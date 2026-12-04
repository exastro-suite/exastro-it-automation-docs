============
Introduction
============

Introduction
============

- The same Conductor is used for building and updating the system.

- The build/update patterns are as follows.
   - If the stack specified in AWS CloudFormation does not exist at execution, the stack is built.
   - If the stack exists and the parameters differ, the stack is updated.
   - If the stack exists and the parameters are the same, the processing is skipped.

- Stack names are registered in AWS CloudFormation in the following format.
   - Stack name format: "<System name>-<Stack name>"
   - The "System name" is registered in "Infrastructure management" > "Common parameters".
   - The "Stack name" is registered in "Infrastructure/Scenarios", "Users/Scenarios", and "System/Scenarios".


Overview of the Build Procedure
===============================

The Conductor execution order is as follows.

Conductor Execution Order
^^^^^^^^^^^^^^^^^^^^^^^^^

| (1) Build the AWS admin infrastructure -> Create AWS administrators
| (2) Build the infra user infrastructure -> Create infra administrators and infra members
| (3) Build the CloudFormation role
| (4) Build the auto-scaling web system
| (5) Build the additional security functions
| (6) Run the Playbook on the web servers

About Operations
^^^^^^^^^^^^^^^^

- In the initial state, "Common operation", "Environment-A", and "Environment-B" are registered as operations.

- | The operations used for the above build steps are as follows.
  | (1)(2): Select "Common operation" at execution.
  | (3)(4)(5)(6): Select "Environment-A" or "Environment-B" at execution.

- | The following procedures are explained using "Common operation" and "Environment-A".
  | The execution procedure for "Environment-B" is the same as for "Environment-A".
