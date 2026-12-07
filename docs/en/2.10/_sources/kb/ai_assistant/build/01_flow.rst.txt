==============
Build Workflow
==============

Overview
--------

Based on the design document (ver10), the build of AWS and the on-premises environment, and the automation of operations, took about 5 weeks (elapsed time, from the start until all planned work was completed). This period includes waiting for the environment team, weekends, and time spent on other work.
The build was done in this way: the person doing the build gave instructions, and the AI Assistant feature created and ran ITA Playbooks and parameter sheets. For the AWS build, CloudFormation was run from ITA.
This section introduces the build workflow, divided into 6 phases.

Prerequisites
-------------

-  Design document: started from ver10 and was also updated during the build (see ":doc:`/kb/ai_assistant/design/02_growth`")
-  VPC, Security Group, and shared IAM user prepared by the environment team
-  ITA: 2.8.0 at the start of the build. It was replaced with the official release of 2.10.0 during the build
-  On-premises: 5 devices. In this knowledge base, devices 1 to 5 are written as 01 to 05. 01 is the business API, 02 is the batch, 03 is the core database, 04 is the integration with AWS and the ITA agent, and 05 is operation management (such as keeping copies of integration files)

Procedure
---------

For each task, the person doing the build asked the AI Assistant feature "what to do next". The AI Assistant feature read the record of the work so far and proposed the next task and how to proceed. The person checked the proposal and decided how to proceed, and told the AI Assistant, for example 'proceed in the most efficient way', 'choose the option that costs nothing', or 'proceed even if it costs money'. The person did not decide and instruct the details of the work every time. In step 1 of each section, 'give instructions' includes telling the AI Assistant these decisions.

The build proceeded in the following 6 phases.

.. list-table::
   :header-rows: 1

   * - Phase
     - Working days
     - Main work
   * - Phase 1
     - 4 days
     - Check that ITA can connect to the on-premises devices and AWS. Set up permissions. Create the network infrastructure stack
   * - Phase 2
     - 5 days
     - Create the stacks for the data store, receiving process, and application layer. After creating them, delete the application layer and stop RDS
   * - Phase 3
     - 4 days
     - Create the RDS and on-premises schemas. Load test data, and set up the integration credentials, scripts, and cron
   * - Phase 4
     - 5 days
     - 6 Lambda functions and the on-premises business processing. Run the integration between AWS and on-premises end to end
   * - Phase 5
     - 5 days
     - Automated operations (OASE, Conductor, scheduled execution). For details, see the :doc:`/kb/ai_assistant/operation/index` part
   * - Phase 6
     - 3 days
     - Deliberately cause anomalies to test automatic recovery. Complete the planned work. For details, see the :doc:`/kb/ai_assistant/operation/index` part

..

The working days totaled 26 days (18 days for Phases 1 to 4, which are covered in the :doc:`/kb/ai_assistant/build/index` part). Working days are the number of days on which there is a record of work (excluding weekends and holidays). They correspond to the number of days actually worked within the elapsed period of about 5 weeks.

The Build part covers Phase 1 to Phase 4.

.. image:: /images/ja/knowledge/ai_assistant_build/01_flow_1.svg
   :alt: Build workflow (6 phases)

Points to Note
--------------

-  The conversation for the design document and the conversation for the build were separated. This is because the conversation filled up quickly when the build and the design document fixes were both done in one conversation. Decisions were made in the build conversation, and only the decided facts and reasons were passed to the design document conversation.
-  Give priority to the actual environment over the environment team's documents. This time, the documents and the actual environment sometimes differed (see ":doc:`/kb/ai_assistant/build/05_aws_permissions`").
-  Builds that incur charges were paused until the cost policy was decided. This time, the work proceeded under the policy 'it is fine to proceed as long as the cost does not become high, but reduce the costs that can be reduced' (see ":doc:`/kb/ai_assistant/build/19_cost_saving`").

