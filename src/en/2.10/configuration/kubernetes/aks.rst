========================
Azure Kubernetes Service
========================

Introduction
============

| This guide explains the system requirements for the Azure Kubernetes Service (AKS) cluster, which is the deployment destination of Exastro IT Automation, and how to build it.


System requirements
===================

Azure Kubernetes Service (AKS) cluster
--------------------------------------

.. list-table:: Hardware requirements (minimum configuration)
 :widths: 20, 20
 :header-rows: 1

 * - Resource type
   - Required resources
 * - Virtual machine size
   - Standard B4as_v2 (4 vCPU / Memory 16 GiB)
 * - Storage (Container image size)
   - 10GB
 * - Kubernetes
   - 1.34.0 or later
 * - Number of servers
   - 1

.. list-table:: Hardware requirements (recommended configuration)
 :widths: 20, 20
 :header-rows: 1

 * - Resource type
   - Required resources
 * - Virtual machine size
   - Standard D4as v6 (4 vCPU / Memory 16 GiB)
 * - Storage
   - 120GB
 * - Kubernetes
   - 1.34.0 or later
 * - Number of servers
   - 2 or more

.. warning::
  | The required resources are values for the core functions of Exastro IT Automation. If external tools such as Keycloak or MariaDB are deployed on the same cluster, additional resources are required for them.
  | A separate storage area such as NFS that can be connected with ReadWriteMany must be prepared for persisting databases and files.
  | The storage size does not include the input/output data files used by Exastro IT Automation, so the capacity must be estimated according to usage.

Communication requirements
--------------------------

- | The client must be able to access the container environment of the deployment destination.
- | Two communication ports are used: one for Platform administrators and one for general users.
- | The container environment must be able to connect to Docker Hub to obtain container images.

External components
-------------------

- | MariaDB or MySQL server
- | A GitLab repository and the ability to issue accounts

..  include:: ../../include/Azure kubernetes_tested_component_version.rst

.. warning::
  | If the GitLab environment is built on the same cluster, additional resources that meet the minimum requirements corresponding to the GitLab system requirements must be prepared.
  | If the Database environment is built on the same cluster, the minimum requirements corresponding to the system requirements of the Database to be used must be defined.


Building the Azure Kubernetes Service (AKS) cluster
===================================================

Prerequisites
-------------

- Azure CLI must be available.
- The user must have the permissions required to perform the following operations.


Example of creating an AKS cluster
----------------------------------

| This section serves as an example on how to create an AKS cluster in order to connect to the Exastro Suite deployed to the AKS environment
| Make sure to check settings and input values suited for your own environment.

#. Start

   | This section explains how to configure External IP and register DNS to the Exastro Platform service so it access through the internet.
   | This guide will also contain steps on how to create a Public IP prefix, as it is required in order to confiure External IPs.
   | While there are way to create Public IP Prefixes using GUI, this guide will show you how to do it using Azure CLI.

#. Configure Variables

   | Define parameters when creating the clsuter.

   .. csv-table::
    :header: Variable, Description
    :widths: 30, 30

      RESOURCE_GROUP, Name of the resource group
      CLUSTER_NAME, Name of AKS cluster
      PUBLIC_IP_PREFIX_NAME, Public IP Prefix name
      AUTHORIZED_IP_RANGES, Set Source IP Address

   | Configure the variables needed in order to run commands.

   .. warning::
    | The following parameters are examples. Change the values to fit your environment.

   .. code:: bash

      # Name of the resource group
      RESOURCE_GROUP=exastro-suite-group
      # Name of AKS cluster
      CLUSTER_NAME=exastro-suite

      # Public IP Prefix name
      PUBLIC_IP_PREFIX_NAME=${CLUSTER_NAME}-ipprefix
      # Set Source IP Address
      AUTHORIZED_IP_RANGES=xxx.xxx.xxx.xxx/31

#. Create Public IP Prefix.

   .. code:: bash

      # Issue Public IP Address
      az network public-ip prefix create \
        --resource-group ${RESOURCE_GROUP} \
        --name ${PUBLIC_IP_PREFIX_NAME} \
        --length 31 \
        --location japaneast

      # Store Public IP Prefix results in Variables
      PUBLIC_IP_PREFIX_ID=$(az network public-ip prefix show --resource-group ${RESOURCE_GROUP} --name ${PUBLIC_IP_PREFIX_NAME} --query id --output tsv)
      AUTHORIZED_IP_RANGES+=,$(az network public-ip prefix show --resource-group ${RESOURCE_GROUP} --name ${PUBLIC_IP_PREFIX_NAME} --query ipPrefix --output tsv)

#. Create AKS cluster

   .. code:: bash

      # Create AKS cluster
      az aks create \
        --resource-group ${RESOURCE_GROUP} \
        --name ${CLUSTER_NAME} \
        --generate-ssh-keys \
        --kubernetes-version 1.36.4 \
        --node-count 1 \
        --node-vm-size Standard_B4as_v2 \
        --os-sku Ubuntu \
        --enable-node-public-ip \
        --node-public-ip-prefix-id ${PUBLIC_IP_PREFIX_ID} \
        --enable-addons http_application_routing \
        --api-server-authorized-ip-ranges ${AUTHORIZED_IP_RANGES}

.. _aks-dns:

Confirm Domain name
-------------------

| Check the domain name in order to connect to the AKS cluster from the internet.

.. code:: bash

   # Gather domain name configured to AKS cluster
   az aks show -g ${RESOURCE_GROUP} -n ${CLUSTER_NAME} --query addonProfiles.httpApplicationRouting.config.HTTPApplicationRoutingZoneName -o table

::

   Result
   ----------------------------------------
   xxxxxxx.japaneast.aksapp.io

| ※The output domain will also be used in configurations when using Ingress.

| When the AKS cluster configuration has finished, follow the  :doc:`../../installation/online/exastro/kubernetes` manual and install Exastro IT Automation.
