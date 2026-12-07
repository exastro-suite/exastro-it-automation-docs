==============================
Operations Automation Workflow
==============================

Overview
--------

In the second half of the build (Phases 5 and 6; 8 working days in total), we automated anomaly detection and predefined responses, and set up the AI Assistant feature to support investigating causes. Responsibilities were divided into the following three.

-  OASE: Predefined responses (events, rules, Conductors). Runs automatically, without individual instructions from a person
-  AI Assistant feature: Investigates on a person's instruction and drafts response proposals. Makes the necessary changes after a person has reviewed and instructed
-  People: Decisions on costs, policies, permissions, and whether to adopt a response proposal

What is automatic is the predefined responses and writing to the AI request sheet. The AI Assistant feature starts investigating, and makes changes, only when a person instructs it.
This section introduces the scope that was automated and the order in which it was built.

Prerequisites
-------------

-  The Build part is complete, and the integration between AWS and on-premises is working (devices are named as in the :doc:`/kb/ai_assistant/build/index` part. 01: business API, 02: batch, 03: core database, 04: AWS integration and ITA agent, 05: operations management)
-  ITA is the official release of 2.10.0
-  The OASE agent is installed on 04 (see ":doc:`/kb/ai_assistant/operation/06_oase_agent`")
-  MCP operations: Operations by which the AI Assistant feature calls ITA functions (registering settings, reading records, and so on). MCP is a convention that lets AI call external functions such as ITA

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are performed by the AI Assistant feature, and steps without a tag are performed by a person.

1.  Instruct the AI to automate operations, and tell it which anomalies to fix automatically and which to only investigate
2.  (AI Assistant) Draft the division of responsibilities and the anomalies to fix automatically
3.  Review the draft and decide whether to adopt it (automatic fixes run at most once per execution. Costs, policies, and permissions are also decided by a person)
4.  (AI Assistant) Build the mechanism that passes the active flag, the status list on 04, the AI request sheet, and AWS-side anomalies to the status list
5.  (AI Assistant) Create a guide on how to arrange the Conductors
6.  Following the guide, create the Conductors on the ITA screen (the MCP operations available in this environment could not create Conductors)
7.  (AI Assistant) Register the OASE labels, label assignments, filters, actions, and rules
8.  Register the event collection on the ITA screen (the MCP operations available in this environment could not register it)
9.  Install the OASE agent on 04 (see ":doc:`/kb/ai_assistant/operation/06_oase_agent`")
10. (AI Assistant) Deliberately cause anomalies and test automatic recovery (see ":doc:`/kb/ai_assistant/operation/09_failure_injection_test`")
11. During operation, when a row is written to the AI request sheet, look at the row and instruct the AI Assistant feature to investigate
12. (AI Assistant) Read the row and the execution records, investigate the cause, and present a response proposal
13. Review the response proposal, decide whether to adopt it, and instruct the change if it is adopted

The scope automated this time is shown below, by route. There are three routes.

-  Event route: The status list on 04 returns anomalies it detected itself (business API, DB, batch, integration cron) as events. The OASE agent reads them every 60 seconds. An event matches a rule, a Conductor runs, and one row is written to the AI request
-  Inspection route: A scheduled-execution Conductor runs the AWS-side inspection and writes the result to S3. The status list reads that result and returns it as events. After that, it is the same as the event route. The scheduled execution itself does not go through OASE, but the events of the inspection results are passed to OASE. Web, EC2, ALB, integration anomalies, action required, and items near or past their expiry use this route
-  Scheduled-execution-only route: A scheduled-execution Conductor handles the anomaly directly. It does not go through OASE, rules, or the AI request

For anomalies on the event route and the inspection route, the response is taken when the event matches a rule and the active flag is on (items near or past their expiry are an exception and run regardless of the flag). In the 'Route and Conditions' column of the table, each row lists its own conditions in addition to these common conditions.

.. list-table::
   :header-rows: 1

   * - Anomaly
     - Route and Conditions
     - Automatic Action
   * - nginx or web application anomaly
     - Inspection route. The AWS-side inspection detects it by checking the web application's response inside each EC2. The scheduled execution (at 15 minutes past every hour) runs the inspection only when the active flag is on
     - In one execution, reinstalls nginx and the web application, and checks the responses of nginx and the web application inside each EC2. If an intermediate check fails, it ends abnormally at that point
   * - EC2 stopped, ALB anomaly
     - Inspection route. The same inspection detects it (for the ALB, it checks things such as whether the number of healthy targets matches the number of EC2 instances)
     - When it is detected and matches a rule, the same Conductor runs. However, only nginx and the web application are reinstalled, and there are no steps that operate EC2 or the ALB. The check also covers only the responses inside each EC2 and does not go through the ALB, so an anomaly caused by the ALB may pass the check and end normally without being fixed. When EC2 is stopped, the first reinstallation fails and the Conductor ends abnormally (confirmed in testing)
   * - Business API stopped
     - Event route. The status list checks the business API's response
     - Reinstalls the business API and verifies it with the evaluation included in the reinstallation. If it passes, it ends normally. If not, it ends abnormally
   * - Integration stopped (the integration cron is enabled, but no inventory has been sent for a certain time)
     - Event route. The status list checks it
     - Re-enables the integration cron and verifies it with the evaluation. If it passes, it ends with a warning (the warning notifies that it has been fixed). If not, it ends abnormally
   * - DB or batch anomaly. The status list's check failed (status_error)
     - Event route. The status list checks it
     - Does not fix it. Ends with a warning
   * - Integration anomaly (record of an import anomaly), action required (record of a web application action required), other AWS-side inspection NG, inspection item unreadable (ERROR)
     - Inspection route. The AWS-side inspection detects them by checking these records. At 15 minutes past every hour, only when the active flag is on
     - Does not fix it. Ends with a warning
   * - Item near its expiry (caution), item past its expiry (NG)
     - Inspection route. The scheduled execution (every day at 09:30) runs the same inspection as the hourly inspection, with the setting that also writes expiry cautions (WARN), and writes the result to S3. Caution and NG are handled by the same rule. Runs regardless of the active flag
     - Does not fix it. When it is detected for the first time and the event matches a rule, one row is written to the AI request (no rows are added while the same state continues). The notifying Conductor ends with a warning when the active flag is on, and ends normally when it is off
   * - A stopped RDS started automatically after 7 days
     - Scheduled-execution-only route. At 5 minutes past every hour. Only when the active flag is off
     - Checks the RDS status. If it is running, it stops it. If it is already stopped, it does nothing. If stopping fails, the Conductor only ends abnormally and nothing is written to the AI request. When the active flag is on, it does not stop it
   * - Known anomaly while the active flag is off (except items near or past their expiry)
     - The event arrives but does not match a rule
     - Does nothing. It remains in the event history only as an 'Unknown' event. No fixing action is taken and nothing is written to the AI request
   * - Event whose type matches none of the categories
     - The event arrives but does not match a rule
     - Does nothing. It remains in the event history only as an 'Unknown' event. No fixing action is taken and nothing is written to the AI request

..

-  Writing to the AI request: On the event route and the inspection route, an event that matches a rule has one row written to the AI request, whether it was fixed or not. The result can be seen from how the Conductor ended (normal, warning, abnormal). The scheduled-execution-only route (stopping the RDS again) does not write to the AI request.
-  Checking the automatic fixes: For the three of nginx and the web application, the business API, and the integration, a check is performed after reinstallation. If the check fails, the Conductor ends abnormally. No retry branch is included in the Conductors.
-  Anomaly categories: They are decided by the event type. An anomaly of the same type is classified under the existing rule even if its content is new. Even when a new item is added to the AWS-side inspection, the type starts with aws:, so it is classified as 'other AWS-side inspection NG'.
-  'Unknown': An event that did not match a rule. There are two causes: when the active flag is off, and when the type matches none of the categories.
-  Targets of the expiry inspection: Access keys and the ALB certificate. Access keys are inspected from two viewpoints. If the number of days to the expiry date entered in the inspection sheet is within the warning days (30 days this time), it is a caution (WARN), and past it, it is NG. If the number of days since the key creation date in the IAM record is 150 or more, it is a caution, and 180 or more, it is NG. For the ALB certificate, it is a caution if the expiry is within the warning days, and NG once past it. In addition, for the certificate, it is NG when there is no issued certificate with a name tag, and a caution when the key type is not RSA-2048.

.. image:: /images/ja/knowledge/ai_assistant_operation/01_flow_1.svg
   :alt: Flow from an anomaly occurring to the AI Assistant feature investigating

Points to Note
--------------

-  What is automatic is the predefined responses and writing to the AI request. The AI Assistant feature starts investigating, and makes changes, only when a person instructs it.
-  'One execution' means one execution of a Conductor. Within it, the fixing action runs only once.
-  The reason a Conductor does not run repeatedly for the same anomaly is how event IDs are assigned. The status list creates the ID from 'type, time first found, active flag'. While the same anomaly continues and the flag does not change, the ID stays the same. The OASE event collection distinguishes events by the ID field (the deduplication setting is not used). The OASE agent does not register an event with the same ID again. In testing, an event with the same ID was not delivered again even after the event's validity period (1 hour) had passed.
-  Once an anomaly disappears, the status list discards the record, and when it occurs again, it assigns an ID with a new time. The ID also changes when the active flag changes. In both cases, it becomes a new event and is treated as a separate execution. In testing, after the flag was turned on, an event with a new ID matched a rule and became a separate Conductor execution. If the flag changes while an expired state continues, the same expiry row may be written to the AI request one more time.
-  While the active flag is off, the fixing action does not run even for on-premises anomalies, and nothing is written to the AI request. You will not notice until you look at the event history on the screen.
-  The expiry is inspected every day at 09:30 even while the active flag is off. When it is found for the first time and the event matches a rule, one row is written to the AI request. While the same state continues and the event ID does not change, the same event is not registered again, so a new row is not created every day. Normally, it takes up to about 1 day to be found. If the inspection is delayed or fails, it may take even longer. There is no notification, so you will not notice until a person goes to look at the AI request.
-  The access key expiry date is entered by a person in the inspection sheet. When a key is recreated, fix the date. If you do not, the expiry evaluation keeps using the old date.
-  Records when an inspection fails are as follows. When an inspection item cannot be read (for example, there is no response), that item becomes ERROR, becomes an event, and is written to the AI request. Items that cannot be read due to missing permissions (DENIED) do not become events. When the inspection result cannot be written to S3, the inspection Movement stops, and an abnormal end remains in the Conductor's execution history. At this time, the S3 file keeps its previous content, so the previous events remain. When the status list cannot read S3, it becomes a status_error event.
-  The hourly inspection and the daily expiry inspection write to the same S3 file. The hourly inspection does not write expiry cautions (WARN), so an expiry caution appears in the status list until the next inspection rewrites it. While the active flag is on, the next hourly inspection (at 15 minutes past every hour) rewrites it. While it is off, the hourly inspection does not run, so the caution remains until the next daily inspection at 09:30. While the caution continues, the ID stays the same.
-  When an expiry caution (WARN) becomes NG because the expiry has passed, the event type changes, so it becomes a new event and a separate row is written to the AI request. While the active flag is on, the expiry caution is written every day at 09:30 and disappears at the next hourly inspection. The status list discards the record of a disappeared anomaly and assigns a new ID when it appears again, so an expiry caution row may be written every day.
-  The status list returns a status_error event when its own checks (API, DB, batch, integration, S3 reading) fail. There is no mechanism to detect and turn into an event the case where the status list program itself stops. If the status list stops, no events are delivered at all.
-  There is no mechanism that automatically makes an unknown anomaly known after the AI Assistant feature has investigated it. To add a rule, a person instructs it and the AI Assistant feature registers it (see ":doc:`/kb/ai_assistant/operation/08_auto_fix_approval`").
-  An anomaly that the status list does not detect does not become an event either.
-  Notification destinations (notifications) are not configured. Operation relies on a person going to look at the AI request sheet and the Conductor's execution history. Who looks, and how often, is not defined in this configuration. An anomaly may be left unattended until someone checks.
-  With the MCP operations available in this environment, creating Conductors and registering event collection were not possible, so they were done on the ITA screen. The event history also cannot be read via MCP, so it is viewed on the screen. The AI Assistant feature prepares a guide for the steps done on the screen.
-  The AWS side is inspected every hour (when the active flag is on). The time until detection varies with when the anomaly occurred, and waiting for execution and processing time are added. On the on-premises side, the status list is read every 60 seconds.

