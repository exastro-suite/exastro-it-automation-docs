==============================
Setting Up Scheduled Execution
==============================

Overview
--------

Inspections and the RDS re-stop are performed by running a Conductor automatically at fixed times. Four scheduled executions were registered. The scheduled executions themselves do not go through OASE and run the Conductor directly. However, events generated from the results written by the inspection's scheduled execution are passed to OASE, and if they match a rule, they are written to the AI request (see ":doc:`/kb/ai_assistant/operation/01_flow`").
This section introduces the registered scheduled executions and how to proceed with registration.

Prerequisites
-------------

-  The Conductors are ready (see ":doc:`/kb/ai_assistant/operation/01_flow`". The Conductors could not be created with the MCP operations available in this environment, so they were created on the ITA screen)
-  The Movements inside a Conductor run with their own individual operations. The starting-point operation specified in the scheduled execution is used only for registration

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are performed by the AI Assistant, and steps without a tag are performed by a person.

1. Tell the AI Assistant the work to run at fixed times and the conditions for running it
2. (AI Assistant) Draft the times. Offset the minutes from the other scheduled executions
3. Check the draft and decide
4. (AI Assistant) Prepare a guide for arranging the Conductor and the starting-point operation
5. Look at the guide and create the Conductor on the ITA screen
6. (AI Assistant) Register the scheduled execution. Select the Conductor and the starting-point operation by name, and enter the start date and time, the cycle, the interval, the days of the week, and the time (the scheduled execution screen could be written to with the MCP operations available in this environment)
7. (AI Assistant) Check the next execution date and time and the status (running)
8. (AI Assistant) After the scheduled execution has run, check how it ended (normal, warning, abnormal) in the Conductor's execution history

The four scheduled executions registered this time are as follows.

.. list-table::
   :header-rows: 1

   * - Scheduled execution
     - Cycle
     - Action
   * - RDS re-stop
     - 5 minutes past every hour
     - Stops RDS when the in-operation flag is off. Does nothing when it is on
   * - AWS-side inspection
     - 15 minutes past every hour
     - Runs the inspection (AWS and on-premises) only when the in-operation flag is on
   * - Expiry inspection
     - Every day at 09:30
     - Inspects expiry regardless of the in-operation flag
   * - Turn the flag off
     - 20:35 on weekdays
     - Turns the flag off if the in-operation flag is on and EC2 is stopped

..

Points to Note
--------------

-  The shortest cycle that could be selected in this environment was every hour (cycle: hour, interval: 1). The minute of the start date and time becomes the minute of each hourly execution.
-  The times were offset so that they do not overlap (5 minutes past every hour, 15 minutes past every hour, every day at 09:30, 20:35 on weekdays).
-  To run only on weekdays, Monday to Friday were specified in a single scheduled execution.
-  The user who registered the scheduled execution is recorded as the execution user. This time, it is the account used by the AI Assistant. The scheduled execution runs with that account's permissions.
-  While a work suspension period (start and end date and time) is set, the scheduled execution does not run. It returns automatically after the end time. Set it on the RDS re-stop every time operation starts (see ":doc:`/kb/ai_assistant/operation/03_scheduled_stop_start`").
-  The scheduled execution that runs the inspection was registered after the OASE agent that receives events had been installed.
-  The scheduled executions themselves do not go through OASE, and the Conductor results are not written to the AI request. However, events generated from the inspection results are passed to OASE, and if they match a rule, they are written to the AI request. For a scheduled execution that does not go through events, such as the RDS re-stop, check it in the Conductor's execution history. There is no notification, so a failure (abnormal end) of a scheduled execution goes unnoticed until a person looks.
-  Check the Movements inside the result of a scheduled execution in the execution record.

