=====================================
Division of Roles and Final Decisions
=====================================

Overview
--------

Four parties were involved in creating the design document: the requester, the person who creates the design document, the environment team, and the AI Assistant feature. The AI Assistant drafted proposals and wrote them into the design document. A person reviewed those proposals and decided how to design.
This section introduces the responsibilities of the four parties and how final decisions are divided.

Procedure
---------

Divide the responsibilities as follows.

.. list-table::
   :header-rows: 1

   * - Who
     - Responsibilities
     - Final decision
   * - Requester
     - Makes the system request. Comments on versions of the design document
     - —
   * - Person who creates the design document
     - Serves as the contact for requests. Gives instructions to the AI Assistant. Shows versions to the requester and the environment team and receives comments. Checks the advantages and disadvantages of the AI Assistant's proposals. Confirms with the environment team. Enters confidential values from the ITA screen
     - Decides whether to adopt the design
   * - Environment team
     - Communicates constraints, the actual state of the environment, and rules. Prepares and changes the environment. Manages the shared IAM user and recreates the access keys every 180 days
     - Decides whether things are possible from the environment's point of view
   * - AI Assistant
     - Drafts and updates the design document. Alternative proposals within the constraints and a table of 'things to give up'. Identifies undecided items and provisional values. Checks the actual environment (device OS and specifications). The build order and work plan
     - Does not make final decisions

..

Examples of design proposals and human decisions are as follows.

.. list-table::
   :header-rows: 1

   * - Design proposal
     - What the person confirmed
     - Decision
   * - Build AWS with Terraform (ver1)
     - Usable build methods
     - Terraform cannot be selected, so changed to CloudFormation (ver2)
   * - Place an agent inside AWS (ver2)
     - Direction of communication and external exposure of ITA
     - External exposure would be required, so withdrawn (ver3)
   * - Separate AWS keys by purpose (ver5)
     - Key rules on the environment side
     - Not possible because there is one key pair for the shared user (ver8)
   * - Which method to use for passing RDS connection information: Secrets Manager, SSM Parameter Store, or environment variables (ver5; undecided)
     - Whether a NAT Gateway exists
     - There is no NAT Gateway, and an interface-type VPC endpoint for connecting to Secrets Manager and similar services was also not included in the design, so it is not used from Lambda and is held in environment variables (ver6)
   * - Create a new VPC (ver10)
     - Who prepares the VPC
     - Use the VPC the environment team prepared exclusively for this system (start of the build)
   * - Automatically stop EC2 and RDS at 20:30 on weekdays (ver8)
     - Whether RDS is covered by the environment team's automatic stop
     - RDS is not covered, so it is stopped by the automated operation

..

Confidential values (AWS access keys, the RDS password, and device passwords) are not written in conversations with the AI Assistant or in the design document. A person enters them from the ITA screen. The AI Assistant handles only things other than the values (such as variable names and their purposes).

Points to Note
--------------

-  The AI Assistant's proposals may include opposing opinions. The AI Assistant writes the reasons for opposing (the risks) in the design document. The person who creates the design document reviews the content and decides whether to accept it.
-  Have the AI Assistant also record in the design document the proposals that were not adopted and the reasons. This time, the withdrawn proposals and their reasons were written in the design document.

