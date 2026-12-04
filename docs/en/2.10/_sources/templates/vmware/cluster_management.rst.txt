==================
Cluster Management
==================

Introduction
============
| This document describes how to register vCenter connection information in Exastro IT Automation (hereinafter, ITA).
| The registered information is used when ITA connects to vCenter.

Menu Items
==========

.. _vcenter_server_master:

vCenter Server (Master)
~~~~~~~~~~~~~~~~~~~~~~~
| Register the information required for ITA to connect to vCenter.

.. figure:: /images/ja/templates/vmware/cluster_management/vcenter_master_v2_5.png
   :width: 800px
   :alt: vCenter Server (Master) menu screen


.. list-table:: Menu item list (vCenter Server (Master))
   :widths: 18 18 12 12 12
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Required
     - | Input method
     - | Constraints
   * - | vCenter host name
     - | Enter the host name of the vCenter to connect to.
     - | ○
     - | Manual entry
     - | Maximum length: 64 bytes
   * - | vCenter user name
     - | Enter the user name used to connect to vCenter.
     - | ○
     - | Manual entry
     - | Maximum length: 32 bytes
   * - | vCenter password
     - | Enter the password used to connect to vCenter.
     - | ○
     - | Manual entry
     - | Password format
       | Maximum length: 32 bytes
   * - | vCenter cluster name
     - | Enter the name of the cluster in which virtual machines will be created.
     - | ○
     - | Manual entry
     - | Maximum length: 64 bytes
