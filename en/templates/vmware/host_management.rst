===============
Host Management
===============

Introduction
============
| This document describes the host management functions and operating procedures in Exastro IT Automation (hereinafter, ITA).
| Note: This function assumes a configuration of one cluster per vCenter host.

Menu Items
==========

.. _host_resource_check:

Host Resource Check
~~~~~~~~~~~~~~~~~~~
| This menu item displays the resources of the ESXi hosts in a cluster in vCenter.
| When the "Host Resource Check" Movement is executed based on the hosts set in "Host Information Source", the resources are automatically registered in this menu.

.. figure:: /images/ja/templates/vmware/host_management/hostresouce_check_v2_5.png
   :width: 800px
   :alt: Host Resource Check menu screen

.. list-table:: Menu item list (Host Resource Check)
   :widths: 18 18 12 12 12
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Required
     - | Input method
     - | Constraints
   * - | vCenter cluster name
     - | Manages the cluster name in vCenter.
     - | ○
     - | Automatic entry
     - | Automatically registered by Movement execution
   * - | ESXi name
     - | Manages each ESXi host in vCenter.
     - | ○
     - | Automatic entry
     - | Automatically registered by Movement execution
   * - | Current memory (GB)
     - | Manages the current memory capacity in GB.
     - | ○
     - | Automatic entry
     - | Automatically registered by Movement execution
   * - | Maximum memory (GB)
     - | Manages the maximum memory capacity in GB.
     - | ○
     - | Automatic entry
     - | Automatically registered by Movement execution
   * - | Remaining memory (GB)
     - | Manages the remaining memory capacity in GB.
     - | ○
     - | Automatic entry
     - | Automatically registered by Movement execution
   * - | Current CPU (cores)
     - | Manages the current CPU in number of cores.
     - | ○
     - | Automatic entry
     - | Automatically registered by Movement execution
   * - | Maximum CPU (cores)
     - | Manages the maximum CPU in number of cores.
     - | ○
     - | Automatic entry
     - | Automatically registered by Movement execution
   * - | Overcommit rate (%)
     - | Manages the CPU overcommit rate in %.
     - | ○
     - | Automatic entry
     - | Automatically registered by Movement execution
   * - | Current disk (GB)
     - | Manages the current disk capacity in GB.
     - | ○
     - | Automatic entry
     - | Automatically registered by Movement execution
   * - | Maximum disk (GB)
     - | Manages the maximum disk capacity in GB.
     - | ○
     - | Automatic entry
     - | Automatically registered by Movement execution
   * - | Remaining disk (GB)
     - | Manages the remaining disk capacity in GB.
     - | ○
     - | Automatic entry
     - | Automatically registered by Movement execution

.. _host_information_source:

Host Information Source
~~~~~~~~~~~~~~~~~~~~~~~
| This menu item registers the source from which resources are obtained.
| Based on this information, executing the "Host Resource Check" Movement automatically obtains and registers the ESXi resource information.
| Note: Set the host name to "localhost".

.. figure:: /images/ja/templates/vmware/host_management/host_souce_v2_5.png
   :width: 800px
   :alt: Host Information Source menu screen

.. list-table:: Menu item list (Host Information Source)
   :widths: 18 18 12 12 12
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Required
     - | Input method
     - | Constraints
   * - | vCenter host name
     - | Select the host name used to connect to vCenter.
     - | ○
     - | List selection
     - | ー


Usage Procedure (Host Resource Check)
=====================================

#. | **Register the vCenter connection information**
   | From :menuselection:`VMware --> Cluster Management --> vCenter Server (Master)`, register the information of the target vCenter.
   | For details, refer to ":ref:`vcenter_server_master`".

#. | **Edit the global variable management**
   | From :menuselection:`Ansible Common --> Global variable list`, set specific values for the target global variables.
   | For details, refer to ":ref:`ansible_common_global_variable_list`".

   .. figure:: /images/ja/templates/vmware/global_variable_list_v2-4.png
        :alt: Global variable edit screen
        :align: left
        :width: 800px

#. | **Register the host information source**
   | Register the host information source from :menuselection:`Host Information Source`.

#. | **Select the Conductor**

   | 4-1 Select the :menuselection:`Conductor` menu from the main menu.

   .. figure:: /images/ja/templates/vmware/mainmenu/conductor_mainmenuv2_5.png
      :width: 800px
      :alt: Main menu screen

   | 4-2 Select the :menuselection:`Conductor class list` menu.

   | 4-3 Click the Details button of :menuselection:`Host Resource Check`.

   .. figure:: /images/ja/templates/vmware/mainmenu/conductorlist_v2_5.png
      :width: 800px
      :alt: Conductor class list screen

#. | **Execute the Conductor**

   | 5-1 Click the Execute button.

   .. figure:: /images/ja/templates/vmware/mainmenu/conductor_execute_resoucev2_5.png
      :width: 800px
      :alt: Conductor Resource Management screen

   | 5-2 Use the Select Operation button to select the operation for which the host resource check is to be executed.


   | 5-3 Use the Execute button to execute the host resource check.

   .. figure:: /images/ja/templates/vmware/mainmenu/conductor_execute2_resoucev2_5.png
      :width: 800px
      :alt: Conductor Resource Management screen

#. | **Check the host resources**
   |  You can check the resources of the target host from :menuselection:`Host Resource Check`.

.. note::
   | The Host Resource Check menu is populated by Movement execution, so as a general rule, do not maintain it manually.
