==================
Ansible-LegacyRole
==================

Introduction
============

| This document describes the LegacyRole function of the Ansible driver and how to operate it.

Ansible-LegacyRole Overview
===========================

| As with Legacy mode, applies settings to various hosts using standard Ansible functionality.
| Provisioning code is registered as a package, and work patterns are composed from combinations of Roles.
| It is intended to be used for installing products and building environments using Role packages provided by product departments and others.

Ansible-LegacyRole Menu Structure
=================================

| This chapter describes the menu structure of Ansible-LegacyRole.

Menu/Screen List
----------------

1. | **Basic Console menus**

| The following is a list of the Basic Console menus used by Ansible-LegacyRole.

.. include:: ../../include/ansible_option_basic-console-menu.rst

|

2. | **Ansible Common menus**

.. include:: ../../include/ansible_option_ansible-common-console-menu.rst

.. tip:: | Note 1: Hidden menus are menus used for internal processing.
   | They are set as menus that are not displayed in the state in which ITA is installed.
   | To display a hidden menu, restore each menu from :menuselection:`Management Console --> Role-Menu Link List`. For details, refer to ":doc:`../it_automation_base/management_console`".
   | Do not register anything in menus used for internal processing.

|

3. | **Ansible-LegacyRole menus**

| The following is a list of the Ansible-LegacyRole menus.

.. list-table::  Ansible-LegacyRole Menu/Screen List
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
     - Role Package List
     - Manages role packages.
   * - 3
     - Movement role link
     - Manages the role packages included in a Movement.
   * - 4
     - Nested variable list
     - Manages the maximum number of repetitions of arrays when a multi-level variable consists of repeated arrays.
   * - 5
     - Substitution Value Auto-Registration Settings
     - Manages the Movements and variables that are linked to the item values per operation and host registered in parameter sheets.
   * - 6
     - Execution
     - Select the Movement and operation to execute, and instruct execution.
   * - 7
     - Execution List
     - Manages the execution history.
   * - 8
     - Check operation status
     - Displays the execution status.
   * - 9
     - Target Hosts
     - Displays the target hosts of each execution.
   * - 10
     - Substitution Value List
     - Displays the specific values of the variables of each execution.
   * - 11
     - Role Name List (Note 1)
     - You can view the links between the role names registered in the role package file "zip" uploaded to the Role Package List and the role packages.
   * - 12
     - Movement variable link (Note 1)
     - Manages the variables used in a Movement.
   * - 13
     - Nested variable member list (Note 1)
     - Manages the structure of multi-level variables defined in the default variable definition files and the ITA readme file in the role package file "zip" uploaded to the Role Package List.
   * - 14
     - Nested variable array combination list (Note 1)
     - Manages the multi-level variable array combinations defined in the default variable definition files and the ITA readme file in the role package file "zip" uploaded to the Role Package List.

.. tip:: | Note 1: Hidden menus are menus used for internal processing.
   | They are set as menus that are not displayed in the state in which ITA is installed.
   | To display a hidden menu, restore each menu from :menuselection:`Management Console --> Role-Menu Link List`. For details, refer to ":doc:`../it_automation_base/management_console`".
   | Do not register anything in menus used for internal processing.


Ansible-LegacyRole Usage Procedure
==================================

| This section describes the procedure for using Ansible-LegacyRole.

Ansible-LegacyRole Work Flow
----------------------------

| The following is the flow up to executing work with Ansible-LegacyRole.

-  **Work flow details and references**

   #. | **Register connection information for the target**
      | From :menuselection:`Ansible Common --> Device List`, register the connection information for the target.
      | For details, refer to ":ref:`ansible_common_device_list`".

   #. | **Register an operation name**
      | From :menuselection:`Basic Console --> Operation List`, register an operation name for the work.
      | For details, refer to ":ref:`basic_console_operation`".

   #. | **Register Ansible Automation Controller host information (perform as needed)**
      | From :menuselection:`Ansible Common --> Ansible Automation Controller Host List`, register the host information of Ansible Automation Controller.
      | For details, refer to ":ref:`ansible_common_ansible_automation_controller_hosts`".

   #. | **Register interface information**
      | From :menuselection:`Ansible Common --> Interface Information`, select which execution engine to use (Ansible Core, Ansible Automation Controller, Ansible Execution Agent, or Ansible Automation Platform(Cloud)), and register the connection information for the server of the execution engine.
      | For details, refer to ":ref:`ansible_common_interface_information`".

   #. | **Register execution environment definition templates (perform as needed)**
      | From :menuselection:`Ansible Common --> Execution Environment Definition Template List`, register the template file of the execution environment definition file (execution-environment.yml) used when building an execution environment (container) with ansible-builder in Ansible Execution Agent.
      | For details, refer to ":ref:`ansible_execution_environment_definition_template_list`" and ":ref:`ansible_common_environment_definition_make`".
      | Note that when ITA is installed, template files to which Python modules and Ansible Galaxy collections can be added are registered.

   #. | **Register the parameter sheet "Execution Environment Parameter Definition" (perform as needed)**
      | Register the parameters to be embedded in the template file of the execution environment definition file (execution-environment.yml) registered from :menuselection:`Ansible Common --> Execution Environment Definition Template List`.
      | For details, refer to ":ref:`ansible_common_environment_definition_make`".
      | Note that when ITA is installed, the :menuselection:`parameter sheet "Execution Environment Parameter Definition"`, in which the parameters to be embedded in the execution environment definition template file (execution-environment.yml) are registered, is registered.

   #. | **Register the execution environment list (perform as needed)**
      | Register the link between the template file of the execution environment definition file (execution-environment.yml) registered in :menuselection:`Ansible Common --> Execution Environment Definition Template List` and the :menuselection:`parameter sheet "Execution Environment Parameter Definition"`.
      | For details, refer to ":ref:`ansible_execution_environment_list`".
      | Note that when ITA is installed, the link between the :menuselection:`parameter sheet "Execution Environment Parameter Definition"` and :menuselection:`Ansible Common --> Execution Environment Definition Template List` is registered.

   #. | **Register a Movement**
      | From :menuselection:`Ansible-LegacyRole --> Movement List`, register a Movement for the work.
      | For details, refer to ":ref:`ansible_legacyrole_movement_list`".

   #. | **Register a role package**
      | From :menuselection:`Ansible-LegacyRole --> Role Package List`, register the role package used for the work.
      | For details, refer to ":ref:`ansible_legacyrole_role_package_list`".

   #. | **Register global variables (perform as needed)**
      | From :menuselection:`Ansible Common --> Global Variable List` and :menuselection:`Ansible Common --> Global variable list (sensitiv)`, register the global variables used in the role package.
      | For details, refer to ":ref:`ansible_common_global_variable_list`" and ":ref:`ansible_common_global_variable_list_for_sensitiv`".

   #. | **Register template files (perform as needed)**
      | From :menuselection:`Ansible Common --> Template List`, register the template files and template embedded variables used in the role package.
      | For details, refer to ":ref:`ansible_common_template_list`".

   #. | **Register file materials (perform as needed)**
      | From :menuselection:`Ansible Common --> File List`, register the file materials and file embedded variables used in the role package.
      | For details, refer to ":ref:`ansible_common_file_list`".

   #. | **Register unmanaged variables (perform as needed)**
      | From :menuselection:`Ansible Common --> Not managed variable list`, register variables that were extracted from the materials subject to variable extraction but that you do not want displayed in :menuselection:`Movement name:Variable name` of :menuselection:`Ansible-LegacyRole --> Substitution Value Auto-Registration Settings`.
      | For details, refer to ":ref:`ansible_common_unmanaged_var_list`".

   #. | **Register the role package in the Movement**
      | From :menuselection:`Ansible-LegacyRole --> Movement role link`, register the role package to be included in the registered Movement.
      | For details, refer to ":ref:`ansible_legacyrole_movement_details`".

   #. | **Register the maximum number of repetitions of multi-level variables (perform as needed)**
      | From :menuselection:`Ansible-LegacyRole --> Nested variable list`, register the maximum number of repetitions of the arrays of member variables defined as arrays in multi-level variables.
      | For details, refer to ":ref:`ansible_legacyrole_nested_variable_list`".

   #. | **Create a parameter sheet**
      | From :menuselection:`Parameter sheet definition and creation`, create a parameter sheet for registering the data used to configure the target.
      | For details, refer to ":doc:`../create_param/menu_creation`".

   #. | **Register data in the parameter sheet**
      | Register the data used to configure the target in the parameter sheet created in the previous step.
      | For details, refer to ":doc:`../create_param/menu_creation`".

   #. | **Substitution value auto-registration settings**
      | From :menuselection:`Ansible-LegacyRole --> Substitution Value Auto-Registration Settings`, link the setting values of the items per operation and host registered in the parameter sheet with the variables of the Movement.
      | For details, refer to ":ref:`ansible_legacyrole_substitution_value_auto_registration_setting`".

   #. | **Execute**
      | From :menuselection:`Ansible-LegacyRole --> Execution`, select a Movement and an operation, and execute the work.
      | For details, refer to ":ref:`ansible_legacyrole_execution`".

   #. | **Check the execution status**
      | From :menuselection:`Ansible-LegacyRole --> Check operation status`, you can view the status of the executed work in real time. You can also perform an emergency stop of the work and monitor the execution log and error log.
      | For details, refer to ":ref:`ansible_legacyrole_check_operation_status`".

   #. | **Check the execution history**
      | From :menuselection:`Ansible-LegacyRole --> Execution List`, a list of executed work is displayed and you can check the history.
      | For details, refer to ":ref:`ansible_legacyrole_execution_list`".


Ansible-LegacyRole Menu Operation Instructions
==============================================

| This chapter describes the menus used by Ansible-LegacyRole.


Basic Console
-------------

| For operations of the Basic Console, refer to ":doc:`../it_automation_base/basic_console`".


Ansible Common
--------------

| For operations of Ansible Common, refer to ":doc:`./ansible_common`".


Ansible-LegacyRole
------------------

| This section describes the operations of Ansible-LegacyRole.

.. _ansible_legacyrole_movement_list:

Movement List
~~~~~~~~~~~~~

#. | Maintain (view/register/update/discard) Movement information.

   .. figure:: /images/ja/ansible-legacyrole/movement_list/movement_list_v2_5.png
      :width: 800px
      :alt: Submenu screen (Movement List)

      Submenu screen (Movement List)

#. | Register Movement information with the :guilabel:`Register` button.

   .. figure:: /images/ja/ansible-legacyrole/movement_list/registration_movement_list_v2_5.gif
      :width: 800px
      :alt: Registration screen (Movement List)

      Registration screen (Movement List)


#. | The items on the registration screen are as follows.

   .. table:: Registration screen item list (Movement List)
      :widths: 10 15 15 60 10 10 20
      :align: left

      +---------------------------------------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      | Item                                  | Description                                                                       | Required  | Input method | Constraints                                           |
      +=======================================+===================================================================================+===========+==============+=======================================================+
      | MovementID                            | A 36-character string that is automatically numbered at registration is           | －        | Auto-input   | －                                                    |
      |                                       | displayed.                                                                        |           |              |                                                       |
      +---------------------------------------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      | Movement name                         | Enter the name of the Movement.                                                   | ○         | Manual input | Maximum length 255 bytes                              |
      +---------------------------------------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      | Delay timer                           | Enter a period (1 or more, in minutes) if you want the :menuselection:`Status` in | －        | Manual input | 0 to 2,147,483,647                                    |
      |                                       | :menuselection:`Ansible-LegacyRole --> Check operation status` to show a warning  |           |              |                                                       |
      |                                       | of "Running (delayed)" when the execution of the Movement is delayed beyond the   |           |              |                                                       |
      |                                       | specified period.                                                                 |           |              |                                                       |
      |                                       |                                                                                   |           |              |                                                       |
      |                                       | If left blank, no warning is displayed.                                           |           |              |                                                       |
      +-------------+-------------------------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      | Ansible     | Host specific format    | Select "Host name" if you want to specify hosts that are not represented by IP    | ○         | List         | As described in the Description column.               |
      | Dedicated   |                         | addresses.                                                                        |           | selection    |                                                       |
      | information |                         |                                                                                   |           |              |                                                       |
      |             +-------------------------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      |             | WinRM connection        | Select "True" if the target is Windows Server.                                    | －        | List         | As described in the Description column.               |
      |             |                         |                                                                                   |           | selection    |                                                       |
      |             +-------------------------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      |             | Header section (Note 1) | Edit the sections from the beginning of the parent Playbook automatically         | －        | Manual input | Maximum length 4000 bytes                             |
      |             |                         | generated by ITA up to the tasks section.                                         |           |              |                                                       |
      |             |                         |                                                                                   |           |              |                                                       |
      |             |                         | If left blank, the following is applied.                                          |           |              |                                                       |
      |             |                         |                                                                                   |           |              |                                                       |
      |             |                         | .. code-block:: yaml                                                              |           |              |                                                       |
      |             |                         |                                                                                   |           |              |                                                       |
      |             |                         |    - hosts: all                                                                   |           |              |                                                       |
      |             |                         |      remote_user: "{{ __loginuser__ }}"                                           |           |              |                                                       |
      |             |                         |      gather_facts: no                                                             |           |              |                                                       |
      |             |                         |      become: yes                                                                  |           |              |                                                       |
      |             |                         |      # become: yes is not applied for winrm connections.                          |           |              |                                                       |
      |             |                         |                                                                                   |           |              |                                                       |
      |             |                         | Each parameter value can also be written as a variable.                           |           |              |                                                       |
      |             |                         |                                                                                   |           |              |                                                       |
      |             |                         | .. code-block:: yaml                                                              |           |              |                                                       |
      |             |                         |                                                                                   |           |              |                                                       |
      |             |                         |     become_user: '{{△vvv△}}'                                                      |           |              |                                                       |
      |             |                         |                                                                                   |           |              |                                                       |
      |             |                         |     △: half-width space                                                           |           |              |                                                       |
      |             |                         |     ': Always enclose in single or double quotation marks.                        |           |              |                                                       |
      |             |                         |                                                                                   |           |              |                                                       |
      |             |                         | For details on writing parameter values as variables, refer to                    |           |              |                                                       |
      |             |                         | ":ref:`ansible_common_option_var_listup`".                                        |           |              |                                                       |
      |             |                         |                                                                                   |           |              |                                                       |
      |             |                         | The specific values of variables are registered from                              |           |              |                                                       |
      |             |                         | :menuselection:`Ansible-LegacyRole -->  Substitution Value Auto-Registration      |           |              |                                                       |
      |             |                         | Settings`.                                                                        |           |              |                                                       |
      |             +-------------------------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      |             | Option parameters       | Enter option parameters specific to the Movement.                                 | －        | Manual input | Maximum length 4000 bytes                             |
      |             |                         |                                                                                   |           |              |                                                       |
      |             |                         | For details on option parameters, refer to                                        |           |              |                                                       |
      |             |                         | ":ref:`ansible_common_option_parameter_list`".                                    |           |              |                                                       |
      |             |                         |                                                                                   |           |              |                                                       |
      |             |                         | + | If the :menuselection:`Execution engine` in                                   |           |              |                                                       |
      |             |                         |     :menuselection:`Ansible Common --> Interface Information`                     |           |              |                                                       |
      |             |                         |     is "Ansible Core" or "Ansible Execution Agent"                                |           |              |                                                       |
      |             |                         |   | Enter the option parameters of the ansible-playbook command.                  |           |              |                                                       |
      |             |                         |                                                                                   |           |              |                                                       |
      |             |                         | + | If the :menuselection:`Execution engine` in                                   |           |              |                                                       |
      |             |                         |     :menuselection:`Ansible Common --> Interface Information`                     |           |              |                                                       |
      |             |                         |     is "Ansible Automation Controller" or                                         |           |              |                                                       |
      |             |                         |     "Ansible Automation Platform(Cloud)"                                          |           |              |                                                       |
      |             |                         |                                                                                   |           |              |                                                       |
      |             |                         |   | Enter the parameters of the job template.                                     |           |              |                                                       |
      |             |                         |   | For details on job templates, refer to the User Guide in the                  |           |              |                                                       |
      |             |                         |     official Ansible Automation Controller manual.                                |           |              |                                                       |
      |             |                         |                                                                                   |           |              |                                                       |
      |             |                         | Option parameters common to all Movements are entered in :menuselection:`Option   |           |              |                                                       |
      |             |                         | parameters` in :menuselection:`Ansible Common --> Interface Information`.         |           |              |                                                       |
      |             +-------------------------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      |             | ansible.cfg             | Upload the ansible.cfg used at execution.                                         | －        | File         | Maximum size 100 MB                                   |
      |             |                         |                                                                                   |           | selection    |                                                       |
      |             |                         | If not uploaded, the default is used.                                             |           |              |                                                       |
      |             +-------------+-----------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      |             | Ansible     | Execution | The :menuselection:`Execution environment name` registered in                     | －        | List         | As described in the Description column.               |
      |             | Execution   | Environ\  | :menuselection:`Ansible Common --> Execution Environment Definition` is           |           | selection    |                                                       |
      |             | Agent Usage | ment      | displayed. Select the execution environment name that is linked to the template   |           |              |                                                       |
      |             | Info        |           | file used when building an execution environment (container) with ansible-builder |           |              |                                                       |
      |             |             |           | in Ansible Execution Agent and to the parameter sheet "Execution Environment      |           |              |                                                       |
      |             |             |           | Parameter Definition".                                                            |           |              |                                                       |
      |             |             |           | Required if "Ansible Execution Agent" is selected for :menuselection:`Execution   |           |              |                                                       |
      |             |             |           | engine` in :menuselection:`Ansible Common --> Interface Information`.             |           |              |                                                       |
      |             +             +-----------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      |             |             | ansible-\ | Enter the ansible-builder parameters used when building an execution environment  | －        | Manual input | Maximum length 4000 bytes                             |
      |             |             | builder   | with ansible-builder in Ansible Execution Agent.                                  |           |              |                                                       |
      |             |             | parame\   | For details, refer to the ansible-builder manual.                                 |           |              |                                                       |
      |             |             | ters      |                                                                                   |           |              |                                                       |
      |             +-------------+-----------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      |             | Ansible     | Execution | The execution environments built in Ansible Automation Controller are displayed.  | －        | List         | As described in the Description column.               |
      |             | Automation  | Environ\  | Select the execution environment to use.                                          |           | selection    |                                                       |
      |             | Controller  | ment      | If not selected, the default execution environment configured in Ansible          |           |              |                                                       |
      |             | Usage Info  | (Note 2)  | Automation Controller is used.                                                    |           |              |                                                       |
      +-------------+-------------+-----------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      | Remarks                               | Free-form field.                                                                  | －        | Manual input | Maximum length 4000 bytes                             |
      +---------------------------------------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+


   .. tip:: | Note 1: When "become: yes" is set in the header section
       | The following setting is required on the target.
       | Set the sudo privilege of the login user in :file:`/etc/sudoers` with NOPASSWD.
       |
       | 　　　**Demo_user ALL=(ALL) NOPASSWD:ALL**

   .. tip:: | Note 2: Select from the data obtained by ":ref:`ansible_common_aac_sync`".

   .. warning:: | If "True" is selected for :menuselection:`WinRM connection`, all connected hosts are regarded as Windows Server.




.. _ansible_legacyrole_role_package_list:

Role Package List
~~~~~~~~~~~~~~~~~

#. | Maintain (view/register/update/discard) role package files (zip) created by users.
   | Register the role package file as a zip archive of the directory at the level containing "roles". For the role package directory structure and other details, refer to ":ref:`ansible_legacyrole_write_role_package_ansible_legacy_role`".

   .. figure:: /images/ja/ansible-legacyrole/role_packeage_management/role_package_list_v2-8.png
      :width: 800px
      :alt: Submenu screen (Role Package List)

      Submenu screen (Role Package List)

#. | Register a role package with the :guilabel:`Register` button.

   .. figure:: /images/ja/ansible-legacyrole/role_packeage_management/registration_role_package_list_v2-8.gif
      :width: 800px
      :alt: Registration screen (Role Package List)

      Registration screen (Role Package List)


#. | The items on the registration screen are as follows.

   .. table:: Registration screen item list (Role Package List)
      :align: left

      +-----------------------------------+-------------------------------------------------------------------------------------+-----------+--------------+------------------------+
      | Item                              | Description                                                                         | Required  | Input method | Constraints            |
      +===================================+=====================================================================================+===========+==============+========================+
      | Item No.                          | A 36-character string that is automatically numbered at registration is displayed.  | －        | Auto-input   | －                     |
      +-----------------------------------+-------------------------------------------------------------------------------------+-----------+--------------+------------------------+
      | Role package name                 | Enter the name of the role package managed by ITA.                                  | ○         | Manual input | Maximum length 255     |
      |                                   |                                                                                     |           |              | bytes                  |
      +-----------------------------------+-------------------------------------------------------------------------------------+-----------+--------------+------------------------+
      | Role package file                 | Upload the created role package file (zip format).                                  | ○         | File         | Maximum size 100 MB    |
      |                                   |                                                                                     |           | selection    |                        |
      |                                   | Create the Playbook files included in the role package file to be uploaded with     |           |              |                        |
      |                                   | UTF-8 character encoding without BOM.                                               |           |              |                        |
      +------------+----------------------+-------------------------------------------------------------------------------------+-----------+--------------+------------------------+
      | Target     | Linux                | Select "＊" if the Playbook can be used on Linux.                                   | －        | List         | As described in the    |
      |            |                      |                                                                                     |           | selection    | Description column.    |
      |            |                      | Execution is not affected even if it is not selected.                               |           |              |                        |
      |            +----------------------+-------------------------------------------------------------------------------------+-----------+--------------+------------------------+
      |            | Windows              | Select "＊" if the Playbook can be used on Windows.                                 | －        | List         | As described in the    |
      |            |                      |                                                                                     |           | selection    | Description column.    |
      |            |                      | Execution is not affected even if it is not selected.                               |           |              |                        |
      |            +----------------------+-------------------------------------------------------------------------------------+-----------+--------------+------------------------+
      |            | Other                | If the Playbook can be used for purposes other than Linux and Windows, enter the    | －        | Manual input | Maximum length 4000    |
      |            |                      | purpose of the Playbook.                                                            |           |              | bytes                  |
      +------------+----------------------+-------------------------------------------------------------------------------------+-----------+--------------+------------------------+
      | Pyhon necessary                   | Select "＊" if Python is required on the target device.                             | －        | List         | As described in the    |
      |                                   |                                                                                     |           | selection    | Description column.    |
      |                                   | Execution is not affected even if it is not selected.                               |           |              |                        |
      +-----------------------------------+-------------------------------------------------------------------------------------+-----------+--------------+------------------------+
      | Description                       | Enter a description of the Playbook.                                                | －        | Manual input | Maximum length 4000    |
      |                                   |                                                                                     |           |              | bytes                  |
      +-----------------------------------+-------------------------------------------------------------------------------------+-----------+--------------+------------------------+
      | Description (en)                  | Enter a description of the Playbook in English.                                     | －        | Manual input | Maximum length 4000    |
      |                                   |                                                                                     |           |              | bytes                  |
      +-----------------------------------+-------------------------------------------------------------------------------------+-----------+--------------+------------------------+
      | Remarks                           | Free-form field.                                                                    | －        | Manual input | Maximum length 4000    |
      |                                   |                                                                                     |           |              | bytes                  |
      +-----------------------------------+-------------------------------------------------------------------------------------+-----------+--------------+------------------------+


.. warning:: | **Timing of extracting variables defined in a role package**
   | Variables defined in a role package are extracted by internal processing. For the extracted variables, specific values can be registered in ":ref:`ansible_legacyrole_substitution_value_auto_registration_setting`".
   | The extraction is not performed in real time, so it **may take time** before the variables can be handled in ":ref:`ansible_legacyrole_substitution_value_auto_registration_setting`".

.. warning:: | Unique management of variable names per Movement
   | In Ansible-LegacyRole, the variable names extracted from the materials subject to variable extraction are managed uniquely per Movement.
   | If the same variable name is used across roles within the same role package and the variable structures differ, registration in :menuselection:`Ansible-LegacyRole --> Role Package List` results in an error.
   | Specifically, using the same variable name results in a registration error if a normal variable and a multi-level variable are mixed, or if the multi-level structures of multi-level variables differ.
   | Note that if the role packages differ, registration is possible even in the above cases.
   |
   | Specific examples are as follows.

   | e.g.)

   .. table:: Specific examples
      :align: left

      +--------------+------------------------+--------------+--------------------------------------------------------------------------+-----------+------------------------------------------------------------------+
      | No.          | Role package           | Role         | defaults/main.yml                                                        | Works     | Pattern                                                          |
      +==============+========================+==============+==========================================================================+===========+==================================================================+
      | 1            | package_A              | role1        | | VAR_SAMPLE:                                                            | ○         | | - The variable names are the same                              |
      |              |                        |              |                                                                          |           | | - The definitions of the member variables of the multi-level   |
      |              |                        |              | |  - { VAR_001: "aaaa" , \VAR_002:\ "bbbb" }                             |           |   variable are the same                                          |
      |              |                        |              |                                                                          |           | | - The order in which the member variables are written differs  |
      |              |                        +--------------+--------------------------------------------------------------------------+           |                                                                  |
      |              |                        | role2        | | VAR_SAMPLE:                                                            |           |                                                                  |
      |              |                        |              |                                                                          |           |                                                                  |
      |              |                        |              | |  - { VAR_002: "bbbb" , \VAR_001:\ "aaaa" }                             |           |                                                                  |
      +--------------+------------------------+--------------+--------------------------------------------------------------------------+-----------+------------------------------------------------------------------+
      | 2            | package_A              | role1        | | VAR_SAMPLE:                                                            | ×         | | - The variable names are the same                              |
      |              |                        |              |                                                                          |           | | - The definitions of the member variables of the multi-level   |
      |              |                        |              | |  - { VAR_001: "aaaa" , \VAR_002:\ "bbbb" }                             |           |   variable differ                                                |
      |              |                        +--------------+--------------------------------------------------------------------------+           |                                                                  |
      |              |                        | role2        | | VAR_SAMPLE:                                                            |           |                                                                  |
      |              |                        |              |                                                                          |           |                                                                  |
      |              |                        |              | |  - { VAR_003: "aaaa" , \VAR_004:\ "bbbb" }                             |           |                                                                  |
      +--------------+------------------------+--------------+--------------------------------------------------------------------------+-----------+------------------------------------------------------------------+
      | 3            | package_A              | role1        | | VAR_SAMPLE:                                                            | ×         | | - The variable names are the same                              |
      |              |                        |              |                                                                          |           | | - Normal variables and multi-level variables are mixed         |
      |              |                        |              | |  - { VAR_001: "aaaa" , \VAR_002:\ "bbbb" }                             |           |                                                                  |
      |              |                        +--------------+--------------------------------------------------------------------------+           |                                                                  |
      |              |                        | role2        | | VAR_SAMPLE: aaaa                                                       |           |                                                                  |
      +--------------+------------------------+--------------+--------------------------------------------------------------------------+-----------+------------------------------------------------------------------+


.. _ansible_legacyrole_movement_details:

Movement role link
~~~~~~~~~~~~~~~~~~

#. | Maintain (view/register/update/discard) the role packages included in a Movement.

   .. figure:: /images/ja/ansible-legacyrole/movement_role/movement_role.png
      :width: 800px
      :alt: Submenu screen (Movement role link)

      Submenu screen (Movement role link)

#. | Register the role package included in a Movement with the :guilabel:`Register` button.

   .. figure:: /images/ja/ansible-legacyrole/movement_role/registration_movement_role.gif
      :width: 800px
      :alt: Registration screen (Movement role link)

      Registration screen (Movement role link)

#. | The items on the registration screen are as follows.

   .. list-table:: Registration screen item list (Movement role link)
      :widths: 30 120 30 30 30
      :header-rows: 1
      :align: left

      * - Item
        - Description
        - Required
        - Input method
        - Constraints
      * - Item No.
        - | A 36-character string that is automatically numbered at registration is displayed.
        - －
        - Auto-input
        - －
      * - Movement
        - | The :menuselection:`Movement name` registered in :menuselection:`Ansible-LegacyRole --> Movement List` is displayed.
          | Select a Movement.
        - ○
        - List selection
        - －
      * - Role package name:Role name
        - | The role names included in the :menuselection:`role package file (ZIP format)` registered in :menuselection:`Ansible-LegacyRole --> Role Package List` are displayed.
          | Select the role of the role package to be included in the Movement.
          | Multiple role packages cannot be registered for the same Movement.
        - ○
        - List selection
        - －
      * - Include order
        - | Enter the execution order (1 or more) of the role.
          | The roles are executed in the entered include order (ascending).
        - ○
        - Manual input
        - 1 to 2,147,483,647
      * - Remarks
        - Free-form field.
        - －
        - Manual input
        - Maximum length 4000 bytes


.. _ansible_legacyrole_nested_variable_list:

Nested variable list
~~~~~~~~~~~~~~~~~~~~

#. | Maintain (view/update) the maximum number of repetitions of the arrays of member variables for which repeated arrays are defined, among the multi-level variables defined in the :menuselection:`role package file (ZIP format)` registered in :menuselection:`Ansible-LegacyRole --> Role Package List`.
   | For how to use it, refer to ":ref:`ansible_legacyrole_substitution_value_auto_registration_setting`".

   .. figure:: /images/ja/ansible-legacyrole/variable_nest_management/nested_variable_list.png
      :width: 800px
      :alt: Submenu screen (Nested variable list)

      Submenu screen (Nested variable list)

#. | Update the maximum number of repetitions with the :guilabel:`Edit` button.

   .. figure:: /images/ja/ansible-legacyrole/variable_nest_management/registration_nested_variable_list.gif
      :width: 800px
      :alt: Registration screen (Nested variable list)

      Registration screen (Nested variable list)

#. | The items on the registration screen are as follows.

   .. list-table:: Registration screen item list (Nested variable list)
      :widths: 30 120 30 30 30
      :header-rows: 1
      :align: left

      * - Item
        - Description
        - Required
        - Input method
        - Constraints
      * - Item No.
        - | A 36-character string that is automatically numbered at registration is displayed.
        - －
        - Auto-input
        - －
      * - Maximum iteration count
        - | Enter the maximum number of repetitions of the array in the range of 1 to 1,024.
          | The upper limit of the maximum number of repetitions can be changed within the range of 1 to 1024 with the setting value of the identification ID "MAXIMUM_ITERATION_ANSIBLE-LEGACYROLE" in "Management Console - :ref:`system_setting`".
        - ○
        - Manual input
        - Input value 1 to 1,024 (varies depending on the setting value in ":ref:`system_setting`")
      * - Remarks
        - Free-form field.
        - －
        - Manual input
        - Maximum length 4000 bytes


.. warning:: | **Timing of initial registration and updating of the number of repetitions**
   | By internal processing, the number of repetitions of member variables defined in the repeated arrays of multi-level variables defined in the role package is initially registered. After the initial registration, you can update the number of repetitions in the Nested variable list.
   | Note that the initial registration and the updating of the number of repetitions are not performed in real time, so it **may take time** before the variables can be handled in ":ref:`ansible_legacyrole_substitution_value_auto_registration_setting`".


.. _ansible_legacyrole_substitution_value_auto_registration_setting:

Substitution Value Auto-Registration Settings
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#. | Manage (view/register/update/discard) the links between the setting values of parameter sheet items and Movement variables.
   | The registered information is reflected in :menuselection:`Ansible-LegacyRole --> Substitution Value List` and :menuselection:`Ansible-LegacyRole --> Target Hosts` when execution is performed.

   .. figure:: /images/ja/ansible-legacyrole/substitution_value_automatic_setting/substitution_value_auto_registration_setting_role.png
      :width: 800px
      :alt: Submenu screen (Substitution Value Auto-Registration Settings)

      Submenu screen (Substitution Value Auto-Registration Settings)

#. | Register the link between the setting value of a parameter sheet item and a Movement variable with the :guilabel:`Register` button.

   .. figure:: /images/ja/ansible-legacyrole/substitution_value_automatic_setting/registration_substitution_value_auto_registration_setting_role.gif
      :width: 800px
      :alt: Registration screen (Substitution Value Auto-Registration Settings)

      Registration screen (Substitution Value Auto-Registration Settings)


#. | The items on the registration screen are as follows.


   .. table:: Registration screen item list (Substitution Value Auto-Registration Settings)
      :align: left

      +-----------------------------------+--------------------------------------------------------------------+----------------------------------------------+--------------+-----------------------------+
      | Item                              | Description                                                        | Required                                     | Input method | Constraints                 |
      +=================+=================+====================================================================+==============================================+==============+=============================+
      | Item No.                          | A 36-character string that is automatically numbered at            | －                                           | Auto-input   | －                          |
      |                                   | registration is displayed.                                         |                                              |              |                             |
      +-----------------+-----------------+--------------------------------------------------------------------+----------------------------------------------+--------------+-----------------------------+
      | Parameter Sheet | Menu            | The items of parameter sheets are displayed.                       | ○                                            | List         | As described in the         |
      | (From)          | Group:Menu:Item |                                                                    |                                              | selection    | Description column.         |
      |                 |                 | Select the target item.                                            |                                              |              |                             |
      |                 |                 |                                                                    |                                              |              |                             |
      |                 |                 | The parameter sheets that can be selected are the items of         |                                              |              |                             |
      |                 |                 | parameter sheets created by selecting                              |                                              |              |                             |
      |                 |                 | Parameter Sheet(Host/Operation) in                                 |                                              |              |                             |
      |                 |                 | :menuselection:`Parameter Sheet Creation -->                       |                                              |              |                             |
      |                 |                 | Parameter sheet definition and creation --> Target to create`.     |                                              |              |                             |
      |                 +-----------------+--------------------------------------------------------------------+----------------------------------------------+--------------+-----------------------------+
      |                 | Substitution    | If the parameter sheet is a bundle, enter the                      | :ref:`Note 1                                 | Manual input | 1 to 2,147,483,647          |
      |                 | order           | :menuselection:`Substitution order` registered in the parameter    | <ansible_legacyrole_parashi_substitution>`   |              |                             |
      |                 |                 | sheet.                                                             |                                              |              |                             |
      +-----------------+-----------------+--------------------------------------------------------------------+----------------------------------------------+--------------+-----------------------------+
      | Registration method               | Select what to set as the specific value of the variable selected  | ○                                            | List         | As described in the         |
      |                                   | in :menuselection:`IaC Variable (To)`.                             |                                              | selection    | Description column.         |
      |                                   |                                                                    |                                              |              |                             |
      |                                   | + | Value type                                                     |                                              |              |                             |
      |                                   |   | The setting value of the item becomes the specific value of    |                                              |              |                             |
      |                                   |     the variable selected in :menuselection:`IaC Variable (To)`.   |                                              |              |                             |
      |                                   |                                                                    |                                              |              |                             |
      |                                   | + | Key type                                                       |                                              |              |                             |
      |                                   |   | The name of the item becomes the specific value of the         |                                              |              |                             |
      |                                   |     variable selected in :menuselection:`IaC Variable (To)`.       |                                              |              |                             |
      +-----------------------------------+--------------------------------------------------------------------+----------------------------------------------+--------------+-----------------------------+
      | Movement name                     | The :menuselection:`Movement name` registered in                   | ○                                            | List         | As described in the         |
      |                                   | :menuselection:`Ansible-LegacyRole --> Movement List` is           |                                              | selection    | Description column.         |
      |                                   | displayed.                                                         |                                              |              |                             |
      |                                   |                                                                    |                                              |              |                             |
      |                                   | Select a Movement.                                                 |                                              |              |                             |
      +-----------------+-----------------+--------------------------------------------------------------------+----------------------------------------------+--------------+-----------------------------+
      | IaC Variable    | Movement        | The variables used in the materials registered in                  | ○                                            | List         | As described in the         |
      | (To)            | name:Variable   | :menuselection:`Ansible-LegacyRole --> Movement role link` are     |                                              | selection    | Description column.         |
      |                 | name            | displayed.                                                         |                                              |              |                             |
      |                 |                 |                                                                    |                                              |              |                             |
      |                 |                 | Select the variable to which you want to link the specific value   |                                              |              |                             |
      |                 |                 | of the item selected in :menuselection:`Parameter Sheet (From)`.   |                                              |              |                             |
      |                 +-----------------+--------------------------------------------------------------------+----------------------------------------------+--------------+-----------------------------+
      |                 | Movement        | If a multi-level variable is selected in :menuselection:`Movement  | :ref:`Note 2 <ansible_legacyrole_member>`    | List         | As described in the         |
      |                 | name:Variable   | name:Variable name`, the member variables of the multi-level       |                                              | selection    | Description column.         |
      |                 | name:Member     | variable are displayed.                                            |                                              |              |                             |
      |                 | variable        |                                                                    |                                              |              |                             |
      |                 |                 | Select a member variable.                                          |                                              |              |                             |
      |                 +-----------------+--------------------------------------------------------------------+----------------------------------------------+--------------+-----------------------------+
      |                 | Substitution    | Required if the variable can have multiple specific values.        | :ref:`Note 3                                 | Manual input | 1 to 2,147,483,647          |
      |                 | order           |                                                                    | <ansible_legacyrole_substitution>`           |              |                             |
      |                 |                 | Enter the substitution order (1 or more) of the specific values.   |                                              |              |                             |
      |                 |                 | They are substituted in ascending order of the entered values.     |                                              |              |                             |
      |                 |                 | Enter a substitution order (1 or more) even if there are no        |                                              |              |                             |
      |                 |                 | multiple specific values.                                          |                                              |              |                             |
      +-----------------+-----------------+--------------------------------------------------------------------+----------------------------------------------+--------------+-----------------------------+
      | NULL linkage                      | Select whether to register a NULL (blank) value in                 | －                                           | List         | As described in the         |
      |                                   | :menuselection:`Ansible-LegacyRole --> Substitution Value List`    |                                              | selection    | Description column.         |
      |                                   | when the specific value in the parameter sheet is NULL (blank).    |                                              |              |                             |
      |                                   |                                                                    |                                              |              |                             |
      |                                   | + | True                                                           |                                              |              |                             |
      |                                   |   | Registered in :menuselection:`Ansible-LegacyRole -->           |                                              |              |                             |
      |                                   |     Substitution Value List` regardless of the value in the        |                                              |              |                             |
      |                                   |     parameter sheet.                                               |                                              |              |                             |
      |                                   |                                                                    |                                              |              |                             |
      |                                   | + | False                                                          |                                              |              |                             |
      |                                   |   | Registered in :menuselection:`Ansible-LegacyRole -->           |                                              |              |                             |
      |                                   |     Substitution Value List` only if a value is entered in the     |                                              |              |                             |
      |                                   |     parameter sheet.                                               |                                              |              |                             |
      |                                   |                                                                    |                                              |              |                             |
      |                                   | If not selected, the value of :menuselection:`NULL linkage` in     |                                              |              |                             |
      |                                   | :menuselection:`Ansible Common --> Interface Information` is       |                                              |              |                             |
      |                                   | applied.                                                           |                                              |              |                             |
      +-----------------------------------+--------------------------------------------------------------------+----------------------------------------------+--------------+-----------------------------+
      | Remarks                           | Free-form field.                                                   | －                                           | Manual input | Maximum length 4000 bytes   |
      +-----------------------------------+--------------------------------------------------------------------+----------------------------------------------+--------------+-----------------------------+

.. _ansible_legacyrole_parashi_substitution:

.. tip:: | Note 1: Required only when using a parameter sheet (bundle)
   | When linking an item with repeat settings in a parameter sheet (bundle) to a Movement variable, you must enter the substitution order of Parameter Sheet (From) in :menuselection:`Ansible-LegacyRole --> Substitution Value Auto-Registration Settings`.
   | The relationship between a parameter sheet (bundle) and the substitution value auto-registration settings is shown in the following figure.

   .. figure:: /images/ja/diagram/parameter.png
      :width: 600px
      :alt: How to register substitution value auto-registration settings when using a parameter sheet (bundle)


.. _ansible_legacyrole_member:

.. tip:: | Note 2: Required only when the selected variable is a multi-level variable
   | Selecting a member variable is required only for multi-level variables. The variables displayed as member variables are only those that require a specific value.
   | Member variable names are displayed by connecting the variables of each level with ".".
   | For repeated arrays, the repetition positions (0 or more) are connected with "[ ]". The number of repetitions of an array is set in :menuselection:`Ansible-LegacyRole --> Nested variable list`.
   |
   | e.g.) Checking the member variables that can be selected in the substitution value auto-registration settings, and the member variables that can be selected after updating the maximum number of repetitions in the Nested variable list

   #. | Define variables in the variable definition file (defaults/main.yml) of the role package as shown below, and register the role package in :menuselection:`Ansible-LegacyRole --> Role Package List`.
      | **Contents of the variable definition file**

      .. code-block:: yaml

         VAR_aaaa:
           - name: alice
             object: obj1
             directory:
               - craete_dir: /dir
             password:
               - craete_pass:
                 sample:
                   - sample_pass: pass1
               - craete_pass:
                 sample:
                   - sample_pass: pass2
             user:
               root:
                 - craete_users:
                   prod:
                     - prod_user: user1
                   dev:
                     - dev_user: user2


   #. | When the role package is registered with the variables defined as in step 1, the following is registered in :menuselection:`Ansible-LegacyRole --> Nested variable list`, and the following member variables can be selected by default in :menuselection:`Ansible-LegacyRole --> Substitution Value Auto-Registration Settings`.

      .. list-table:: Contents registered in the Nested variable list
         :widths: 40 30 30
         :header-rows: 1
         :align: left

         * - Variable name
           - Member variable name
           - Maximum iteration count
         * - VAR_aaaa
           - 0
           - 1
         * - VAR_aaaa
           - 0.directory
           - 1
         * - VAR_aaaa
           - 0.password
           - 1
         * - VAR_aaaa
           - 0.password.sample
           - 1
         * - VAR_aaaa
           - 0.user.root
           - 1
         * - VAR_aaaa
           - 0.user.root.dev
           - 1
         * - VAR_aaaa
           - 0.user.root.prod
           - 1

      .. list-table:: Member variables that can be selected in the substitution value auto-registration settings
         :widths: 40 50
         :header-rows: 1
         :align: left

         * - Variable name
           - Member variable name
         * - VAR_aaaa
           - [0].directory[0].create_dir
         * - VAR_aaaa
           - [0].name
         * - VAR_aaaa
           - [0].object
         * - VAR_aaaa
           - [0].password[0].create_pass
         * - VAR_aaaa
           - [0].password[0].sample[0].sample_pass
         * - VAR_aaaa
           - [0].user.root[0].create_users
         * - VAR_aaaa
           - [0].user.root[0].dev[0].dev_user
         * - VAR_aaaa
           - [0].user.root[0].prod[0].prod_user


   #. | In :menuselection:`Ansible-LegacyRole --> Nested variable list`, update the maximum number of repetitions of the member variable "0.user.root.prod" from the initial value "1" to "3".

      .. list-table:: Update contents of the Nested variable list
         :widths: 40 30 30
         :header-rows: 1
         :align: left

         * - Variable name
           - Member variable name
           - Maximum iteration count
         * - VAR_aaaa
           - 0.user.root.prod
           - 3


   #. | When the member variable is updated as in step 3, the member variables that can be selected in :menuselection:`Ansible-LegacyRole --> Substitution Value Auto-Registration Settings` are also updated as follows.
      | (The member variables [0].user.root[0].prod[1].prod_user and [0].user.root[0].prod[2].prod_user have been added to the pull-down.)

      .. list-table:: Member variables that can be selected in the substitution value auto-registration settings
         :widths: 40 50
         :header-rows: 1
         :align: left

         * - Variable name
           - Member variable name
         * - VAR_aaaa
           - [0].directory[0].create_dir
         * - VAR_aaaa
           - [0].name
         * - VAR_aaaa
           - [0].object
         * - VAR_aaaa
           - [0].password[0].create_pass
         * - VAR_aaaa
           - [0].password[0].sample[0].sample_pass
         * - VAR_aaaa
           - [0].user.root[0].create_users
         * - VAR_aaaa
           - [0].user.root[0].dev[0].dev_user
         * - VAR_aaaa
           - [0].user.root[0].prod[0].prod_user
         * - VAR_aaaa
           - [0].user.root[0].prod[1].prod_user
         * - VAR_aaaa
           - [0].user.root[0].prod[2].prod_user



.. _ansible_legacyrole_substitution:

.. tip:: | Note 3: Required only when the selected variable can have multiple specific values
   | The substitution orders for a particular variable with multiple specific values do not need to be consecutive.
   | If they are not consecutive, they are processed with the gaps closed.
   |
   | e.g.) When executing with substitution orders entered for variables with multiple specific values

   #. | Define variables in the variable definition file (defaults/main.yml) of the role package as shown below, and register the role package in :menuselection:`Ansible-LegacyRole --> Role Package List`.
      | **Contents of the variable definition file**

      .. code-block:: yaml

         VAR_substitutionA:
           - user-name
           - group-name
           - meta-name

         VAR_substitutionB:
           - login
           - authorized
           - space
           - cluster

   #. | In :menuselection:`Ansible-LegacyRole --> Substitution Value Auto-Registration Settings`, link the setting values of the items registered in the parameter sheet with the variables in the Role.

      .. table:: Contents registered in the parameter sheet
         :align: left

         +----------------+------------------------+----------+----------+----------+----------+
         | **Host name**  | **Operation name**     | **Parameter**                             |
         |                |                        +----------+----------+----------+----------+
         |                |                        | **Item1**| **Item2**| **Item3**| **Item4**|
         +================+========================+==========+==========+==========+==========+
         | test-host      | test-ope               | value1   | value2   | value3   | value4   |
         +----------------+------------------------+----------+----------+----------+----------+

      .. list-table:: Contents registered in the substitution value auto-registration settings
         :widths: 40 20 30 20
         :header-rows: 1
         :align: left

         * - Menu name
           - Item
           - Variable name
           - Substitution order
         * - sample-menu
           - Item1
           - VAR_substitutionA
           - 30
         * - sample-menu
           - Item2
           - VAR_substitutionA
           - 10
         * - sample-menu
           - Item3
           - VAR_substitutionA
           - 20
         * - sample-menu
           - Item1
           - VAR_substitutionB
           - 2
         * - sample-menu
           - Item2
           - VAR_substitutionB
           - 4
         * - sample-menu
           - Item3
           - VAR_substitutionB
           - 1
         * - sample-menu
           - Item4
           - VAR_substitutionB
           - 3

   #. | At execution, the variables registered in the substitution value auto-registration settings are output to the host variable file (host_vars/test-host) as follows.
      | **Contents output to the host variable file**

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
   | Only the variables registered in the substitution value auto-registration settings are output to the host variable file at execution.
   | The same applies to multi-level variables: only the member variables for which specific values are registered are output.
   |
   | e.g.) Checking the variables for which specific values are registered in the substitution value auto-registration settings and the variables output to the host variable file at execution

   #. | Define variables in the variable definition file (defaults/main.yml) of the role package as shown below, and register the role package in :menuselection:`Ansible-LegacyRole --> Role Package List`.
      | **Contents of the variable definition file**

      .. code-block:: yaml

         VAR_output:
           - name: alice
             group: root
             user:
               root:
                 - craete_users:
                   prod:
                     - prod_user: user1
                   dev:
                     - dev_user: user2

   #. | In :menuselection:`Ansible-LegacyRole --> Substitution Value Auto-Registration Settings`, link the setting values of the items registered in the parameter sheet with the variables in the Role.

      .. table:: Contents registered in the parameter sheet
         :align: left

         +----------------+------------------------+---------------------+
         | Host name      | Operation name         | Parameter           |
         |                |                        +----------+----------+
         |                |                        | Item1    | Item2    |
         +================+========================+==========+==========+
         | test-host      | test-ope               | value1   | value2   |
         +----------------+------------------------+----------+----------+

      .. list-table:: Contents registered in the substitution value auto-registration settings
         :widths: 30 15 30 50
         :header-rows: 1
         :align: left

         * - Menu name
           - Item
           - Variable name
           - Member variable name
         * - sample-menu
           - Item1
           - VAR_output
           - [0].name
         * - sample-menu
           - Item2
           - VAR_output
           - [0].user.root[0].dev[0].dev_user


   #. | At execution, the variables registered in the substitution value auto-registration settings are output to the host variable file (host_vars/test-host) as follows.
      | **Contents output to the host variable file**

      .. code-block:: yaml

         VAR_output:
           - name: value1
             user:
               root:
               - dev:
                 - dev_user: value2

.. _ansible_legacyrole_file_and_templete:

.. tip:: | **Example of linking a file embedded variable and a template embedded variable to Playbook variables**
   | e.g.) When a file embedded variable CPF_test and a template embedded variable TPF_sample are linked to Playbook variables in the substitution value auto-registration settings

   #. | Register as follows in :menuselection:`Ansible Common --> File List` / :menuselection:`Ansible Common --> Template List`.

      .. list-table:: Contents registered in the File List
         :widths: 50 40
         :header-rows: 1
         :align: left

         * - File embedded variable name
           - File material
         * - CPF_test
           - test_file.txt

      .. list-table:: Contents registered in the Template List
         :widths: 50 40
         :header-rows: 1
         :align: left

         * - Template embedded variable name
           - Template material
         * - TPF_sample
           - sample.tpl

   #. | In :menuselection:`Parameter sheet definition and creation`, create a parameter sheet that has "Ansible Common:File List:File embedded variable name" and "Ansible Common:Template List:Template embedded variable name" as items, and then register the file embedded variable and the template embedded variable as the setting values of the items in the parameter sheet.

      .. figure:: /images/ja/ansible_common/menu_definition_and_create/menu_create.png
         :width: 800px
         :alt: Parameter sheet definition and creation screen

         Parameter sheet definition and creation screen

      .. table:: Contents registered in the sample parameter sheet
         :align: left

         +----------------+------------------------+-----------------+---------------------+
         | **Host name**  | **Operation name**     | **Parameter**                         |
         |                |                        +-----------------+---------------------+
         |                |                        | **File List**   | **Template List**   |
         +================+========================+=================+=====================+
         | test-host      | test-ope               | CPF_test        | TPF_sample          |
         +----------------+------------------------+-----------------+---------------------+

   #. | In :menuselection:`Ansible-LegacyRole --> Substitution Value Auto-Registration Settings`, link the setting values of the items registered in the parameter sheet of step 2 with the Playbook variables, and execute from :menuselection:`Ansible-LegacyRole --> Execution`.

      .. list-table:: Contents registered in the substitution value auto-registration settings
         :widths: 50 30 30
         :header-rows: 1
         :align: left

         * - Menu name
           - Item
           - Variable name
         * - Sample parameter sheet
           - File List
           - VAR_filetest
         * - Sample parameter sheet
           - Template List
           - VAR_temptest

   #. | With the :guilabel:`Check Substitution Values` button in :menuselection:`Ansible-LegacyRole --> Check operation status`, you can confirm that '{{ CPF_test }}' and '{{ TPF_sample }}' are reflected in the specific values.

      .. figure:: /images/ja/ansible-legacyrole/assigned_value_management/general_operations_note.png
         :width: 800px
         :alt: Substitution Value List in Check operation status

         Substitution Value List in Check operation status

.. tip::
 For the items subject to linkage in the substitution value auto-registration settings, refer to :ref:`About the items subject to linkage in the substitution value auto-registration settings <About_linkage_target_items_for_substitution_value_auto-registration_setting>`.

.. _ansible_legacyrole_execution:

Execution
~~~~~~~~~

| Select the target Movement from the Movement List.
| Select the target operation from the Operation List.
| There are three execution types. Clicking the button for the execution type moves to :menuselection:`Ansible-LegacyRoleRole --> Check operation status`, where the execution is performed.

.. figure:: /images/ja/ansible-legacyrole/execution/execution_screen_v2_5.gif
   :width: 800px
   :alt: Execution screen

   Execution screen

| The execution types are described below.

#. | **Execute**
   | Clicking the :guilabel:`Execute` button performs the provisioning work on the target.

#. | **Dry run**
   | Clicking the :guilabel:`Dry run` button performs a dry run without actually performing the provisioning work on the target.
   | A dry run is executed with the --check parameter of the ansible-playbook command specified.

#. | **Check parameters**
   | Clicking the :guilabel:`Check parameters` button does not actually perform the provisioning work on the target. Instead, the information linked to the target operation and Movement, from the information registered in :menuselection:`Ansible-LegacyRoleRole --> Substitution Value Auto-Registration Settings`, is reflected in :menuselection:`Ansible-LegacyRoleRole --> Substitution Value List` and :menuselection:`Ansible-LegacyRoleRole --> Target Hosts` so that you can check it.

.. tip:: |  **Specifying a reserved date and time**
   | You can reserve an execution by entering a "Reserved date and time".
   | Only a future date and time can be entered for the "Reserved date and time".


.. _ansible_legacyrole_check_operation_status:

Check operation status
~~~~~~~~~~~~~~~~~~~~~~

| Monitor the execution status of the work.

.. figure:: /images/ja/ansible-legacyrole/check_work_status/check_operation_status_v2_9.png
   :width: 800px
   :alt: Submenu screen (Check operation status)

   Submenu screen (Check operation status)

#. | **Execution status display**
   | The "Status" corresponding to the execution status is displayed.
   | Details of the execution status are also displayed in the execution log and error log.
   | "Execution type" displays "Normal" for execution, "Dry run" for a dry run, and "Check parameters" for a parameter check.
   | If the status ends with an unexpected error, a message is displayed in the error log.
   | "Caller conductor" displays which Conductor executed the work when it was executed from a Conductor. It is blank when executed directly from Ansible-LegacyRoleRole.

#. | **Check target hosts**
   | The :guilabel:`Check Target Hosts` button displays :menuselection:`Ansible-LegacyRoleRole --> Target Hosts`, showing the hosts filtered by the target operation and Movement.

#. | **Check substitution values**
   | The :guilabel:`Check Substitution Values` button displays :menuselection:`Ansible-LegacyRoleRole --> Substitution Value List`, showing the variables and specific values filtered by the target operation and Movement.

#. | **Emergency stop/Cancel reservation**
   | The :guilabel:`Emergency Stop` button stops the provisioning work.
   | For work with a "reserved execution" that has not yet been executed, the :guilabel:`Cancel Reservation` button is displayed. The :guilabel:`Cancel Reservation` button cancels the reserved execution.

#. | **Execution log display**
   | When executed with Ansible Automation Controller, the Playbook is executed per target unit grouped by the item values of :menuselection:`User`, :menuselection:`Password`, :menuselection:`SSH private key file`, :menuselection:`Passphrase`, :menuselection:`Connection type`, and :menuselection:`Instance group` in :menuselection:`Ansible Common --> Device List` of the target, and the Ansible execution log is split.
   | Furthermore, if you specify the number of job slices in :menuselection:`Option parameters` in :menuselection:`Ansible Common --> Interface Information` or :menuselection:`Ansible-LegacyRoleRole --> Movement List`, the grouped targets are further split by the number of job slices, the Playbook is executed, and the Ansible execution log is also split.
   | When the execution log is split, the execution logs are displayed on separate tabs, and you can select the execution log you want to display.

   | The names displayed on the execution log tabs are of the following two kinds.
   | exec.log: A log file that combines all execution logs.
   | Other than exec.log: Split execution log files. The file naming convention is as follows.
   | exec_<group number>_<serial number>

   .. list-table:: Naming elements of split execution log files
      :widths: 20 50
      :header-rows: 1
      :align: left

      * - Element
        - Content
      * - Group number
        - A serial number starting from 1 for the groups formed by grouping by the item values of :menuselection:`User`, :menuselection:`Password`, :menuselection:`SSH private key file`, :menuselection:`Passphrase`, :menuselection:`Connection type`, and :menuselection:`Instance group` in :menuselection:`Ansible Common --> Device List` of the target.
      * - Serial number
        - | A serial number starting from 1 for the split within a group according to the job slice setting.
          | 0 indicates that the group was not split by the number of job slices.

   ..  include:: ../../include/aap_cloud_exec_log.rst


#. | **Log search**
   | For the execution log and error log, enter the string you want to search for in the log search text box of each log, and the matching parts of the entered string are highlighted.
   | If you check the "Log search" checkbox, only the matching lines are displayed.
   | The refresh interval and the maximum number of displayed lines of the execution log and error log can be set with :menuselection:`Status monitoring interval (unit: milliseconds)` and :menuselection:`Number of progress display lines` in :menuselection:`Ansible Common --> Interface Information`.

#. | **Populated data**
   | You can download the executed Playbooks and other files.
   | For the structure of the input data, refer to ":ref:`ansible_legacyrole_the_linkage_between_the_input_data_used_during_ansible_execution_and_ita_menu`".

#. | **Result data**
   | You can download the execution log, error log, and other files.
   | For the structure of the result data, refer to ":ref:`ansible_legacyrole_the_linkage_between_the_output_data_used_during_ansible_execution_and_ita_menu`".

#. | **Collection status**
   | The status of the collection function and the collection log are displayed.
   | "Status" displays one of "Collected", "Collected (with notification)", "Not applicable", or "Collection error" depending on the execution status of the collection function.
   | From the link of the log file name displayed in "Collection log", you can download the log of the collection function.
   | For details on the collection function and statuses, refer to ":ref:`about_collect_status`".

.. _ansible_legacyrole_execution_list:

Execution List
~~~~~~~~~~~~~~

| You can view the history of the work.
| Specify conditions and click the :guilabel:`Filter` button to view the history of matching work.
| The :guilabel:`Details` button moves to :menuselection:`Ansible-LegacyRoleRole --> Check operation status`, where you can view the details of the execution status.

.. figure:: /images/ja/ansible-legacyrole/work_management/execution_list_v2_5.png
   :width: 800px
   :alt: Submenu screen (Execution List)

   Submenu screen (Execution List)

#. | The items on the view screen are as follows.


   .. table:: View screen item list (Execution List)
      :widths: 10 10 10 50
      :align: left

      +-------------------------------------------------------------------------------+------------------------------------------------------------------------------+
      | Item                                                                          | Description                                                                  |
      +===============================================================================+==============================================================================+
      | Execution No.                                                                 | An automatically numbered 36-character string is displayed.                  |
      +-------------------------------------------------------------------------------+------------------------------------------------------------------------------+
      | Execution type                                                                | Displays the execution type.                                                 |
      +-------------------------------------------------------------------------------+------------------------------------------------------------------------------+
      | Status                                                                        | Displays the status of the execution.                                        |
      +-------------------------------------------------------------------------------+------------------------------------------------------------------------------+
      | Emergency stop flag                                                           | Displays whether an emergency stop was performed with the                    |
      |                                                                               | :guilabel:`Emergency Stop` button in :menuselection:`Ansible-LegacyRoleRole  |
      |                                                                               | --> Check operation status`.                                                 |
      +-------------------------------------------------------------------------------+------------------------------------------------------------------------------+
      | Execution engine                                                              | Displays the execution engine that performed the execution.                  |
      +-------------------------------------------------------------------------------+------------------------------------------------------------------------------+
      | Caller conductor                                                              | Displays the Conductor name when executed from a Conductor.                  |
      +-------------------------------------------------------------------------------+------------------------------------------------------------------------------+
      | Execution user                                                                | Displays the name of the user who performed the execution.                   |
      +-------------------------------------------------------------------------------+------------------------------------------------------------------------------+
      | Register time                                                                 | Displays the date and time when the button was clicked for the execution.    |
      +---------------------+---------------------------------------------------------+------------------------------------------------------------------------------+
      | Movement            | ID                                                      | Displays the ID of the Movement selected for the execution.                  |
      |                     +---------------------------------------------------------+------------------------------------------------------------------------------+
      |                     | Name                                                    | Displays the name of the Movement selected for the execution.                |
      |                     +---------------------------------------------------------+------------------------------------------------------------------------------+
      |                     | Delay timer                                             | Displays the delay timer of the Movement selected for the execution.         |
      |                     +-------------------------------+-------------------------+------------------------------------------------------------------------------+
      |                     | Ansible Dedicated information | Host specific format    | Displays the host specification format of the Movement selected for the      |
      |                     |                               |                         | execution.                                                                   |
      |                     |                               +-------------------------+------------------------------------------------------------------------------+
      |                     |                               | WinRM connection        | Displays the WinRM connection of the Movement selected for the execution.    |
      |                     |                               +-------------------------+------------------------------------------------------------------------------+
      |                     |                               | Header section          | Displays the header section of the Movement selected for the execution.      |
      |                     |                               +-------------------------+------------------------------------------------------------------------------+
      |                     |                               | ansible.cfg             | The ansible.cfg of the Movement selected for the execution can be uploaded.  |
      |                     +-------------------------------+-------------------------+------------------------------------------------------------------------------+
      |                     | Ansible Execution Agent usage | Execution environment   | Displays the Ansible Execution Agent execution environment of the Movement   |
      |                     | info                          |                         | selected for the execution.                                                  |
      |                     |                               +-------------------------+------------------------------------------------------------------------------+
      |                     |                               | ansible-builder         | Displays the ansible-builder parameters of the Movement selected for the     |
      |                     |                               | parameters              | execution.                                                                   |
      |                     +-------------------------------+-------------------------+------------------------------------------------------------------------------+
      |                     | Ansible Automation Controller | Execution environment   | Displays the execution environment of the Movement selected for the          |
      |                     | usage info                    |                         | execution.                                                                   |
      +---------------------+-------------------------------+-------------------------+------------------------------------------------------------------------------+
      | Operation           | No.                                                     | Displays the ID of the operation selected for the execution.                 |
      |                     +---------------------------------------------------------+------------------------------------------------------------------------------+
      |                     | Name                                                    | Displays the name of the operation selected for the execution.               |
      +---------------------+---------------------------------------------------------+------------------------------------------------------------------------------+
      | Populated data                                                                | A set of input data can be uploaded in zip format.                           |
      +-------------------------------------------------------------------------------+------------------------------------------------------------------------------+
      | Result data                                                                   | A set of result data can be uploaded in zip format.                          |
      +---------------------+---------------------------------------------------------+------------------------------------------------------------------------------+
      | Operation status    | Time book                                               | Displays the reserved date and time if one was set for the execution.        |
      |                     +---------------------------------------------------------+------------------------------------------------------------------------------+
      |                     | Time start                                              | Displays the date and time when the execution started.                       |
      |                     +---------------------------------------------------------+------------------------------------------------------------------------------+
      |                     | Time end                                                | Displays the date and time when the execution ended.                         |
      +---------------------+---------------------------------------------------------+------------------------------------------------------------------------------+
      | Collection status   | Status                                                  | Displays the status of the collection function.                              |
      |                     +---------------------------------------------------------+------------------------------------------------------------------------------+
      |                     | Collection log                                          | The log of the collection function can be downloaded.                        |
      +---------------------+---------------------------------------------------------+------------------------------------------------------------------------------+
      | Conductor instance ID                                                         | Displays the Conductor instance number when executed from a Conductor.       |
      +---------------------+---------------------------------------------------------+------------------------------------------------------------------------------+


.. _ansible_legacyrole_target_host:

Target Hosts
~~~~~~~~~~~~

#. | You can view the target hosts of each execution.

   .. figure:: /images/ja/ansible-legacyrole/work_taget_host/target_host.png
      :width: 800px
      :alt: Submenu screen (Target Hosts)

      Submenu screen (Target Hosts)


#. | The items on the view screen are as follows.

   .. list-table:: View screen item list (Target Hosts)
      :widths: 45 120
      :header-rows: 1
      :align: left

      * - Item
        - Description
      * - Item No.
        - A 36-character string that is automatically numbered at execution is displayed.
      * - Execution No.
        - The execution number at the time of execution is displayed.
      * - Operation
        - The operation at the time of execution is displayed.
      * - Movement name
        - The Movement at the time of execution is displayed.
      * - Hostname
        - The target host at the time of execution is displayed.
      * - Remarks
        - Free-form field.


.. _ansible_legacyrole_substitution_value_list:

Substitution Value List
~~~~~~~~~~~~~~~~~~~~~~~

#. | You can view the specific values of the variables of each execution.


   .. figure:: /images/ja/ansible-legacyrole/assigned_value_management/substitution_value_list.png
      :width: 800px
      :alt: Submenu screen (Substitution Value List)

      Submenu screen (Substitution Value List)


#. | The items on the view screen are as follows.

   .. table:: View screen item list (Substitution Value List)
      :align: left

      +-------------------------------------------+-------------------------------------------------------------------------------------------------------------+
      | Item                                      | Description                                                                                                 |
      +===========================================+=============================================================================================================+
      | Item No.                                  | A 36-character string that is automatically numbered at execution is displayed.                             |
      +-------------------------------------------+-------------------------------------------------------------------------------------------------------------+
      | Execution No.                             | The execution number at the time of execution is displayed.                                                 |
      +-------------------------------------------+-------------------------------------------------------------------------------------------------------------+
      | Operation                                 | The operation at the time of execution is displayed.                                                        |
      +-------------------------------------------+-------------------------------------------------------------------------------------------------------------+
      | Movement name                             | The Movement at the time of execution is displayed.                                                         |
      +-------------------------------------------+-------------------------------------------------------------------------------------------------------------+
      | Hostname                                  | The target host at the time of execution is displayed.                                                      |
      +-------------------------------------------+-------------------------------------------------------------------------------------------------------------+
      | Movement name:Variable name               | The variable at the time of execution is displayed.                                                         |
      +-------------------------------------------+-------------------------------------------------------------------------------------------------------------+
      | Movement name:Variable name:Member        | The member variables of a multi-level variable are displayed.                                               |
      | variable                                  |                                                                                                             |
      +------------+-----------+------------------+-------------------------------------------------------------------------------------------------------------+
      | Specific   | String    | Sensitive        | "True" or "False" is displayed.                                                                             |
      | value      |           | setting          |                                                                                                             |
      |            |           +------------------+-------------------------------------------------------------------------------------------------------------+
      |            |           | Value            | The specific value of the variable at the time of execution is displayed.                                   |
      |            |           |                  |                                                                                                             |
      |            |           |                  | + | If :menuselection:`Sensitive setting` is "True"                                                         |
      |            |           |                  |   | The specific value entered in the parameter sheet is encrypted and is not displayed in ITA.             |
      |            |           |                  |     The specific value of the variable is set to the content encrypted with ansible-vault.                  |
      |            |           |                  |                                                                                                             |
      |            |           |                  | + | If :menuselection:`Sensitive setting` is "False"                                                        |
      |            |           |                  |   | The specific value entered in the parameter sheet is displayed.                                         |
      |            +-----------+------------------+-------------------------------------------------------------------------------------------------------------+
      |            | File                         | The file name linked to the variable of the execution is displayed.                                         |
      +------------+------------------------------+-------------------------------------------------------------------------------------------------------------+
      | Substitution order                        | For a variable with multiple specific values, the substitution order is displayed.                          |
      +-------------------------------------------+-------------------------------------------------------------------------------------------------------------+
      | Remarks                                   | Free-form field.                                                                                            |
      +-------------------------------------------+-------------------------------------------------------------------------------------------------------------+


Provisioning Code Writing Guide
===============================

.. _ansible_legacyrole_write_role_package_ansible_legacy_role:

Writing a Role Package
----------------------

| For the basic format of role packages, refer to the Ansible Best Practices in the official Ansible manual.
| This section describes the directories that should be included in the zip of the role package file uploaded in ":ref:`ansible_legacyrole_role_package_list`", and how ITA handles them.

.. code-block:: text

   (Top-level directory)
   │
   ├─── site.yml                                             ........................ (1)
   │
   ├─── hosts                                                ........................ (2)
   │
   ├─── group_vars                                           ........................ (3)
   │
   ├─── host_vars                                            ........................ (4)
   │
   ├─── ITA readme                                           ........................ (5)
   │
   └─── roles                                                ........................ (6)
           │
           ├─ [role name 1]                                  ........................ (7)
           │     │
           │     ├── readme.md                               ........................ (8)
           │     │
           │     ├── tasks                                   ........................ (9)
           │     │      ├── main.yml
           │     │      └── user_files
           │     │      └── user.yml
           │     │
           │     ├── handlers                                ........................ (10)
           │     │      ├── main.yml
           │     │      └── user_files
           │     │      └── user.yml
           │     │
           │     ├── templates                               ........................ (11)
           │     │      ├── hosts.j2
           │     │      └── user_files
           │     │      └── user.j2
           │     │
           │     ├── files                                   ........................ (12)
           │     │      └── sudoers
           │     │
           │     ├── vars                                    ........................ (13)
           │     │      └─ main.yml
           │     │
           │     ├── defaults                                ........................ (14)
           │     │      ├── main.yml
           │     │      └── user_files
           │     │              └── user.yml
           │     │
           │     ├── meta                                    ........................ (15)
           │     │      └── main.yml
           │     │
           │     If other directories or files exist, ITA does not handle them.
           │
           └─ [role name 2] There is no particular limit on the number of roles.

.. list-table::
   :widths: 25 15 40
   :header-rows: 1
   :align: left

   * -
     - | File to include
       | ○: Required
       | △: Optional
     - How ITA handles it
   * - \(1) site.yml (master Playbook)
     - △
     - It is created by ITA, so if it exists it is overwritten.
   * - \(2) hosts
     - △
     - It is created by ITA, so if it exists it is overwritten.
   * - \(3) group_vars
     - △
     - It is not handled by ITA, so if it exists it is deleted.
   * - \(4) host_vars
     - △
     - It is created by ITA, so if it exists it is overwritten.
   * - \(5) ITA readme
     - △
     - | The ITA readme is defined per role. It is not an error if it does not exist.
       | Create the ITA readme with UTF-8 character encoding without BOM.
       | For details, refer to ":ref:`ansible_legacyrole_write_ita_readme_ansible_legacy_role_only`".
   * - \(6) roles
     - ○
     - If the roles directory does not exist, the upload results in an error.
   * - \(7) roles/[role name 1]
     - ○
     - | If the role name directory does not exist, the upload results in an error.
       | A directory that contains a tasks directory is treated as a role.
       | The directory hierarchy may be deep.
   * - \(8) roles/[role name 1]/readme.md
     - △
     - ITA does not handle it.
   * - \(9) roles/[role name 1]/tasks
     - ○
     - | The tasks directory is required.
       | Create Playbook files with UTF-8 character encoding without BOM.
       | If main.yml does not exist, the upload results in an error.
       | Files other than main.yml can also be placed.
       | Files other than main.yml can be placed in subdirectories.
   * - \(10) roles/[role name 1]/handlers
     - △
     - | ITA does not care whether the handlers directory exists.
       | Create Playbook files with UTF-8 character encoding without BOM.
       | ITA does not care whether main.yml exists.
       | Files other than main.yml can also be placed.
       | Files can be placed in subdirectories.
   * - \(11) roles/[role name 1]/templates
     - △
     - | ITA does not care whether the templates directory exists.
       | Create files with UTF-8 character encoding without BOM.
       | Files can be placed in subdirectories.
   * - \(12) roles/[role name 1]/files
     - △
     - | ITA does not care whether the files directory exists.
       | ITA does not care whether files and subdirectories exist.
       | ITA does not care about the file contents.
   * - \(13) roles/[role name 1]/vars
     - △
     - | ITA does not care whether the vars directory exists.
       | Create Playbook files with UTF-8 character encoding without BOM.
       | ITA does not care whether files and subdirectories exist.
       | ITA does not care about the file contents.
   * - \(14) roles/[role name 1]/defaults
     - △
     - | ITA does not care whether the defaults directory exists.
       | Create Playbook files with UTF-8 character encoding without BOM.
       | ITA does not care whether main.yml exists.
       | Files other than main.yml can also be placed.
       | Files other than main.yml can be placed in subdirectories.
   * - \(15) roles/[role name 1]/meta
     - △
     - | ITA does not care whether the meta directory exists.
       | Create Playbook files with UTF-8 character encoding without BOM.
       | ITA does not care whether files and subdirectories exist.
       | ITA does not care about the file contents.


Master Playbook
~~~~~~~~~~~~~~~

| The master Playbook created by ITA consists of a header section and a roles section.

#. | Header section
   | The header section has default values, but they can be changed in :menuselection:`Header section` in :menuselection:`Ansible-LegacyRole --> Movement List`.

   | ▼Default values of the header section

   .. code-block:: yaml

        - hosts: all
          remote_user: "{{ __loginuser__ }}"
          gather_facts: no
          become: yes
        # "become: yes" is omitted for winrm connections.

#. | roles section
   | The roles in the uploaded role package are executed as roles according to the :menuselection:`Include order` in :menuselection:`Ansible-LegacyRole --> Movement role link`.

   .. figure:: /images/ja/diagram/role_session.png
      :align: center
      :width: 8.85417in
      :height: 6.67187in


Notes when role names in a role package are directory hierarchies
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| The explanation uses a role package with the following directory hierarchy as an example.

.. code-block:: text

   └── roles
          ├── parent
          │     ├── sample_role1
          │     │ ├── defaults
          │     │ └── tasks
          │     └── sample_role2
          │            ├── defaults
          │            ├── sample_role3
          │            │     ├── defaults
          │            │     └── tasks
          │            ├── sample_role4
          │            │     ├── defaults
          │            │     └── tasks
          │            └── tasks
          ├── sample_role5
          │     └── defaults
          └── sample_role6
                 ├── defaults
                 └── tasks


#. | A directory that contains a tasks directory is recognized as a role.
   | In this example, the following three directory hierarchies (role names) are treated as roles.

   - parent/sample_role1
   - parent/sample_role2
   - sample_role6

#. | Exclusion of directory hierarchies with multiple tasks directories
   | parent/sample_role2/sample_role3 and parent/sample_role2/sample_role4 also have tasks directories, but because parent/sample_role2 has a tasks directory and is recognized as a role, they are not treated as roles.


.. _ansible_legacyrole_write_ita_readme_ansible_legacy_role_only:

Writing the ITA readme
----------------------

| When you do not want to define variables directly in the Playbook, or when variables are not defined in the defaults variable definition file, you can specify variable values in the Substitution Value List function by defining the variables in the ITA readme file.

Naming convention of the ITA readme file name
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| 　ita_readme_[role name].yml
| 　e.g.)

.. list-table::
   :widths: 20 40
   :header-rows: 1
   :align: left

   * - Role name
     - File name to create
   * - mysql
     - ita_readme_mysql.yml
   * - mysql/install
     - ita_readme_mysql%install.yml


.. warning:: | If the role directory hierarchy is deep, the / contained in the role name must be replaced with %.


ITA readme format
~~~~~~~~~~~~~~~~~

| The format is YAML.
| Create it with UTF-8 character encoding without BOM.
| The flow until the specific values of the variables defined in the ITA readme are output to the host variable file is hereinafter referred to as the ":ref:`Substitution value management function.<ansible_common_legacy_role_var_value>`".
| If variable definitions overlap between the ITA readme and the defaults variable definition file, the variable structure of the ITA readme is applied.

.. tip:: | When variable definitions overlap between the ITA readme and the defaults variable definition file, they are processed according to the following rules.

  .. list-table:: Variable adoption rules
     :widths: 30 30 50
     :header-rows: 1
     :align: left

     * - defaults variable definition file
       - ITA readme
       - Where the variable structure is applied from
     * - Defined
       - Not defined
       - Default variable definition file
     * - Not defined
       - Defined
       - ITA readme
     * - Defined
       - Defined
       - ITA readme


  | The ITA readme is separated from the role package at execution.
  | The variables and specific values written in the ITA readme are never passed to Ansible.


Examples of using "ita_readme"
------------------------------

| This section lists Points 1 to 7 as examples of using "ita_readme" in Ansible-LegacyRole.
|
| As a premise, Ansible-LegacyRole (the "roles" directory) is assumed to be obtained from an external source.
| The following is an overall diagram showing the process from upload to checking the results using "ita_readme".

.. figure:: /images/ja/diagram/ansible-legacyrole_usage_base.png
   :width: 1000px
   :alt: Overall diagram

   Overall diagram

| Based on the above diagram, Points 1 to 7 are explored in more detail below.

.. list-table:: Ansible Automation Controller System Requirements
   :widths: 35 80
   :header-rows: 1
   :align: left

   * - No.
     - Point
   * - 1
     - Use Ansible-LegacyRole obtained externally without editing it
   * - 2
     - The role of "ita_readme"
   * - 3
     - Variable definitions and default values described in "defaults/main.yml"
   * - 4
     - The "host_vars file" and the "ITA parameter sheet"
   * - 5
     - Workaround when you want to add to "defaults/main.yml"
   * - 6
     - Application to length evaluation in a playbook
   * - 7
     - Application to defined evaluation in a playbook


- | **Point 1: Use Ansible-LegacyRole obtained externally without editing it**
  | Ansible-LegacyRole (the "roles" directory) obtained from an external source (such as Galaxy) can be used without any edits.
  | Therefore, by placing "ita_readme" outside the "roles" directory, you can give parameters to the variables used in Ansible-LegacyRole (the "roles" directory).

.. figure:: /images/ja/diagram/ansible-legacyrole_usage_example1.png
   :width: 1000px
   :alt: Diagram for Point 1

   Diagram for Point 1


- | **Point 2: The role of "ita_readme"**
  | "ita_readme" is a function for telling ITA the variable names and variable types.
  | In other words, "ita_readme" is not a function for defining the specific values (parameters) of variables (even if you write specific values, ITA does not recognize them).
  |
  | How to give specific values is explained in the following points.

.. figure:: /images/ja/diagram/ansible-legacyrole_usage_example2.png
   :width: 1000px
   :alt: Diagram for Point 2

   Diagram for Point 2

- | **Point 3: Variable definitions and default values described in "defaults/main.yml"**
  | "defaults/main.yml" under "roles" is passed to Ansible as is, without any changes.
  | The variable definitions and default values are effective unless they are defined in host_vars. (Example: 'VAR_A: aaa')

.. figure:: /images/ja/diagram/ansible-legacyrole_usage_example3.png
   :width: 1000px
   :alt: Diagram for Point 3

   Diagram for Point 3

- | **Point 4: The "host_vars file" and the "ITA parameter sheet"**
  | The host_vars file is created automatically for each execution from the ITA parameter sheet.

.. figure:: /images/ja/diagram/ansible-legacyrole_usage_example4.png
   :width: 1000px
   :alt: Diagram for Point 4

   Diagram for Point 4

- | **Point 5: Workaround when you want to add to "defaults/main.yml"**
  | If you want to make changes to Ansible-LegacyRole (the "roles" directory), as a workaround you can write variable names and types in "ita_readme".
  |
  | There is no need to define again in "ita_readme" a variable that is already written in "defaults/main.yml".
  | If the same variable is defined in both files, the "ita_readme" side takes precedence.
  |
  | Note: As shown in the figure below, a variable can be added by writing the variable "VAR_H" in "ita_readme"

.. figure:: /images/ja/diagram/ansible-legacyrole_usage_example5.png
   :width: 1000px
   :alt: Diagram for Point 5

   Diagram for Point 5

- | **Point 6: Application to length evaluation in a playbook**
  | Depending on whether a variable has a specific value, you can use it for conditional branching in length evaluation.
  | For example, if "defaults/main.yml" has 'VAR_C:[]' and you execute without giving a specific value to the variable "VAR_C", length = 0.
  | Conversely, if you execute with some specific value given, length > 0. (Example: 'VAR_X:sss')

.. figure:: /images/ja/diagram/ansible-legacyrole_usage_example6.png
   :width: 1000px
   :alt: Diagram for Point 6

   Diagram for Point 6

- | **Point 7: Application to defined evaluation in a playbook**
  | Depending on whether a specific value is defined for a variable, you can use it for conditional branching in defined evaluation.
  | For example, the variables "VAR_G" and "VAR_H", which are not defined in "defaults/main.yml", are defined in "ita_readme". By writing them in "ita_readme", they can be handled in the ITA parameter sheet.
  |
  | If you execute without assigning a specific value to the variable "VAR_G", it operates without being defined in "defaults/main.yml" or "host_vars", so defined -> false.
  | Conversely, if you execute with the specific value "kkk" assigned to the variable "VAR_H", it operates with the value defined in "host_vars", so defined -> true.

.. figure:: /images/ja/diagram/ansible-legacyrole_usage_example7.png
   :width: 1000px
   :alt: Diagram for Point 7

   Diagram for Point 7


Appendix
========

.. _ansible_legacyrole_the_linkage_between_the_input_data_used_during_ansible_execution_and_ita_menu:

Linkage between the input data used during Ansible execution and ITA menus
--------------------------------------------------------------------------

| Information is extracted from each ITA menu to create the input data required for Ansible execution. At this time, the :menuselection:`Password` in :menuselection:`Ansible Common --> Device List` and the specific values of variables whose :menuselection:`Sensitive setting` is set to "True" in :menuselection:`Ansible-LegacyRole --> Substitution Value List` are encrypted with ansible-vault.
| The "input data" can be downloaded in ZIP format from :menuselection:`Populated data` in :menuselection:`Ansible-LegacyRole --> Check operation status`.
| By extracting the downloaded input data to a specified directory, you can also run Ansible directly.
|
| The relationship between the various data and ITA menus is as follows.

Ansible-LegacyRole input data
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Ansible-LegacyRole input data
   :widths: 20 20 30 40 20
   :header-rows: 1
   :align: left

   * - Menu group
     - Menu
     - Item
     - Path when extracted to a directory
     - Remarks
   * - Ansible-LegacyRole
     - Role Package List
     - Role package
     - /roles
     -
   * - Ansible Common
     - Template List
     - Template material
     - /template_files
     -
   * - Ansible Common
     - File List
     - File material
     - /copy_files
     -
   * - Ansible-LegacyRole
     - Substitution Value List
     - Specific value (file)
     - /upload_files
     -
   * - Ansible Common
     - Global Variable List
     - Variable name/Specific value
     - /host_vars
     -
   * - Ansible Common
     - Global variable list (sensitiv)
     - Variable name/Specific value
     - /host_vars
     - Note: Encrypted with ansible-vault
   * - Ansible-LegacyRole
     - Substitution Value List
     - Variable name/Specific value
     - /host_vars
     -
   * - Ansible-LegacyRole
     - Template List
     - Template embedded variable
     - /host_vars
     -
   * - Ansible-LegacyRole
     - File List
     - File embedded variable
     - /host_vars
     -
   * - Ansible Common
     - Device List
     - | Login user ID
       | Login password   Note: Encrypted with ansible-vault
       | Host name
       | DNS host name
       | IP address
     - /host_vars
     -
   * - Ansible Common
     - Device List
     - SSH authentication key file
     - /ssh_key_files
     -
   * - Ansible Common
     - Device List
     - | WinRM public key file
       | WinRM private key file
     - /winrm_key_files
     -
   * - Ansible Common
     - Device List
     - Server certificate
     - /winrm_ca_files
     -
   * - Ansible Common
     - Interface Information
     - Option parameters
     - | If the :menuselection:`Execution engine` in :menuselection:`Ansible Common --> Interface Information` is "Ansible Core", "Ansible Automation Controller", or "Ansible Automation Platform(Cloud)"
       | /AnsibleExecOption.txt
       | If the :menuselection:`Execution engine` in :menuselection:`Ansible Common --> Interface Information` is "Ansible Execution Agent"
       | /env/cmdline
     -
   * - Ansible-LegacyRole
     - Movement List
     - Option parameters
     - | If the :menuselection:`Execution engine` in :menuselection:`Ansible Common --> Interface Information` is "Ansible Core", "Ansible Automation Controller", or "Ansible Automation Platform(Cloud)"
       | /AnsibleExecOption.txt
       | If the :menuselection:`Execution engine` in :menuselection:`Ansible Common --> Interface Information` is "Ansible Execution Agent"
       | /env/cmdline
     -
   * - Ansible Common
     - Device List
     - | Login user ID
       | Login password  Note: Encrypted with ansible-vault
       | Host name
       | DNS host name
       | IP address
       | Additional inventory file options
       | WinRM connection information
       | Connection options
     - | If the :menuselection:`Execution engine` in :menuselection:`Ansible Common --> Interface Information` is "Ansible Core", "Ansible Automation Controller", or "Ansible Automation Platform(Cloud)"
       | /hosts
       | If the :menuselection:`Execution engine` in :menuselection:`Ansible Common --> Interface Information` is "Ansible Execution Agent"
       | /inventory/hosts
     -
   * - Ansible-LegacyRole
     - Movement role link
     - Role name/Include order
     - /site.yml
     -
   * - Ansible Common
     - Execution Environment Definition Template List
     - Template file
     - builder_executable_files/execution-environment.yml
     - Only if the :menuselection:`Execution engine` in :menuselection:`Ansible Common --> Interface Information` is "Ansible Execution Agent"
   * - Ansible Common
     - Parameter sheet "Execution Environment Parameter Definition"
     - Various uploaded files
     - builder_executable_files/{{Item name for REST API}}_uploaded file name
     - Only if the :menuselection:`Execution engine` in :menuselection:`Ansible Common --> Interface Information` is "Ansible Execution Agent"
   * - Ansible Common
     - Execution Environment List
     - Tag name
     - | builder_executable_files/builder.sh
       | runner_executable_files/start.sh
     - Only if the :menuselection:`Execution engine` in :menuselection:`Ansible Common --> Interface Information` is "Ansible Execution Agent"

.. _ansible_legacyrole_the_linkage_between_the_output_data_used_during_ansible_execution_and_ita_menu:

Result data created during Ansible execution
--------------------------------------------

| The result of running the "input data" with Ansible is saved as "result data" in ZIP format.
| The "result data" can be downloaded in ZIP format from :menuselection:`Result data` in :menuselection:`Ansible-LegacyRole --> Check operation status`.


List of files saved in Ansible-LegacyRole result data
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: List of files saved in Ansible-LegacyRole result data
   :widths: 20 40 20 30 20
   :header-rows: 1
   :align: left

   * - File name
     - Recorded content
     - Ansible Core
     - | Ansible Automation Controller/
       | Ansible Automation Platform(Cloud)
     - Ansible Execution Agent
   * - result.txt
     - Records the Ansible execution result
     - ○
     -
     -
   * - error.log
     - | Output destination file for error messages during execution
       | Output destination file for the standard error output of the ansible-playbook command
       | Content displayed in the error log of Check operation status
     - ○
     - ○
     - ○
   * - exec.log.org
     - Output destination file for the standard output of the ansible-playbook command
     - ○
     - ○
     - ○
   * - exec.log
     - | File created by processing exec.log.org
       | Content displayed in the execution log of Check operation status
     - ○
     - ○
     - ○
   * - exec_<execution number>_<group number>
     - | Split execution log files
       | For the file naming convention, refer to the execution log display in ":ref:`ansible_legacyrole_check_operation_status`".
     -
     - ○
     -
   * - forced.txt
     - Record file when an emergency stop is performed
     - ○
     -
     - ○
   * - user_files
     - Output destination directory when files are output to the ITA-specific variable "\__\workflowdir\__\" in the executed Playbook.
     - ○
     - ○
     - ○
   * - | child_exec.log
       | child_error.log
     - Execution log of ansible-builder
     -
     -
     - ○
