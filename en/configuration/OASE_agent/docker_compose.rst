============================
OASE Agent on Docker Compose
============================

Introduction
============

| This describes how to configure Exastro OASE Agent, which is required for integration with external systems when using OASE, when you want to start using it easily, for example for evaluation or temporary use.
| If you want to build a system with high availability and service level, we recommend using the :doc:`Kubernetes version of OASE Agent<kubernetes>`.


System Requirements
===================

| The minimum required resources and versions of the container environment that have been verified are as follows.


Server Requirements
-------------------

.. list-table:: Hardware requirements (minimum configuration)
 :widths: 1, 1
 :header-rows: 1

 * - Resource type
   - Required resources
 * - CPU
   - 2 Cores (3.0 GHz, x86_64)
 * - Memory
   - 4GB
 * - Storage (Container image size)
   - 10GB

.. warning::
    | When building on the same server as Exastro IT Automation, you must provide the minimum requirements for OASE Agent in addition.


Verified Environments
---------------------

| The following are the operating system and container platform versions that have been verified.

.. list-table:: Verified environments
 :widths: 25, 20, 20, 20
 :header-rows: 1

 * - OS version
   - podman version
   - Docker Compose version
   - Docker version
 * - Red Hat Enterprise Linux 10.0 (Coughlan)
   - podman version 5.8.2
   - Docker Compose version v2.20.3
   - N/A
 * - Red Hat Enterprise Linux release 9.5 (Plow)
   - podman version 5.8.2
   - Docker Compose version v2.20.3
   - N/A
 * - Red Hat Enterprise Linux release 9.4 (Plow)
   - podman version 4.9.4-rhel
   - Docker Compose version v2.20.3
   - N/A
 * - AlmaLinux release 9.6 (Sage Margay)
   - N/A
   - N/A
   - Docker version 29.5.3, build d1c06ef

.. tip::
   | In RHEL 8.2 or early versions of podman 4.x, name resolution has been reported not to work properly in rootless mode. Please use RHEL 8.3 or later.
   |
   | https://github.com/containers/podman/issues/10672
   | https://github.com/containers/podman/issues/12565
