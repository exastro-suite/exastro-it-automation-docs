:show_toc: true

============
Introduction
============

Overview
--------

This knowledge base summarizes procedures and points to note, based on a case in which a hybrid system (AWS and on-premises) was designed, built, and operated using the AI Assistant feature of ITA.
The subject is a system for a manufacturing and wholesale business that handles orders and inventory (an order and inventory management system).
The design took about 3.5 weeks, and the automation of the build and operation took about 5 weeks. All 85 target items in the work plan were completed. Separately, 2 items are on hold.
The periods given are elapsed time. They include waiting for the environment team, weekends, and time spent on other work. They do not match the actual working time spent on interacting with the AI Assistant or on design and build.
This knowledge base has the following features.

-  It is a record of a system that was actually built. Versions and numbers are taken from the records that remain.
-  Each section is written as 'Procedure' and 'Points to Note'.
-  It shows how work is divided between people and the AI Assistant. The AI Assistant drafts and writes the design documents and code. People give instructions, review the proposals, and make decisions. People also confirm environment-specific constraints and enter confidential values.
-  It also describes what did not go well. Under 'Points to Note', it lists what happened and what to do.
-  It is intended for readers who want to design, build, and operate with the AI Assistant feature of ITA.

The Five Items Conveyed First
-----------------------------

The person who created the design document first told the AI Assistant the following five points.

-  What to build: a hybrid system (AWS and on-premises)
-  What to do: build it automatically
-  Type of system: an order and inventory management system
-  Available devices: devices in the on-premises environment
-  Environment constraints: such as the direction of communication between sites

The AI Assistant asked questions about these five points, and the person who created the design document answered. Repeating this exchange produced the first design document (ver1) (see ":doc:`/kb/ai_assistant/design/05_first_draft`").

System Configuration of the Subject
-----------------------------------

-  AWS: ALB (2 AZs), EC2 Web/AP (one per AZ), RDS for MySQL (Multi-AZ), S3, Lambda (6 functions), EventBridge, and a VPC endpoint for S3. The system uses the VPC, subnets, Internet Gateway, route tables, VPC flow logs, and Security Groups (for ALB, for Web/AP, and for Lambda) that the environment team prepared exclusively for this system. The only network-related resources created by this system's CloudFormation are the S3 VPC endpoint and the Security Group for RDS. Environment-specific names and address ranges are not included
-  On-premises: 5 devices

   -  | 01: Business API (inventory inquiry, goods receipt and issue)
   -  02: Batch machine (order import, inventory allocation)
   -  03: Core database (source of inventory and product master)
   -  | 04: Integration gateway (ITA agent, access to AWS, integration cron)
   -  | 05: Monitoring and operations machine (storage of backup copies of the integration data)

-  Business: customers place orders themselves. Orders are received on AWS. The source of inventory and product master data is kept on-premises
-  Integration: files are exchanged via S3. Integration communication between sites is one-way, originating from the on-premises side. Connections from AWS to on-premises are not accepted. Communication within the system, such as access from users to the ALB, is designed separately
-  Operations automation: the OASE agent on 04 collects events, Conductor and scheduled execution perform fixed responses, and the AI Assistant supports cause investigation. People perform approvals and enter confidential values
-  Execution method: Ansible Legacy + CloudFormation. AWS is built and operated from the Ansible execution agent placed on the on-premises 04

.. image:: /images/ja/knowledge/ai_assistant_introduction/introduction_1.svg
   :alt: System configuration diagram

The system was not used for production business. Operation was verified with test data. No availability target was set. The system is stopped during idle hours, the application layer is deleted when operation ends, and it is recreated when operation starts.

Glossary
--------

-  ITA: Exastro IT Automation. Software for automating system build and operation
-  AI Assistant feature: a feature of ITA. You can ask an AI to operate ITA and to carry out investigations
-  OASE: a feature of ITA. It collects events such as anomalies, and when a rule matches, it runs a fixed process
-  Conductor: a feature of ITA. It links multiple tasks (Movements) by order or condition and runs them
-  MCP: a convention that lets an AI call external functions such as ITA. In this knowledge base, operations that the AI Assistant performs on ITA are written as 'MCP operations'

Contents of the Design, Build, and Operation Parts
--------------------------------------------------

.. list-table::
   :header-rows: 1

   * - Part
     - Number of Sections
     - Contents
   * - Design part
     - 14
     - Create design documents with the AI Assistant. Confirmation with the environment team, design changes, and what to write in the design document
   * - Build part
     - 22
     - Build with the AI Assistant. AWS, on-premises, applications, operation checks, and tips for proceeding
   * - Operation part
     - 13
     - Automate operation with the AI Assistant. Running and stopping, responding to anomalies, and the limits and safeguards of operation

..

Reading the Design, Build, and Operation parts in that order gives you the whole flow. If you know what you want to find, search by section name.

Prerequisites
-------------

For environment preparation (ITA installation procedure and Amazon Bedrock settings), see `the environment preparation page <https://ita-docs-staging.exastro.org/ja/2.10/index.html>`__. The following are the prerequisites of this case.

-  ITA version: 2.8.0 at the start of the build. It was replaced with the official release of 2.10.0 during the build
-  Platform version: 1.12.0 at the start of the build. It was replaced with 2.10.0 during the build
-  Installation environment: docker-compose version
-  AWS region: Tokyo

Points to Note
--------------

-  This case is a record from a specific environment (a shared IAM user, communication through a proxy, a VPC prepared by the environment team, and so on). The constraints in your environment will differ. Before designing, check them in your own environment (see ":doc:`/kb/ai_assistant/design/03_constraints`").
-  Before registering or running a design document or code created by the AI Assistant, a person should review the content and then adopt it.

