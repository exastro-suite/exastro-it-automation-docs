========================================================
Design Document Chapter Structure and Changes by Version
========================================================

Overview
--------

The chapter structure of the design document grew over successive versions. The first version (ver1) had 12 chapters and about 37 sections, and ver10 has 13 chapters and about 110 sections. The only chapter added is 'Availability Design', newly created in ver2 (renamed 'Availability and Non-Functional Requirements' in ver7, with more sections added). In the other chapters, sections increased.
This section introduces the chapter structure of ver10 and the changes from ver1. It can be used as an example of what to write in a design document.

Procedure
---------

Start with a small chapter structure and add sections over successive versions. The chapter structure from this project is as follows.

.. list-table::
   :header-rows: 1

   * - ver10 Chapter
     - Sections in ver1
     - Sections in ver10
     - Main Additions (from Headings)
   * - 1\. System Overview
     - 3
     - 3
     - No change
   * - 2\. Network Design
     - 3
     - 5
     - Security Group design, security considerations
   * - 3\. On-Premises Device Configuration
     - 3
     - 6
     - File transfer method, availability and resilience, connection method, device specifications
   * - 4\. AWS Resource Configuration
     - 1
     - 8
     - Resource list, scope of redundancy, RDS, Lambda, SSM Run Command, tags, ALB certificate
   * - 5\. Data Design
     - 4
     - 16
     - Definition for each table, primary keys and identifiers, idempotency, status definitions
   * - 6\. Integration Design
     - 5
     - 11
     - Processing result notification, S3 key design, reconciliation, lifecycle of provisional allocation, cancellation processing, Lambda functions
   * - 7\. Analytics Design
     - 3
     - 8
     - Sales trends, lost opportunities, inventory efficiency, order processing status, integration quality, use in management decisions
   * - 8\. Monitoring Design
     - 3
     - 6
     - Integration monitoring items, AWS-side monitoring, management platform monitoring, aggregation of monitoring results
   * - 9\. Ansible/Exastro ITA Design
     - 6
     - 12
     - Execution environment, implementation policy for AWS operations, CloudFormation operation policy (changed from the Terraform operation policy), deployment method, asset organization policy, loading test data
   * - 10\. Availability and Non-Functional Requirements
     - — (newly created in ver2)
     - 10
     - Newly created as 'Availability Design' in ver2 and renamed in ver7. Availability target, RPO, RTO, backup, performance requirements, data retention period, and so on
   * - 11\. Operation Design (chapter 10 in ver1)
     - 4
     - 8
     - Execution method for batch processing, starting and ending operation, status check at the start of work, failure response scenarios
   * - 12\. Undecided Items (chapter 11 in ver1)
     - 0 (heading only)
     - 7
     - Work that must be carried out, confirmed items, items requiring fact checking, items to confirm during implementation, out of scope, future issues
   * - 13\. Points to Note (chapter 12 in ver1)
     - 2
     - 10
     - Business design, overselling countermeasures, Ansible execution agent, workspace separation, CloudFormation implementation, AWS operations, manual work, build order
   * - Total
     - About 37
     - About 110
     -

..

The number of sections is counted from the headings in the table of contents.

Points to Note
--------------

-  When a chapter is added, the numbers of the later chapters shift. This time, because 'Availability Design' was inserted as chapter 10 in ver2, Operation Design moved from chapter 10 to chapter 11, Undecided Items from chapter 11 to chapter 12, and Points to Note from chapter 12 to chapter 13.
-  When section numbers of the design document are referenced from other documents such as the work plan, fix them to match the number changes.
-  Place the 'Undecided Items' chapter from the start, even if it is only a heading. This time, ver1 had the heading, and in ver10 it became 7 sections.

