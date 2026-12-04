========================
OASE Agent on Kubernetes
========================

Introduction
============

| This describes how to configure Exastro OASE Agent, which is required for integration with external systems when using OASE, for operation with high availability and service levels.
| If you want to start using it easily, for example for evaluation or temporary use, we recommend using the :doc:`Docker Compose version of OASE Agent<docker_compose>`.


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
 * - Kubernetes
   - 1.23 or later
 * - Number of servers
   - 1

.. warning::
    | When building on the same Kubernetes cluster as Exastro IT Automation, you must provide the minimum requirements for OASE Agent in addition.

