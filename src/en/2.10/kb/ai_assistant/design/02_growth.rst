===============================
How the Design Document Evolved
===============================

Overview
--------

The design document grew through 10 versions, from ver1 (29KB) to ver10 (363KB). It took about three and a half weeks. This period includes waiting time due to the environment team's schedule, weekends, and time the person who creates the design document spent on other work. The number of chapters and sections also increased (for details, see ":doc:`/kb/ai_assistant/design/12_document_structure`").
After ver10, the design document continued to be updated during the build and operation, and the final version was ver23. This section introduces the changes up to ver10 by version, and the changes after ver10 by period.
It introduces the size of each version, the interval from the previous version, the trigger for the change, and the main changes. You can use this as a guide for how much time and volume it takes to create a design document.

Procedure
---------

Each time you update a version, record its size, the interval from the previous version, the trigger for the change, and the main changes. The record for this project is as follows.

.. image:: /images/ja/knowledge/ai_assistant_design/02_growth_1.svg
   :alt: Size of each version

.. list-table::
   :header-rows: 1

   * - Version
     - Size
     - From previous version
     - Trigger for change
     - Main changes
   * - ver1
     - 29KB
     - —
     - First version
     - Starting point. One-way communication between sites, success evaluation based on record counts
   * - ver2
     - 44KB
     - About 3 days
     - Requester's comment (the only execution method supported by the AI Assistant feature is Ansible Legacy)
     - From Terraform to Ansible Legacy + CloudFormation. A proposal to place an agent inside AWS. Redundancy policy changed from "not mandatory" to "make the AWS-side order-receiving path redundant; on-premises is a single configuration plus resilience". A chapter on availability design was added
   * - ver3
     - 46KB
     - About 4 hours
     - Confirmation with the environment team (external exposure of ITA would be required)
     - The agent inside AWS was withdrawn. Only communication originating from the on-premises side. Consolidated on 04
   * - ver4
     - 61KB
     - About 1 day
     - —
     - EC2 operations through SSM, receiving processing through Lambda. An item for manual work
   * - ver5
     - 79KB
     - About 1 day
     - Requester's proposal (place the agent on 04)
     - The Ansible execution agent and the OASE agent are placed on 04. Users are limited to inside the company (Security Group). The design document was split into four files
   * - ver6
     - 162KB
     - About 1 day
     - Environment team's comment (an environment without a NAT Gateway)
     - Detailed business design. Aligned with the existing AWS environment (no NAT Gateway). Policy for the ITA asset structure (Playbooks are shared; Movements and parameter sheets are per task). Password authentication for SSH continues for the time being. The design document was merged back into one file
   * - ver7
     - 178KB
     - About 5 days
     - —
     - Borrow the existing network (do not create a new VPC; use 3 stacks). The availability design chapter was expanded to "Availability and Non-Functional Requirements"
   * - ver8
     - 227KB
     - About 4 hours
     - Rules on the environment side (one shared key pair, a rule against exposure, automatic stop)
     - Responded to the rules (one shared key pair, reuse the existing internal-only Security Group for the ALB, assume the existing flow logs, fix the no-exposure rule in the template, automatic stop)
   * - ver9
     - 246KB
     - About 1 day
     - —
     - Details (direction of the RDS SG, Lambda zip, test data)
   * - ver10
     - 363KB
     - About 12 days
     - It became known that a dedicated VPC could be provided
     - New creation of a dedicated VPC and 4 stacks (a proposal at the design stage; in the build, this changed to using a VPC that the environment team prepared exclusively for this system), proxy, dedicated workspace, confidential values entered by a person from the screen

..

"From previous version" includes weekends and waiting time due to the environment team's schedule (especially before ver7 and ver10). A "—" in "Trigger for change" means a version for which there is no record.

Main Changes After ver10
~~~~~~~~~~~~~~~~~~~~~~~~

The changes made after ver10 up to ver23 cannot be attributed to specific versions. Therefore, they are introduced by period.

Start of the Build
^^^^^^^^^^^^^^^^^^

-  Network: Use the VPC and Security Groups prepared by the environment team. Resources of the environment team are verified by inspection
-  ITA execution environment: Register from the definition for AWS (amazon.aws 9.5.2, Python 3.9)
-  Agent: Run as a service of a dedicated user
-  Certificate: Create a self-signed certificate inside the execution environment container and import it into ACM
-  IAM role: Attach a permissions boundary

During the Build
^^^^^^^^^^^^^^^^

-  RDS: MySQL 8.4.11. Separate DB users for administration and for business use, and require TLS for communication
-  Passing passwords: Pass them to EC2 using a temporary S3 file and SSM Run Command
-  Lambda: Create the zip inside the container
-  Web/AP: Do not use Auto Scaling; create one fixed EC2 instance per AZ
-  Handover within the on-premises side: Done through a table in the core database
-  Test data: Load 13 months of data directly
-  ALB: Accepts HTTP and HTTPS. In this environment, the internal proxy replaces the self-signed certificate, so HTTP was used for checks from internal PCs (an environment-specific workaround, used only for checks with test data. This does not recommend using HTTP in general)

Operations Automation
^^^^^^^^^^^^^^^^^^^^^

-  Detection and response: Detect anomalies with OASE and perform fixed responses
-  Investigation: The AI Assistant feature supports the investigation of causes
-  Decisions and confidential values: Handled by a person
-  Start and end of operation: Set an operating flag and define the start and end procedures. At the end of operation, delete the application-layer stacks every time
-  For details, see the :doc:`/kb/ai_assistant/operation/index` part

Points to Note
--------------

-  The size of the version roughly doubled at ver6. This was because the detailed business design was added all at once. After a version with large additions, reread the whole document to check that no descriptions contradicting the decisions remain (for details, see ":doc:`/kb/ai_assistant/design/08_provisional_values`").
-  The record of versions (size, interval, trigger, main changes) is used when tracing the history later.

