=======================================
Workflow for Creating a Design Document
=======================================

Overview
--------

Using the AI Assistant feature of ITA, we created the basic design document for an "order and inventory management system" with a hybrid configuration of AWS and five on-premises devices, from ver1 to ver10, over about three and a half weeks. This period includes waiting time due to the environment team's schedule, weekends, and time the person who creates the design document spent on other work.
The AI Assistant wrote the design document. Even for people not familiar with ITA, the design could proceed because a person reviewed the AI Assistant's proposals and made the decisions. For environment-specific matters, we asked the environment team.
This section introduces the overall workflow for creating a design document. For the details of each step, see the related sections.

Prerequisites
-------------

-  ITA version: 2.8.0
-  Platform version: 1.12.0
-  Installation environment: docker-compose version
-  Configuration: AWS and five on-premises devices
-  Execution method: Ansible Legacy + CloudFormation (for building AWS)
-  Environment constraints (known at the start of the design):

   -  | Integration traffic between sites is one-way only, originating from the on-premises side. Connections from AWS to the on-premises side are not accepted (traffic within the system, such as access from users to the ALB, is designed separately)
   -  | The only execution method supported by the AI Assistant feature (the version used for this build) is Ansible Legacy mode. Terraform cannot be selected (this became clear from the requester's comment)

-  Requirements: Redundancy is not mandatory, but a certain level of resilience is to be ensured
-  Design policy: Make the order-receiving path on the AWS side redundant. Keep the on-premises side as a single configuration and prepare for failures with resilience (backups)

Procedure
---------

The design document is created in the following flow.

1. Before the design, confirm the constraints and rules with the environment team (see ":doc:`/kb/ai_assistant/design/03_constraints`")
2. Tell the AI Assistant an overview of the system you want to create (the configuration, what you want done, the type of system, the usable devices, and the environment constraints) (see ":doc:`/kb/ai_assistant/design/05_first_draft`")
3. Answer the AI Assistant's questions to add the information needed for the design (see ":doc:`/kb/ai_assistant/design/05_first_draft`")
4. Have the AI Assistant create the first design document (see ":doc:`/kb/ai_assistant/design/05_first_draft`")
5. Show each version of the design document to the requester and the environment team, and receive their comments
6. When constraints or rules become known, have the AI Assistant change the design (see ":doc:`/kb/ai_assistant/design/10_design_change`")
7. Have the AI Assistant fill undecided items with provisional values (see ":doc:`/kb/ai_assistant/design/08_provisional_values`")
8. Before starting the build, organize what to confirm in the design document (see ":doc:`/kb/ai_assistant/design/14_pre_build_check`")

Update the version while repeating steps 5 to 7.

.. image:: /images/ja/knowledge/ai_assistant_design/01_flow_1.svg
   :alt: Workflow for creating a design document

Points to Note
--------------

-  A design document is not completed in one go. Each time constraints or rules on the environment side became known, the design had to be changed (examples: ver3, ver6, ver8, ver10).
-  The design document is also updated during the build and operation (for details, see ":doc:`/kb/ai_assistant/design/02_growth`").
-  Instruct the AI Assistant to write confirmed facts, adopted design decisions, and unconfirmed assumptions separately in the design document. Items that cannot be confirmed before the build are stated clearly as assumptions or as 'things to confirm during the build'.

