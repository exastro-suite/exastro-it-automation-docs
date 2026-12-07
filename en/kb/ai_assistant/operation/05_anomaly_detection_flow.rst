================================================
Detecting Anomalies and Requesting Investigation
================================================

Overview
--------

When an anomaly occurs, a row is written to the AI request sheet after the predefined handling. The AI Assistant feature reads that row and the execution records on a person's instruction, investigates the cause, and prepares a response proposal. For the investigation, it uses read-only operations. Changes are made only after a person has reviewed the proposal and given instructions.
This section introduces the investigation flow and two examples from this project.

Prerequisites
-------------

-  A mechanism that writes anomalies to the AI request sheet is in place (see ":doc:`/kb/ai_assistant/operation/01_flow`")
-  Each row of the AI request sheet has the items anomaly type, target, message, status, result, and AI Assistant memo. The status starts empty (empty means not yet handled)

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are performed by the AI Assistant, and steps without a tag are performed by a person.

1. When a row is written to the AI request sheet, check the row and instruct the AI Assistant to investigate
2. (AI Assistant) Read the row, the Conductor execution history, and the evaluation results (records of rules that matched) to confirm what happened
3. (AI Assistant) Investigate the cause. Use read-only operations such as log checks, inspections, and tests, and make no changes
4. (AI Assistant) Write the cause and the response proposal in the row's result and memo, and set the status to "In progress"
5. Review the response proposal and decide whether to adopt it. For information that can be seen only on screen (the list of items requiring action, the event history), check it on screen and report the result
6. If you adopt the proposal, instruct the AI Assistant to make the change
7. (AI Assistant) Make the change (run plan, have a person review it, and then apply)
8. (AI Assistant) Confirm through inspections and tests that the problem is fixed, write the result in the row, and set the status to "Done"

Example 1: 11 Integration Anomalies (Day 31 from the Start)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

-  A row for an integration anomaly and an item requiring action was written to the AI request. The AI Assistant ran a read-only operation that checks the import log (this operation does not output the details)
-  A person checked the list of items requiring action on screen. All 11 items had expired and were unhandled. 10 of them matched the times of the tests in the previous run, and it was found that the results of the batch allocation in this run had reached test orders left over from before
-  Because there was no harm, the result was "leave as is", and a person marked the 11 items as handled in the list of items requiring action. The row became "Done"

Example 2: When EC2 Was Stopped (Day 36 from the Start)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

-  The Conductor that recovers the Web failed at the first reinstall and ended abnormally. One row was written to the AI request
-  The AI Assistant read the row and the execution history, found that EC2 was stopped, and proposed starting EC2
-  A person gave permission, and the AI Assistant started EC2. It confirmed through the Web test (17 steps) and the inspection that the problem was fixed

Points to Note
--------------

-  Separate operations that investigate from operations that change. The AI Assistant performs the investigating operations, and the changing operations are performed after a person gives permission.
-  Even if you mark items in the list of items requiring action as handled, the number of integration anomalies counted by the inspection does not decrease (it stayed at 15 this time). The integration anomaly table is handled separately.
-  For the same anomaly, events may arrive repeatedly and AI request rows may overlap (when the contents of the list change). Set the status of each row to "Done" one by one.
-  The status of an AI request starts empty. Treat empty as not yet handled.
-  Checking the import log does not output the details. A person checks the details on screen.
-  The AI Assistant's assessment can be wrong. Confirm with the real thing before drawing a conclusion.
-  There is no notification. You cannot notice a row until a person goes to look at the AI request sheet.

