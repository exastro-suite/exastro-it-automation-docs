================================================
Checking When an Anomaly Does Not Match an Event
================================================

Overview
--------

If you caused an anomaly but the Conductor does not run, check in order how far the event has progressed. This time, an event that arrived while the active flag was off did not arrive again even after the flag was turned on, and it did not match a rule.
This section introduces a table for narrowing down the cause from the symptom, and the course of events this time.

Prerequisites
-------------

-  The OASE agent is running (see ":doc:`/kb/ai_assistant/operation/06_oase_agent`")
-  The evaluation results (records of rules that matched) and the Conductor execution history can be read with the MCP operations available in this environment. The event history cannot be read, so check it on screen

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are performed by the AI Assistant, and steps without a tag are performed by a person.

1. Report that an anomaly was caused but nothing runs automatically, and instruct the AI Assistant to investigate
2. (AI Assistant) Read the evaluation results and the Conductor execution history, and confirm whether a rule matched
3. Check the event history on screen, and report the event status and the labels (type, active flag, and work number (a number that indicates which response an event is linked to; it is determined from the event type by label assignment))
4. (AI Assistant) Narrow down the cause by checking against the following table
5. (AI Assistant) Prepare a fix proposal
6. Review the proposal and decide whether to adopt it. If you adopt it, instruct the AI Assistant to fix it
7. (AI Assistant) Make the fix (run plan, have a person review it, and then apply)
8. (AI Assistant) Confirm that a new event matches a rule

.. list-table::
   :header-rows: 1

   * - Symptom
     - Cause
     - Check and fix
   * - There is no event in the event history
     - The agent is not running. The status list is not returning anything. The event collection settings
     - Check whether the agent log shows event collection. Check the response of the status list
   * - The status is "Unknown" and the active flag is off
     - While the flag is off, no rule matches (correct behavior)
     - Turn the flag on. An event with a new ID arrives
   * - The status is "Unknown", the flag is on, and there is no work number
     - The type does not match any label assignment
     - Add a label assignment (the AI Assistant registers it on a person's instruction)
   * - The status stays "Under review" and does not progress
     - The evaluation process is not progressing
     - See ":doc:`/kb/ai_assistant/operation/12_judgment_stopped`"
   * - A rule matched, but the Conductor does not run or fails
     - The action settings. The Conductor
     - Read the Conductor execution history and the evaluation results
   * - The anomaly continues, but no new event arrives
     - An event with the same ID does not arrive again
     - Fix the anomaly once so that it disappears. When the active flag changes, it becomes a new event

..

Course of Events This Time (Day 31 from the Start)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

-  While the active flag was off, 4 events arrived and became "Unknown". The ID consisted only of the type and the first detected time
-  Even after the flag was turned on, events with the same ID did not arrive again. The AI Assistant assumed that the events would arrive again and match the rule after the event validity period (1 hour) passed, and waited about 45 minutes, but the assumption was wrong
-  The active flag was added to the end of the ID in the status list. When the flag changes, the ID becomes new, so new events arrived and the 4 events matched the rule

Points to Note
--------------

-  Confirm an assumption with the real thing before waiting. Before waiting, check the event history and the evaluation results.
-  The OASE agent does not register an event with the same ID again. Even if the anomaly continues, no new event arrives.
-  The event history cannot be read with the MCP operations available in this environment, so a person checks it on screen and reports it.
-  If the event type does not match any classification, it remains "Unknown". Rules are added only when a person instructs it (see ":doc:`/kb/ai_assistant/operation/08_auto_fix_approval`").

