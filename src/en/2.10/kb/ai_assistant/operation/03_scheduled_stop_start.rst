============================================
Automatic Stop and Restart During Idle Hours
============================================

Overview
--------

Resources are stopped during idle hours to reduce costs. The 2 EC2 instances stop automatically at 20:30 on weekdays, according to the environment's rules. RDS and ALB do not stop automatically. RDS is stopped at 5 minutes past every hour when the in-operation flag is off. ALB cannot be stopped, so the application layer is deleted together with its stack.
This section introduces what stops and what does not, the procedure for ending operation, and the procedure for resuming it.

Prerequisites
-------------

-  The in-operation flag and the scheduled executions are in place (see ":doc:`/kb/ai_assistant/operation/01_flow`" and ":doc:`/kb/ai_assistant/operation/04_scheduled_execution`")
-  The procedures for starting and ending operation are summarized in a procedure document (see ":doc:`/kb/ai_assistant/build/19_cost_saving`" in the :doc:`/kb/ai_assistant/build/index` part)

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are performed by the AI Assistant, and steps without a tag are performed by a person.

Ending Operation
^^^^^^^^^^^^^^^^

1.  Give an instruction to end operation
2.  (AI Assistant) Wait at least 10 minutes after the last Web test (to allow the test order to reach the on-premises side and the result to come back), then use the inspection to check that integration anomalies and items requiring action have not increased compared with when operation started
3.  If they have increased, view the list of items requiring action on the screen and check the contents. If there is no problem and they can be confirmed as leftovers such as test orders from the previous operation, mark them as handled in the list and continue. If the cause is unknown, give an instruction to investigate before stopping. A person decides whether to stop or to give priority to handling them (the procedure document does not define how to decide)
4.  (AI Assistant) Turn the in-operation flag off (do this first)
5.  (AI Assistant) Stop the cron of the 02 batch, and confirm that the remaining import and allocation items are 0
6.  If the remaining items are not 0, decide whether to stop as is or to wait for processing to finish (the procedure document does not define how to decide). If you stop as is, the remaining items are processed in the next operation, and orders more than 30 minutes past provisional allocation expire immediately. If you wait, give an instruction to re-enable the 02 cron. Once the remaining items reach 0, return to step 5, stop the cron, and confirm again that the remaining items are 0
7.  (AI Assistant) Stop the integration cron of 04 (confirm that all rows are disabled)
8.  (AI Assistant) Disable the receiving process (confirm that the 4 rules are disabled)
9.  (AI Assistant) Delete the application layer together with its stack (about 3 minutes)
10. RDS is stopped by the scheduled execution (RDS re-stop) at the next 5 minutes past the hour. If you are in a hurry, give an instruction to stop RDS (about 7.5 minutes)
11. (AI Assistant) Record the date and time of the stop and the date and time of the automatic start after 7 days

The checks before stopping cover the following.

-  Items defined in the procedure document and checked: at least 10 minutes have passed since the last Web test; the increase or decrease in integration anomalies and items requiring action; the remaining import and allocation items of 02 are 0; all rows of the 04 cron are disabled; the 4 rules of the receiving process are disabled.
-  Items not defined in the procedure document: confirming that processing running at the time of the stop has completed; checking files waiting to be sent or received in S3 (they are left as they are, without checking); checking orders in progress; how to handle remaining items that are not 0 (a person decides).
-  How processing that is not defined is handled: the 02 batch runs every minute by cron, and only one runs at a time. Allocation is done in one transaction per order, and the 04 import in one transaction per file, so no intermediate state remains even if processing stops. Disabling a cron row does not stop an execution that is already running, and it runs to the end. Items that were not processed remain as unprocessed rows in the DB or as files in S3, and are processed the next time operation starts. Old test orders are recorded as integration anomalies (in S3, they are deleted after 7 days).
-  To check whether running processing has finished: after stopping the cron, count the remaining import and allocation items again (this is an example of a check, not a procedure defined in the procedure document).

Resuming Operation (When Only the 20:30 Automatic Stop Has Happened)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

This is the procedure for when the ending procedure has not been performed (when only EC2 is stopped). The receiving process and the cron of 02 and 04 remain enabled, so there is no need to restore them. RDS was stopped by the re-stop at 21:05, after the flag was turned off at 20:35. For each operation, run plan and check it, and then apply. A person confirms the RDS start before apply.

1. Give an instruction to continue operation
2. (AI Assistant) Set a work suspension period on the scheduled execution for the RDS re-stop (the start is now; the end is a time that includes all the 5-minutes-past-the-hour times until the procedure finishes, including the time for the person to confirm)
3. (AI Assistant) If RDS is stopped, start it first (about 9 minutes). A person confirms before the start
4. (AI Assistant) Check the state of EC2 and start it (about 1 minute). nginx and the Web application start automatically
5. (AI Assistant) Run the Web test (17 stages)
6. (AI Assistant) Turn the in-operation flag on (do this last). After 1 to 2 minutes, check whether the event matched the rule
7. (AI Assistant) Remove the work suspension period (even if you forget to remove it, it returns automatically at the end time)

Resuming Operation (After the Ending Procedure)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

This is the procedure for restoring what was stopped by the ending procedure. It follows the same order as the 15 stages (stage 0 to stage 14) for starting operation in the procedure document. Steps 2 to 16 correspond to the 15 stages. Enabling the receiving process and resuming the cron are done after the application layer, the DB connection, and the Web application are running, and the in-operation flag is turned on last.

Stages 0 to 14 are run in sequence, but for each stage, create a new operation, run plan, check the result, and then apply. A person always confirms the following operations before apply: starting RDS (stage 1), creating the application layer (stage 3), and deleting data past the retention period (stages 7 and 8). The work suspension period keeps counting while a person is confirming, so decide the end time including the confirmation time.

1.  Give an instruction to start operation
2.  (AI Assistant) Stage 0: Set a work suspension period on the scheduled execution for the RDS re-stop (the start is now; the end is a time that includes all the 5-minutes-past-the-hour times until the procedure finishes, including the time for the person to confirm)
3.  (AI Assistant) Stage 1: Start RDS (about 9 minutes). A person confirms before the start
4.  (AI Assistant) Stage 2: Check the latest AMI
5.  (AI Assistant) Stage 3: Create the application layer (about 4 minutes). Wait until both instances are Online. A person confirms before creation
6.  (AI Assistant) Stage 4: Set up the DB connection
7.  (AI Assistant) Stage 5: Deploy nginx
8.  (AI Assistant) Stage 6: Deploy the Web application
9.  (AI Assistant) Stage 7: Check the number of data items in RDS that are past the retention period. If it is not 0, wait for a person's decision. A person confirms before deletion
10. (AI Assistant) Stage 8: Check the number of data items in the core database that are past the retention period. If it is not 0, wait for a person's decision. A person confirms before deletion
11. (AI Assistant) Stage 9: Enable the receiving process. Old orders more than 30 minutes past provisional allocation expire immediately
12. (AI Assistant) Stage 10: Turn on the integration cron of 04 (first, send the product master once)
13. (AI Assistant) Stage 11: Enable the cron of the 02 batch
14. (AI Assistant) Stage 12: Check with the Web test, screen capture, and inspection (AWS and on-premises)
15. (AI Assistant) Stage 13: Turn the in-operation flag on (do this last). After 1 to 2 minutes, check whether the event matched the rule
16. (AI Assistant) Stage 14: Remove the work suspension period

When RDS is started for maintenance, turn the in-operation flag on in the same way (set the reason to 'maintenance').

.. list-table::
   :header-rows: 1

   * - Time
     - Action
   * - 20:30 on weekdays
     - The 2 EC2 instances stop according to the environment's rules. RDS and ALB do not stop
   * - 20:35 on weekdays
     - If the in-operation flag is on but EC2 is stopped, the scheduled execution turns the flag off (it does not look at RDS)
   * - 5 minutes past every hour
     - When the in-operation flag is off, the scheduled execution stops RDS. If it is already stopped, nothing happens

..

Points to Note
--------------

-  The automatic stop at 20:30 on weekdays applies to EC2 only. RDS and ALB do not stop. EC2 can be started manually the next day (it began running in about 25 seconds, and nginx and the Web application also started automatically).
-  Even if RDS is stopped, it starts automatically after 7 days. If the in-operation flag is off, it is stopped again at 5 minutes past every hour. While the flag is on, it is not stopped.
-  At 20:35, the flag is turned off only when the flag is on and EC2 is stopped. It is not turned off while EC2 is running.
-  Set the end time of the work suspension period so that it includes all the 5-minutes-past-the-hour times until the flag is turned on, including the time a person spends confirming. If the procedure takes longer and the end time will not be met, move it later before the end time passes. If it passes, the re-stop may run before the flag is turned on and stop RDS. If that happens, set the work suspension period and redo the procedure from starting RDS.
-  If you run the stop operation while RDS is still starting, it ends with an error without changing anything. Stop it after the start has finished.
-  Check that the number of stages in the procedure document matches the number of steps in this text. The resume procedure describes the 15 stages of the procedure document one by one. When the procedure document is revised, revise this procedure too.
-  ALB cannot be stopped. To reduce costs, the application layer is deleted (see ":doc:`/kb/ai_assistant/build/19_cost_saving`" in the :doc:`/kb/ai_assistant/build/index` part).

