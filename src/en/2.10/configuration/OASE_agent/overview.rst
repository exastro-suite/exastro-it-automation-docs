========
Overview
========

Introduction
============

| Exastro OASE Agent is a function that integrates with external systems when using OASE in Exastro IT Automation.
| Specifically, it collects information from external systems (e.g., monitoring systems and mail servers) and sends it to OASE as optimized events.
| This document describes the build requirements and configuration patterns for deploying Exastro OASE Agent.


System Requirements
===================

Build Environment
-----------------
| OASE Agent is provided as a container.
| This manual describes cases where it is built on Kubernetes, or on Docker and Podman.


Server Requirements
-------------------
Please refer to :doc:`OASE Agent on Kubernetes<kubernetes>` or :doc:`OASE Agent on Docker Compose<docker_compose>`.


Communication Requirements
--------------------------

| OASE Agent must be able to communicate outbound to the servers to be collected from and to Exastro IT Automation.


.. list-table:: Communication requirements
 :widths: 6, 20, 5, 8, 5
 :header-rows: 1

 * - Purpose
   - Description
   - Source (FROM)
   - Destination (TO)
   - Protocol
 * - For Exastro OASE integration
   - Retrieves collection settings and sends collected events to the OASE function
   - OASE Agent
   - | Exastro IT Automation
     |  (Exastro ITA OASE Receiver API)
   - HTTP/HTTPS
 * - For event collection source integration
   - Collects information (such as failures) from external systems (e.g., monitoring tools and mail servers)
   - OASE Agent
   - Server to collect from (monitoring tool)
   - HTTP/HTTPS/IMAP


System Configuration
====================


Basic Configuration Image
-------------------------

.. figure:: /images/ja/diagram/oase_agent_kousei_default.drawio.png
    :alt: OASE Agent default
    :width: 750px


Configuration Patterns
----------------------

.. list-table:: Configuration patterns
   :widths: 100 200
   :header-rows: 1
   :align: left

   * - Configuration
     - Description
   * - Integrate with multiple external systems together
     - A single OASE Agent can collect information from multiple collection targets (serial processing).
   * - Integrate with external systems individually
     - | Prepare an OASE Agent for each collection target.
       | It is also possible to run multiple OASE Agents on a single container platform.
   * - Active-Standby configuration
     - Availability is achieved with an Active-Standby configuration that shares storage.
   * - Redundant configuration of monitoring tools and Agents
     - | When there is a single collection target and the monitoring tools are redundant, multiple OASE Agents collect information from each monitoring tool.
       | The deduplication function makes it possible to consolidate and collect the information as one.
       | This function achieves high availability through a redundant OASE Agent configuration.


- Integrate with multiple external systems together

.. figure:: /images/ja/diagram/oase_agent_kousei_01.drawio.png
   :alt: Image of integrating with multiple external systems together
   :width: 750px

- Integrate with external systems individually

.. figure:: /images/ja/diagram/oase_agent_kousei_02.drawio.png
   :alt: Image of integrating with external systems individually
   :width: 750px

- Active-Standby configuration

.. figure:: /images/ja/diagram/oase_agent_kousei_03.drawio.png
   :alt: Image of Active-Standby configuration
   :width: 750px

- Redundant configuration of monitoring tools and Agents

.. figure:: /images/ja/diagram/oase_agent_kousei_04.drawio.png
   :alt: Redundant configuration of monitoring tools and Agents
   :width: 750px
