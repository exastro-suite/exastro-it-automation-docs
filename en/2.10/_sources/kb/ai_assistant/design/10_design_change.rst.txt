=====================================================
Design Changes When Constraints or Rules Become Known
=====================================================

Overview
--------

During the design period, the design document was changed many times to match confirmations, constraints, and rules from the environment team. This section introduces four examples (ver3, ver6, ver8, and ver10).
Each time, the AI Assistant feature presented alternative options and a table of 'what was given up', and a person decided whether to accept it.

Procedure
---------

The person who writes the design document proceeds in the following order.

1. A constraint, rule, or comment arrives from the environment team
2. Ask the AI Assistant to propose alternative options
3. Have the AI Assistant put what is given up with each alternative into a table (see ":doc:`/kb/ai_assistant/design/11_compare_options`")
4. A person decides whether to accept what is given up
5. The AI Assistant updates the version. The person who writes the design document checks the content

Example 1: Withdrawing the Plan to Place Agents Inside AWS (ver3)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

What Happened
^^^^^^^^^^^^^

In ver2, agents (the Ansible agent and the OASE agent) were placed inside AWS, and only the communication from the agents to ITA was an exception. When we checked with the environment team, we found that this required exposing the on-premises ITA externally. About 4 hours later, in ver3, this plan was withdrawn.

What Changed
^^^^^^^^^^^^

-  The exception was removed, and all communication between sites now starts from the on-premises side
-  04 became the 'integration gateway and execution point for AWS operations'. ITA connects to 04 by SSH, and 04 operates AWS
-  ITA does not go out, and does not receive from outside
-  SFTP was removed

What Was Given Up
^^^^^^^^^^^^^^^^^

The goal of ver2: 'AWS keys do not leak even if ITA is breached'. Because the AWS keys are placed on 04, there remains a possibility that AWS privileges could be taken if 04 is breached.

Example 2: Matching the Constraints of the Existing AWS Environment (ver6)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. _what-happened-1:

What Happened
^^^^^^^^^^^^^

When we showed ver5 to the environment team, they commented: 'The current environment has no NAT Gateway, and VMs get public IPs through an Internet Gateway. The network in the design document is stronger than the current environment.' In the same version (ver6), we matched the constraints of the current environment.

.. _what-changed-1:

What Changed
^^^^^^^^^^^^

-  No NAT Gateway. Internet Gateway, public IPs, and 2 subnets
-  S3 uses a Gateway-type VPC endpoint
-  Lambda was placed in the VPC, and public access to RDS was disabled
-  The RDS connection information is held in Lambda environment variables (there is no NAT Gateway, and the Interface-type VPC endpoints for connecting to Secrets Manager and similar services were not included in the design, so they are not used from Lambda)

.. _what-was-given-up-1:

What Was Given Up
^^^^^^^^^^^^^^^^^

The strong network configuration. The use of external services such as Secrets Manager. The RDS password is held as a Lambda environment variable. The Lambda environment variables are used without specifying a customer-managed KMS key. A user with permission to view the Lambda configuration can see the password value. This remaining risk was accepted.

Example 3: Matching the Environment Team's Rules (ver8)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. _what-happened-2:

What Happened
^^^^^^^^^^^^^

The environment team handed over rules. Keys older than 180 days from creation are deleted or disabled. Therefore, one set of keys of a shared IAM user prepared by the environment side is to be used.

.. _what-changed-2:

What Changed
^^^^^^^^^^^^

-  One set of keys of the shared IAM user is used
-  For the ALB SG, the existing internal-only SG is reused, and ITA does not hold the allowed addresses
-  It is assumed that VPC flow logs are enabled
-  The rules for not exposing resources publicly are written fixed into the templates of this design (as of ver8: do not write 0.0.0.0/0 or ::/0 in the inbound rules of Security Groups; do not allow SSH (port 22) in the Security Group for Web/AP; S3 Block Public Access; disable public access for RDS). In the build, the Security Groups for the ALB and others became the environment team's, and these are now confirmed by inspection (see ":doc:`/kb/ai_assistant/design/13_design_rules`")
-  RDS snapshots are set to Private. Because the storage is not encrypted, enforcement through encryption does not work. This is ensured by operational rules and confirmed by inspection
-  Automatic stop (the ver8 plan): attach a Schedule tag to EC2 and RDS, and stop them at 20:30 on weekdays. Starting is manual. The final method is as follows: EC2 uses the Schedule tag, and RDS is outside the scope of the environment team's automatic stop, so it is stopped by automated operation after the in-operation flag is lowered (the same applies when it starts automatically 7 days after being stopped; for details, see ":doc:`/kb/ai_assistant/design/03_constraints`")
-  The order of starting and ending operation is decided. Confidential values such as AWS access keys and the RDS password are registered in confidential global variables, and no_log is added to tasks that handle confidential values (device connection passwords are managed in the device list)

.. _what-was-given-up-2:

What Was Given Up
^^^^^^^^^^^^^^^^^

Separating the credentials of the shared IAM user by purpose. Narrowing the permissions of the shared user itself. Identifying the individual who operated the shared user. CloudTrail records operations by the shared IAM user, but it cannot identify the individual who operated the shared user. Tracking of workers is done with ITA's execution history.

Example 4: Returning to a Dedicated VPC (ver10; the Plan at Design Time)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. _what-happened-3:

What Happened
^^^^^^^^^^^^^

We had thought a dedicated VPC could not be created, but we learned that it could be created for us.

.. _what-changed-3:

What Changed
^^^^^^^^^^^^

-  We returned to creating a new dedicated network, with 4 stacks (network, datastore, app, receiver)
-  Because the VPC is separate, the existing SG cannot be used. The allowed addresses are carried over and a new SG is created
-  All external communication goes through a proxy (passed to the agents through systemd settings)
-  A dedicated workspace is created, separating assets and execution engines from the existing environment
-  A person enters confidential values from the ITA screen, and they do not go through the conversation with the AI Assistant

.. _what-was-given-up-3:

What Was Given Up
^^^^^^^^^^^^^^^^^

Reuse of the existing internal-only SG (the form in which ITA does not hold the allowed addresses).

   Final fact at build time: when the build started, the environment team had prepared a VPC, subnets, Security Groups (for the ALB, for Web/AP, and for Lambda), and so on, dedicated to this system. The only network-related items created by this system's CloudFormation became the S3 VPC endpoint and the Security Group for RDS, and the network foundation stack was reduced to only the S3 VPC endpoint.

Points to Note
--------------

-  Each time, have the AI Assistant write the withdrawn plan, the adopted plan, and what was given up into the design document.
-  Rules and constraints on the environment side are confirmed at the beginning of the design (see ":doc:`/kb/ai_assistant/design/03_constraints`").
-  Design changes are kept as separate versions (see ":doc:`/kb/ai_assistant/design/02_growth`").

