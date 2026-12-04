========
Overview
========

Introduction
============

| The Ansible execution engines supported by Exastro IT Automation (hereinafter also referred to as ITA) are "Ansible Core", "Ansible Automation Controller", "Ansible Automation Platform (Cloud)", and "Ansible Execution Agent".
| The characteristics of each Ansible execution engine are as follows.

.. list-table:: Characteristics of Ansible execution engines
   :widths: 10  20
   :header-rows: 1
   :align: left

   * - | Ansible execution engine
     -	| Characteristics
   * - | **Ansible Core**
     - | **Simple and lightweight:** Agentless, with a low introduction cost.
       | For details, see :ref:`ansible_overview_ansible_core`.
   * - | **Ansible Automation Controller**
     - | **Use of your own AAP:** Can integrate with your existing Red Hat Ansible Automation Platform environment.
       | For details, see :ref:`ansible_overview_aap`.
   * - | **Ansible Automation Platform (Cloud)**
     - | **Material integration using the IaC method:** For ITA-specific materials, no SSH connection from ITA to the execution node is required; the execution node can integrate materials with ITA via API.
       | **Supports AAP 2.5 or later:** Can integrate with AAP 2.5 or later, or Red Hat Ansible Automation Platform (Managed Service).
       | For details, see :ref:`ansible_overview_aap_cloud`.
   * - | **Ansible Execution Agent**
     - | **Harmony with execution nodes:** An automation function that integrates ITA itself with Ansible Engine placed on execution nodes (closed environments).
       | **Building dynamic Ansible execution environments:** Dynamically generates Ansible job execution environments using Ansible Builder and Ansible Runner.
       | For details, see :ref:`ansible_overview_ansible_excecution_agent`.

.. note::
   - | AAP, the integration target system, comes in two forms: Self-Managed, which you build and operate yourself, and Managed Service, which is provided in the cloud.
   - | Before introducing and using Red Hat Ansible Automation Platform (Managed Service), check the communication requirements in the latest manual of the service provider (Red Hat or each cloud vendor).
     | Based on those requirements, design and build the connectivity with each network (on-premises environment, other VPCs, etc.) and the network configuration (firewall, DNS settings, etc.).

Configuration Images
====================

.. figure:: /images/ja/configuration/ansible/ansible_overview_ansible_core_diagram.drawio.png
   :alt: Ansible Core configuration image
   :align: center

.. figure:: /images/ja/configuration/ansible/ansible_overview_ansible_automation_platform_diagram.drawio.png
   :alt: Red Hat Ansible Automation Platform configuration image
   :align: center

.. figure:: /images/ja/configuration/ansible/ansible_overview_aap_cloud_diagram.drawio.png
   :alt: Red Hat Ansible Automation Platform (Cloud) configuration image
   :align: center

.. figure:: /images/ja/configuration/ansible/ansible_overview_ansible_execution_agent_diagram.drawio.png
   :alt: Ansible Execution Agent configuration image
   :align: center


.. _ansible_execution_engine_features:

Characteristics of Each Ansible Execution Engine
================================================

.. _ansible_overview_ansible_core:

Ansible Core
------------

| Ansible Core is an open source automation engine. :doc:`Click here for the configuration and build guide<./ansible_core>`
| It uses playbooks written in simple YAML syntax and performs configuration management, application deployment, and task automation on remote nodes through standard protocols such as SSH and WinRM.
| Because it is agentless, no additional software needs to be installed on the managed servers.

.. note::

   | Because of its low introduction cost, it is suitable for running simple workflows.

.. _ansible_overview_aap:

Ansible Automation Platform (AAP)
---------------------------------

| Ansible Automation Platform (AAP) is an enterprise automation platform based on Ansible Core. :doc:`Click here for the configuration and build guide<./ansible_automation_platform>`
| If you already have a Red Hat Ansible Automation Platform environment, integrating it with Exastro IT Automation allows you to use it more efficiently and effectively.

.. note::

   | This is suitable when you want to make full use of your existing AAP resources through integration.

.. _ansible_overview_aap_cloud:

Ansible Automation Platform (Cloud)
-----------------------------------

| Ansible Automation Platform (Cloud) is an execution engine for integrating with AAP 2.5 or later, or with Red Hat Ansible Automation Platform (Managed Service). :doc:`Click here for the configuration and build guide<./ansible_automation_platform>`
| Unlike the conventional SSH method for ITA-specific material integration, in which ITA communicates with the execution node, this engine adopts the IaC (Infrastructure as Code) method, in which the execution node communicates with ITA.
| In material integration with the IaC (Infrastructure as Code) method, materials are synchronized and exchanged with ITA via API by using local actions of the Execution Environment (EE).

**Main features:**

- **No SSH connection required:** An SSH connection from ITA to AAP is no longer needed, which simplifies the network configuration.
- **Material integration via API:** A pull-type communication method in which the AAP execution node calls the ITA API to obtain materials.
- **Secure communication:** A configuration that allows only communication from the execution node to the Platform Gateway is possible.

**Differences in material integration methods:**

Ansible Automation Controller:
  For ITA-specific materials, ITA pushes the materials to AAP via SSH/SCP and places them in the AAP working directory.

Ansible Automation Platform (Cloud):
  The AAP execution node accesses the ITA API and obtains the necessary materials. After execution completes, result data is also sent to ITA via API.

.. note::

   | This is suitable for AAP 2.5 or later environments, or for using AAP in a cloud environment.
   | It can also be used in environments where SSH connections are restricted.
   | The following service account is used for material integration.

   - aap_service_account_user_<organization_id>_<workspace_id>

   | For service accounts, see :ref:`service_account_settings`.

.. _ansible_overview_ansible_excecution_agent:

Ansible Execution Agent
-----------------------

| Ansible Execution Agent is an agent function for executing "Ansible-Legacy", "Ansible-Pioneer", and "Ansible-LegacyRole" jobs run in Exastro IT Automation in a PULL manner.
| It provides a dynamic Ansible job execution environment using Ansible Builder and Ansible Runner. :doc:`Click here for the configuration and build guide<./ansible_execution_agent>`

| Ansible Builder and Ansible Runner are tools for running Ansible automation in a more flexible and consistent way.
| They are the underlying technologies of Ansible Automation Platform and are particularly important when building and managing your own automation execution environments.

- | Ansible Builder

  | A tool for creating custom Execution Environment images.
  | You can package a specific Python version, Ansible version, required collections, additional libraries, and so on, and define them as a container image.
  | This ensures that automation always runs in the same environment, eliminating problems caused by environment differences.

- | Ansible Runner
  | A tool for running Ansible playbooks and modules within the execution environment.
  | Runner provides the logic for running Ansible in a containerized environment and manages the execution lifecycle (environment setup, playbook execution, and result collection).

| By using these, you can build a dynamic automation environment such as the following.

- | Standardization of execution environments

  | The exact same Ansible execution environment can be used in different phases such as development, testing, and production.

- | Isolation of dependencies

  | You can create execution environments with different dependencies for each project and avoid conflicts.

- | Efficient distribution and deployment
  | Because the execution environment can be distributed and deployed as a container image with all the necessary dependencies built in, the effort of building environments is reduced.

.. note::

   | Through integration with Exastro IT Automation, this is highly effective for custom automation needs for building on execution nodes and for managing complex automation workflows with specific dependencies.
