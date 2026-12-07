====================================
Requesting the First Design Document
====================================

Overview
--------

The first version (ver1) was created by the person who writes the design document. That person described the outline of the system to build and answered the questions from the AI Assistant feature. Ver1 was 29 KB. It covered the purpose of the system, the role of each site, the direction of communication, the device configuration, data, integration, analysis, monitoring, how to use ITA, operations, and undecided items.
This section introduces what was communicated and what was confirmed for the first version.

Procedure
---------

The person who writes the design document proceeds in the following order.

1. Describe the outline of the system to build. This time, the following five points were given

   -  Hybrid configuration (AWS and on-premises)
   -  Automatic build is wanted
   -  Order and inventory management system
   -  Available devices (on-premises environment)
   -  | Environment constraints (direction of communication, etc.; see ":doc:`/kb/ai_assistant/design/03_constraints`")

2. Answer the questions from the AI Assistant feature. Exchange questions and answers to collect the information needed for the design
3. Describe the functions you want to realize. This time, during the exchange, the person asked for an analysis function to make the system practical (see ":doc:`/kb/ai_assistant/design/06_idea_consultation`")
4. Check the framework of the first version created by the AI Assistant feature. The framework this time was as follows

   -  | Communication between sites is one-way, from on-premises to AWS
   -  | Orders are centralized in AWS, and the source of inventory is kept on-premises
   -  All records are sent via S3 every minute
   -  | "Do not treat a normal completion alone as success." Even when the status is Completed, the record counts are cross-checked

5. Have the undecided items listed explicitly. Ver1 had 6 items
6. Show the version to the requester and the environment team, and get their comments

..

   [Example of a request] This is not the actual text used. It is an example written from the five points given and the design request.

   "I want to automatically build an order and inventory management system with a hybrid configuration of AWS and on-premises. Check the device list for the on-premises devices that can be used.

   As an environment constraint, communication between sites is limited to one way, from on-premises to AWS.

   Please create the design on this premise."

.. image:: /images/ja/knowledge/ai_assistant_design/05_first_draft_1.png
   :alt: Screen for making a request to the AI Assistant feature

For the chapter structure of ver1, see ":doc:`/kb/ai_assistant/design/12_document_structure`".

Points to Note
--------------

-  Confirm the available means first. In ver1, the plan was to use Terraform to build AWS. However, the version used allowed only Ansible Legacy mode, so ver2 changed to CloudFormation.
-  Do not aim for completion in the first version. State the framework and the undecided items explicitly, and refine them over several versions.
-  Communicate functions that make the system practical at an early stage. This time, the analysis function was communicated during the exchange and was included in ver1.

