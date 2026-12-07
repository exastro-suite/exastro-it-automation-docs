=================================
Progress of Operations Automation
=================================

Overview
--------

Operations automation was carried out in build phases 5 and 6 (day 27 to day 37 from the start; 8 working days in total). Eight operations automation tasks were added to the work plan (83 tasks became 91). Of these, 2 were put on hold, 2 were found unnecessary, and 2 were merged into other tasks. The remaining 85 tasks were all completed.
This section introduces how the automation progressed, in order, and what was learned along the way. The period is given as the number of days elapsed since the start.

Prerequisites
-------------

-  Build phases 1 to 4 of the :doc:`/kb/ai_assistant/build/index` part are finished (see ":doc:`/kb/ai_assistant/build/01_flow`" in the :doc:`/kb/ai_assistant/build/index` part)

Procedure
---------

Operations automation progressed in the following order.

.. list-table::
   :header-rows: 1

   * - From start
     - What was done
   * - Day 27
     - Add the 8 operations automation tasks to the work plan. Create the in-operation flag and the status list in 04
   * - Day 28
     - Create the mechanism that passes AWS-side anomalies to the status list, and the AI request sheet. Confirm the automatic stop at 20:30 on weekdays
   * - Day 29
     - Set up OASE labeling and filters. Create 8 Conductors and the scheduled executions. The RDS re-stop runs automatically for the first time
   * - Day 30
     - Start the OASE agent in 04. Set up the rules and actions
   * - Day 31
     - The chain of anomaly, OASE, Conductor, AI request, and AI Assistant investigation works from end to end
   * - Day 34
     - Find and fix 2 missing points in the Conductor that recovers the Web by reading how it is built. Put the notification destination on hold
   * - Day 36
     - Deliberately cause anomalies to test automatic recovery. The business API and the integration are fixed automatically. For the Web, a person approves the AI Assistant's proposal and it is fixed
   * - Day 37
     - Replace ITA with the official release of 2.10.0. Complete all the tasks in the plan

..

Points to Note
--------------

-  At first, OASE was put on hold because it was judged to have no use, and Conductor was not going to be used. Once operations automation started, these two became central. Items put on hold at the beginning of the build should be reviewed later.
-  The AI Assistant's assessment can be wrong. It assumed that after expiry, the event would arrive again and match the rule, and we waited about 45 minutes, but the assumption was wrong. The cause was that the event ID did not have the in-operation flag (see ":doc:`/kb/ai_assistant/operation/07_event_not_matched`"). Check the assumption against the real system before waiting.
-  Even when an anomaly occurs, the event may stay 'under review' and evaluation may not proceed. This time, it was noticed on day 36, when anomalies were deliberately caused as a test. Evaluation was resumed by restarting the evaluation process on the ITA server. For how to tell that this has happened, and what to keep before restarting, see ":doc:`/kb/ai_assistant/operation/12_judgment_stopped`".
-  The notification destination has not been decided. Even if evaluation does not proceed, no notification arrives, so a person needs to check the event history to see whether 'under review' continues (see ":doc:`/kb/ai_assistant/operation/01_flow`").

