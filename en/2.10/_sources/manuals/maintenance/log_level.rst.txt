.. _log_level:

=========
Log Level
=========

Introduction
============

| This document describes the log level in ITA.
| Only the system administrator can configure the log level (it cannot be accessed by organization users).

What Is the Log Level
=====================

| The log level is used to manage the log level of each ITA service.
| You can change the log level for a specified service.
| The service log level is common to all organizations and workspaces.

.. _ita_log_level_list:

Log Level Settings and Output
-----------------------------

.. list-table:: Log Level Settings and Output
    :header-rows: 1
    :align: left

    * - Service log level setting
      - Levels output to the log
    * - INFO
      - | INFO
        | ERROR
    * - DEBUG
      - | INFO
        | ERROR
        | DEBUG

.. note:: Immediately after installation, the log level is set to INFO.

.. _ita_service_list:

List of Services Whose Log Level Can Be Changed
-----------------------------------------------

| The following is the list of services whose log level can be changed.

.. list-table:: Service List
   :header-rows: 1
   :align: left

   * - Service name
     - Function overview
   * - ita-api-admin
     - ITA administrator function API
   * - ita-api-organization
     - ITA user API
   * - ita-by-ansible-execute
     - Ansible work execution
   * - ita-by-ansible-legacy-role-vars-listup
     - Ansible-LegacyRole variable harvesting
   * - ita-by-ansible-legacy-vars-listup
     - Ansible-Legacy variable harvesting
   * - ita-by-ansible-pioneer-vars-listup
     - Ansible-Pioneer variable harvesting
   * - ita-by-ansible-towermaster-sync
     - Ansible Automation controller synchronization
   * - ita-by-cicd-for-iac
     - CI/CD execution
   * - ita-by-collector
     - Collection
   * - ita-by-conductor-regularly
     - Conductor scheduled work execution
   * - ita-by-conductor-synchronize
     - Conductor work execution
   * - ita-by-excel-export-import
     - Bulk Excel export/import execution
   * - ita-by-execinstance-dataautoclean
     - Operation deletion
   * - ita-by-file-autoclean
     - File deletion
   * - ita-by-hostgroup-split
     - Host group splitting process
   * - ita-by-menu-create
     - Parameter sheet creation
   * - ita-by-menu-export-import
     - Menu export/import execution
   * - ita-by-terraform-cli-execute
     - Terraform-CLI work execution
   * - ita-by-terraform-cli-vars-listup
     - Terraform-CLI variable harvesting
   * - ita-by-terraform-cloud-ep-execute
     - Terraform-Cloud/EP work execution
   * - ita-by-terraform-cloud-ep-vars-listup
     - Terraform-Cloud/EP variable harvesting
   * - ita-api-oase-receiver
     - OASE user API
   * - ita-by-oase-conclusion
     - OASE evaluation function


Checking and Configuring the Log Level
======================================

..  include:: ../../include/setting_running_state_loglevel.rst
