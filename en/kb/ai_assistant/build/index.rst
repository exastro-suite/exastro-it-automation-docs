=====
Build
=====

This part introduces how to build AWS and on-premises systems with the AI Assistant feature, based on a case that was actually carried out.

.. rubric:: Overview

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Page
     - When to read
   * - :doc:`01_flow`
     - Where to start and in what order to proceed
   * - :doc:`02_progress`
     - How long it takes and what tends to get stuck

.. rubric:: Preparation

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Page
     - When to read
   * - :doc:`03_register_onprem`
     - What to prepare first and what to check
   * - :doc:`04_runtime_agent`
     - What to do when the execution environment version does not match
   * - :doc:`05_aws_permissions`
     - How to fix a permission error

.. rubric:: Building AWS

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Page
     - When to read
   * - :doc:`06_cloudformation_plan_apply`
     - What to create first and how to check as you proceed
   * - :doc:`07_failed_stack_cleanup`
     - What to do with a stack that failed
   * - :doc:`08_change_set`
     - I want to see in advance what an update will change
   * - :doc:`09_aws_parameter_values`
     - Why plan fails or creation is rejected

.. rubric:: Building On-Premises

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Page
     - When to read
   * - :doc:`10_onprem_db_schema`
     - How to prepare the on-premises database
   * - :doc:`11_test_data`
     - How much data to prepare for checking operation
   * - :doc:`12_aws_integration`
     - How to build the mechanism that sends data from on-premises to AWS
   * - :doc:`13_business_processing`
     - How to create and deploy business processing

.. rubric:: Creating AWS Applications

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Page
     - When to read
   * - :doc:`14_lambda_code`
     - How to deploy and update code
   * - :doc:`15_certificate`
     - Where to create certificates and how to install them
   * - :doc:`16_rds_schema`
     - Database preparation and connection check

.. rubric:: Verifying Operation

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Page
     - When to read
   * - :doc:`17_end_to_end_test`
     - How to check that everything works together
   * - :doc:`18_browser_check`
     - When the screen does not open from a company PC

.. rubric:: Tips for Proceeding

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Page
     - When to read
   * - :doc:`19_cost_saving`
     - How to keep costs down during the build
   * - :doc:`20_secret_protection`
     - How to keep keys and passwords away from the AI
   * - :doc:`21_small_iteration`
     - How to build in a way that reduces failures
   * - :doc:`22_conversation_handover`
     - When a conversation gets long and stops

.. toctree::
   :hidden:
   :maxdepth: 2

   group_overview
   group_preparation
   group_aws_build
   group_onprem_build
   group_aws_app
   group_verification
   group_tips
