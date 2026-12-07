=====================================
Handling Insufficient AWS Permissions
=====================================

Overview
--------

The environment team's documents differed from the actual environment, and the shared IAM user's permissions were insufficient. We asked for permissions to be added, and rebuilt the IAM roles so that a permissions boundary (Permissions boundary) is always attached.
This part cannot be done automatically. The environment team adds the permissions, and a person makes the request. The AI Assistant creates the list of required permissions, the form of the countermeasure, and a draft of the request.
This section introduces how to proceed from finding out that permissions are insufficient until the form is decided. The form of the policy is an example from this environment. Do not reuse it as is, but check it against your own environment.

Prerequisites
-------------

-  AWS operations are done with the shared IAM user prepared by the environment team
-  The environment team's documents assumed that the user would be added to a group

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are done by the AI Assistant, steps marked (environment team) are done by the environment team, and steps without a tag are done by a person.

1.  Check the permissions in the actual environment. This time, the shared user was not in any group, and its permissions were only for CloudFormation and EC2 in Tokyo
2.  (AI Assistant) Create the list of required permissions and a draft of the request. This time: S3, RDS, load balancer, Lambda, EventBridge, logs, SSM, certificates, and creation of IAM roles
3.  Check the list and the request, and make the request to the environment team
4.  (environment team) Add the permissions to the shared user's policy. This time, the user was not added to a group, and the permissions were added to the policy
5.  (AI Assistant) Make IAM role creation always attach a permissions boundary (Permissions boundary). Check the official documents (the IAM User Guide, the list of service permissions, and the CloudFormation resource type schema), and create the form of the countermeasure and the request. The example sent first had a gap that could not be closed, so it was replaced. The form is as follows

    -  Create the boundary policy (it is not attached to the user)
    -  | Create a delegation policy and attach it to the shared user. Role operations are conditioned on 'the boundary is attached' and 'the role and instance profile are for this system (the name starts with oims-)'
    -  | Remove the unconditioned IAM allow from the shared user's inline policy (if it remains, the countermeasure does not work)
    -  | Inline policies have a size limit (2,048 characters), so the IAM part was moved to a managed policy
    -  | When rebuilding the IAM part, the shared user's other permissions (EC2, CloudFormation, RDS, and others, including those added in step 4) are not changed. The conditions on IAM roles apply only to the roles for this system, so they do not affect the roles of other systems
    -  | A permissions boundary does not grant permissions. It defines the upper limit of the permissions granted to a role. Even if the role's policy allows an operation, an operation that the boundary does not allow cannot be performed.
    -  | Whether you can create roles or set policies also depends on the permissions of the creator (the shared user this time).
    -  | With the operations and policies this time, a permission that was not within the boundary did not cause an error when the role was created, and became AccessDenied when it was used. The behavior at creation and at use may change depending on the operation and how the policy is written, and the result is not always the same. This time, we compared the permissions to be used against the boundary before creating the role.

6.  Check the form of the countermeasure and the request, and make the request to the environment team
7.  (environment team) Set the policies
8.  Check with the policy simulator. This time, 8 items (creating a role without a boundary is denied, creating one with a boundary is allowed, and removing the boundary is explicitly denied, among others) were as expected
9.  (AI Assistant) Do not use the environment team's roles, and create roles for this system. Adding permissions to the environment team's roles would also affect other things that use those roles, so we tried to affect others as little as possible. The shared user is allowed to pass roles (iam:PassRole) only when passing roles whose names start with oims- to EC2 and Lambda (the iam:PassedToService condition). The roles are created from CloudFormation with the shared user's own permissions, without specifying a service role
10. (AI Assistant) Check that the operations actually used go through. This time, in the creation of the 4 stacks that followed and in the end-to-end test (see ":doc:`/kb/ai_assistant/build/17_end_to_end_test`"), EC2 and Lambda using the roles for this system worked

Points to Note
--------------

-  It took 4 days from finding the permission problem until the form was decided. The earlier you check, the less rework you have later.
-  In the work plan, 32 tasks were set to 'waiting'. Many of them were waiting for the shared user to be added to the environment team's group. In practice, the user was not added to a group, and the permissions were added to the policy. Before waiting, check whether the assumption you are waiting on matches the actual environment.
-  The shared user may also be used by other systems. When adding IAM role permissions for another system, we asked the environment team to limit the target to the role names of that system. If the target is '*', the unconditioned allow also applies to the roles of this system, and the boundary countermeasure stops working.
-  The policy conditions (how role names are given, iam:PassedToService, and so on) differ by environment. Do not reuse them as is, but check them against your own environment's policies and the official documents before use.
-  A Japanese middle dot character in a stack tag value was rejected at creation. Check the strings passed to AWS in advance (see ":doc:`/kb/ai_assistant/build/09_aws_parameter_values`").

