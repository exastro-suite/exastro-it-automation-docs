=========================================
Finding Missing Items with a Different AI
=========================================

Overview
--------

It is hard for the author to find gaps in a design document. This time, ver4 was given to a different AI and checked from two viewpoints.
This section introduces the flow of having a different AI read the document and identify the missing items.

Procedure
---------

The person who writes the design document proceeds in the following order.

1. Hand the design document to a different AI (be careful with how information is handled; see ":ref:`ai_assistant_design_09_cross_review_notes`")
2. Ask the different AI from the following two viewpoints

   -  ① Is it sufficient as a basic design document?
   -  | ② If you received this design document, could you build the whole system?

3. Have the AI Assistant feature add the missing items to the design document as undecided items
4. Have the undecided items filled with provisional values (see ":doc:`/kb/ai_assistant/design/08_provisional_values`")

The answers this time were as follows.

.. list-table::
   :header-rows: 1

   * - Viewpoint
     - Answer this time
   * - ① Is it sufficient?
     - Missing items (17 items): user authentication and permissions, order statuses, customer information, order confirmation, cancellation, and returns, specification of allocation result return, file formats, DB details, AWS exposure scope, WAF, certificates, and DNS, EC2 configuration, RTO/RPO, backup retention period, reprocessing on error, screen specifications, API specifications, performance requirements, acceptance test conditions
   * - ② Could it be built completely?
     - What can be built: the CloudFormation skeleton, build of VPC, ALB, EC2, RDS, S3, and Lambda, initial design of IAM and Security Groups, prototype of S3 integration, deployment by SSM Run Command, template of on-premises batch processing, inventory snapshot integration, templates of ITA Movements, monitoring and inspection scripts, environment build for incident response. However, a system that can run in production cannot be completely built from this design document alone. Reason: there are many undecided items

..

   [Example of a request] This is not the actual text used. It is an example written from the two viewpoints.
   "Please read the attached design document and answer the following two points. ① Is it sufficient as a basic design document? ② If you received this design document, could you build the whole system? If anything is missing, please list it."

.. _ai_assistant_design_09_cross_review_notes:

Points to Note
--------------

-  You do not need to decide every pointed-out item in detail. If you place provisional values, you can proceed without redesigning during the build.
-  The person who writes the design document checks the points raised by the different AI and decides which to adopt.
-  When handing the design document to a different AI service, use a service permitted by your organization's information management rules. Before handing it over, remove confidential values and identifiable information such as device names and addresses. The design document may contain internal configuration, network information, permissions, and so on.

