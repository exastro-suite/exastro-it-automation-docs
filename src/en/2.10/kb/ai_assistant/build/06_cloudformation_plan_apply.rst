========================================================
Procedure for Creating AWS Resources with CloudFormation
========================================================

Overview
--------

The AWS build was done by creating CloudFormation stacks from ITA. There are four stacks (network foundation, data store, application layer, and receiving process). Before creating anything, the content is checked with plan, and after that it is created with apply.
In this knowledge article, checking the changes is called plan, and actually applying them is called apply. These are not the names of CloudFormation features. They are the names of the two ways the ITA work was run this time.
This section describes how to proceed with plan and apply.

Prerequisites
-------------

-  A Playbook shared by the four stacks (stack operations), small Playbooks that pass the differences between stacks (the template to use, the time after which creation is aborted, and termination protection), and a parameter sheet are registered in ITA (for how to create them, see ":doc:`/kb/ai_assistant/build/21_small_iteration`")
-  The shared IAM user has the necessary permissions (see ":doc:`/kb/ai_assistant/build/05_aws_permissions`")

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are performed by the AI Assistant, and steps without a tag are performed by a person.

1. Tell the AI Assistant which stack to create, and instruct it to start with plan
2. (AI Assistant) Create a new operation for every execution. For rows with the same values, copy the previous row and write the source of the copy in the remarks
3. (AI Assistant) Set 'how to run' on the sheet to plan, and execute. For a new creation, a list of the resources to be created is displayed. For an update of an existing stack, it creates a change set, displays its contents (action, logical ID, type, and whether a replacement occurs), and then deletes the change set
4. Check the result of plan. Check whether any Replacement is included and whether the number of resources is as expected
5. (AI Assistant) For a build that incurs charges, show an estimated cost (for how to handle the estimate, see ":doc:`/kb/ai_assistant/build/19_cost_saving`")
6. Check the estimated cost and decide whether to proceed to apply
7. (AI Assistant) Set 'how to run' to apply, and execute. After apply, it performs an evaluation, and stops as a failure unless all items pass. When updating an existing stack, it creates another change set just before apply to check, and stops if the change set includes a replacement. If it passes, the stack is updated by the module (see ":doc:`/kb/ai_assistant/build/08_change_set`")
8. (AI Assistant) Check the result and report it. The approximate creation times are about 15 minutes for the data store, about 4 minutes for the application layer, and about 4 minutes for the receiving process. Deleting the application layer takes about 3 minutes

This time, the stacks were created in the following order.

.. list-table::
   :header-rows: 1

   * - Order
     - Stack
     - When created
   * - 1
     - Network foundation (only the S3 VPC endpoint)
     - 1 day after the start
   * - 2
     - Data store, application layer, receiving process
     - 9 days after the start

..

The application layer was deleted on the same day it was created (to save costs). RDS was stopped. The receiving process was created with temporary code for checking, and the schedule rule was disabled.

.. image:: /images/ja/knowledge/ai_assistant_build/06_cloudformation_plan_apply_1.svg
   :alt: Flow of plan and apply

Points to Note
--------------

-  If you run plan with a template that has no changes, the change set fails with 'no changes'. Only when the reason text says 'no changes', plan is regarded as successful (see ":doc:`/kb/ai_assistant/build/08_change_set`").
-  apply is performed all at once, after the preparations that incur no charges are finished. Checks are done once for read-only work and plan. apply, fixes to existing assets, and anything that requires a decision are done one at a time.
-  plan may fail several times. Fix the cause and repeat the same operation. This time, plan for the DB connection settings passed on the third attempt (see ":doc:`/kb/ai_assistant/build/20_secret_protection`" and ":doc:`/kb/ai_assistant/build/21_small_iteration`").

