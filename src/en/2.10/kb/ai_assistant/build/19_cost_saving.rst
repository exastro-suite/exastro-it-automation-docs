====================
Ways to Reduce Costs
====================

Overview
--------

During the build, AWS costs were kept down by stopping or deleting resources when they were not in use. Builds that incur costs were put on hold until the cost policy was decided. After that, the work proceeded under the policy 'Go ahead as long as costs do not become high, but reduce the costs that can be reduced'.
This section introduces how to stop and delete resources to reduce costs, and the procedures for starting and ending operation.

Prerequisites
-------------

-  The cost policy is decided by the person who proceeds with the build (see ":doc:`/kb/ai_assistant/build/01_flow`")
-  The procedures for starting and ending operation are summarized in a procedure document

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are performed by the AI Assistant, and steps without a tag are performed by a person.

1. Decide to put builds that incur costs on hold until the cost policy is decided. This time, they were put on hold until the meeting on day 3 from the start. The policy was decided on day 8 from the start
2. (AI Assistant) Before starting resources, tell the person the length of operation and an estimate of the cost
3. Check the length of operation and the cost estimate, and decide whether to start the resources
4. (AI Assistant) Create a proposal, for each resource type, on whether to stop or delete it when it is not in use. This time, an ALB cannot be stopped, so the application layer is deleted together with its stack. RDS is stopped. EC2 is stopped automatically on weekday nights
5. Check the proposal and decide
6. (AI Assistant) Summarize the procedures for starting and ending operation in a procedure document. Starting has 15 steps, restarting has 5 steps, and ending has 7 steps. The procedure document was corrected every time it was run through once (11 times)
7. (AI Assistant) Create a separate procedure document for deleting everything. It is used when the demo is over and the whole environment is cleaned up. Resources prepared by the environment team are not deleted. The deletion order is the application layer, the receiving process, the data store, and the network foundation
8. When deleting everything, first decide whether to keep the final RDS snapshot (the first item of 'Items to decide first' in the procedure document). If it is kept, the environment can be rebuilt later, but storage costs are incurred and the data also remains. If it is decided not to keep it, the snapshot is also deleted, and the check after deletion confirms that it no longer exists. This time, the day for deleting everything has not been decided, so this has not been decided yet

Points to Note
--------------

-  RDS starts automatically after 7 days even if it is stopped. Add stopping it again to the procedure (for the mechanism that stops it again automatically, see the :doc:`/kb/ai_assistant/operation/index` part).
-  The automatic stop on weekday nights applies only to EC2. RDS and ALB are not stopped.
-  Costs for the application layer start every time it is created. Before creating it, have the length of operation and a cost estimate reported, and check them.
-  The cost reported before starting resources is an estimate that the AI Assistant calculates from the resource types and the operating hours. It does not guarantee the actual billed amount.
-  The estimate this time is based on the resource types and counts (RDS Multi-AZ, 2 EC2 instances, ALB, and so on) and on three cases of operating hours (running all the time, running only during use hours, and while stopped).
-  In a shared account, an attempt was made to check the costs of this system alone separately by using tags and similar means, but it was not possible. When building in a shared account, decide in advance with the environment team how to view costs separately for each system (such as enabling cost allocation tags).

