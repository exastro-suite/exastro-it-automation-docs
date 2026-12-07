==============================================================
Checking Automatic Recovery with Deliberately Caused Anomalies
==============================================================

Overview
--------

We confirmed that automatic recovery works by deliberately causing anomalies. We tested three cases: the business API, the integration, and the Web. The business API and the integration were fixed automatically. For the Web, EC2 was stopped, so it was not fixed automatically, and it was fixed when a person gave permission for the AI Assistant's proposal. Because the environment is started up, costs are incurred. The whole process takes about 4 to 5 hours (about 2 hours to start up, 1.5 to 2 hours to test, and about 40 minutes to clean up).
This section introduces the order of testing and what to look at.

Prerequisites
-------------

-  The rules, the Conductor, and the scheduled execution are in place (see ":doc:`/kb/ai_assistant/operation/01_flow`")
-  For the Conductor that recovers the Web, a person created a corrected version on screen (JSON import). The action was reassigned, and the old Conductor was retired
-  A procedure for starting up the environment exists (see ":doc:`/kb/ai_assistant/operation/03_scheduled_stop_start`")

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are performed by the AI Assistant, and steps without a tag are performed by a person.

1.  Instruct the AI Assistant to test automatic recovery, and decide the date
2.  (AI Assistant) Confirm the configuration of the rules, label assignment, actions, Conductor, and inspection against the real environment, and create the plan
3.  Review the plan and the cost estimate, and decide whether to start up the environment
4.  (AI Assistant) Start the operation
5.  (AI Assistant) Run only the verification of the Conductor that recovers the Web first, and confirm that the nginx and Web application responses are normal on both servers. Run the inspection, and confirm that the Web item becomes OK
6.  (AI Assistant) Stop the business API
7.  (AI Assistant) Wait until a rule matches and the Conductor ends normally, and confirm. Confirm that the anomaly in the status list disappears and that a row is written to the AI request
8.  (AI Assistant) Set the integration cron to remain enabled and change the inventory interval to 30 minutes
9.  (AI Assistant) Wait until a rule matches and the Conductor ends with a warning, and confirm. Return the interval to 1 minute
10. (AI Assistant) Stop EC2 and run the inspection manually
11. (AI Assistant) Confirm that the Conductor that recovers the Web ended abnormally and that one row was written to the AI request
12. (AI Assistant) Read the row and the execution history, and propose starting EC2
13. Review the proposal and give permission
14. (AI Assistant) Start EC2, and confirm through the Web test and the inspection that the problem is fixed
15. (AI Assistant) Write the result in the AI request row and set the status to "Done"
16. (AI Assistant) Clean up (see ":doc:`/kb/ai_assistant/operation/03_scheduled_stop_start`")

The results (Day 36 from the start) are as follows.

.. list-table::
   :header-rows: 1

   * - What was tested
     - Result
   * - Stop the business API
     - Ended normally in about 2 minutes 46 seconds (fixed automatically)
   * - Change the integration cron interval
     - Ended with a warning in about 5 minutes (fixed automatically)
   * - Stop EC2
     - The Web Conductor ended abnormally. It was started and fixed through the AI Assistant's proposal

..

Points to Note
--------------

-  Test the Web before the automatic stop at 20:30.
-  For the integration, if you stop cron, it counts as 'deliberately stopped' and no event is generated. Keep it enabled and change the inventory interval instead.
-  The AWS-side inspection runs at 15 minutes past every hour, so waiting takes up to 1 hour. Run it manually.
-  We did not test the flow in which only the Web application stops and is fixed automatically, because there was no means to stop only the Web application. This is a separate issue.
-  For the same anomaly, events arrived repeatedly and the AI request rows overlapped (13 rows). All of them were set to "Done".
-  When EC2 is stopped, the inspection shows drift and ERROR in the counts. They disappear when it is started.
-  If a Playbook has no no_log, values such as access keys appear in the execution log. An execution log in which they have appeared cannot be deleted with MCP operations. If a usable key appears in a log, treat it as leaked, recreate the key, and disable the old key (see ":doc:`/kb/ai_assistant/operation/11_secret_protection`" and ":doc:`/kb/ai_assistant/build/20_secret_protection`" in the :doc:`/kb/ai_assistant/build/index` part). Before testing, check the Playbook's no_log.

