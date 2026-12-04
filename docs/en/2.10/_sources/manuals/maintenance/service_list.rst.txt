============
Service List
============

| This document lists each service of Exastro IT Automation.

Service List Details
====================

| The "Monitoring Target" column in the following list indicates the services that should be monitored.
| Services to be monitored are marked "Yes", and services not to be monitored are marked "No".

| The "Probe" column indicates the services for which Probe, the Kubernetes health-check function, is configured.
| Services with Probe configured are marked "Yes", and services without Probe are marked "No".
| For details of Probe, see :doc:`Automatic restoring in Kubernetes<../../configuration/kubernetes/overview>`.

Front-end Containers
--------------------

.. list-table::
   :widths: 15 1 1 25 25
   :header-rows: 1
   :align: left

   * - | Service
     - | Monitoring Target
     - | Probe
     - | Description
     - | Notes
   * - | ita-api-admin
     - | Yes
     - | Yes
     - | API that accepts system administration related requests
     - |
   * - | ita-api-oase-receiver
     - | Yes
     - | Yes
     - | API that accepts OASE-specific requests
     - |
   * - | ita-api-ansible-execution-receiver
     - | Yes
     - | Yes
     - | API used when integrating with Ansible Execution Agent
     - |
   * - | ita-api-organization
     - | Yes
     - | Yes
     - | API for ITA in general
     - |
   * - | ita-api-mcp-server
     - | Yes
     - | Yes
     - | MCP server (receives requests from the AI Assistant screen and others, and calls the ITA API)
     - |
   * - | ita-web-server
     - | Yes
     - | Yes
     - | ITA frontend web service
     - |
   * - | platform-api
     - | Yes
     - | Yes
     - | Common platform API controller service
     - |
   * - | platform-auth
     - | Yes
     - | Yes
     - | Common platform authentication and authorization service
     - |
   * - | platform-web
     - | Yes
     - | Yes
     - | Common platform frontend web service
     - |
   * - | keycloak
     - | Yes
     - | Yes
     - | Identity and access management service
     - | General user management for the Exastro system

Server-side Job Containers
--------------------------

.. list-table::
   :widths: 15 1 1 25 25
   :header-rows: 1
   :align: left

   * - | Service
     - | Monitoring Target
     - | Probe
     - | Description
     - | Notes
   * - | platform-job
     - | Yes
     - | Yes
     - | Common platform job service
     - |
   * - | ita-by-ansible-execute
     - | Yes
     - | Yes
     - | Background service that manages Ansible work execution
     - |
   * - | ita-by-ansible-legacy-role-vars-listup
     - | Yes
     - | Yes
     - | Background service that harvests variables used by Ansible-LegacyRole
     - |
   * - | ita-by-ansible-legacy-vars-listup
     - | Yes
     - | Yes
     - | Background service that harvests variables used by Ansible-Legacy
     - |
   * - | ita-by-ansible-pioneer-vars-listup
     - | Yes
     - | Yes
     - | Background service that harvests variables used by Ansible-Pioneer
     - |
   * - | ita-by-ansible-towermaster-sync
     - | Yes
     - | Yes
     - | Background service that synchronizes Ansible Tower registration information with ITA
     - |
   * - | ita-by-cicd-for-iac
     - | Yes
     - | Yes
     - | Background service that links remote repositories and ITA materials based on CI/CD for IaC settings
     - |
   * - | ita-by-collector
     - | Yes
     - | Yes
     - | Background service that automatically registers Ansible work execution results in parameter sheets based on the Collected item value list settings
     - |
   * - | ita-by-conductor-regularly
     - | Yes
     - | Yes
     - | Background service that executes Conductor regularly execution
     - |
   * - | ita-by-conductor-synchronize
     - | Yes
     - | Yes
     - | Background service that manages Conductor work
     - |
   * - | ita-by-excel-export-import
     - | Yes
     - | No
     - | Background service that executes bulk Excel export/import
     - |
   * - | ita-by-execinstance-dataautoclean
     - | Yes
     - | No
     - | Background service that deletes data linked to expired operations based on the Operation delete list settings
     - |
   * - | ita-by-file-autoclean
     - | Yes
     - | No
     - | Background service that deletes expired files based on the File delete list settings
     - |
   * - | ita-by-hostgroup-split
     - | Yes
     - | Yes
     - | Background service that splits data registered in parameter sheets by host and registers it based on the host group settings
     - |
   * - | ita-by-menu-create
     - | Yes
     - | No
     - | Background service that creates menus (parameter sheets)
     - |
   * - | ita-by-menu-export-import
     - | Yes
     - | No
     - | Background service that executes menu export/import
     - |
   * - | ita-by-oase-conclusion
     - | Yes
     - | Yes
     - | Background service that executes OASE rule evaluation
     - |
   * - | ita-by-terraform-cli-execute
     - | Yes
     - | Yes
     - | Background service that manages Terraform-CLI work execution
     - |
   * - | ita-by-terraform-cli-vars-listup
     - | Yes
     - | Yes
     - | Background service that harvests variables used by Terraform-CLI
     - |
   * - | ita-by-terraform-cloud-ep-execute
     - | Yes
     - | Yes
     - | Background service that manages Terraform-Cloud/EP work execution
     - |
   * - | ita-by-terraform-cloud-ep-vars-listup
     - | Yes
     - | Yes
     - | Background service that harvests variables used by Terraform-Cloud/EP
     - |

Containers That Can Be Configured as External Services
------------------------------------------------------

.. list-table::
   :widths: 15 1 1 25 25
   :header-rows: 1
   :align: left

   * - | Service
     - | Monitoring Target
     - | Probe
     - | Description
     - | Notes
   * - | mariadb
     - | Yes
     - | Yes
     - | Database
     - | Main database of the Exastro system
   * - | mongodb
     - | Yes
     - | Yes
     - | Document-oriented database
     - | Mainly used by the OASE function
   * - | gitlab
     - | Yes
     - | Yes
     - | DevSecOps platform service
     - | Used for integration with Red Hat Ansible Automation Platform

Agent Containers
----------------

.. list-table::
   :widths: 15 1 1 25 25
   :header-rows: 1
   :align: left

   * - | Service
     - | Monitoring Target
     - | Probe
     - | Description
     - | Notes
   * - | ita-ag-oase
     - | Yes
     - | No
     - | Agent between OASE and external services from which events are to be collected
     - |
   * - | ita-by-ansible-agent
     - | No
     - | No
     - | Agent for the work target used when executing work with Ansible-Core
     - | Not a monitoring target because it is monitored via ita-by-ansible-execute.

Other Containers
----------------

.. list-table::
   :widths: 15 1 1 25 25
   :header-rows: 1
   :align: left

   * - | Service
     - | Monitoring Target
     - | Probe
     - | Description
     - | Notes
   * - | ita-qdrant
     - | Yes
     - | Yes
     - | Vector database
     - |
   * - | ita-migration
     - | No
     - | No
     - | Service for ITA migration
     - | Not a monitoring target because it runs only during installation/upgrade.
   * - | platform-migration
     - | No
     - | No
     - | Common platform migration service
     - | Not a monitoring target because it runs only during installation/upgrade.
