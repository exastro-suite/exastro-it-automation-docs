===============================================
Filling Undecided Items with Provisional Values
===============================================

Overview
--------

Many things remain undecided in a design document. If you redesign during the build, the rework becomes large. This time, provisional values were placed on the undecided items so that the work could move forward. Provisional values are set in a form that can be changed later.
This section introduces the flow of filling undecided items with provisional values.

Procedure
---------

The person who writes the design document proceeds in the following order.

1. List the undecided items. Have the AI Assistant feature identify them. This time, there were 6 items in ver1, and 14 items in ver4, divided into 3 levels

2. For each item, have the AI Assistant feature propose a provisional value, and check it. Set it in a form that can be changed later

   Example: The backup retention period is set to '7 days'. However, make it changeable in operations.

3. Have the design document state clearly that the value is provisional. Have it written separately from what has been decided

4. Separate the items that can be decided only with the actual devices as 'confirm during the build' (see ":doc:`/kb/ai_assistant/design/14_pre_build_check`")

This time, the policy was 'do not let the AI design during execution; decide the details in advance with provisional values'. With this policy, ver6 added the business flow (customers placing orders themselves, the states and transitions of order lines, two-stage cancellation, a 30-minute limit on provisional allocation, 10 types of cross-checks, 6 Lambda functions), and the design document roughly doubled in size (162 KB).

Points to Note
--------------

-  After adding a large amount of content, reread the whole document. In ver6, it was decided not to use Secrets Manager, but a description of 'Secrets Manager rotation' remained in the chapter on monitoring and incident response scenarios. This description remained until ver7 and was fixed in ver8. After adding content, the person who writes the design document attaches the whole design document to the AI Assistant feature and has it cross-check against what has been decided. A person checks the result.
-  Avoid writing 'all decided'. In ver6, 'all design decisions are finalized' was written, but working with the actual devices revealed undecided items, and ver10 rewrote it as '5 undecided items'. Have decided and undecided matters written separately, and keep the undecided ones together with their count.
-  If a provisional value turns out not to match the actual devices, have the design document corrected.

