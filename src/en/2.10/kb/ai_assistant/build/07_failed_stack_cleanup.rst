===========================================================
Cleaning Up After a Failed Creation and Deletion Protection
===========================================================

Overview
--------

When creating a stack fails, a leftover failed stack gets in the way of a retry. This time, we decided to 'delete the stack if creation fails', to 'set a time after which creation is aborted', and to 'set termination protection only after creation succeeds'.
This section describes what happens on a failure and the procedure for deleting.

Prerequisites
-------------

-  CloudFormation stacks are created from the ITA Playbook shared by the four stacks (see ":doc:`/kb/ai_assistant/build/06_cloudformation_plan_apply`")

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are performed by the AI Assistant, and steps without a tag are performed by a person.

1. Instruct the AI Assistant to prepare a proposal for what happens when creation fails and the procedure for deleting
2. (AI Assistant) Prepare proposals a to d below

   -  | a\. What happens when creation fails (on_create_failure). Choose from DO_NOTHING, ROLLBACK, and DELETE. It cannot be used together with disable_rollback. This time, DELETE (delete the stack if creation fails) was chosen
   -  | b\. The time after which creation is aborted, for each stack (create_timeout, in minutes). This time, 40 minutes for the data store, and 20 minutes for the application layer and the receiving process
   -  | c\. Termination protection. Set it after creation succeeds. The application layer is deleted every time, so no termination protection is set
   -  | d\. The procedure for deleting. Deleting the application layer stack takes about 3 minutes. Empty the S3 bucket before deleting it. An ALB cannot be stopped, so delete the whole stack. RDS can be stopped (it starts automatically after 7 days, so stop it again). For RDS, the setting was made so that a snapshot remains when the stack is deleted (DeletionPolicy set to Snapshot). Because the snapshot remains even after the stack is deleted, storage charges apply and the data is kept (for how to handle deleting everything, see ":doc:`/kb/ai_assistant/build/19_cost_saving`")

3. Check the proposals and decide
4. (AI Assistant) Put the decisions into the Playbook and templates. The module checks the creation, update, and deletion status every 5 seconds and waits until it completes. The module's wait has no upper limit, so set the time after which creation is aborted for each stack (b in step 2). For waiting on change set creation, an upper limit is set in the Playbook (600 seconds this time), and if it is exceeded, the change set is deleted and the run stops

Points to Note
--------------

-  When the cause of a failure cannot be seen (for example, in a no_log task), look at the stack events or the CloudTrail event history, depending on the type of error (see ":doc:`/kb/ai_assistant/build/09_aws_parameter_values`"). This time, the cause of the rejection in the first apply of the network foundation was found in CloudTrail.
-  RDS starts automatically after 7 days. Do not forget to stop it again after stopping it (see the :doc:`/kb/ai_assistant/operation/index` part).
-  An ALB cannot be stopped. To reduce costs, delete the application layer together with the whole stack and recreate it when needed (see ":doc:`/kb/ai_assistant/build/19_cost_saving`").

