==========================================
Checking Before Updating an Existing Stack
==========================================

Overview
--------

When updating an existing stack, use a change set to check whether any resources that would be replaced (Replacement) are mixed in. This is because a replacement can lead to data loss or broken connections.
This section describes what to check with a change set before an update.

Prerequisites
-------------

-  The stack to be updated has already been created

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are performed by the AI Assistant, and steps without a tag are performed by a person.

1. Instruct the AI Assistant to update the stack. This time, stack updates were run only when a person gave the instruction, and no Movement that updates a stack was included in the scheduled execution and automatic recovery Conductors. Do not update the same stack at the same time
2. (AI Assistant) Run plan for the existing stack. It creates a change set, displays its contents (action, logical ID, type, whether a replacement occurs, and the cause of 'Conditional'), and deletes the change set
3. Check the result of plan. If you run plan with a template that has no changes, the change set becomes FAILED, and the reason shows 'The submitted information didn't contain changes.'. Only for this reason, plan is regarded as successful (no changes). The Playbook only displays the reason and does not make an automatic judgment based on it, so check the wording of the reason
4. After plan, confirm that the template and the stack have not changed (no updates by other people and no manual changes), and then instruct the AI Assistant to run apply
5. (AI Assistant) Run apply with the row that has the same values as plan (a different operation). apply does not apply the change set seen in plan. Just before apply, it creates another change set and makes the same evaluation (it stops if the change set includes a replacement, or includes 'Conditional' whose cause is not only 'a reference to a resource that is not recreated'). This change set is also displayed and deleted, and if it passes the evaluation, the CloudFormation module updates the stack as a separate update process. The change set that was checked is not itself applied, so if the template or the stack state changes after the check, the actual update content may change
6. Check that the change set displayed during apply is the same as the one seen in plan
7. (AI Assistant) For the first update, try a small one. This time, an update that adds a Name tag to the network foundation was tried first (3 days after the start)

Points to Note
--------------

-  Updating Lambda code (changing S3ObjectVersion) does not recreate the function. The change set shows 'No interruption'.
-  Change set creation waits for at most 10 minutes.
-  Some resources, such as RDS and ALB, are greatly affected by a replacement. Do not update without checking whether a replacement is included.
-  The change sets of plan and apply are different. If the template or the stack changes after plan, the result of apply may differ from plan. In step 4 and step 6, check that nothing has changed.

