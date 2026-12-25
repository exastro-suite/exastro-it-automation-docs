==========================
Virtual Machine Management
==========================

Introduction
============
| This document describes the virtual machine creation function and its operating procedure in Exastro IT Automation (hereinafter, ITA).

Menu Items
==========

.. _vmware_vmcreate:

Virtual Machine
~~~~~~~~~~~~~~~
| This is the central menu for creating virtual machines. Virtual machines are created based on the information registered in this menu.
| Note: Set the host name to "localhost". Manage virtual machines on a per-operation basis.

.. figure:: /images/ja/templates/vmware/vm_management/vm_v2_5.png
   :width: 800px
   :alt: Virtual Machine menu screen


.. list-table:: Menu item list (Virtual Machine creation)
   :widths: 18 18 12 12 12
   :header-rows: 1
   :align: left

   * -  Item
     -  Description
     -  Required
     -  Input method
     -  Constraints
   * -  Virtual machine
     -  Select the display name of the virtual machine to be created in vCenter.
     -  ○
     -  List selection
     -  ー
   * -  Template
     -  Select the template name of the virtual machine to be created.
     -  ○
     -  List selection
     -  ー
   * -  IP address
     -  Select the IP address to assign to the virtual machine to be created.
     -  ○
     -  List selection
     -  ー
   * -  vCenter host name
     -  Select the host name of the vCenter to connect to.
     -  ○
     -  List selection
     -  ー
   * -  Datastore
     -  Select the name of the datastore to use in vCenter.
     -  ○
     -  List selection
     -  ー
   * -  Folder
     -  Select the name of the folder in which to store the virtual machine to be created.
     -  ○
     -  List selection
     -  ー
   * -  CPU
     -  Select the number of CPUs of the virtual machine to be created.
     -  ○
     -  List selection
     -  ー
   * -  Memory
     -  Select the memory capacity (MB) of the virtual machine to be created.
     -  ○
     -  List selection
     -  ー
   * -  Disk
     -  Select the disk capacity (GB) of the virtual machine to be created.
     -  ○
     -  List selection
     -  ー

.. _vmware_vmcreate_master:

Virtual Machine (Master)
~~~~~~~~~~~~~~~~~~~~~~~~
| Register the virtual machine names used when creating virtual machines.

.. figure:: /images/ja/templates/vmware/vm_management/vm_master_v2_5.png
   :width: 800px
   :alt: Virtual Machine (Master) menu screen

.. list-table:: Menu item list (Virtual Machine (Master))
   :widths: 18 18 12 12 12
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Required
     - | Input method
     - | Constraints
   * - | Virtual machine name
     - | Register the display name of the virtual machine to be created in vCenter.
     - | ○
     - | Manual entry
     - | Maximum length: 64 bytes

.. _vmware_template_master:

Template (Master)
~~~~~~~~~~~~~~~~~
| Register the template information used when creating virtual machines.

.. figure:: /images/ja/templates/vmware/vm_management/template_master_v2_5.png
   :width: 800px
   :alt: Template (Master) menu screen

.. list-table:: Menu item list (Template (Master))
   :widths: 18 18 12 12 12
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Required
     - | Input method
     - | Constraints
   * - | Template name
     - | Enter the template name of the virtual machine to be created.
     - | ○
     - | Manual entry
     - | Maximum length: 128 bytes
   * - | User
     - | Enter the user name used to log in to the specified template.
     - | ○
     - | Manual entry
     - | Maximum length: 32 bytes
   * - | Password
     - | Enter the password used to log in to the specified template.
     - | ○
     - | Manual entry
     - | Password format
       | Maximum length: 32 bytes

.. _vmware_datastore_master:

Datastore (Master)
~~~~~~~~~~~~~~~~~~
| Register the datastore information used when creating virtual machines.

.. figure:: /images/ja/templates/vmware/vm_management/datastore_master_v2_5.png
   :width: 800px
   :alt: Datastore (Master) menu screen

.. list-table:: Menu item list (Datastore (Master))
   :widths: 18 18 12 12 12
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Required
     - | Input method
     - | Constraints
   * - | Datastore name
     - | Enter the name of the datastore to use in vCenter.
     - | ○
     - | Manual entry
     - | Maximum length: 42 bytes

.. _vmware_nw_master:

Network (Master)
~~~~~~~~~~~~~~~~
| Register the network information used when creating virtual machines.

.. figure:: /images/ja/templates/vmware/vm_management/nw_master_v2_5.png
   :width: 800px
   :alt: Network (Master) menu screen

.. list-table:: Menu item list (Network (Master))
   :widths: 18 18 12 12 12
   :header-rows: 1
   :align: left

   * -  Item
     -  Description
     -  Required
     -  Input method
     -  Constraints
   * -  IP address
     -  Enter the IP address to assign to the virtual machine to be created.
     -  ○
     -  Manual entry
     -  Maximum length: 64 bytes
   * -  Network name
     -  Enter the name of the network to use in vCenter.
     -  ○
     -  Manual entry
     -  Maximum length: 64 bytes
   * -  Subnet mask
     -  Enter the subnet mask corresponding to the specified IP address.
     -  ○
     -  Manual entry
     -  Maximum length: 64 bytes
   * -  Default gateway
     -  Enter the default gateway corresponding to the specified IP address.
     -  ○
     -  Manual entry
     -  Maximum length: 64 bytes
   * -  DNS server 1
     -  Enter the first DNS server corresponding to the specified IP address.
     -  ー
     -  Manual entry
     -  Maximum length: 64 bytes
   * -  DNS server 2
     -  Enter the second DNS server corresponding to the specified IP address.
     -  ー
     -  Manual entry
     -  Maximum length: 64 bytes

.. _vmware_folder_master:

Folder (Master)
~~~~~~~~~~~~~~~
| Register the folder information used when creating virtual machines.

.. figure:: /images/ja/templates/vmware/vm_management/folder_master_v2_5.png
   :width: 800px
   :alt: Folder (Master) menu screen

.. list-table:: Menu item list (Folder)
   :widths: 18 18 12 12 12
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Required
     - | Input method
     - | Constraints
   * - | Folder name
     - | Enter the name of the folder in which to store the virtual machine to be created.
     - | ○
     - | Manual entry
     - | Maximum length: 128 bytes

.. _vmware_cpu_master:

CPU (Master)
~~~~~~~~~~~~
| Register the number of CPUs used when creating virtual machines.
| Set this according to the template specifications.

.. figure:: /images/ja/templates/vmware/vm_management/cpu_master_v2_5.png
   :width: 800px
   :alt: CPU (Master) menu screen

.. list-table:: Menu item list (CPU (Master))
   :widths: 18 18 12 12 12
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Required
     - | Input method
     - | Constraints
   * - | CPU
     - | Enter the number of CPUs of the virtual machine to be created.
     - | ○
     - | Manual entry
     - | Maximum length: 32 bytes

.. _vmware_memory_master:

Memory (Master)
~~~~~~~~~~~~~~~
| Register the memory capacity used when creating virtual machines.
| Set this according to the template specifications.

.. figure:: /images/ja/templates/vmware/vm_management/memory_master_v2_5.png
   :width: 800px
   :alt: Memory (Master) menu screen

.. list-table:: Menu item list (Memory (Master))
   :widths: 18 18 12 12 12
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Required
     - | Input method
     - | Constraints
   * - | Memory (MB)
     - | Enter the memory capacity of the virtual machine to be created, in MB.
     - | ○
     - | Manual entry
     - | Maximum length: 32 bytes

.. _vmware_disk_master:

Disk (Master)
~~~~~~~~~~~~~
| Register the disk capacity used when creating virtual machines.
| Set this according to the template specifications.

.. figure:: /images/ja/templates/vmware/vm_management/disk_master_v2_5.png
   :width: 800px
   :alt: Disk (Master) menu screen

.. list-table:: Menu item list (Disk (Master))
   :widths: 18 18 12 12 12
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Required
     - | Input method
     - | Constraints
   * - | Disk (GB)
     - | Enter the disk capacity of the virtual machine to be created, in GB.
     - | ○
     - | Manual entry
     - | Maximum length: 32 bytes

.. _vmware_vmstate_master:

Virtual Machine State (Master)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
| Define the "state name" and "state" required for managing virtual machine states.
| This menu is used by the virtual machine state Movement in ITA and serves as master data for controlling operations such as starting, stopping, restarting, and suspending virtual machines.

| Note that the start setting is already registered as master data.

.. figure:: /images/ja/templates/vmware/vm_management/vm_state_master_v2_5.png
   :width: 800px
   :alt: Virtual Machine State (Master) menu screen

.. list-table:: Menu item list (Virtual Machine State (Master))
   :widths: 18 18 12 12 12
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Required
     - | Input method
     - | Constraints
   * - | State name
     - | Manages the operation name of the virtual machine.
       | (Examples: start, stop, suspend)
     - | ○
     - | Manual entry
     - | Maximum length: 64 bytes
   * - | State
     - | Enter the state to be applied to the virtual machine.
       | (Examples: powered-On, powered-Off, suspended)
     - | ○
     - | Manual entry
     - | Maximum length: 64 bytes

Usage Procedure (Virtual Machine Creation)
===========================================
| This section describes the usage procedure for virtual machine creation.
| Before performing this procedure, **you must create a template for virtual machine creation in vCenter in advance**.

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

#. | **Register the virtual machine name**
   | From :menuselection:`Virtual Machine Management --> Virtual Machine (Master)`, register the name of the virtual machine to be created.
   | For details, refer to ":ref:`vmware_vmcreate_master`".

#. | **Register the template name**
   | From :menuselection:`Virtual Machine Management --> Template (Master)`, register the template name of the virtual machine to be created.
   | For details, refer to ":ref:`vmware_template_master`".

#. | **Register the datastore name**
   | From :menuselection:`Virtual Machine Management --> Datastore (Master)`, register the name of the datastore in the vCenter to connect to.
   | For details, refer to ":ref:`vmware_datastore_master`".

#. | **Register the network name**
   | From :menuselection:`Virtual Machine Management --> Network (Master)`, register the network name of the virtual machine to be created.
   | For details, refer to ":ref:`vmware_nw_master`".

#. | **Register the folder name**
   | From :menuselection:`Virtual Machine Management --> Folder (Master)`, register the name of the folder in which to store the virtual machine to be created.
   | For details, refer to ":ref:`vmware_folder_master`".

#. | **Register the number of CPUs**
   | From :menuselection:`Virtual Machine Management --> CPU (Master)`, register the number of CPUs of the virtual machine to be created.
   | Set this value based on the template specifications.
   | For details, refer to ":ref:`vmware_cpu_master`".

#. | **Register the memory capacity**
   | From :menuselection:`Virtual Machine Management --> Memory (Master)`, register the memory capacity of the virtual machine to be created.
   | Set this value based on the template specifications.
   | For details, refer to ":ref:`vmware_memory_master`".

#. | **Register the disk capacity**
   | From :menuselection:`Virtual Machine Management --> Disk (Master)`, register the disk capacity of the virtual machine to be created.
   | Set this value based on the template specifications.
   | For details, refer to ":ref:`vmware_disk_master`".

#. | **Register the target virtual machine information**
   | From :menuselection:`Virtual Machine Management --> Virtual Machine`, register the information of the target virtual machine.
   | For details, refer to ":ref:`vmware_vmcreate`".

#. | **Select the Conductor**

   | 12-1 Select the :menuselection:`Conductor` menu from the main menu.

   .. figure:: /images/ja/templates/vmware/mainmenu/conductor_mainmenuv2_5.png
      :width: 800px
      :alt: Main menu screen

   | 12-2 Select the :menuselection:`Conductor class list` menu.

   | 12-3 Click the Details button of :menuselection:`Virtual Machine Creation`.

   .. figure:: /images/ja/templates/vmware/mainmenu/conductorlist_v2_5.png
      :width: 800px
      :alt: Conductor class list screen

#. | **Execute the Conductor**

   | 13-1 Click the Execute button.

   .. figure:: /images/ja/templates/vmware/mainmenu/conductor_execute_createvmv2_5.png
      :width: 800px
      :alt: Conductor Virtual Machine Creation screen

   | 13-2 Use the Select Operation button to select the operation for which virtual machine creation is to be executed.


   | 13-3 Use the Execute button to execute virtual machine creation.

   .. figure:: /images/ja/templates/vmware/mainmenu/conductor_execute2_createvmv2_5.png
      :width: 800px
      :alt: Conductor Virtual Machine Creation screen

.. warning::
  | If "Unexpected error" or "Abnormal end" is displayed in the Conductor history,
  | please check that the information entered in each menu under :menuselection:`Virtual Machine Management` and in :menuselection:`Ansible Common --> Global variable list` is correct.


Usage Procedure (Virtual Machine State Management)
===================================================
| This section describes the usage procedure for virtual machine states.
| From the "Server state" item of :menuselection:`Virtual Machine Management --> Virtual Machine`, you can control operations such as starting, stopping, restarting, and suspending virtual machines.
| Note: This procedure assumes that the target virtual machine has already been created by executing the virtual machine creation Movement.


#. | **Register the power state of the target virtual machine**
   | From the "Server state" item of :menuselection:`Virtual Machine Management --> Virtual Machine`, register the power state of the target virtual machine.

   .. figure:: /images/ja/templates/vmware/vm_management/vmstate_v2_5.png
        :alt: Server state edit screen
        :align: left
        :width: 800px

#. | **Select the Conductor**

   | 2-1 Select the :menuselection:`Conductor` menu from the main menu.

   .. figure:: /images/ja/templates/vmware/mainmenu/conductor_mainmenuv2_5.png
      :width: 800px
      :alt: Main menu screen

   | 2-2 Select the :menuselection:`Conductor class list` menu.

   | 2-3 Click the Details button of :menuselection:`Virtual Machine State`.

   .. figure:: /images/ja/templates/vmware/mainmenu/conductorlist_v2_5.png
      :width: 800px
      :alt: Conductor class list screen

#. | **Execute the Conductor**

   | 3-1 Click the Execute button.

   .. figure:: /images/ja/templates/vmware/mainmenu/conductor_execute_vmstatev2_5.png
      :width: 800px
      :alt: Conductor Virtual Machine State screen

   | 3-2 Use the Select Operation button to select the operation for which the virtual machine state change is to be executed.


   | 3-3 Use the Execute button to execute the virtual machine state change.

   .. figure:: /images/ja/templates/vmware/mainmenu/conductor_execute2_vmstatev2_5.png
      :width: 800px
      :alt: Conductor Virtual Machine State screen

