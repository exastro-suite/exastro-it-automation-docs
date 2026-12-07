========================
Examples of Design Rules
========================

Overview
--------

The design document contained rules to be observed during the build and operation. The rules increased little by little over the course of the design.
This section introduces the rules placed in this design. They can be used as examples of what kinds of rules to include in a design.

Procedure
---------

The AI Assistant feature proposes rules, and the person who writes the design document checks them and has the ones to adopt put into the design document. The rules from this project are as follows.

.. list-table::
   :header-rows: 1

   * - Rule
     - Version Decided
     - Content
   * - Integration communication between sites is one-way, starting from the on-premises side
     - ver1
     - Connections from AWS to on-premises are not accepted. This comes from environment constraints. Communication inside the system, such as user access to the ALB, is designed separately
   * - Do not treat normal completion alone as success
     - ver1
     - Even when the status is Completed, the counts are reconciled. The criteria for judging success are put into a table
   * - Do not design during execution
     - ver4 onward
     - Details are decided first with provisional values, and the design is not redone partway through the build
   * - Do not set an availability target
     - ver7
     - Resources may be stopped or even deleted during periods of non-use. This reduces cost and the period of exposure to attacks
   * - Fix the rules for not exposing resources publicly in the templates of this design
     - ver8
     - Do not write 0.0.0.0/0 or ::/0 in the inbound rules of the RDS Security Group created by this design (the only allowed source is a reference to a Security Group). Enable S3 Block Public Access and disable ACLs. Disable public access for RDS. Do not make these variable in parameter sheets. As of ver8, the Security Groups for Web/AP and Lambda were also created by this design, and the rule of not allowing SSH (port 22) for Web/AP was also fixed in the templates
   * - Resources of the environment team are confirmed by inspection
     - Start of the build
     - Confirm by inspection that the inbound rules of the Security Groups for the ALB, Web/AP, and Lambda do not allow 0.0.0.0/0, ::/0, or SSH (port 22), and that VPC flow logs are enabled. These are managed by the environment team
   * - RDS snapshots are set to Private
     - ver8
     - Because the storage is not encrypted, enforcement through encryption does not work. This is ensured by operational rules and confirmed by inspection
   * - Register confidential values in confidential global variables. Add no_log to tasks that handle confidential values
     - ver8, ver10
     - Confidential values such as AWS access keys and the RDS password are registered in confidential global variables. Device connection passwords are managed in the device list, and non-confidential values such as the proxy URL are managed in regular global variables. No integration with external repositories
   * - A person enters confidential values from the ITA screen
     - ver10
     - They do not go through the conversation with the AI Assistant. What the AI Assistant handles is everything except the values
   * - Separate assets and execution engines with a dedicated workspace
     - ver10
     - They do not mix with the assets of the existing environment

..

Points to Note
--------------

-  Rules are not observed just by writing them. For example, even if it is decided that 'tasks that handle confidential values get no_log', forgetting to add it may cause values such as access keys to appear in the execution log. When a usable key appears in a log, treat it as leaked (for details, see ":doc:`/kb/ai_assistant/build/20_secret_protection`" in the :doc:`/kb/ai_assistant/build/index` part). Some items, such as account IDs, may appear in the execution log unintentionally even though they are not confidential values.
-  The person who writes the design document instructs the AI Assistant to turn the rules into specific items (example: add no_log to tasks that handle confidential values) and to include them in the build checklist.
-  Resources managed by the environment team cannot be fixed in this design's templates. Include them in the rules as items to be confirmed by inspection.

