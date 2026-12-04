=====================
Guest OS Management
=====================

Introduction
============
| This document describes how to configure file distribution to guest OSs in Exastro IT Automation (ITA).

Menu Items
==========

File Distribution
~~~~~~~~~~~~~~~~~
| This is the menu item used to distribute files.

.. figure:: /images/ja/templates/vmware/guestos_management/file_copy_v2_5.png
   :width: 800px
   :alt: File Distribution (Master) menu screen

.. list-table:: Menu item list (File Distribution)
   :widths: 10 18 10 12 20
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Required
     - | Input method
     - | Constraints
   * - | Destination path
     - | Enter the destination path of the file.
     - | ○
     - | Manual entry
     - | Maximum length: 64 bytes
       | Do not add a trailing slash (/)
       | (Example) To distribute to the /etc directory, enter **/etc**
   * - | File name
     - | Enter the name of the file to distribute.
     - | ○
     - | Manual entry
     - | Maximum length: 64 bytes
       | (Example) test.txt
   * - | File embedded variable
     - | Select the file variable to distribute.
     - | ○
     - | List selection
     - | Must begin with CPF\_

.. note::
   | File embedded variables are defined in the :menuselection:`Ansible Common --> File list` menu.
   | For details, refer to ":ref:`ansible_common_file_list`".

   .. figure:: /images/ja/templates/vmware/file_list_v2-4.png
      :width: 600px
      :alt: File list


Usage Procedure (File list)
=================================
#. | **Register the target host and distribution file information**
   | From :menuselection:`VMware --> Guest OS Management --> File Distribution`, register the target host, destination path, and file information.

#. | **Select the Conductor**

   | 2-1 Select the :menuselection:`Conductor` menu from the main menu.

   .. figure:: /images/ja/templates/vmware/mainmenu/conductor_mainmenuv2_5.png
      :width: 800px
      :alt: Main menu screen

   | 2-2 Select the :menuselection:`Conductor class list` menu.

   | 2-3 Click the Details button of :menuselection:`File Distribution`.

   .. figure:: /images/ja/templates/vmware/mainmenu/conductorlist_v2_5.png
      :width: 800px
      :alt: Conductor class list screen

#. | **Execute the Conductor**

   | 3-1 Click the Execute button.

   .. figure:: /images/ja/templates/vmware/mainmenu/conductor_execute_filev2_5.png
      :width: 800px
      :alt: Conductor File Distribution screen

   | 3-2 Use the Select Operation button to select the operation for which file distribution is to be executed.

   | 3-3 Use the Execute button to execute the file distribution.

   .. figure:: /images/ja/templates/vmware/mainmenu/conductor_execute2_filev2_5.png
      :width: 800px
      :alt: Conductor File Distribution screen
