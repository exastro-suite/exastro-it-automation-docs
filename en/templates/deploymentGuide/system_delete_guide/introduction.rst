============
Introduction
============

Introduction
============

- This chapter describes the procedure for deleting the built stacks from the Conductor.

- | Unlike building/updating, no parameter changes are required for deletion.
  | By selecting the Conductor class for deletion and executing it, you can delete the system or environment.


Points to Note When Deleting
============================

- Do not change the parameters used when building/updating, such as "AWS account ID" and "System name".
   
   | (Example)
   | If the project code used when building/updating differs from the project code used when deleting, the deletion is executed against stacks that do not exist. In that case, no stacks are deleted.

- If stack termination protection is enabled, deletion from the Conductor is not possible.
- If deletion protection is enabled for AWS resources such as ELB, deletion from the Conductor is not possible.


Execution Order
===============

- Execute deletion in the reverse order of the build.

- | The deletion order is as follows.

      | Security add-on
      | → Auto-scaling Web system
      | → Infra member / Infra administrator
      | → Infra user base
      | → AWS administrator
      | → AWS administrator base
