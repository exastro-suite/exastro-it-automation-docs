===============
Ansible-Pioneer
===============

Introduction
============

| This document describes the Pioneer feature of the Ansible driver and how to operate it.

Ansible-Pioneer Overview
========================

| Ansible-Pioneer adds a custom module to Ansible and enables configuration to be applied interactively.
| It supports servers, storage devices, and network devices that can be logged in to via Telnet or SSH.

Ansible-Pioneer Menu Structure
==============================

| This chapter describes the menu structure of Ansible-Pioneer.

Menu/Screen List
----------------

1. | **Basic Console menus**

| The list of Basic Console menus used by Ansible-Pioneer is described below.

.. include:: ../../include/ansible_option_basic-console-menu.rst

|

2. | **Ansible Common menus**

.. include:: ../../include/ansible_option_ansible-common-console-menu.rst

.. tip:: | \*1 Hidden menus are menus used for internal processing.
   | They are set as menus that are not displayed in the state where ITA has just been installed.
   | To display hidden menus, perform the restore process for each menu in :menuselection:`Management Console --> Role/Menu Link Management`. For details, refer to ":doc:`../it_automation_base/management_console`".
   | Do not register anything in menus used for internal processing.

|

3. | **Ansible-Pioneer menus**

| The list of Ansible-Pioneer menus is described below.

.. list-table::  Ansible-Pioneer menu/screen list
   :widths: 20 30 80
   :header-rows: 1
   :align: left

   * - No
     - Menu/Screen
     - Description
   * - 1
     - Movement List
     - Manages the list of Movements.
   * - 2
     - Dialog Type
     - Manages dialog types, which group dialog files that serve the same purpose.
   * - 3
     - OS Type
     - Manages the OS types of the devices that Pioneer works on.
   * - 4
     - Dialog File Collection
     - Manages the OS types linked to dialog types and the work procedure files in the ITA system's own format (hereinafter referred to as dialog files).
   * - 5
     - Movement dialogue type link
     - Manages the dialog types that correspond to the dialog files included in a Movement.
   * - 6
     - Substitution Value Auto-Registration Settings
     - Manages the Movements and variables that are linked to the per-operation, per-host item values registered in parameter sheets.
   * - 7
     - Execute Work
     - Select the Movement and operation to execute, and instruct the work to run.
   * - 8
     - Execution list
     - Manages the work execution history.
   * - 9
     - Check operation status
     - Displays the work execution status.
   * - 10
     - Work Target Hosts
     - Displays the target hosts of each work execution.
   * - 11
     - Substitution value list
     - Displays the concrete values of the variables for each work execution.
   * - 12
     - Movement variable link (\*1)
     - Manages the variables used in Movements.

.. tip:: | \*1 Hidden menus are menus used for internal processing.
   | They are set as menus that are not displayed in the state where ITA has just been installed.
   | To display hidden menus, perform the restore process for each menu in :menuselection:`Management Console --> Role/Menu Link Management`. For details, refer to ":doc:`../it_automation_base/management_console`".
   | Do not register anything in menus used for internal processing.


How to Use Ansible-Pioneer
==========================

| This section describes how to use Ansible-Pioneer.

Ansible-Pioneer Work Flow
-------------------------

| The following is the flow up to executing work with Ansible-Pioneer.

-  **Work flow details and references**

   #. | **Register an OS type**
      | From :menuselection:`Ansible-Pioneer --> OS Type`, register the OS type of the work target.
      | For details, refer to ":ref:`ansible_pioneer_os_types`".

   #. | **Register connection information for the work target**
      | From :menuselection:`Ansible Common --> Device List`, register the connection information for the work target.
      | For details, refer to ":ref:`ansible_common_device_list`".

   #. | **Register an operation name**
      | From :menuselection:`Basic Console --> Operation List`, register an operation name for the work.
      | For details, refer to ":ref:`basic_console_operation`".

   #. | **Register Ansible Automation Controller host information (perform as needed)**
      | From :menuselection:`Ansible Common --> Ansible Automation Controller Host List`, register the host information of Ansible Automation Controller.
      | For details, refer to ":ref:`ansible_common_ansible_automation_controller_hosts`".

   #. | **Register interface information**
      | From :menuselection:`Ansible Common --> Interface Information`, select which execution engine to use (Ansible Core, Ansible Automation Controller, Ansible Execution Agent, or Ansible Automation Platform (Cloud)), and register the connection information for the execution engine server.
      | For details, refer to ":ref:`ansible_common_interface_information`".

   #. | **Register Execution environment definition template list (perform as needed)**
      | From :menuselection:`Ansible Common --> Execution environment definition template list`, register the template file of the execution environment definition file (execution-environment.yml) used when building the execution environment (container) with ansible-builder in the Ansible Execution Agent.
      | For details, refer to ":ref:`ansible_execution_environment_definition_template_list`" and ":ref:`ansible_common_environment_definition_make`".
      | Note that when ITA is installed, template files to which Python modules and Ansible Galaxy collections can be added are registered.

   #. | **Register the parameter sheet "Execution Environment Parameter Definition" (perform as needed)**
      | Register the parameters to be embedded in the template file of the execution environment definition file (execution-environment.yml) registered in :menuselection:`Ansible Common --> Execution environment definition template list`.
      | For details, refer to ":ref:`ansible_common_environment_definition_make`".
      | Note that when ITA is installed, the :menuselection:`parameter sheet "Execution Environment Parameter Definition"`, in which the parameters to be embedded in the execution environment definition template file (execution-environment.yml) are registered, is registered.

   #. | **Register Execution environment list (perform as needed)**
      | Register the link between the template file of the execution environment definition file (execution-environment.yml) registered in :menuselection:`Ansible Common --> Execution environment definition template list` and the :menuselection:`parameter sheet "Execution Environment Parameter Definition"`.
      | For details, refer to ":ref:`ansible_execution_environment_list`".
      | Note that when ITA is installed, the link between the :menuselection:`parameter sheet "Execution Environment Parameter Definition"` and :menuselection:`Ansible Common --> Execution environment definition template list` is registered.

   #. | **Register a Movement**
      | From :menuselection:`Ansible-Pioneer --> Movement List`, register a Movement for the work.
      | For details, refer to ":ref:`ansible_pioneer_movement_list`".

   #. | **Register a dialog type**
      | From :menuselection:`Ansible-Pioneer --> Dialog Type`, register a dialog type.
      | For details, refer to ":ref:`ansible_pioneer_dialog_type_list`".

   #. | **Register dialog files**
      | From :menuselection:`Ansible-Pioneer --> Dialog File Collection`, register a dialog file for each combination of dialog type and OS type.
      | For details, refer to ":ref:`ansible_pioneer_dialog_files`".

   #. | **Register global variables (perform as needed)**
      | From :menuselection:`Ansible Common --> Global variable list` and :menuselection:`Ansible Common --> Global variable list (sensitiv)`, register the global variables used in dialog files.
      | For details, refer to ":ref:`ansible_common_global_variable_list`" and ":ref:`ansible_common_global_variable_list_for_sensitiv`".

   #. | **Register template files (perform as needed)**
      | From :menuselection:`Ansible Common --> Template Management`, register the template files and template embedded variables used in dialog files.
      | For details, refer to ":ref:`ansible_common_template_list`".

   #. | **Register file materials (perform as needed)**
      | From :menuselection:`Ansible Common --> File list`, register the file materials and file embedded variables used in dialog files.
      | For details, refer to ":ref:`ansible_common_file_list`".

   #. | **Register unmanaged variables (perform as needed)**
      | From :menuselection:`Ansible Common --> Not managed variable list`, register variables that were extracted from the variable-extraction target materials and that you do not want displayed in :menuselection:`Movement name:Variable name` of :menuselection:`Ansible-Pioneer --> Substitution Value Auto-Registration`.
      | For details, refer to ":ref:`ansible_common_unmanaged_var_list`".

   #. | **Register dialog files in the Movement**
      | From :menuselection:`Ansible-Pioneer --> Movement dialogue type link`, register the dialog types that correspond to the dialog files included in the registered Movement.
      | For details, refer to ":ref:`ansible_pioneer_movement_details`".

   #. | **Create a parameter sheet**
      | From :menuselection:`Parameter sheet creation/definition`, create a parameter sheet for registering the data used to configure the work target.
      | For details, refer to ":doc:`../create_param/menu_creation`".

   #. | **Register data in the parameter sheet**
      | In the parameter sheet created in the previous step, register the data used to configure the work target.
      | For details, refer to ":doc:`../create_param/menu_creation`".

   #. | **Substitution value auto-registration settings**
      | From :menuselection:`Ansible-Pioneer --> Substitution Value Auto-Registration Settings`, link the setting values of the per-operation, per-host items registered in the parameter sheet with the variables of the Movement.
      | For details, refer to ":ref:`ansible_pioneer_substitution_value_auto_registration_setting`".

   #. | **Execute work**
      | From :menuselection:`Ansible-Pioneer --> Execute Work`, select a Movement and operation and execute the work.
      | For details, refer to ":ref:`ansible_pioneer_execution`".

   #. | **Check the work status**
      | From :menuselection:`Ansible-Pioneer --> Check operation status`, you can view the status of executed work in real time. You can also perform an emergency stop of the work and monitor the execution log and error log.
      | For details, refer to ":ref:`ansible_pioneer_check_operation_status`".

   #. | **Check the work history**
      | From :menuselection:`Ansible-Pioneer --> Execution list`, a list of executed work is displayed and you can check the history.
      | For details, refer to ":ref:`ansible_pioneer_execution_list`".


Ansible-Pioneer Menu Operation Description
==========================================

| This chapter describes the menus used by Ansible-Pioneer.


Basic Console
-------------

| For operations in the Basic Console, refer to ":doc:`../it_automation_base/basic_console`".


Ansible Common
--------------

| For operations in Ansible Common, refer to ":doc:`./ansible_common`".


Ansible-Pioneer
---------------

| This section describes operations in Ansible-Pioneer.

.. _ansible_pioneer_os_types:

OS Type
~~~~~~~
#. | Maintain (view/register/update/discard) the OS types of the devices that are work targets.

   .. figure:: /images/ja/ansible_pioneer/os_type_list/os_type_list.png
      :width: 800px
      :alt: Submenu screen (OS Type)

      Submenu screen (OS Type)

#. | Register an OS type with the :guilabel:`Register` button.

   .. figure:: /images/ja/ansible_pioneer/os_type_list/registration_os_type_list.gif
      :width: 800px
      :alt: Registration screen (OS Type)

      Registration screen (OS Type)


#. | The items on the registration screen are as follows.

   .. table:: Registration screen item list (OS Type)
      :align: left

      +------------------+---------------------------------------------------------+----------+----------------+--------------------------+
      | Item             | Description                                             | Required | Input format   | Constraints              |
      +==================+=========================================================+==========+================+==========================+
      | Item No.         | A 36-character string that is automatically numbered at | \-       | Auto-input     | \-                       |
      |                  | registration is displayed.                              |          |                |                          |
      +------------------+---------------------------------------------------------+----------+----------------+--------------------------+
      | OS type name     | Enter any OS name.                                      | Yes      | Manual input   | Maximum length 255 bytes |
      +-------------+----+---------------------------------------------------------+----------+----------------+--------------------------+
      | Device type | SV | Select "True" for a server device.                      | \-       | List selection | \-                       |
      |             +----+---------------------------------------------------------+----------+----------------+--------------------------+
      |             | NW | Select "True" for a network device.                     | \-       | List selection | \-                       |
      |             +----+---------------------------------------------------------+----------+----------------+--------------------------+
      |             | ST | Select "True" for a storage device.                     | \-       | List selection | \-                       |
      +-------------+----+---------------------------------------------------------+----------+----------------+--------------------------+
      | Remarks          | Free-text field.                                        | \-       | Manual input   | \-                       |
      +------------------+---------------------------------------------------------+----------+----------------+--------------------------+


.. _ansible_pioneer_movement_list:

Movement List
~~~~~~~~~~~~~

#. | Maintain (view/register/update/discard) Movement information.

   .. figure:: /images/ja/ansible_pioneer/movement_list/movement_list_v2_5.png
      :width: 800px
      :alt: Submenu screen (Movement List)

      Submenu screen (Movement List)

#. | Register Movement information with the :guilabel:`Register` button.

   .. figure:: /images/ja/ansible_pioneer/movement_list/registration_movement_list_v2_5.gif
      :width: 800px
      :alt: Registration screen (Movement List)

      Registration screen (Movement List)


#. | The items on the registration screen are as follows.

   .. table:: Registration screen item list (Movement List)
      :widths: 10 15 15 60 10 10 20
      :align: left

     +---------------------------------------------------------------+-----------------------------------------------------------------+----------+----------------+-----------------------------------------+
     | Item                                                          | Description                                                     | Required | Input method   | Constraints                             |
     +===============================================================+=================================================================+==========+================+=========================================+
     | Movement ID                                                   | A 36-character string that is automatically numbered at         | \-       | Auto-input     | \-                                      |
     |                                                               | registration is displayed.                                      |          |                |                                         |
     +---------------------------------------------------------------+-----------------------------------------------------------------+----------+----------------+-----------------------------------------+
     | Movement name                                                 | Enter the name of the Movement.                                 | Yes      | Manual input   | Maximum length 255 bytes                |
     +---------------------------------------------------------------+-----------------------------------------------------------------+----------+----------------+-----------------------------------------+
     | Delay timer                                                   | Enter a period (1 or more, in minutes) if you want a warning to | \-       | Manual input   | 0 to 2,147,483,647                      |
     |                                                               | be displayed as "Running (delayed)" in :menuselection:`Status`  |          |                |                                         |
     |                                                               | of :menuselection:`Ansible-Pioneer --> Check operation status`  |          |                |                                         |
     |                                                               | when the execution of the Movement is delayed by the specified  |          |                |                                         |
     |                                                               | period.                                                         |          |                |                                         |
     |                                                               |                                                                 |          |                |                                         |
     |                                                               | If left blank, no warning is displayed.                         |          |                |                                         |
     +-------------------------------+-------------------------------+-----------------------------------------------------------------+----------+----------------+-----------------------------------------+
     | Ansible Dedicated information | Host specific format          | Select "Host name" if you want to specify a host that is not    | Yes      | List selection | As described in the Description column. |
     |                               |                               | expressed by an IP address.                                     |          |                |                                         |
     |                               +-------------------------------+-----------------------------------------------------------------+----------+----------------+-----------------------------------------+
     |                               | ansible.cfg                   | Upload the ansible.cfg to use when executing work.              | \-       | File selection | Maximum size 100 MB                     |
     |                               |                               |                                                                 |          |                |                                         |
     |                               |                               | If nothing is uploaded, the default is used.                    |          |                |                                         |
     |                               +-------------------------------+-----------------------------------------------------------------+----------+----------------+-----------------------------------------+
     |                               | Parallel execution count      | Enter a value if you want to specify the "--forks" option       | \-       | Manual input   | 1 to 4,294,967,296                      |
     |                               |                               | parameter of the ansible-playbook command.                      |          |                |                                         |
     |                               +-------------+-----------------+-----------------------------------------------------------------+----------+----------------+-----------------------------------------+
     |                               | Ansible     | Execution       | The :menuselection:`Execution environment name` registered in   | \-       | List selection | As described in the Description column. |
     |                               | Execution   | environment     | :menuselection:`Ansible Common --> Execution Environment        |          |                |                                         |
     |                               | Agent usage |                 | Definition` is displayed. Select the execution environment name |          |                |                                         |
     |                               | information |                 | that is linked to the template file used when building the      |          |                |                                         |
     |                               |             |                 | execution environment (container) with ansible-builder in the   |          |                |                                         |
     |                               |             |                 | Ansible Execution Agent and to the parameter sheet "Execution   |          |                |                                         |
     |                               |             |                 | Environment Parameter Definition".                              |          |                |                                         |
     |                               |             |                 | Required if "Ansible Execution Agent" is selected for           |          |                |                                         |
     |                               |             |                 | :menuselection:`Execution engine` in :menuselection:`Ansible    |          |                |                                         |
     |                               |             |                 | Common --> Interface Information`.                              |          |                |                                         |
     |                               |             +-----------------+-----------------------------------------------------------------+----------+----------------+-----------------------------------------+
     |                               |             | ansible-builder | Enter the ansible-builder parameters used when building the     | \-       | Manual input   | Maximum length 4000 bytes               |
     |                               |             | parameters      | execution environment with ansible-builder in the Ansible       |          |                |                                         |
     |                               |             |                 | Execution Agent.                                                |          |                |                                         |
     |                               |             |                 | For details, refer to the ansible-builder manual.               |          |                |                                         |
     |                               +-------------+-----------------+-----------------------------------------------------------------+----------+----------------+-----------------------------------------+
     |                               | Ansible     | Execution       | The execution environments built in Ansible Automation          | \-       | List selection | As described in the Description column. |
     |                               | Automation  | environment     | Controller are displayed.                                       |          |                |                                         |
     |                               | Controller  | \*2             | Select the execution environment to use.                        |          |                |                                         |
     |                               | usage       |                 | If none is selected, the default execution environment set in   |          |                |                                         |
     |                               | information |                 | Ansible Automation Controller is used.                          |          |                |                                         |
     +-------------------------------+-------------+-----------------+-----------------------------------------------------------------+----------+----------------+-----------------------------------------+
     | Remarks                                                       | Free-text field.                                                | \-       | Manual input   | Maximum length 4000 bytes               |
     +---------------------------------------------------------------+-----------------------------------------------------------------+----------+----------------+-----------------------------------------+


   .. tip:: | \*1 Select from the data obtained by ":ref:`ansible_common_aac_sync`".


.. _ansible_pioneer_dialog_type_list:

Dialog Type
~~~~~~~~~~~

#. | Maintain (view/register/update/discard) dialog types.
   | In Ansible-Pioneer, the differences for each "OS type" are defined in each dialog file, and dialog files that serve the same purpose are grouped as a "dialog type" to absorb (abstract) device differences.

   .. figure:: /images/ja/ansible_pioneer/dialog_type_list/dialog_type_list_v2-8.png
      :width: 800px
      :alt: Submenu screen (Dialog Type)

      Submenu screen (Dialog Type)

#. | Register a dialog type with the :guilabel:`Register` button.

   .. figure:: /images/ja/ansible_pioneer/dialog_type_list/registration_dialog_type_list_v2-8.gif
      :width: 800px
      :alt: Registration screen (Dialog Type)

      Registration screen (Dialog Type)

#. | The items on the registration screen are as follows.

   .. list-table:: Registration screen item list (Dialog Type)
      :widths: 15 50 5 10 20
      :header-rows: 1
      :align: left

      * - Item
        - Description
        - Required
        - Input method
        - Constraints
      * - Item No.
        - A 36-character string that is automatically numbered at registration is displayed.
        - \-
        - Auto-input
        - \-
      * - Dialog type name
        - Enter the dialog type name.
        - Yes
        - List selection
        - Maximum length 255 bytes
      * - Remarks
        - Free-text field.
        - \-
        - Manual input
        - Maximum length 4000 bytes


.. _ansible_pioneer_dialog_files:

Dialog File Collection
~~~~~~~~~~~~~~~~~~~~~~

#. | Maintain (view/register/update/discard) the dialog files created by the user.
   | For how to write dialog files, refer to ":ref:`ansible_pioneer_write_dialog_file_ansible_pioneer`".
   | Register a dialog file for each combination of dialog type and OS type.
   | If you want one dialog type to support multiple OSs, register a dialog file for each OS type under the same dialog type.

   .. figure:: /images/ja/ansible_pioneer/dialog_list/dialog_list.png
      :width: 800px
      :alt: Submenu screen (Dialog File Collection)

      Submenu screen (Dialog File Collection)

#. | Register a dialog file material with the :guilabel:`Register` button.

   .. figure:: /images/ja/ansible_pioneer/dialog_list/registration_dialog_list.gif
      :width: 800px
      :alt: Registration screen (Dialog File Collection)

      Registration screen (Dialog File Collection)

#. | The items on the registration screen are as follows.

   .. table:: Registration screen item list (Dialog File Collection)
      :align: left

      +----------------------+----------------------------------------------------------------+----------+----------------+---------------------+
      | Item                 | Description                                                    | Required | Input method   | Constraints         |
      +======================+================================================================+==========+================+=====================+
      | Item No.             | A 36-character string that is automatically numbered at        | \-       | Auto-input     | \-                  |
      |                      | registration is displayed.                                     |          |                |                     |
      +----------------------+----------------------------------------------------------------+----------+----------------+---------------------+
      | Dialog type name     | The :menuselection:`Dialog type` registered in                 | Yes      | List selection | As described in the |
      |                      | :menuselection:`Ansible-Pioneer --> Dialog Type` is displayed. |          |                | Description column. |
      |                      |                                                                |          |                |                     |
      |                      | Select the dialog type of the dialog file to register.         |          |                |                     |
      +----------------------+----------------------------------------------------------------+----------+----------------+---------------------+
      | OS type              | The :menuselection:`OS type` registered in                     | Yes      | List selection | As described in the |
      |                      | :menuselection:`Ansible-Pioneer --> OS Type` is displayed.     |          |                | Description column. |
      |                      |                                                                |          |                |                     |
      |                      | Select the OS type of the dialog file to register.             |          |                |                     |
      +----------------------+----------------------------------------------------------------+----------+----------------+---------------------+
      | Dialog file material | Upload the dialog file that corresponds to the                 | Yes      | File selection | Maximum size 100 MB |
      |                      | :menuselection:`Dialog type` and :menuselection:`OS type`.     |          |                |                     |
      |                      |                                                                |          |                |                     |
      |                      | Create the dialog file to upload with the UTF-8 character      |          |                |                     |
      |                      | encoding without a BOM.                                        |          |                |                     |
      |                      |                                                                |          |                |                     |
      |                      | Write the dialog file in accordance with YAML syntax.          |          |                |                     |
      +--------+-------------+----------------------------------------------------------------+----------+----------------+---------------------+
      | Target | Linux       | Select "\*" if the Playbook can be used on Linux.              | \-       | List selection | As described in the |
      |        |             |                                                                |          |                | Description column. |
      |        |             | Work execution is not affected even if this is not selected.   |          |                |                     |
      |        +-------------+----------------------------------------------------------------+----------+----------------+---------------------+
      |        | Windows     | Select "\*" if the Playbook can be used on Windows.            | \-       | List selection | As described in the |
      |        |             |                                                                |          |                | Description column. |
      |        |             | Work execution is not affected even if this is not selected.   |          |                |                     |
      |        +-------------+----------------------------------------------------------------+----------+----------------+---------------------+
      |        | Other       | If the Playbook can be used for purposes other than Linux and  | \-       | Manual input   | Maximum length 4000 |
      |        |             | Windows, enter the purpose of the Playbook.                    |          |                | bytes               |
      +--------+-------------+----------------------------------------------------------------+----------+----------------+---------------------+
      | Pyhon necessary      | Select "\*" if Python is required on the target device.        | \-       | List selection | As described in the |
      |                      |                                                                |          |                | Description column. |
      |                      | Work execution is not affected even if this is not selected.   |          |                |                     |
      +----------------------+----------------------------------------------------------------+----------+----------------+---------------------+
      | Description          | Enter a description of the Playbook.                           | \-       | Manual input   | Maximum length 4000 |
      |                      |                                                                |          |                | bytes               |
      +----------------------+----------------------------------------------------------------+----------+----------------+---------------------+
      | Description (en)     | Enter a description of the Playbook in English.                | \-       | Manual input   | Maximum length 4000 |
      |                      |                                                                |          |                | bytes               |
      +----------------------+----------------------------------------------------------------+----------+----------------+---------------------+
      | Remarks              | Free-text field.                                               | \-       | Manual input   | Maximum length 4000 |
      |                      |                                                                |          |                | bytes               |
      +----------------------+----------------------------------------------------------------+----------+----------------+---------------------+

.. warning:: | **Timing of extracting variables defined in dialog files**
   | Internal processing extracts the variables defined in dialog files. Concrete values for the extracted variables can be registered in ":ref:`ansible_pioneer_substitution_value_auto_registration_setting`".
   | The extraction is not performed in real time, so it may **take time** before the variables can be handled in ":ref:`ansible_pioneer_substitution_value_auto_registration_setting`".

.. _ansible_pioneer_movement_details:

Movement dialogue type link
~~~~~~~~~~~~~~~~~~~~~~~~~~~

#. | Maintain (view/register/update/discard) the dialog types that correspond to the dialog files included in a Movement.

   .. figure:: /images/ja/ansible_pioneer/movement_dialog_link/movement_dialog_link.png
      :width: 800px
      :alt: Submenu screen (Movement dialogue type link)

      Submenu screen (Movement dialogue type link)

#. | With the :guilabel:`Register` button, register the dialog types that correspond to the dialog files included in a Movement.

   .. figure:: /images/ja/ansible_pioneer/movement_dialog_link/registration_movement_dialog_link.gif
      :width: 800px
      :alt: Registration screen (Movement dialogue type link)

      Registration screen (Movement dialogue type link)

#. | The items on the registration screen are as follows.

   .. list-table:: Registration screen item list (for Movement dialogue type link)
      :widths: 15 50 5 10 20
      :header-rows: 1
      :align: left

      * - Dialog type
        - Description
        - Required
        - Input method
        - Constraints
      * - Item No.
        - A 36-character string that is automatically numbered at registration is displayed.
        - \-
        - Auto-input
        - \-
      * - Movement
        - | The :menuselection:`Movement name` registered in :menuselection:`Ansible-Pioneer --> Movement List` is displayed.
          | Select a Movement.
        - Yes
        - List selection
        - As described in the Description column.
      * - Dialog type
        - | The :menuselection:`Dialog type` registered in :menuselection:`Ansible-Pioneer --> Dialog Type` is displayed.
          | Select the dialog type that corresponds to the dialog file included in the Movement.
          | For each work target, the dialog file linked to the OS type and dialog type is the execution target.
        - Yes
        - List selection
        - As described in the Description column.
      * - Include order
        - | Enter the execution order (1 or more) of the dialog type.
          | The dialog file materials linked to the dialog types are executed in ascending order of the entered include order.
        - Yes
        - Manual input
        - 1 to 2,147,483,647
      * - Remarks
        - Free-text field.
        - Yes
        - Manual input
        - Maximum length 4000 bytes


.. _ansible_pioneer_substitution_value_auto_registration_setting:

Substitution Value Auto-Registration Settings
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#. | Manage (view/register/update/discard) the links between parameter sheet item setting values and Movement variables.
   | The registered information is reflected in :menuselection:`Ansible-Pioneer --> Substitution value list` and :menuselection:`Ansible-Pioneer --> Work Target Hosts` by work execution.

   .. figure:: /images/ja/ansible_pioneer/substitution_value_automatic_setting/substitution_value_auto_registration_setting.png
      :width: 800px
      :alt: Submenu screen (Substitution Value Auto-Registration Settings)

      Submenu screen (Substitution Value Auto-Registration Settings)

#. | With the :guilabel:`Register` button, register the links between parameter sheet item setting values and Movement variables.

   .. figure:: /images/ja/ansible_pioneer/substitution_value_automatic_setting/registration_substitution_value_automatic_setting.gif
      :width: 800px
      :alt: Registration screen (Substitution Value Auto-Registration Settings)

      Registration screen (Substitution Value Auto-Registration Settings)


#. | The items on the registration screen are as follows.


   .. table:: Registration screen item list (Substitution Value Auto-Registration Settings)
      :align: left

      +-------------------------------------+------------------------------------------------------------------+------------------------------------------+----------------+---------------------------+
      | Item                                | Description                                                      | Required                                 | Input method   | Constraints               |
      +=====================================+==================================================================+==========================================+================+===========================+
      | Item No.                            | A 36-character string that is automatically numbered at          | \-                                       | Auto-input     | \-                        |
      |                                     | registration is displayed.                                       |                                          |                |                           |
      +-------------------+-----------------+------------------------------------------------------------------+------------------------------------------+----------------+---------------------------+
      | Parameter sheet   | Menu            | The parameter sheet items are displayed.                         | Yes                                      | List selection | As described in the       |
      | (From)            | group:Menu:Item |                                                                  |                                          |                | Description column.       |
      |                   |                 | Select the target item.                                          |                                          |                |                           |
      |                   |                 |                                                                  |                                          |                |                           |
      |                   |                 | The selectable parameter sheets are the items of parameter       |                                          |                |                           |
      |                   |                 | sheets created by selecting a Parameter Sheet(Host/Operation)    |                                          |                |                           |
      |                   |                 | in :menuselection:`Parameter sheet create -->                    |                                          |                |                           |
      |                   |                 | Parameter sheet definition and creation --> Creation Target`.    |                                          |                |                           |
      |                   +-----------------+------------------------------------------------------------------+------------------------------------------+----------------+---------------------------+
      |                   | Substitution    | If the parameter sheet is a bundle, enter the                    | :ref:`*1                                 | Manual input   | 1 to 2,147,483,647        |
      |                   | order           | :menuselection:`Substitution order` registered in the parameter  | <ansible_pioneer_parashi_substitution>`  |                |                           |
      |                   |                 | sheet.                                                           |                                          |                |                           |
      +-------------------+-----------------+------------------------------------------------------------------+------------------------------------------+----------------+---------------------------+
      | Registration method                 | Select what to set as the concrete value of the variable         | Yes                                      | List selection | As described in the       |
      |                                     | selected in :menuselection:`IaC variable (To)`.                  |                                          |                | Description column.       |
      |                                     |                                                                  |                                          |                |                           |
      |                                     | + | Value type                                                   |                                          |                |                           |
      |                                     |   | The setting value of the item becomes the concrete value of  |                                          |                |                           |
      |                                     |     the variable selected in :menuselection:`IaC variable (To)`. |                                          |                |                           |
      |                                     |                                                                  |                                          |                |                           |
      |                                     | + | Key type                                                     |                                          |                |                           |
      |                                     |   | The name of the item becomes the concrete value of the       |                                          |                |                           |
      |                                     |     variable selected in :menuselection:`IaC variable (To)`.     |                                          |                |                           |
      +-------------------------------------+------------------------------------------------------------------+------------------------------------------+----------------+---------------------------+
      | Movement name                       | The :menuselection:`Movement name` registered in                 | Yes                                      | List selection | As described in the       |
      |                                     | :menuselection:`Ansible-Pioneer --> Movement List` is displayed. |                                          |                | Description column.       |
      |                                     |                                                                  |                                          |                |                           |
      |                                     | Select a Movement.                                               |                                          |                |                           |
      +-------------------+-----------------+------------------------------------------------------------------+------------------------------------------+----------------+---------------------------+
      | IaC variable (To) | Movement        | The variables used in the materials registered in                | Yes                                      | List selection | As described in the       |
      |                   | name:Variable   | :menuselection:`Ansible-Pioneer --> Movement dialogue type link` |                                          |                | Description column.       |
      |                   | name            | are displayed.                                                   |                                          |                |                           |
      |                   |                 |                                                                  |                                          |                |                           |
      |                   |                 | Select the variable to which you want to link the concrete value |                                          |                |                           |
      |                   |                 | of the item selected in :menuselection:`Parameter sheet (From)`. |                                          |                |                           |
      |                   +-----------------+------------------------------------------------------------------+------------------------------------------+----------------+---------------------------+
      |                   | Substitution    | Enter this when making the variable a multiple-value variable.   | :ref:`*2 <ansible_pioneer_substitution>` | Manual input   | 1 to 2,147,483,647        |
      |                   | order           |                                                                  |                                          |                |                           |
      |                   |                 | Enter the substitution order (1 or more) of the concrete values. |                                          |                |                           |
      |                   |                 | Values are substituted in ascending order of the entered values. |                                          |                |                           |
      |                   |                 | Enter a substitution order (1 or more) even when there are not   |                                          |                |                           |
      |                   |                 | multiple concrete values.                                        |                                          |                |                           |
      +-------------------+-----------------+------------------------------------------------------------------+------------------------------------------+----------------+---------------------------+
      | NULL link                           | Select whether to register a NULL (blank) value in               |                                          | List selection | As described in the       |
      |                                     | :menuselection:`Ansible-Pioneer --> Substitution Value           |                                          |                | Description column.       |
      |                                     | Management` when the concrete value in the parameter sheet is    |                                          |                |                           |
      |                                     | NULL (blank).                                                    |                                          |                |                           |
      |                                     |                                                                  |                                          |                |                           |
      |                                     | + | True                                                         |                                          |                |                           |
      |                                     |   | Registration in :menuselection:`Ansible-Pioneer -->          |                                          |                |                           |
      |                                     |     Substitution value list` is performed regardless of          |                                          |                |                           |
      |                                     |     the value in the parameter sheet.                            |                                          |                |                           |
      |                                     |                                                                  |                                          |                |                           |
      |                                     | + | False                                                        |                                          |                |                           |
      |                                     |   | Registration in :menuselection:`Ansible-Pioneer -->          |                                          |                |                           |
      |                                     |     Substitution value list` is performed if a value is          |                                          |                |                           |
      |                                     |     entered in the parameter sheet.                              |                                          |                |                           |
      |                                     |                                                                  |                                          |                |                           |
      |                                     | If not selected, the value of :menuselection:`NULL link` in      |                                          |                |                           |
      |                                     | :menuselection:`Ansible Common --> Interface Information` is     |                                          |                |                           |
      |                                     | applied.                                                         |                                          |                |                           |
      +-------------------------------------+------------------------------------------------------------------+------------------------------------------+----------------+---------------------------+
      | Remarks                             | Free-text field.                                                 | \-                                       | Manual input   | Maximum length 4000 bytes |
      +-------------------------------------+------------------------------------------------------------------+------------------------------------------+----------------+---------------------------+

.. _ansible_pioneer_parashi_substitution:

.. tip:: | \*1: Required only when a parameter sheet (bundle) is used
   | When linking an item with a repeat setting in a parameter sheet (bundle) to a Movement variable, you must enter the substitution order of the parameter sheet (From) in :menuselection:`Ansible-Pioneer --> Substitution Value Auto-Registration Settings`.
   | The relationship between a parameter sheet (bundle) and the substitution value auto-registration settings is shown in the following diagram.

   .. figure:: /images/ja/diagram/parameter.png
      :width: 600px
      :alt: How to register substitution value auto-registration settings when using a parameter sheet (bundle)


.. _ansible_pioneer_substitution:

.. tip:: | \*2: **Entering the substitution order**

   | In Ansible-Pioneer, if the substitution order is not entered, the variable is handled as a normal variable.
   | If the substitution order is entered, the variable is handled as a multiple-value variable. For a multiple-value variable, enter the substitution order
   | even when multiple concrete values are not needed (a single concrete value is sufficient).
   | The substitution orders for a particular multiple-value variable do not have to be consecutive.
   | If they are not consecutive, they are processed with the gaps closed up.
   |
   | e.g.) When executing work after entering substitution orders for a multiple-value variable

   #. | In :menuselection:`Ansible-Pioneer --> Substitution Value Auto-Registration Settings`, link the setting values of the items registered in the parameter sheet with the variables in the dialog file.

      .. table:: Registered content of the parameter sheet
         :align: left

         +---------------+--------------------+---------------------------------------------------+
         | **Host name** | **Operation name** | **Parameter**                                     |
         |               |                    +------------+------------+------------+------------+
         |               |                    | **Item 1** | **Item 2** | **Item 3** | **Item 4** |
         +===============+====================+============+============+============+============+
         | test-host     | test-ope           | value1     | value2     | value3     | value4     |
         +---------------+--------------------+------------+------------+------------+------------+

      .. list-table:: Registered content of the substitution value auto-registration settings
         :widths: 40 20 30 20
         :header-rows: 1
         :align: left

         * - Menu name
           - Item
           - Variable name
           - Substitution order
         * - sample-menu
           - Item 1
           - VAR_substitutionA
           - 30
         * - sample-menu
           - Item 2
           - VAR_substitutionA
           - 10
         * - sample-menu
           - Item 3
           - VAR_substitutionA
           - 20
         * - sample-menu
           - Item 1
           - VAR_substitutionB
           - 2
         * - sample-menu
           - Item 2
           - VAR_substitutionB
           - 4
         * - sample-menu
           - Item 3
           - VAR_substitutionB
           - 1
         * - sample-menu
           - Item 4
           - VAR_substitutionB
           - 3

   #. | When the work is executed, the variables registered in the substitution value auto-registration settings are output to the host variable file (host_vars/test-host) as follows.
      | **Content output to the host variable file**

      .. code-block:: yaml

         VAR_substitutionA:
           - value2
           - value3
           - value1
         VAR_substitutionB:
           - value3
           - value1
           - value4
           - value2

.. _host:

.. tip:: | **Output to the host variable file**
   | Only the variables registered in the substitution value auto-registration settings are output to the host variable file when work is executed.
   | If a variable used in a dialog file is not registered in the substitution value auto-registration settings when work is executed, the work ends in error.
   |


.. _ansible_pioneer_file_and_templete:

.. tip:: | **Example of linking a file embedded variable and a template embedded variable to variables in a dialog file**
   | e.g.) When the file embedded variable CPF_test and the template embedded variable TPF_sample are linked to variables in a dialog file through the substitution value auto-registration settings

   #. | Register them in :menuselection:`Ansible Common --> File list` / :menuselection:`Ansible Common --> Template Management` as follows.

      .. list-table:: Registered content of File list
         :widths: 50 40
         :header-rows: 1
         :align: left

         * - File embedded variable name
           - File material
         * - CPF_test
           - test_file.txt

      .. list-table:: Registered content of Template Management
         :widths: 50 40
         :header-rows: 1
         :align: left

         * - Template embedded variable name
           - Template material
         * - TPF_sample
           - sample.tpl

   #. | In :menuselection:`Parameter sheet definition and creation`, create a parameter sheet with "Ansible Common:File list:File embedded variable name" and "Ansible Common:Template Management:Template embedded variable name" as parameter sheet items, then register the file embedded variable and the template embedded variable as the setting values of the items in the parameter sheet.

      .. figure:: /images/ja/ansible_common/menu_definition_and_create/menu_create.png
         :width: 800px
         :alt: Parameter sheet definition and creation screen

         Parameter sheet definition and creation screen

      .. table:: Registered content of the sample parameter sheet
         :align: left

         +---------------+--------------------+-----------------------------+
         | **Host name** | **Operation name** | **Parameter**               |
         |               |                    +--------------+--------------+
         |               |                    | **File       | **Template   |
         |               |                    | Management** | Management** |
         +===============+====================+==============+==============+
         | test-host     | test-ope           | CPF_test     | TPF_sample   |
         +---------------+--------------------+--------------+--------------+

   #. | In :menuselection:`Ansible-Pioneer --> Substitution Value Auto-Registration Settings`, link the setting values of the items registered in the parameter sheet in step 2 with the variables in the dialog file, and execute the work from :menuselection:`Ansible-Pioneer --> Execute Work`.

      .. list-table:: Registered content of the substitution value auto-registration settings
         :widths: 50 30 30
         :header-rows: 1
         :align: left

         * - Menu name
           - Item
           - Variable name
         * - Sample parameter sheet
           - File list
           - VAR_filetest
         * - Sample parameter sheet
           - Template Management
           - VAR_temptest

   #. | With the :guilabel:`Check Substitution Values` button in :menuselection:`Ansible-Pioneer --> Check operation status`, you can confirm that '{{ CPF_test }}' and '{{ TPF_sample }}' are reflected in the concrete values.

      .. figure:: /images/ja/ansible-legacyrole/assigned_value_management/general_operations_note.png
         :width: 800px
         :alt: Substitution value list in Check operation status

         Substitution value list in Check operation status

.. tip::
 For the target items of the substitution value auto-registration settings, refer to :ref:`About the target items of the substitution value auto-registration settings <About_linkage_target_items_for_substitution_value_auto-registration_setting>`.

.. _ansible_pioneer_execution:

Execute Work
~~~~~~~~~~~~
| Select the Movement for the work target from the Movement list.
| Select the operation for the work target from the operation list.
| There are three execution types. Clicking the button for the execution type takes you to :menuselection:`Ansible-Pioneer --> Check operation status`, where the work is executed.

.. figure:: /images/ja/ansible_pioneer/execution/execution_screen_v2_5.gif
   :width: 800px
   :alt: Execute Work screen

   Execute Work screen

| The execution types are described below.

#. | **Execute work**
   | Clicking the :guilabel:`Execute Work` button executes the build work on the work target.

#. | **Dry run**
   | Clicking the :guilabel:`Dry Run` button performs a dry run without actually performing the build work on the work target.
   | A dry run is executed with the --check parameter of the ansible-playbook command.

#. | **Parameter check**
   | Clicking the :guilabel:`Parameter Check` button does not actually perform the build work on the work target. Instead, the information linked to the target operation and Movement is reflected from the information registered in :menuselection:`Ansible-Pioneer --> Substitution Value Auto-Registration Settings` into :menuselection:`Ansible-Pioneer --> Substitution value list` and :menuselection:`Ansible-Pioneer --> Work Target Hosts`, so that you can check it.

.. tip:: |  **Specifying a scheduled date and time**
   | You can schedule an execution by entering a "Scheduled date and time".
   | Only a future date and time can be entered for the "Scheduled date and time".


.. _ansible_pioneer_check_operation_status:

Check operation status
~~~~~~~~~~~~~~~~~~~~~~

| Monitor the execution status of work.

.. figure:: /images/ja/ansible_pioneer/check_work_status/check_operation_status_v2_9.png
   :width: 800px
   :alt: Submenu screen (Check operation status)

   Submenu screen (Check operation status)

#. | **Execution status display**
   | A "Status" corresponding to the execution status is displayed.
   | The details of the execution status are displayed in the execution log and error log.
   | "Execution type" displays "Normal" for work execution, "Dry run" for a dry run, and "Parameter check" for a parameter check.
   | If the status ends with an unexpected error, a message is displayed in the error log.
   | "Caller conductor" shows which Conductor executed the work when it was executed from a Conductor. It is blank when executed directly from Ansible-Pioneer.

#. | **Check work target hosts**
   | The :guilabel:`Check Work Target Hosts` button displays :menuselection:`Ansible-Pioneer --> Work Target Hosts`, showing the hosts filtered by the target operation and Movement.

#. | **Check substitution values**
   | The :guilabel:`Check Substitution Values` button displays :menuselection:`Ansible-Pioneer --> Substitution value list`, showing the variables and concrete values filtered by the target operation and Movement.

#. | **Emergency stop/Cancel reservation**
   | The :guilabel:`Emergency Stop` button can stop the build work.
   | For work with a "scheduled execution" that has not yet started, a :guilabel:`Cancel Reservation` button is displayed. The :guilabel:`Cancel Reservation` button cancels the scheduled execution.

#. | **Execution log display**
   | When executed with Ansible Automation Controller, the dialog files are executed in units of work targets grouped by the values of the :menuselection:`User`, :menuselection:`Password`, :menuselection:`SSH private key file`, :menuselection:`Passphrase`, :menuselection:`Connection type`, and :menuselection:`Instance group` items of the work target in :menuselection:`Ansible Common --> Device List`, and the Ansible execution log is split accordingly.
   | In addition, when the number of job slices is specified in :menuselection:`Option parameters` of :menuselection:`Ansible Common --> Interface Information`, the grouped work targets are further divided by the number of job slices when the playbook is executed, and the Ansible execution log is also split.
   | When the execution log is split, it is displayed in separate tabs, and you can select the execution log you want to view.

   | The names displayed on the execution log tabs are of the following two types.
   | exec.log: A log file that combines all the execution logs.
   | Other than exec.log: A split execution log file. The file naming convention is as follows.
   | exec_<group number>_<sequence number>

   .. list-table:: Naming elements of split execution log files
      :widths: 20 50
      :header-rows: 1
      :align: left

      * - Element
        - Content
      * - Group number
        - A sequence number starting from 1 for groups formed by the values of the :menuselection:`User`, :menuselection:`Password`, :menuselection:`SSH private key file`, :menuselection:`Passphrase`, :menuselection:`Connection type`, and :menuselection:`Instance group` items of the work target in :menuselection:`Ansible Common --> Device List`.
      * - Sequence number
        - | A sequence number starting from 1 for the division within a group according to the job slice setting.
          | 0 indicates that the group was not divided by the number of job slices.

   ..  include:: ../../include/aap_cloud_exec_log.rst

#. | **Log search**
   | For the execution log and error log, entering a string in the log search text box of each log highlights the matching parts.
   | Also, checking the "Log search" check box displays only the matching lines.
   | The refresh interval and the maximum number of displayed lines for the execution log and error log can be set with :menuselection:`Status monitoring interval (milliseconds)` and :menuselection:`Number of progress display lines` in :menuselection:`Ansible Common --> Interface Information`.

#. | **Input data**
   | You can download the executed Playbook and other files.
   | For the structure of the input data, refer to ":ref:`ansible_pioneer_the_linkage_between_the_input_data_used_during_ansible_execution_and_ita_menu`".

#. | **Result data**
   | You can download the execution log, error log, and other files.
   | For the structure of the result data, refer to ":ref:`ansible_pioneer_the_linkage_between_the_output_data_used_during_ansible_execution_and_ita_menu`".

#. | **Collection status**
   | The status of the collection feature and the collection log are displayed.
   | "Status" displays one of "Collected", "Collected (with notification)", "Not applicable", or "Collection error", depending on the execution status of the collection feature.
   | From the log file name link displayed in "Collection log", you can download the log of the collection feature.
   | For details on the collection feature and statuses, refer to ":ref:`about_collect_status`".

.. _ansible_pioneer_execution_list:

Execution list
~~~~~~~~~~~~~~~

| You can view the work history.
| Specify conditions and click the :guilabel:`Filter` button to view the history of the matching work.
| The :guilabel:`Details` button takes you to :menuselection:`Ansible-Pioneer --> Check operation status`, where you can view the details of the execution status.

.. figure:: /images/ja/ansible_pioneer/work_management/execution_list_v2_5.png
   :width: 800px
   :alt: Submenu screen (Execution list)


   Submenu screen (Execution list)

#. | The items on the view screen are as follows.

   .. table:: View screen item list (Execution list)
      :widths: 10 10 10 50
      :align: left

      +-------------------------------------------------------------------------------+------------------------------------------------------------------+
      | Item                                                                          | Description                                                      |
      +===============================================================================+==================================================================+
      | Execution No.                                                                 | A 36-character string that is automatically numbered is          |
      |                                                                               | displayed.                                                       |
      +-------------------------------------------------------------------------------+------------------------------------------------------------------+
      | Execution type                                                                | Displays the execution type.                                     |
      +-------------------------------------------------------------------------------+------------------------------------------------------------------+
      | Status                                                                        | Displays the status of the work execution.                       |
      +-------------------------------------------------------------------------------+------------------------------------------------------------------+
      | Emergency stop flag                                                           | Displays whether an emergency stop was performed with the        |
      |                                                                               | :guilabel:`Emergency Stop` button in                             |
      |                                                                               | :menuselection:`Ansible-Pioneer --> Check operation status`.     |
      +-------------------------------------------------------------------------------+------------------------------------------------------------------+
      | Execution engine                                                              | Displays the execution engine that executed the work.            |
      +-------------------------------------------------------------------------------+------------------------------------------------------------------+
      | Caller conductor                                                              | When executed from a Conductor, the Conductor name is displayed. |
      +-------------------------------------------------------------------------------+------------------------------------------------------------------+
      | Execution user                                                                | The name of the user who executed the work is displayed.         |
      +-------------------------------------------------------------------------------+------------------------------------------------------------------+
      | Register time                                                                 | The date and time when the button was clicked for work execution |
      |                                                                               | is displayed.                                                    |
      +-------------------+-----------------------------------------------------------+------------------------------------------------------------------+
      | Movement          | ID                                                        | The ID of the Movement selected for the work execution is        |
      |                   |                                                           | displayed.                                                       |
      |                   +-----------------------------------------------------------+------------------------------------------------------------------+
      |                   | Name                                                      | The name of the Movement selected for the work execution is      |
      |                   |                                                           | displayed.                                                       |
      |                   +-----------------------------------------------------------+------------------------------------------------------------------+
      |                   | Delay timer                                               | The delay timer of the Movement selected for the work execution  |
      |                   |                                                           | is displayed.                                                    |
      |                   +-------------------------------+---------------------------+------------------------------------------------------------------+
      |                   | Ansible Dedicated information | Host specific format      | The host specification format of the Movement selected for the   |
      |                   |                               |                           | work execution is displayed.                                     |
      |                   |                               +---------------------------+------------------------------------------------------------------+
      |                   |                               | WinRM connection          | The WinRM connection of the Movement selected for the work       |
      |                   |                               |                           | execution is displayed.                                          |
      |                   |                               +---------------------------+------------------------------------------------------------------+
      |                   |                               | Header section            | The header section of the Movement selected for the work         |
      |                   |                               |                           | execution is displayed.                                          |
      |                   |                               +---------------------------+------------------------------------------------------------------+
      |                   |                               | ansible.cfg               | The ansible.cfg of the Movement selected for the work execution  |
      |                   |                               |                           | can be uploaded.                                                 |
      |                   +-------------------------------+---------------------------+------------------------------------------------------------------+
      |                   | Ansible Execution Agent usage | Execution environment     | The Ansible Execution Agent execution environment of the         |
      |                   | information                   |                           | Movement selected for the work execution is displayed.           |
      |                   |                               +---------------------------+------------------------------------------------------------------+
      |                   |                               | ansible-builder           | The ansible-builder parameters of the Movement selected for the  |
      |                   |                               | parameters                | work execution are displayed.                                    |
      |                   +-------------------------------+---------------------------+------------------------------------------------------------------+
      |                   | Ansible Automation Controller | Execution environment     | The execution environment of the Movement selected for the work  |
      |                   | usage information             |                           | execution is displayed.                                          |
      +-------------------+-------------------------------+---------------------------+------------------------------------------------------------------+
      | Operation         | No.                                                       | The ID of the operation selected for the work execution is       |
      |                   |                                                           | displayed.                                                       |
      |                   +-----------------------------------------------------------+------------------------------------------------------------------+
      |                   | Name                                                      | The name of the operation selected for the work execution is     |
      |                   |                                                           | displayed.                                                       |
      +-------------------+-----------------------------------------------------------+------------------------------------------------------------------+
      | Populated data                                                                | The complete set of input data can be uploaded in zip format.    |
      +-------------------------------------------------------------------------------+------------------------------------------------------------------+
      | Result data                                                                   | The complete set of result data can be uploaded in zip format.   |
      +-------------------+-----------------------------------------------------------+------------------------------------------------------------------+
      | Operation status  | Time book                                                 | When a scheduled date and time was set at work execution, the    |
      |                   |                                                           | scheduled date and time is displayed.                            |
      |                   +-----------------------------------------------------------+------------------------------------------------------------------+
      |                   | Time start                                                | The date and time when the work execution started is displayed.  |
      |                   +-----------------------------------------------------------+------------------------------------------------------------------+
      |                   | Time end                                                  | The date and time when the work execution ended is displayed.    |
      +-------------------+-----------------------------------------------------------+------------------------------------------------------------------+
      | Collection status | Status                                                    | Displays the status of the collection feature.                   |
      |                   +-----------------------------------------------------------+------------------------------------------------------------------+
      |                   | Collection log                                            | The log of the collection feature can be downloaded.             |
      +-------------------+-----------------------------------------------------------+------------------------------------------------------------------+
      | Conductor instance ID                                                             | When executed from a Conductor, the Conductor instance ID is |
      |                                                                               | displayed.                                                       |
      +-------------------------------------------------------------------------------+------------------------------------------------------------------+


.. _ansible_pioneer_target_host:

Work Target Hosts
~~~~~~~~~~~~~~~~~

#. | You can view the work target hosts for each work execution.

   .. figure:: /images/ja/ansible_pioneer/work_taget_host/target_host.png
      :width: 800px
      :alt: Submenu screen (Work Target Hosts)

      Submenu screen (Work Target Hosts)


#. | The items on the view screen are as follows.

   .. list-table:: View screen item list (Work Target Hosts)
      :widths: 45 120
      :header-rows: 1
      :align: left

      * - Item
        - Description
      * - Item No.
        - A 36-character string that is automatically numbered at work execution is displayed.
      * - Execution No.
        - The work number at the time of work execution is displayed.
      * - Operation
        - The operation at the time of work execution is displayed.
      * - Movement name
        - The Movement at the time of work execution is displayed.
      * - Host name
        - The target host at the time of work execution is displayed.
      * - Remarks
        - Free-text field.


.. _ansible_pioneer_substitution_value_list:

Substitution value list
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#. | You can view the concrete values of variables for each work execution.


   .. figure:: /images/ja/ansible_pioneer/assigned_value_management/substitution_value_list.png
      :width: 800px
      :alt: Submenu screen (Substitution value list)

      Submenu screen (Substitution value list)


#. | The items on the view screen are as follows.

   .. table:: View screen item list (Substitution value list)
      :align: left

      +---------------------------------------------+------------------------------------------------------------------+
      | Item                                        | Description                                                      |
      +=============================================+==================================================================+
      | Item No.                                    | A 36-character string that is automatically numbered at work     |
      |                                             | execution is displayed.                                          |
      +---------------------------------------------+------------------------------------------------------------------+
      | Execution No.                               | The work number at the time of work execution is displayed.      |
      +---------------------------------------------+------------------------------------------------------------------+
      | Operation                                   | The operation at the time of work execution is displayed.        |
      +---------------------------------------------+------------------------------------------------------------------+
      | Movement name                               | The Movement at the time of work execution is displayed.         |
      +---------------------------------------------+------------------------------------------------------------------+
      | Host name                                   | The work target host at the time of work execution is displayed. |
      +---------------------------------------------+------------------------------------------------------------------+
      | Movement name:Variable name                 | The variable at the time of work execution is displayed.         |
      +----------------+--------+-------------------+------------------------------------------------------------------+
      | Specific value | String | Sensitive setting | "True" or "False" is displayed.                                  |
      |                |        +-------------------+------------------------------------------------------------------+
      |                |        | Value             | The concrete value of the variable at the time of work execution |
      |                |        |                   | is displayed.                                                    |
      |                |        |                   |                                                                  |
      |                |        |                   | + | If :menuselection:`Sensitive setting` is "True"              |
      |                |        |                   |   | The concrete value entered in the parameter sheet is         |
      |                |        |                   |     encrypted and is not displayed in ITA. The concrete value of |
      |                |        |                   |     the variable is set to the content encrypted with            |
      |                |        |                   |     ansible-vault.                                               |
      |                |        |                   |                                                                  |
      |                |        |                   | + | If :menuselection:`Sensitive setting` is "False"             |
      |                |        |                   |   | The concrete value entered in the parameter sheet is         |
      |                |        |                   |     displayed.                                                   |
      |                +--------+-------------------+------------------------------------------------------------------+
      |                | File                       | The file name linked to the variable of the work execution is    |
      |                |                            | displayed.                                                       |
      +----------------+----------------------------+------------------------------------------------------------------+
      | Substitution order                          | For a multiple-value variable, the substitution order is         |
      |                                             | displayed.                                                       |
      +---------------------------------------------+------------------------------------------------------------------+
      | Remarks                                     | Free-text field.                                                 |
      +---------------------------------------------+------------------------------------------------------------------+


.. _ansible_pioneer_write_dialog_file_ansible_pioneer:

How to Write Dialog Files (Ansible-Pioneer)
===========================================

| Ansible-Pioneer incorporates ITA's own modules into Ansible.

| This section explains the terms used in this section.

.. list-table:: Glossary of terms
      :widths: 10 50
      :header-rows: 1
      :align: left

      * - Term
        - Description
      * - Command prompt
        - A string that indicates the state of waiting for command input when connecting to the work target server from a terminal via ssh.
      * - Standard output
        - The processing result of a command that is output before the command prompt after the command is entered on the work target server.

.. figure:: /images/ja/diagram/ansible_pioneer_command_prompt.png
   :alt: Command prompt and standard output

   Command prompt and standard output


Structure of Dialog Files
-------------------------

| A dialog file consists of two types of sections.

.. table:: List of dialog file sections
   :align: Left

   +--------------+----------------------------------------------------+
   | Section name | Purpose                                            |
   +==============+====================================================+
   | conf         | Specifies the timeout value with the timeout       |
   |              | parameter.                                         |
   |              |                                                    |
   |              | Timeout value: 1 to 3600 (unit: seconds)           |
   +--------------+----------------------------------------------------+
   | exec_list    | Describes the build processing for the work target |
   |              | with four types of dialog modules.                 |
   +--------------+----------------------------------------------------+

| Write the timeout parameter of the conf section at the beginning of the dialog file.

- | e.g.) Example of writing the timeout parameter of the conf section

  .. code-block:: yaml

     # Comment
     conf:
     △△timeout: 10
     exec_list:

     △: Half-width space

| ITA's own module makes an ssh or telnet connection to the work target when the dialog file is executed.
| Password authentication may be required in the first process of the exec_list section, as needed.

- | e.g.) Example of writing password authentication

  .. code-block:: yaml

     exec_list:
       # Wait for the password prompt on the ssh connection and enter the password.
       - expect: '*assword'
         exec: 'password'


| The dialog modules are described below.

Dialog Modules
--------------

| There are the following four types of dialog modules.

.. table:: List of dialog modules
  :align: Left

  +-------------+----------------------------------------------------------+
  | Module      | Purpose                                                  |
  +=============+==========================================================+
  | expect      | Waits for the command prompt from the work target host,  |
  |             | and then enters a command.                               |
  +-------------+----------------------------------------------------------+
  | state       | Enters a command on the work target host, waits for the  |
  |             | command prompt, and then analyzes the standard output of |
  |             | the entered command with an external shell to determine  |
  |             | the result.                                              |
  +-------------+----------------------------------------------------------+
  | command     | Allows commands to be entered on the work target host in |
  |             | succession, and allows conditional branching before and  |
  |             | after entry.                                             |
  +-------------+----------------------------------------------------------+
  | localaction | Enters a command in the environment where Ansible        |
  |             | Core/Ansible Automation Controller/Ansible Execution     |
  |             | Agent runs.                                              |
  +-------------+----------------------------------------------------------+

expect Module
~~~~~~~~~~~~~

Overview
********
| Waits for the command prompt from the work target host, and then enters a command.
| The operation overview of the expect module is shown in the following diagram.

.. figure:: /images/ja/diagram/ansible-pioneer-expect-exec.png
   :alt: Operation overview of the expect module


| (1) Wait for the command prompt specified by expect in the standard output of the command entered in the previous process.
| (2) Enter the command specified by exec.
| (3) Wait for the command prompt specified by expect in the standard output of the command entered in (2).
| (4) Enter the command specified by exec.


Syntax
******
| The syntax of the expect module is as follows.

.. table:: Syntax of the expect module
   :widths: 20 40 10 60
   :align: Left

   +-----------+--------------------------------+-------------------+------------------------------------------------------------------+
   | Parameter | Syntax                         | Required/Optional | Description                                                      |
   +===========+================================+===================+==================================================================+
   | expect    | .. code-block:: yaml           | Required          | Describes the command prompt. It can be written as a regular     |
   |           |                                |                   | expression.                                                      |
   |           |    exec_list:                  |                   |                                                                  |
   |           |    △△-△expect:△parameter value |                   | If the command prompt is not received within the time specified  |
   |           |                                |                   | by the conf->timeout parameter, the dialog file ends abnormally. |
   |           |    △: Half-width space         |                   |                                                                  |
   +-----------+--------------------------------+-------------------+------------------------------------------------------------------+
   | exec      | .. code-block:: yaml           | Required          | Describes the command to enter after waiting for the command     |
   |           |                                |                   | prompt specified by expect.                                      |
   |           |    exec_list:                  |                   |                                                                  |
   |           |    △△-△expect:△parameter value |                   |                                                                  |
   |           |    △△△△exec:△parameter value   |                   |                                                                  |
   |           |                                |                   |                                                                  |
   |           |    △: Half-width space         |                   |                                                                  |
   +-----------+--------------------------------+-------------------+------------------------------------------------------------------+

Examples
********
| Examples of the expect module are described below.

- | e.g.) Example of the expect module

  .. code-block:: yaml

     # Wait for the password prompt on the ssh connection and enter the password.
     - expect: '*assword'
       exec: 'password'


state Module
~~~~~~~~~~~~

Overview
********
| Enters a command on the work target host, waits for the command prompt, and then analyzes the standard output with an external shell to determine the result.
| The operation overview of the state module is shown in the following diagram.

.. figure:: /images/ja/diagram/ansible-pioneer-state.png
   :alt: Operation overview of the state module


| (1) Wait for the command prompt specified by prompt in the standard output of the command entered in the previous process.
| (2) Enter the command specified by state.
| (3) Wait for the command prompt specified by prompt in the standard output of the command entered in (2).
| (4) Save the content of the standard output to the file specified by stdout_file.
| (5) Grep the content of stdout_file with the words specified by parameter.
| (6) Enter a return so that the command prompt can be awaited in the immediately following process.

Syntax
******
| The syntax of the state module is as follows.

.. table:: Syntax of the state module
   :widths: 20 40 10 60
   :align: Left

   +---------------+---------------------------------------+-------------------+------------------------------------------------------------------+
   | Parameter     | Syntax                                | Required/Optional | Description                                                      |
   +===============+=======================================+===================+==================================================================+
   | state         | .. code-block:: yaml                  | Required          | Describes the command to enter.                                  |
   |               |                                       |                   |                                                                  |
   |               |    exec_list:                         |                   |                                                                  |
   |               |    △△-△state:△parameter value         |                   |                                                                  |
   |               |                                       |                   |                                                                  |
   |               |    △: Half-width space                |                   |                                                                  |
   +---------------+---------------------------------------+-------------------+------------------------------------------------------------------+
   | prompt        | .. code-block:: yaml                  | Required          | Describes the command prompt. It can be written as a regular     |
   |               |                                       |                   | expression.                                                      |
   |               |    exec_list:                         |                   |                                                                  |
   |               |    △△-△state:△parameter value         |                   | If the command prompt is not received within the time specified  |
   |               |    △△△△prompt:△parameter value        |                   | by the conf->timeout parameter, the dialog file ends abnormally. |
   |               |                                       |                   |                                                                  |
   |               |    △: Half-width space                |                   |                                                                  |
   +---------------+---------------------------------------+-------------------+------------------------------------------------------------------+
   | shell         | .. code-block:: yaml                  | Optional          | Describes the shell file name when checking the result of the    |
   |               |                                       |                   | entered command with a shell created by the user.                |
   |               |    exec_list:                         |                   |                                                                  |
   |               |    △△-△state:△parameter value         |                   | If the exit code of the created shell is 0, the result is judged |
   |               |    △△△△shell:△parameter value         |                   | to be normal; otherwise it is judged to be abnormal.             |
   |               |                                       |                   |                                                                  |
   |               |    △: Half-width space                |                   | This parameter is not needed when checking the result with the   |
   |               |                                       |                   | default shell.                                                   |
   |               |                                       |                   |                                                                  |
   |               |                                       |                   | The default shell greps the content of the standard output with  |
   |               |                                       |                   | the string specified by parameter (-).                           |
   |               |                                       |                   |                                                                  |
   |               |                                       |                   | If there is even one matching line, the result is judged to be   |
   |               |                                       |                   | normal; if there is no matching line, it is judged to be         |
   |               |                                       |                   | abnormal.                                                        |
   |               |                                       |                   |                                                                  |
   |               |                                       |                   | If parameter is not written, the result is judged to be          |
   |               |                                       |                   | abnormal.                                                        |
   |               |                                       |                   |                                                                  |
   |               |                                       |                   | To use this to save the standard output of the command written   |
   |               |                                       |                   | in state to the file specified by stdout_file, specify           |
   |               |                                       |                   | **ignore_errors: yes**.                                          |
   |               |                                       |                   |                                                                  |
   |               |                                       |                   | The arguments when the user-created shell is started are         |
   |               |                                       |                   | described below.                                                 |
   |               |                                       |                   |                                                                  |
   |               |                                       |                   | User-created shell $1 $2...                                      |
   |               |                                       |                   |                                                                  |
   |               |                                       |                   | $1: stdout_file                                                  |
   |               |                                       |                   |                                                                  |
   |               |                                       |                   | If stdout_file is not written, the file name automatically       |
   |               |                                       |                   | generated by ITA                                                 |
   |               |                                       |                   |                                                                  |
   |               |                                       |                   | $2...: Content of parameter                                      |
   +---------------+---------------------------------------+-------------------+------------------------------------------------------------------+
   | parameter     | .. code-block:: yaml                  | Optional          | Specifies the strings to search for in the result (standard      |
   |               |                                       |                   | output) of the command written in state.                         |
   |               |    exec_list:                         |                   | If there are multiple strings, list the search strings.          |
   |               |    △△-△state:△parameter value         |                   |                                                                  |
   |               |    △△△△parameter:                     |                   | If shell is specified, these become the startup parameters of    |
   |               |    △△△△△△-△'parameter value'          |                   | the user-created shell.                                          |
   |               |    △△△△△△-△'parameter value'          |                   |                                                                  |
   |               |                                       |                   |                                                                  |
   |               |    △: Half-width space                |                   |                                                                  |
   |               |    ' : Single quotation mark          |                   |                                                                  |
   |               |                                       |                   |                                                                  |
   |               | Enclose the conditional expression in |                   |                                                                  |
   |               | single quotation marks                |                   |                                                                  |
   +---------------+---------------------------------------+-------------------+------------------------------------------------------------------+
   | stdout_file   | .. code-block:: yaml                  | Optional          | The file to which the result (standard output) of the command    |
   |               |                                       |                   | written in state is saved.                                       |
   |               |    exec_list:                         |                   |                                                                  |
   |               |    △△-△state:△parameter value         |                   | If stdout_file is not specified, the result is saved with a file |
   |               |    △△△△stdout_file:△parameter value   |                   | name automatically generated by ITA.                             |
   |               |                                       |                   |                                                                  |
   |               |    △: Half-width space                |                   |                                                                  |
   +---------------+---------------------------------------+-------------------+------------------------------------------------------------------+
   | success_exit  | .. code-block:: yaml                  | Optional          | Specify "yes" if, when the search result is normal, you want to  |
   |               |                                       |                   | end the dialog file normally without performing the subsequent   |
   |               |    exec_list:                         |                   | processes.                                                       |
   |               |    △△-△state:△parameter value         |                   |                                                                  |
   |               |    △△△△success_exit:△<yes/no>         |                   | If "no", processing proceeds to the next process when the result |
   |               |                                       |                   | is normal.                                                       |
   |               |    △: Half-width space                |                   |                                                                  |
   |               |                                       |                   | The default is "no".                                             |
   +---------------+---------------------------------------+-------------------+------------------------------------------------------------------+
   | ignore_errors | .. code-block:: yaml                  | Optional          | Specify "yes" if you want to proceed to the next process even    |
   |               |                                       |                   | when the search result is abnormal.                              |
   |               |    exec_list:                         |                   |                                                                  |
   |               |    △△-△state:△parameter value         |                   | If "no", the dialog file ends abnormally when the result is      |
   |               |    △△△△ignore_errors:△<yes/no>        |                   | abnormal.                                                        |
   |               |                                       |                   |                                                                  |
   |               |    △: Half-width space                |                   | The default is "no".                                             |
   +---------------+---------------------------------------+-------------------+------------------------------------------------------------------+


Examples
********
| Examples of the state module are described below.

- | e.g.) Example of the state module

  .. code-block:: yaml

    # Cat the hosts file. Grep the content of the standard output with the parameter values.
    # If there is a line containing 127.0.0.1 and localhost, the result is judged to be normal and processing proceeds to the next process.
    # If there is no such line, the result is judged to be abnormal and the dialog file ends abnormally.
    exec_list:
      - state: 'cat /etc/hosts'
        prompt: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
        parameter:
          - '127.0.0.1'
          - 'localhost'
      - expect: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
        exec: exit


- | e.g.) Example of using success_exit

  .. code-block:: yaml

     # Cat the hosts file. Grep the content of the standard output with the parameter values.
     # If there is a line containing 127.0.0.1 and localhost, the result is judged to be normal, but the dialog file ends normally because of the "success_exit: yes" setting.
     # If there is no such line, the result is judged to be abnormal and the dialog file ends abnormally.

     exec_list:
       - state: 'cat /etc/hosts'
         prompt: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
         parameter:
           - '127.0.0.1'
           - 'localhost'
         success_exit: yes
       - expect: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
         exec: exit


- | e.g.) Example of using ignore_errors

  .. code-block:: yaml

     # Cat the hosts file. Grep the content of the standard output with the parameter values.
     # If there is a line containing 127.0.0.1 and localhost, the result is judged to be normal and processing proceeds to the next process.
     # If there is no such line, the result is judged to be abnormal, but processing proceeds to the next process because of the "ignore_errors: yes" setting.

     exec_list:
      - state: 'cat /etc/hosts'
        prompt: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
        parameter:
          - '127.0.0.1'
          - 'localhost'
        ignore_errors: yes
      - expect: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
        exec: exit


- | e.g.) Example of using shell

  .. code-block:: yaml

     # Cat the hosts file and judge the content of the standard output with a user-created shell.
     # The parameter values are passed as parameters to the user-created shell.
     # If the user-created shell ends abnormally, the dialog file ends abnormally.

     exec_list:
      - state: 'cat /etc/hosts'
        prompt: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
        shell: '/tmp/grep.sh'
        stdout_file: '/tmp/stdout.txt'
        parameter:
          - '127.0.0.1'
          - 'localhost'
      - expect: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
        exec: exit


- | e.g.) Example of a user shell (/tmp/grep.sh)

  .. code-block:: shell

     #!/bin/bash
     STDOUT=/tmp/STDOUT.tmp
     STDERR=/tmp/STDERR.tmp
     cat $1 | grep $2 | grep $3 | wc -l >${STDOUT} 2>${STDERR}
     RET=$?
     if [ $RET -ne 0 ]; then
        EXIT_CODE=$RET
     else
        if [ -s ${STDERR} ]; then
            EXIT_CODE=1
        else
            CNT=`cat ${STDOUT}`
            if [ ${CNT} -eq 0 ]; then
                EXIT_CODE=1
            else
                EXIT_CODE=0
            fi
        fi
     fi
     /bin/rm -rf ${STDOUT} ${STDERR} >/dev/null 2>&1
     exit ${EXIT_CODE}


- | e.g.) Example of saving a file on the work target host to the "result data" with the state module

  .. code-block:: yaml

     # Cat the hosts file. Save the content of the standard output to the file specified by stdout_file and proceed to the next process.
     # The default shell judges the result to be abnormal if parameter is not set. To proceed to the next process, set "ignore_errors: yes".
     exec_list:
      - state: 'cat /etc/hosts'
        prompt: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
        stdout_file: '{{ __workflowdir__ }}/hosts'
        ignore_errors: yes
      - expect: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
        exec: exit


command Module
~~~~~~~~~~~~~~

Overview
********
| Allows commands to be entered on the work target host in succession, and allows conditional branching before and after entry.
| The operation overview of the command module is shown in the following diagram.

.. figure:: /images/ja/diagram/ansible_pioneer_command.png
   :alt: Operation overview of the command module


| (1) Wait for the command prompt specified by prompt in the standard output of the command entered in the previous process.
| (2) Enter the concrete value of {{ commands }}.
| (3) Wait for the command prompt specified by prompt in the standard output of the command entered in (2).
| (4) Save the content of the standard output to the register variable name specified by register.
| (5) Enter the concrete value of {{ commands }}.
| (6) Wait for the command prompt specified by prompt in the standard output of the command entered in (5).
| (7) Save the content of the standard output to the register variable name specified by register.
| (8) Enter a return so that the command prompt can be awaited in the immediately following process.

Syntax
******
| The syntax of the command module is as follows.

.. table:: Syntax of the command module
   :widths: 20 40 10 60
   :align: Left

   +-------------+------------------------------------------+-------------------+------------------------------------------------------------------+
   | Parameter   | Syntax                                   | Required/Optional | Description                                                      |
   +=============+==========================================+===================+==================================================================+
   | command     | .. code-block:: yaml                     | Required          | Describes the command to enter.                                  |
   |             |                                          |                   |                                                                  |
   |             |    exec_list:                            |                   |                                                                  |
   |             |    △△-△command:△parameter value          |                   |                                                                  |
   |             |                                          |                   |                                                                  |
   |             |    △: Half-width space                   |                   |                                                                  |
   +-------------+------------------------------------------+-------------------+------------------------------------------------------------------+
   | prompt      | .. code-block:: yaml                     | Required          | Describes the command prompt. It can be written as a regular     |
   |             |                                          |                   | expression.                                                      |
   |             |    exec_list:                            |                   |                                                                  |
   |             |    △△-△command:△parameter value          |                   |                                                                  |
   |             |    △△△△prompt:△parameter value           |                   |                                                                  |
   |             |                                          |                   |                                                                  |
   |             |    △: Half-width space                   |                   |                                                                  |
   +-------------+------------------------------------------+-------------------+------------------------------------------------------------------+
   | timeout     | .. code-block:: yaml                     | Optional          | Describes the timer value for waiting for the command prompt     |
   |             |                                          |                   | after entering the command written in command.                   |
   |             |    exec_list:                            |                   |                                                                  |
   |             |    △△-△command:△parameter value          |                   | If omitted, conf->timeout is used.                               |
   |             |    △△△△timeout:△parameter value          |                   |                                                                  |
   |             |                                          |                   |                                                                  |
   |             |    △: Half-width space                   |                   |                                                                  |
   +-------------+------------------------------------------+-------------------+------------------------------------------------------------------+
   | register    | .. code-block:: yaml                     | Optional          | Describes the variable (any string) in which the standard output |
   |             |                                          |                   | information is saved after entering the command written in       |
   |             |    exec_list:                            |                   | command.                                                         |
   |             |    △△-△command:△parameter value          |                   |                                                                  |
   |             |    △△△△register:△parameter value         |                   | When looping with with_items, the standard output information    |
   |             |                                          |                   | after the last command entry is saved.                           |
   |             |    △: Half-width space                   |                   |                                                                  |
   |             |                                          |                   | The variable that is set can be used only in the conditional     |
   |             |                                          |                   | evaluations of the command module (when, exec_when,              |
   |             |                                          |                   | failed_when).                                                    |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | Only one variable can be held. If a value is saved to another    |
   |             |                                          |                   | variable with register next, the information of the previously   |
   |             |                                          |                   | saved variable is deleted.                                       |
   +-------------+------------------------------------------+-------------------+------------------------------------------------------------------+
   | with_items  | .. code-block:: yaml                     | Optional          | with_items is used when entering commands in succession.         |
   |             |                                          |                   |                                                                  |
   |             |    exec_list:                            |                   | Write the variable names of multiple-value variables in          |
   |             |    △△-△command:△parameter value          |                   | with_items.                                                      |
   |             |    △△△△with_items:△                      |                   |                                                                  |
   |             |    △△△△△△-△'{{△variable name△}}'         |                   | To use the values of these variables in each parameter of the    |
   |             |                                          |                   | command module, write {{ item.X }} (X is 0 to 99).               |
   |             |    △: Half-width space                   |                   |                                                                  |
   |             |    ' : Single quotation mark             |                   | If the number of concrete values of the variables set in         |
   |             |                                          |                   | with_items is not the same, the loop runs for the maximum number |
   |             | Enclose the variable in single quotation |                   | of concrete values among the variables. The concrete values of a |
   |             | marks                                    |                   | variable that has too few are treated as empty "null".           |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | **When using variables set in with_items with prompt and         |
   |             |                                          |                   | timeout, pay attention to the number of concrete values.**       |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | The values of each variable are needed in the order prompt ->    |
   |             |                                          |                   | command -> prompt -> command -> prompt ...                       |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | The variable used for prompt needs **one more** concrete value   |
   |             |                                          |                   | than the one used for command. The same applies to timeout.      |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | For details, refer to ":ref:`ansible_pioneer_coomand_example`".  |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | If the number of concrete values of the prompt or timeout        |
   |             |                                          |                   | variables is insufficient, an error occurs at work execution.    |
   +-------------+------------------------------------------+-------------------+------------------------------------------------------------------+
   | when        | .. code-block:: yaml                     | Optional          | A conditional evaluation before the command written in command   |
   |             |                                          |                   | is entered.                                                      |
   |             |    exec_list:                            |                   |                                                                  |
   |             |    △△-△command:△parameter value          |                   | If the condition matches, the command written in command is      |
   |             |    △△△△when:△                            |                   | entered.                                                         |
   |             |    △△△△△△-△'conditional expression'      |                   |                                                                  |
   |             |                                          |                   | If the condition does not match, processing proceeds to the next |
   |             |    △: Half-width space                   |                   | process.                                                         |
   |             |    ' : Single quotation mark             |                   |                                                                  |
   |             |                                          |                   | Conditional expressions                                          |
   |             | Enclose the conditional expression in    |                   |                                                                  |
   |             | single quotation marks                   |                   | Variable definition check                                        |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | VAR_xx is define: the variable is defined -> true                |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | VAR_xx is undefine: the variable is undefined -> true            |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | - | e.g.) Defined/undefined check example                        |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   |   | - 'VAR_status is define'                                     |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   |   | - 'VAR_status is undefine'                                   |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | Variable concrete value check                                    |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | VAR_xx or register variable, comparison operator, string         |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | VAR_xx or register variable, comparison operator, VAR_xx         |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | VAR_xx or register variable, match (regular expression string or |
   |             |                                          |                   | VAR_xx)                                                          |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | VAR_xx or register variable, no match (regular expression string |
   |             |                                          |                   | or VAR_xx)                                                       |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | Note: The comparison operators are "==", "!=", ">", ">=", "<",   |
   |             |                                          |                   | and "<=".                                                        |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | Note: The comparison operators ">", ">=", "<", and "<=" assume   |
   |             |                                          |                   | numeric values.                                                  |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | - | e.g.) Example of a variable concrete value check             |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   |   | - '{{ VAR_status }} match(active)'                           |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   |   | - '{{ VAR_status }} == active'                               |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | - | e.g.) Example of a regular expression check                  |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   |   | - 'register variable match(\*active)'                        |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | Note: **Strings to be evaluated, such as active, do not need to  |
   |             |                                          |                   | be enclosed in quotation marks.**                                |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | Compound conditions with and/or                                  |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | To make an or condition, write OR between the conditions.        |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | - | e.g.) Example of a compound condition with or                |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   |   | - '{{ VAR_status }} == 1 OR {{ VAR_status }} == 2'           |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | To make an and condition, write the conditions on multiple       |
   |             |                                          |                   | lines.                                                           |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | - | e.g.) Example of a compound condition with or/and            |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   |   | - '{{ VAR_status }} == 1 OR {{ VAR_status }} == 2'           |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   |   | - '{{ VAR_sub_status }} == 1'                                |
   +-------------+------------------------------------------+-------------------+------------------------------------------------------------------+
   | exec_when   | .. code-block:: yaml                     | Optional          | A conditional evaluation for each loop iteration (continue       |
   |             |                                          |                   | condition).                                                      |
   |             |    exec_list:                            |                   |                                                                  |
   |             |    △△-△command:△parameter value          |                   | The condition is evaluated when with_items is written.           |
   |             |    △△△△exec_when:△                       |                   |                                                                  |
   |             |    △△△△△△-△'conditional expression'      |                   | If the condition matches, the command of that loop iteration is  |
   |             |                                          |                   | executed.                                                        |
   |             |    △: Half-width space                   |                   |                                                                  |
   |             |    ' : Single quotation mark             |                   | If it does not match, processing moves to the next loop          |
   |             |                                          |                   | iteration.                                                       |
   |             | Enclose the conditional expression in    |                   |                                                                  |
   |             | single quotation marks                   |                   | Conditional expressions                                          |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | The same notation as when: can be used.                          |
   +-------------+------------------------------------------+-------------------+------------------------------------------------------------------+
   | failed_when | .. code-block:: yaml                     | Optional          | A conditional evaluation on the content of stdout after the      |
   |             |                                          |                   | command written in command is entered (for each loop iteration). |
   |             |    exec_list:                            |                   |                                                                  |
   |             |    △△-△command:△parameter value          |                   | The condition is evaluated when with_items is written.           |
   |             |    △△△△failed_when:△                     |                   |                                                                  |
   |             |    △△△△△△-△'conditional expression'      |                   | If the condition matches, the result is judged to be normal.     |
   |             |                                          |                   |                                                                  |
   |             |    △: Half-width space                   |                   | If it does not match, the result is judged to be abnormal and    |
   |             |    ' : Single quotation mark             |                   | the dialog file ends abnormally.                                 |
   |             |                                          |                   |                                                                  |
   |             | Enclose the conditional expression in    |                   | Conditional expressions                                          |
   |             | single quotation marks                   |                   |                                                                  |
   |             |                                          |                   | The same notation as when: can be used.                          |
   |             |                                          |                   |                                                                  |
   |             |                                          |                   | The content of the standard output after the command written in  |
   |             |                                          |                   | command is entered can be written as "stdout".                   |
   |             |                                          |                   | stdout comparison operator string                                |
   +-------------+------------------------------------------+-------------------+------------------------------------------------------------------+

.. _ansible_pioneer_coomand_example:

Examples
********
| Examples of the command module are described below.

- | e.g.) Example of the command module

  | When entering the following commands with the command module

  .. code-block:: shell

     systemctl start httpd
     systemctl start mysql

  | The dialog file content and the concrete values of the variables used in with_items are as follows.

  - | Dialog file content

  .. code-block:: yaml

     - command: "systemctl  {{ item.0 }}  {{ item.1 }}"
       prompt: '{{ item.2 }}'
       timeout: '{{ item.3 }}'
       with_items:
         - '{{ VAR_status_list }}'    # item.0
         - '{{ VAR_service_list }}'   # item.1
         - '{{ VAR_prompt_list }}'    # item.2
         - '{{ VAR_timeout_list }}'   # item.3

  - | Concrete values of the variables used in with_items

  .. code-block:: yaml

     VAR_status_list:
       - start
       - start
     VAR_service_list:
       - httpd
       - mysql
     # The variables used in command have 2 concrete values,
     # so the variables used in prompt and timeout need 3 concrete values.
     VAR_prompt_list:
       - command prompt
       - command prompt
       - command prompt
     VAR_timeout_list:
       - 10
       - 10
       - 10


- | e.g.) Example of using when

  .. code-block:: yaml

     conf:
       timeout: 30

     exec_list:
       - expect: 'password:'
         exec:   '{{ __loginpassword__ }}'

       # If the ITA variable VAR_hosts_make is written in the host variable file (the parameter sheet item and the variable are linked through the substitution value auto-registration),
       # cat the hosts file. If it is not written, skip.
       - command: cat /etc/hosts
         prompt: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
         when:
           - VAR_hosts_make is define
       - expect: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
         exec: exit


- | e.g.) Example of using exec_when and register

  .. code-block:: yaml

     conf:
       timeout: 30

     exec_list:
       - expect: 'password:'
         exec:   '{{ __loginpassword__ }}'

       # If the variable VAR_hosts_make is written in the host variable file, cat the hosts file.
       # If it is not written, skip.
       # Save the content of the hosts file output to the standard output by cat into result_stdout.
       - command: cat /etc/hosts
         prompt: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
         register: result_stdout
         when:
           - VAR_hosts_make is define

       # If the variable VAR_hosts_make is written in the host variable file,
       # enter the command. If it is not written, skip.
       # The command is entered as many times as the number of concrete values set in the multiple-value variables of with_items.
       # As the per-loop condition, if the hosts file does not have the corresponding line "IP address host name",
       # the command is entered and "IP address host name"
       # is appended to the last line of the hosts file.
       - command: 'echo {{ item.0 }}  {{ item.1 }} >> /etc/hosts'
         prompt: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
         when:
           - VAR_hosts_make is define
         with_items:
           - '{{ VAR_hosts_ip }}'     # item.0
           - '{{ VAR_hosts_name }}'   # item.1
         exec_when:
           - result_stdout no match({{ item.0 }} *{{ item.1 }})

       - expect: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
         exec: exit


- | e.g.) Example of using failed_when

  .. code-block:: yaml

     conf:
       timeout: 30

     exec_list:
       - expect: 'password:'
         exec:   '{{ __loginpassword__ }}'

       # Enter the command as many times as the number of concrete values set in the multiple-value variable of with_items.
       # Set the service to start automatically.
       - command: 'systemctl enable {{ item.0 }}'
         prompt: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
         with_items:
           - '{{ VAR_service_name_list }}'  # item.0

       # Enter the command as many times as the number of concrete values set in the multiple-value variable of with_items.
       # Start the service.
       - command: 'systemctl start {{ item.0 }}'
         prompt: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
         with_items:
           - '{{ VAR_service_name_list }}'  # item.0

       # Enter the command as many times as the number of concrete values set in the multiple-value variables of with_items.
       # Save the service status (stdout).
       # If the content of the standard output (stdout) contains item.1, the result is normal.
       # For example, if the concrete value of VAR_service_status_list is set to running and the service is started,
       # "running" in "Active: active (running)" matches, so the result is normal. (Processing moves to the next loop iteration.)
       # Otherwise, the result is judged to be abnormal and the dialog file ends abnormally.
       - command: 'systemctl status {{ item.0 }}'
         prompt: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
         with_items:
           - '{{ VAR_service_name_list }}'  # item.0
           - '{{ VAR_service_status_list }}'  # item.1
         failed_when:
           - stdout match({{ item.1 }})

       - expect: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
         exec: exit


- | e.g.) Example of using or/and conditions in when

  .. code-block:: yaml

     conf:
       timeout: 30

     exec_list:
       - expect: 'password:'
         exec:   '{{ __loginpassword__ }}'

       # This is an example of a compound condition with and/or.
       # To make an or condition, the conditions can be written side by side.
       # To make an and condition, write the conditions on multiple lines.
       # when is used as the example here, but the same applies to exec_when and failed_when.
       - command: systemctl stop my_service
         prompt: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
         when:
           - '{{ VAR_status }} == 10 OR {{ VAR_status }} == 11'
           - '{{ VAR_sub_status }} == 20 OR {{ VAR_sub_status }} == 21'

       - expect: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
         exec: exit


localaction Module
~~~~~~~~~~~~~~~~~~

Overview
********

| Enters a command in the environment where Ansible Core/Ansible Automation Controller/Ansible Execution Agent runs.

Syntax
******

| The syntax of the localaction module is as follows.

.. table:: Syntax of the localaction module
   :widths: 20 40 10 60
   :align: Left

   +---------------+-------------------------------------+-------------------+-----------------------------------------------------------------+
   | Parameter     | Syntax                              | Required/Optional | Description                                                     |
   +===============+=====================================+===================+=================================================================+
   | localaction   | .. code-block:: yaml                | Required          | | Describes the command to enter.                               |
   |               |                                     |                   | | Timer monitoring by the timeout parameter of the conf section |
   |               |    exec_list:                       |                   |   does not apply.                                               |
   |               |    △△-△localaction:△parameter value |                   | | Processing does not proceed to the next process until the     |
   |               |                                     |                   |   command completes.                                            |
   |               |    △: Half-width space              |                   |                                                                 |
   +---------------+-------------------------------------+-------------------+-----------------------------------------------------------------+
   | ignore_errors | .. code-block:: yaml                | Optional          | Specify "yes" if you want to proceed to the next process even   |
   |               |                                     |                   | when the command execution result is abnormal.                  |
   |               |    exec_list:                       |                   |                                                                 |
   |               |    △△-△localaction:△parameter value |                   | If "no", the dialog file ends abnormally when the result is     |
   |               |    △△△△ignore_errors:△<yes/no>      |                   | abnormal.                                                       |
   |               |                                     |                   |                                                                 |
   |               |    △: Half-width space              |                   | The default is "no".                                            |
   +---------------+-------------------------------------+-------------------+-----------------------------------------------------------------+

Examples
********
| Examples of the localaction module are described below.

- | e.g.) Example of localaction

  .. code-block:: yaml

     exec_list:
       - expect: 'password:'
         exec:   '{{ __loginpassword__ }}'
       # Create a directory for each host in the directory shared by the Movement ({{ __workflowdir__ }}).
       - localaction: mkdir -p 0755 {{ __workflowdir__ }}/{{ __inventory_hostname__ }}
         ignore_errors: yes
       # Save the content of the hosts file to the directory created by the localaction module.
       - state: cat /etc/hosts
         prompt: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
         stdout_file: '{{ __workflowdir__ }}/{{ __inventory_hostname__ }}/hosts'
         ignore_errors: yes
       - expect: '{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
         exec: exit

Regular Expressions
-------------------

| Strings written in the following modules and parameters are evaluated as regular expressions.
| - The expect parameter of the expect module
| - The prompt parameter of the state module
| - The prompt parameter of the command module
| - match() in the when/exec_when/failed_when parameters of the command module
| If a string written as a regular expression contains any of the following characters, you must insert the escape character "\\".

.. list-table:: Characters that need to be escaped
   :widths: 10 10
   :header-rows: 1
   :align: left

   * - Target character
     - After escaping
   * - \\
     - | \\\\
   * - \*
     - \\*
   * - \.
     - \\.
   * - \+
     - \\+
   * - ?
     - \\?
   * - \|
     - \\|
   * - { }
     - \\{ \\}
   * - ( )
     - \\( \\)
   * - [ ]
     - \\[ \\]
   * - ^
     - \\^
   * - $
     - \\$

- | e.g.) Correct example

  .. code-block:: yaml

     expect: 'XAMPP Developer Files ¥[Y/n¥] exec_list:'

- | e.g.) Incorrect example

  .. code-block:: yaml

     expect: 'XAMPP Developer Files [Y/n] exec_list:'


Notes
-----

Notes on Using the state Module and the command Module
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#. | When a suffix-match regular expression ".*" is written in the prompt parameter
   | After a command is entered, the state module and the command module treat the data before the command prompt specified by the prompt parameter as the standard output.
   | If you write the suffix-match ".*", the result (standard output) of the executed command becomes empty.
   | Do not use suffix-match regular expressions.

   - | e.g.) Example of using a suffix-match regular expression

   .. code-block:: yaml

       - state: echo 'sample data'
         prompt: '\.\*{{ __loginuser__ }}@{{ __inventory_hostname__ }}'
         stdout_file: '{{ __workflowdir__ }}/{{ __inventory_hostname__ }}/hosts'

#. | When processing interactive commands
   | They cannot be processed with the command and state modules. Create a dialog file with the expect module.

   - | e.g.) Example of processing the interactive command "ssh-keygen"

   .. code-block:: yaml

      # Process ssh-keygen with a dialog file.
      conf:
        timeout: 10

      exec_list:
        # ssh connection: password authentication
        - expect: 'assword:'
          exec: '{{ __loginpassword__ }}'

        # Execute the ssh-keygen command
        - expect: '{{ __loginuser__ }}@{{ __loginhostname__ }}'
          exec: ssh-keygen

        # The following handles prompts other than the command prompt
        # Set the path of the private key file
        # Because expect is evaluated as a regular expression, the escape character (\) must be inserted before characters that need to be escaped.
        - expect: 'id_rsa\):'
          exec: '{{ VAR_id_rsa_path }}'

        # Set the passphrase
        - expect: ' passphrase\):'
          exec: '{{ VAR_passphrase }}'

        # Confirm the passphrase
        - expect: ' passphrase again:'
          exec: '{{ VAR_passphrase }}'

        # Check the generated private key file
        - expect: '{{ __loginuser__ }}@{{ __loginhostname__ }}'
          exec: 'ls -al {{ VAR_id_rsa_path }}'

        # Close the ssh connection
        - expect: '{{ __loginuser__ }}@{{ __loginhostname__ }}'
          exec: exit


Notes on Using Multiple-Value Variables
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| In a dialog file, the only parameter in which multiple-value variables can be used is the with_items parameter of the command module. If they are used anywhere else, an error occurs at work execution.


Notes on Ending a Dialog File
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| Make sure to enter the command "exit", which ends the session, on the last line of the dialog file.
| When the processing of the last line ends, the session is disconnected without waiting for the command prompt.
| If a command that takes time to process, such as a file copy, is written on the last line, the session may be disconnected before the command ends, and the command may end abnormally.

- | e.g.) Example of entering the command "exit", which ends the session, on the last line of the dialog file

  .. code-block:: yaml

     conf:
       timeout: 10

     exec_list:
       # ssh connection: password authentication
       - expect: 'assword:'
         exec: '{{ __loginpassword__ }}'

       # File copy
       - expect: '{{ __loginuser__ }}@{{ __loginhostname__ }}'
         exec: 'cp -rfp {{ VAR_src_path }} {{ VAR_dest_path }}'

       # Insert, at the end of the dialog file, an entry that waits for the end of the previous command at the command prompt and then enters the exit command
       - expect: '{{ __loginuser__ }}@{{ __loginhostname__ }}'
         exec: exit

.. _ansible_pioneer_things_to_keep_in_mind_when_writing_dialogue_files_in_yaml_format:

Notes on Writing Dialog Files in YAML Format
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| Dialog files are handled as YAML-format files. If there is content that does not conform to YAML format, such as the following, an error occurs when the dialog module is registered.

- | When a variable is written in a parameter of a module and the whole parameter is not enclosed in quotation marks.
- | When a parameter is written with constants only and the whole parameter is not enclosed in quotation marks, for example when the constant ends with "\ **:**\ ".

| Enclose the whole parameter of each module in quotation marks.

.. figure:: /images/ja/diagram/ansible_pioneer_yaml_syntax.png
   :width: 800px
   :alt: Notes on writing dialog files in YAML format

   Notes on writing dialog files in YAML format


Notes on the LANG of the Login User on the Work Target
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| The "LANG" of the login user supports three types: "UTF-8/euc/shift_jis".
| Set the "LANG" of the login user in :menuselection:`LANG` in :menuselection:`Ansible Common --> Device List`.
| If "euc/shift_jis" is set, dialog files may not be processed correctly because of the characteristics of the UTF-8 decoding performed by the pexpect module used for communication control with the work target.
| Some full-width characters (such as circled numbers) cannot be decoded to UTF-8. Characters that cannot be decoded are displayed as ??.
| If some full-width characters (such as the full-width hyphen) are used when waiting for a command prompt in expect or similar, the wait works correctly in UTF-8 but times out in euc/shift_jis.


Notes on the Line Terminator of Commands Entered on the Work Target
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The line terminator of commands entered on the work target is "LF". If the command line terminator of the work target is "CRLF", add "\\r" to the end of the commands entered on the work target in the dialog file.

.. code-block:: yaml

   conf:
     timeout: 10
   exec_list:
     - expect: 'password:'
       exec: 'XXXXXXXX\r'
     - command: '{{ VAR_command }}\r'
       prompt: '{{ __loginuser__ }}@{{ __loginhostname__ }}'
     - state: '{{ VAR_state }}\r'
       prompt: '{{ __loginuser__ }}@{{ __loginhostname__ }}'
       parameter:
        - '{{ VAR_parameter1 }}'
        - '{{ VAR_parameter2 }}'

Operating System Command Sequences
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| Depending on the work target, an Operating System Command sequence may be added immediately before the command prompt sent from the work target. ITA removes the escape sequence located immediately before the string specified by the prompt parameter.



Appendix
========

.. _ansible_pioneer_the_linkage_between_the_input_data_used_during_ansible_execution_and_ita_menu:

Link Between the Input Data Used During Ansible Execution and ITA Menus
-----------------------------------------------------------------------
| Information is extracted from each ITA menu to create the input data needed for Ansible execution. At this time, the concrete values of variables for which :menuselection:`Sensitive setting` is set to "True" in :menuselection:`Password` of :menuselection:`Ansible Common --> Device List` and in :menuselection:`Ansible-Pioneer --> Substitution value list` are encrypted with ansible-vault.
| The "input data" can be downloaded in ZIP format from :menuselection:`Populated data` in :menuselection:`Ansible-Pioneer --> Check operation status`.
| You can also run Ansible directly by extracting the downloaded input data into a designated directory.
|
| The relationship between each type of data and the ITA menus is as follows.

Ansible-Pioneer Input Data
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Ansible-Pioneer input data
   :widths: 20 20 30 40 20
   :header-rows: 1
   :align: left

   * - Menu group
     - Menu
     - Item
     - Path when the directory is extracted
     - Remarks
   * - Ansible-Pioneer
     - Dialog File Collection
     - Dialog file
     - /child_playbooks
     -
   * - Ansible Common
     - Template Management
     - Template material
     - /template_files
     -
   * - Ansible Common
     - File list
     - File material
     - /copy_files
     -
   * - Ansible-Pioneer
     - Substitution value list
     - Concrete value (file)
     - /upload_files
     -
   * - Ansible Common
     - Global variable list
     - Variable name/Concrete value
     - /host_vars
     -
   * - Ansible Common
     - Global variable list (sensitiv)
     - Variable name/Concrete value
     - /host_vars
     - \*Encrypted with ansible-vault
   * - Ansible-Pioneer
     - Substitution value list
     - Variable name/Concrete value
     - /host_vars
     -
   * - Ansible-Pioneer
     - Template Management
     - Template embedded variable
     - /host_vars
     -
   * - Ansible-Pioneer
     - File list
     - File embedded variable
     - /host_vars
     -
   * - Ansible Common
     - Device List
     - | Login user ID
       | Login password   Encrypted with ITA's own method
       | Protocol
       | Host name
       | DNS host name
       | IP address
     - /host_vars
     -
   * - Ansible Common
     - Device List
     - ssh authentication key file
     - /ssh_key_files
     -
   * - Ansible Common
     - Interface Information
     - Option parameters
     - | When :menuselection:`Execution engine` in :menuselection:`Ansible Common --> Interface Information` is "Ansible Core", "Ansible Automation Controller", or "Ansible Automation Platform (Cloud)"
       | /AnsibleExecOption.txt
       | When :menuselection:`Execution engine` in :menuselection:`Ansible Common --> Interface Information` is "Ansible Execution Agent"
       | /env/cmdline
     -
   * - Ansible-Pioneer
     - Movement List
     - Parallel execution count
     - | When :menuselection:`Execution engine` in :menuselection:`Ansible Common --> Interface Information` is "Ansible Core", "Ansible Automation Controller", or "Ansible Automation Platform (Cloud)"
       | /AnsibleExecOption.txt
       | When :menuselection:`Execution engine` in :menuselection:`Ansible Common --> Interface Information` is "Ansible Execution Agent"
       | /env/cmdline
     -
   * - Ansible Common
     - Device List
     - | Host name
       | DNS host name
       | IP address
     - | When :menuselection:`Execution engine` in :menuselection:`Ansible Common --> Interface Information` is "Ansible Core", "Ansible Automation Controller", or "Ansible Automation Platform (Cloud)"
       | /hosts
       | When :menuselection:`Execution engine` in :menuselection:`Ansible Common --> Interface Information` is "Ansible Execution Agent"
       | /inventory/hosts
     -
   * - Ansible Common
     - Device List
     - Connection options
     - /host_vars
     -
   * - Ansible-Pioneer
     - Movement dialogue type link
     - | Dialog file
       | Include order
     - /playbook.yml
     -
   * - Ansible Common
     - Execution environment definition template list
     - Template file
     - builder_executable_files/execution-environment.yml
     - Only when :menuselection:`Execution engine` in :menuselection:`Ansible Common --> Interface Information` is "Ansible Execution Agent"
   * - Ansible Common
     - Parameter sheet "Execution Environment Parameter Definition"
     - Various uploaded files
     - builder_executable_files/{{REST API item name}}_uploaded file name
     - Only when :menuselection:`Execution engine` in :menuselection:`Ansible Common --> Interface Information` is "Ansible Execution Agent"
   * - Ansible Common
     - Execution environment list
     - Tag name
     - | builder_executable_files/builder.sh
       | runner_executable_files/start.sh
     - Only when :menuselection:`Execution engine` in :menuselection:`Ansible Common --> Interface Information` is "Ansible Execution Agent"

.. _ansible_pioneer_the_linkage_between_the_output_data_used_during_ansible_execution_and_ita_menu:

Result Data Created During Ansible Execution
--------------------------------------------

| The result of running the "input data" with Ansible is saved in ZIP format as the "result data".
| The "result data" can be downloaded in ZIP format from :menuselection:`Result data` in :menuselection:`Ansible-Pioneer --> Check operation status`.



List of Files Saved in the Ansible-Pioneer Result Data
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: List of files saved in the Ansible-Pioneer result data
   :widths: 20 40 20 30 20
   :header-rows: 1
   :align: left

   * - File name
     - Recorded content
     - For Ansible Core
     - | For Ansible Automation Controller/
       | Ansible Automation Platform (Cloud)
     - For Ansible Execution Agent
   * - result.txt
     - Records the Ansible execution result
     - Yes
     -
     -
   * - xxx.pid
     - | File that records the process ID of the ansible-playbook command
       | xxx: Process ID of the ansible-playbook command
     - Yes
     -
     - Yes
   * - pioneer.xxx
     - | File that records the process ID of the Pioneer module.
       | xxx: Process ID of the Pioneer module
     - Yes
     - Yes
     - Yes
   * - xxx_private.log
     - | File that records the log of the Pioneer module.
       | xxx: Work target host
     - Yes
     - Yes
     - Yes
   * - error.log
     - | Output destination file for error messages at work execution
       | Output destination file for the standard error output of the ansible-playbook command
       | Content displayed in the error log of Check operation status
     - Yes
     - Yes
     - Yes
   * - exec.log.org
     - Output destination file for the standard output of the ansible-playbook command
     - Yes
     - Yes
     - Yes
   * - exec.log
     - | File obtained by processing exec.log.org
       | Content displayed in the execution log of Check operation status
     - Yes
     - Yes
     - Yes
   * - exec_<work number>_<group number>
     - | Split execution log file
       | For the file naming convention, refer to the execution log display in ":ref:`ansible_legacyrole_check_operation_status`".
     -
     - Yes
     -
   * - forced.txt
     - Record file for when an emergency stop was performed
     - Yes
     -
     - Yes
   * - user_files
     - Output destination directory when files are output to the ITA-specific variable "\__\workflowdir\__\" in the executed playbook.
     - Yes
     - Yes
     - Yes
   * - | child_exec.log
       | child_error.log
     - Execution log of ansible-builder
     -
     -
     - Yes

