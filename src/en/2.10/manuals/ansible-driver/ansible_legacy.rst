==============
Ansible-Legacy
==============

Introduction
============

| This document describes the Legacy function of the Ansible driver and how to operate it.

Ansible-Legacy Overview
=======================

| Applies settings to various hosts using standard Ansible functionality.
| Provisioning code is registered as standalone YAML files, and work patterns are composed from combinations of them.
| It is intended to be used for work such as configuring the environment of servers, storage, and network devices.

Ansible-Legacy Menu Structure
=============================

| This chapter describes the menu structure of Ansible-Legacy.

Menu/Screen List
----------------

1. | **Basic Console menus**

| The following is a list of the Basic Console menus used by Ansible-Legacy.

.. include:: ../../include/ansible_option_basic-console-menu.rst

|

2. | **Ansible Common menus**

.. include:: ../../include/ansible_option_ansible-common-console-menu.rst

.. tip:: | Note 1: Hidden menus are menus used for internal processing.
   | They are set as menus that are not displayed in the state in which ITA is installed.
   | To display a hidden menu, restore each menu from :menuselection:`Management Console --> Role-Menu Link List`. For details, refer to ":doc:`../it_automation_base/management_console`".
   | Do not register anything in menus used for internal processing.

|

3. | **Ansible-Legacy menus**

| The following is a list of the Ansible-Legacy menus.

.. list-table::  Ansible-Legacy Menu/Screen List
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
     - Playbook Collection
     - Manages Playbook files.
   * - 3
     - Movement playbook link
     - Manages the Playbooks included in a Movement.
   * - 4
     - Substitution Value Auto-Registration Settings
     - Manages the Movements and variables that are linked to the item values per operation and host registered in parameter sheets.
   * - 5
     - Execution
     - Select the Movement and operation to execute, and instruct execution.
   * - 6
     - Execution List
     - Manages the execution history.
   * - 7
     - Check operation status
     - Displays the execution status.
   * - 8
     - Target Hosts
     - Displays the target hosts of each execution.
   * - 9
     - Substitution Value List
     - Displays the specific values of the variables of each execution.
   * - 10
     - Movement variable link (Note 1)
     - Manages the variables used in a Movement.


.. tip:: | Note 1: Hidden menus are menus used for internal processing.
   | They are set as menus that are not displayed in the state in which ITA is installed.
   | To display a hidden menu, restore each menu from :menuselection:`Management Console --> Role-Menu Link List`. For details, refer to ":doc:`../it_automation_base/management_console`".
   | Do not register anything in menus used for internal processing.


Ansible-Legacy Usage Procedure
==============================

| This section describes the procedure for using Ansible-Legacy.

Ansible-Legacy Work Flow
------------------------

| The following is the flow up to executing work with Ansible-Legacy.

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
      | From :menuselection:`Ansible-Legacy --> Movement List`, register a Movement for the work.
      | For details, refer to ":ref:`ansible_legacy_movement_list`".

   #. | **Register a Playbook**
      | From :menuselection:`Ansible-Legacy --> Playbook Collection`, register the Playbook used for the work.
      | For details, refer to ":ref:`ansible_legacy_playbook_file_list`".

   #. | **Register global variables (perform as needed)**
      | From :menuselection:`Ansible Common --> Global Variable List` and :menuselection:`Ansible Common --> Global variable list (sensitiv)`, register the global variables used in the Playbook.
      | For details, refer to ":ref:`ansible_common_global_variable_list`" and ":ref:`ansible_common_global_variable_list_for_sensitiv`".

   #. | **Register template files (perform as needed)**
      | From :menuselection:`Ansible Common --> Template List`, register the template files and template embedded variables used in the Playbook.
      | For details, refer to ":ref:`ansible_common_template_list`".

   #. | **Register file materials (perform as needed)**
      | From :menuselection:`Ansible Common --> File List`, register the file materials and file embedded variables used in the Playbook.
      | For details, refer to ":ref:`ansible_common_file_list`".

   #. | **Register unmanaged variables (perform as needed)**
      | From :menuselection:`Ansible Common --> Not managed variable list`, register variables that were extracted from the materials subject to variable extraction but that you do not want displayed in :menuselection:`Movement name:Variable name` of :menuselection:`Ansible-Legacy --> Substitution Value Auto-Registration Settings`.
      | For details, refer to ":ref:`ansible_common_unmanaged_var_list`".

   #. | **Register Playbooks to the Movement**
      | From :menuselection:`Ansible-Legacy --> Movement playbook link`, register the Playbooks to be included in the registered Movement.
      | For details, refer to ":ref:`ansible_legacy_movement_details`".

   #. | **Create a parameter sheet**
      | From :menuselection:`Parameter sheet definition and creation`, create a parameter sheet for registering the data used to configure the target.
      | For details, refer to ":doc:`../create_param/menu_creation`".

   #. | **Register data in the parameter sheet**
      | Register the data used to configure the target in the parameter sheet created in the previous step.
      | For details, refer to ":doc:`../create_param/menu_creation`".

   #. | **Substitution value auto-registration settings**
      | From :menuselection:`Ansible-Legacy --> Substitution Value Auto-Registration Settings`, link the setting values of the items per operation and host registered in the parameter sheet with the variables of the Movement.
      | For details, refer to ":ref:`ansible_legacy_substitution_value_auto_registration_setting`".

   #. | **Execute**
      | From :menuselection:`Ansible-Legacy --> Execution`, select a Movement and an operation, and execute the work.
      | For details, refer to ":ref:`ansible_legacy_execution`".

   #. | **Check the execution status**
      | From :menuselection:`Ansible-Legacy --> Check operation status`, you can view the status of the executed work in real time. You can also perform an emergency stop of the work and monitor the execution log and error log.
      | For details, refer to ":ref:`ansible_legacy_check_operation_status`".

   #. | **Check the execution history**
      | From :menuselection:`Ansible-Legacy --> Execution List`, a list of executed work is displayed and you can check the history.
      | For details, refer to ":ref:`ansible_legacy_execution_list`".


Ansible-Legacy Menu Operation Instructions
==========================================

| This chapter describes the menus used by Ansible-Legacy.


Basic Console
-------------

| For operations of the Basic Console, refer to ":doc:`../it_automation_base/basic_console`".


Ansible Common
--------------

| For operations of Ansible Common, refer to ":doc:`./ansible_common`".


Ansible-Legacy
--------------

| This section describes the operations of Ansible-Legacy.

.. _ansible_legacy_movement_list:

Movement List
~~~~~~~~~~~~~

#. | Maintain (view/register/update/discard) Movement information.

   .. figure:: /images/ja/ansible-legacy/movement_list/movement_list_v2_5.png
      :width: 800px
      :alt: Submenu screen (Movement List)

      Submenu screen (Movement List)

#. | Register Movement information with the :guilabel:`Register` button.

   .. figure:: /images/ja/ansible-legacy/movement_list/registration_movement_list_v2_5.gif
      :width: 800px
      :alt: Registration screen (Movement List)

      Registration screen (Movement List)


#. | The items on the registration screen are as follows.

   .. table:: Registration screen item list (Movement List)
      :widths: 10 15 15 60 10 10 20
      :align: left

      +-------------------------------------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      | Item                                | Description                                                                       | Required  | Input method | Constraints                                           |
      +=====================================+===================================================================================+===========+==============+=======================================================+
      | MovementID                          | A 36-character string that is automatically numbered at registration is           | －        | Auto-input   | －                                                    |
      |                                     | displayed.                                                                        |           |              |                                                       |
      +-------------------------------------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      | Movement name                       | Enter the name of the Movement.                                                   | ○         | Manual input | Maximum length 255 bytes                              |
      +-------------------------------------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      | Delay timer                         | Enter a period (1 or more, in minutes) if you want the :menuselection:`Status` in | －        | Manual input | 0 to 2,147,483,647                                    |
      |                                     | :menuselection:`Ansible-Legacy --> Check operation status` to show a warning of   |           |              |                                                       |
      |                                     | "Running (delayed)" when the execution of the Movement is delayed beyond the      |           |              |                                                       |
      |                                     | specified period.                                                                 |           |              |                                                       |
      |                                     |                                                                                   |           |              |                                                       |
      |                                     | If left blank, no warning is displayed.                                           |           |              |                                                       |
      +-----------+-------------------------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      | Ansible   | Host specific format    | Select "Host name" if you want to specify hosts that are not represented by IP    | ○         | List         | As described in the Description column.               |
      | Usage     |                         | addresses.                                                                        |           | selection    |                                                       |
      | Info      |                         |                                                                                   |           |              |                                                       |
      |           +-------------------------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      |           | WinRM connection        | Select "True" if the target is Windows Server.                                    | －        | List         | As described in the Description column.               |
      |           |                         |                                                                                   |           | selection    |                                                       |
      |           +-------------------------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      |           | Header section (Note 1) | Edit the sections from the beginning of the parent Playbook automatically         | －        | Manual input | Maximum length 4000 bytes                             |
      |           |                         | generated by ITA up to the tasks section.                                         |           |              |                                                       |
      |           |                         |                                                                                   |           |              |                                                       |
      |           |                         | If left blank, the following is applied.                                          |           |              |                                                       |
      |           |                         |                                                                                   |           |              |                                                       |
      |           |                         | .. code-block:: yaml                                                              |           |              |                                                       |
      |           |                         |                                                                                   |           |              |                                                       |
      |           |                         |    - hosts: all                                                                   |           |              |                                                       |
      |           |                         |      remote_user: "{{ __loginuser__ }}"                                           |           |              |                                                       |
      |           |                         |      gather_facts: no                                                             |           |              |                                                       |
      |           |                         |      become: yes                                                                  |           |              |                                                       |
      |           |                         |      # become: yes is not applied for winrm connections.                          |           |              |                                                       |
      |           |                         |                                                                                   |           |              |                                                       |
      |           |                         | Each parameter value can also be written as a variable.                           |           |              |                                                       |
      |           |                         |                                                                                   |           |              |                                                       |
      |           |                         | .. code-block:: yaml                                                              |           |              |                                                       |
      |           |                         |                                                                                   |           |              |                                                       |
      |           |                         |     become_user: '{{△vvv△}}'                                                      |           |              |                                                       |
      |           |                         |                                                                                   |           |              |                                                       |
      |           |                         |     △: half-width space                                                           |           |              |                                                       |
      |           |                         |     ': Always enclose in single or double quotation marks.                        |           |              |                                                       |
      |           |                         |                                                                                   |           |              |                                                       |
      |           |                         | For details on writing parameter values as variables, refer to                    |           |              |                                                       |
      |           |                         | ":ref:`ansible_common_option_var_listup`".                                        |           |              |                                                       |
      |           |                         |                                                                                   |           |              |                                                       |
      |           |                         | The specific values of variables are registered from                              |           |              |                                                       |
      |           |                         | :menuselection:`Ansible-Legacy -->  Substitution Value Auto-Registration          |           |              |                                                       |
      |           |                         | Settings`.                                                                        |           |              |                                                       |
      |           +-------------------------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      |           | Option parameters       | Enter option parameters specific to the Movement.                                 | －        | Manual input | Maximum length 4000 bytes                             |
      |           |                         |                                                                                   |           |              |                                                       |
      |           |                         | For details on option parameters, refer to                                        |           |              |                                                       |
      |           |                         | ":ref:`ansible_common_option_parameter_list`".                                    |           |              |                                                       |
      |           |                         |                                                                                   |           |              |                                                       |
      |           |                         | + | If the :menuselection:`Execution engine` in                                   |           |              |                                                       |
      |           |                         |     :menuselection:`Ansible Common --> Interface Information`                     |           |              |                                                       |
      |           |                         |     is "Ansible Core" or "Ansible Execution Agent"                                |           |              |                                                       |
      |           |                         |   | Enter the option parameters of the ansible-playbook command.                  |           |              |                                                       |
      |           |                         |                                                                                   |           |              |                                                       |
      |           |                         | + | If the :menuselection:`Execution engine` in                                   |           |              |                                                       |
      |           |                         |     :menuselection:`Ansible Common --> Interface Information`                     |           |              |                                                       |
      |           |                         |     is "Ansible Automation Controller" or                                         |           |              |                                                       |
      |           |                         |     "Ansible Automation Platform(Cloud)"                                          |           |              |                                                       |
      |           |                         |                                                                                   |           |              |                                                       |
      |           |                         |   | Enter the parameters of the job template.                                     |           |              |                                                       |
      |           |                         |   | For details on job templates, refer to the User Guide in the                  |           |              |                                                       |
      |           |                         |     official Ansible Automation Controller manual.                                |           |              |                                                       |
      |           |                         |                                                                                   |           |              |                                                       |
      |           |                         | Option parameters common to all Movements are entered in :menuselection:`Option   |           |              |                                                       |
      |           |                         | parameters` in :menuselection:`Ansible Common --> Interface Information`.         |           |              |                                                       |
      |           +-------------------------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      |           | ansible.cfg             | Upload the ansible.cfg used at execution.                                         | －        | File         | Maximum size 100 MB                                   |
      |           |                         |                                                                                   |           | selection    |                                                       |
      |           |                         | If not uploaded, the default is used.                                             |           |              |                                                       |
      |           +-------------+-----------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      |           | Ansible     | Execution | The :menuselection:`Execution environment name` registered in                     | －        | List         | As described in the Description column.               |
      |           | Execution   | Environ\  | :menuselection:`Ansible Common --> Execution Environment Definition` is           |           | selection    |                                                       |
      |           | Agent Usage | ment      | displayed. Select the execution environment name that is linked to the template   |           |              |                                                       |
      |           | Info        |           | file used when building an execution environment (container) with ansible-builder |           |              |                                                       |
      |           |             |           | in Ansible Execution Agent and to the parameter sheet "Execution Environment      |           |              |                                                       |
      |           |             |           | Parameter Definition".                                                            |           |              |                                                       |
      |           |             |           | Required if "Ansible Execution Agent" is selected for :menuselection:`Execution   |           |              |                                                       |
      |           |             |           | engine` in :menuselection:`Ansible Common --> Interface Information`.             |           |              |                                                       |
      |           +             +-----------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      |           |             | ansible-\ | Enter the ansible-builder parameters used when building an execution environment  | －        | Manual input | Maximum length 4000 bytes                             |
      |           |             | builder   | with ansible-builder in Ansible Execution Agent.                                  |           |              |                                                       |
      |           |             | parame\   | For details, refer to the ansible-builder manual.                                 |           |              |                                                       |
      |           |             | ters      |                                                                                   |           |              |                                                       |
      |           +-------------+-----------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      |           | Ansible     | Execution | The execution environments built in Ansible Automation Controller are displayed.  | －        | List         | As described in the Description column.               |
      |           | Automation  | Environ\  | Select the execution environment to use.                                          |           | selection    |                                                       |
      |           | Controller  | ment      | If not selected, the default execution environment configured in Ansible          |           |              |                                                       |
      |           | Usage Info  | (Note 2)  | Automation Controller is used.                                                    |           |              |                                                       |
      +-----------+-------------+-----------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      | Remarks                             | Free-form field.                                                                  | －        | Manual input | Maximum length 4000 bytes                             |
      +-------------------------------------+-----------------------------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+

   .. tip:: | Note 1: When "become: yes" is set in the header section
       | The following setting is required on the target.
       | Set the sudo privilege of the login user in :file:`/etc/sudoers` with NOPASSWD.
       |
       | 　　　**Demo_user ALL=(ALL) NOPASSWD:ALL**

   .. tip:: | Note 2: Select from the data obtained by ":ref:`ansible_common_aac_sync`".

   .. warning:: | If "True" is selected for :menuselection:`WinRM connection`, all connected hosts are regarded as Windows Server.


.. _ansible_legacy_playbook_file_list:

Playbook Collection
~~~~~~~~~~~~~~~~~~~

#. | Maintain (view/register/update/discard) Playbooks created by users.
   | For how to write Playbooks, refer to ":ref:`ansible_legacy_write_playbook_ansible_legacy`".
   | Sample Playbooks intended to improve convenience are registered in the Playbook Collection in the initial state.
   | The Playbook material names of the sample Playbooks are prefixed with "~[Exastro standard]".
   | You can use the sample Playbooks by linking them to a Movement.

   .. figure:: /images/ja/ansible-legacy/playbook_list/playbook_listv2-8.png
      :width: 800px
      :alt: Submenu screen (Playbook Collection)

      Submenu screen (Playbook Collection)

#. | Register a Playbook with the :guilabel:`Register` button.

   .. figure:: /images/ja/ansible-legacy/playbook_list/registration_playbook_list_v2-8.gif
      :width: 800px
      :alt: Registration screen (Playbook Collection)

      Registration screen (Playbook Collection)

#. | The items on the registration screen are as follows.

   .. table:: Registration screen item list (Playbook Collection)
      :widths: 10 15 60 10 10 20
      :align: left

      +-----------------------------------+-------------------------------------------------------------------------------------+-----------+--------------+------------------------+
      | Item                              | Description                                                                         | Required  | Input method | Constraints            |
      +===================================+=====================================================================================+===========+==============+========================+
      | Item No.                          | A 36-character string that is automatically numbered at registration is displayed.  | －        | Auto-input   | －                     |
      +-----------------------------------+-------------------------------------------------------------------------------------+-----------+--------------+------------------------+
      | Playbook material name            | Enter the name of the Playbook material managed by ITA.                             | ○         | Manual input | Maximum length 255     |
      |                                   |                                                                                     |           |              | bytes                  |
      +-----------------------------------+-------------------------------------------------------------------------------------+-----------+--------------+------------------------+
      | Playbook material                 | Upload the created Playbook file.                                                   | ○         | File         | Maximum size 100 MB    |
      |                                   | Create the Playbook file to be uploaded with UTF-8 character encoding without BOM.  |           | selection    |                        |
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

.. warning:: | **Timing of extracting variables defined in a Playbook**
   | Variables defined in a Playbook file are extracted by internal processing. For the extracted variables, specific values can be registered in ":ref:`ansible_legacy_substitution_value_auto_registration_setting`".
   | The extraction is not performed in real time, so it **may take time** before the variables can be handled in ":ref:`ansible_legacy_substitution_value_auto_registration_setting`".

.. _ansible_legacy_movement_details:

Movement playbook link
~~~~~~~~~~~~~~~~~~~~~~

#. | Maintain (view/register/update/discard) the Playbooks included in a Movement.

   .. figure:: /images/ja/ansible-legacy/movement_playbook_link/movement_playbook_link.png
      :width: 800px
      :alt: Submenu screen (Movement playbook link)

      Submenu screen (Movement playbook link)

#. | Register the Playbooks included in a Movement with the :guilabel:`Register` button.

   .. figure:: /images/ja/ansible-legacy/movement_playbook_link/registration_movement_playbook_link.gif
      :width: 800px
      :alt: Registration screen (Movement playbook link)

      Registration screen (Movement playbook link)


#. | The items on the registration screen are as follows.

   .. list-table:: Registration screen item list (Movement playbook link)
      :widths: 10 50 10 10 10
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
        - | The :menuselection:`Movement name` registered in :menuselection:`Ansible-Legacy --> Movement List` is displayed.
          | Select a Movement.
        - ○
        - List selection
        - As described in the Description column.
      * - Playbook material
        - | The :menuselection:`Playbook material name` registered in :menuselection:`Ansible-Legacy --> Playbook Collection` is displayed.
          | Select the Playbook material to be included in the Movement.
        - ○
        - List selection
        - As described in the Description column.
      * - Include order
        - | Enter the execution order (1 or more) of the Playbook material.
          | The Playbook materials are executed in the entered include order (ascending).
        - ○
        - Manual input
        - 1 to 2,147,483,647
      * - Remarks
        - Free-form field.
        - －
        - Manual input
        - Maximum length 4000 bytes


.. _ansible_legacy_substitution_value_auto_registration_setting:

Substitution Value Auto-Registration Settings
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#. | Manage (view/register/update/discard) the links between the setting values of parameter sheet items and Movement variables.
   | The registered information is reflected in :menuselection:`Ansible-Legacy --> Substitution Value List` and :menuselection:`Ansible-Legacy --> Target Hosts` when execution is performed.

   .. figure:: /images/ja/ansible-legacy/substitution_value_automatic_setting/substitution_value_auto_registration_setting.png
      :width: 800px
      :alt: Submenu screen (Substitution Value Auto-Registration Settings)

      Submenu screen (Substitution Value Auto-Registration Settings)

#. | Register the link between the setting value of a parameter sheet item and a Movement variable with the :guilabel:`Register` button.

   .. figure:: /images/ja/ansible-legacy/substitution_value_automatic_setting/registration_substitution_value_automatic_setting.gif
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
      |                 |                 | Parameter Sheet(Host/Operation) in :menuselection:`Parameter Sheet |                                              |              |                             |
      |                 |                 | Creation --> Parameter sheet definition and creation --> Target to |                                              |              |                             |
      |                 |                 | create`.                                                           |                                              |              |                             |
      |                 +-----------------+--------------------------------------------------------------------+----------------------------------------------+--------------+-----------------------------+
      |                 | Substitution    | If the parameter sheet is a bundle, enter the                      | :ref:`Note 1                                 | Manual input | 1 to 2,147,483,647          |
      |                 | order           | :menuselection:`Substitution order` registered in the parameter    | <ansible_legacy_parashi_substitution>`       |              |                             |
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
      |                                   | :menuselection:`Ansible-Legacy --> Movement List` is displayed.    |                                              | selection    | Description column.         |
      |                                   |                                                                    |                                              |              |                             |
      |                                   | Select a Movement.                                                 |                                              |              |                             |
      +-----------------+-----------------+--------------------------------------------------------------------+----------------------------------------------+--------------+-----------------------------+
      | IaC Variable    | Movement        | The variables used in the materials registered in                  | ○                                            | List         | As described in the         |
      | (To)            | name:Variable   | :menuselection:`Ansible-Legacy --> Movement playbook link` are     |                                              | selection    | Description column.         |
      |                 | name            | displayed.                                                         |                                              |              |                             |
      |                 |                 |                                                                    |                                              |              |                             |
      |                 |                 | Select the variable to which you want to link the specific value   |                                              |              |                             |
      |                 |                 | of the item selected in :menuselection:`Parameter Sheet (From)`.   |                                              |              |                             |
      |                 +-----------------+--------------------------------------------------------------------+----------------------------------------------+--------------+-----------------------------+
      |                 | Substitution    | Enter this if the variable has multiple specific values.           | :ref:`Note 2 <ansible_legacy_substitution>`  | Manual input | 1 to 2,147,483,647          |
      |                 | order           |                                                                    |                                              |              |                             |
      |                 |                 | Enter the substitution order (1 or more) of the specific values.   |                                              |              |                             |
      |                 |                 | They are substituted in ascending order of the entered values.     |                                              |              |                             |
      |                 |                 | Enter a substitution order (1 or more) even if there are no        |                                              |              |                             |
      |                 |                 | multiple specific values.                                          |                                              |              |                             |
      +-----------------+-----------------+--------------------------------------------------------------------+----------------------------------------------+--------------+-----------------------------+
      | NULL linkage                      | Select whether to register a NULL (blank) value in                 | －                                           | List         | As described in the         |
      |                                   | :menuselection:`Ansible-Legacy --> Substitution Value List` when   |                                              | selection    | Description column.         |
      |                                   | the specific value in the parameter sheet is NULL (blank).         |                                              |              |                             |
      |                                   |                                                                    |                                              |              |                             |
      |                                   | + | True                                                           |                                              |              |                             |
      |                                   |   | Registered in :menuselection:`Ansible-Legacy --> Substitution  |                                              |              |                             |
      |                                   |     Value List` regardless of the value in the parameter sheet.    |                                              |              |                             |
      |                                   |                                                                    |                                              |              |                             |
      |                                   | + | False                                                          |                                              |              |                             |
      |                                   |   | Registered in :menuselection:`Ansible-Legacy --> Substitution  |                                              |              |                             |
      |                                   |     Value List` only if a value is entered in the parameter sheet. |                                              |              |                             |
      |                                   |                                                                    |                                              |              |                             |
      |                                   | If not selected, the value of :menuselection:`NULL linkage` in     |                                              |              |                             |
      |                                   | :menuselection:`Ansible Common --> Interface Information` is       |                                              |              |                             |
      |                                   | applied.                                                           |                                              |              |                             |
      +-----------------------------------+--------------------------------------------------------------------+----------------------------------------------+--------------+-----------------------------+
      | Remarks                           | Free-form field.                                                   | －                                           | Manual input | Maximum length 4000 bytes   |
      +-----------------------------------+--------------------------------------------------------------------+----------------------------------------------+--------------+-----------------------------+

.. _ansible_legacy_parashi_substitution:

.. tip:: | Note 1: Required only when using a parameter sheet (bundle)
   | When linking an item with repeat settings in a parameter sheet (bundle) to a Movement variable, you must enter the substitution order of Parameter Sheet (From) in :menuselection:`Ansible-Legacy --> Substitution Value Auto-Registration Settings`.
   | The relationship between a parameter sheet (bundle) and the substitution value auto-registration settings is shown in the following figure.

   .. figure:: /images/ja/diagram/parameter.png
      :width: 600px
      :alt: How to register substitution value auto-registration settings when using a parameter sheet (bundle)


.. _ansible_legacy_substitution:

.. tip:: | Note 2 **Entering the substitution order**

   | In Ansible-Legacy, if the substitution order is not entered, the variable is treated as a normal variable.
   | If the substitution order is entered, the variable is treated as a variable with multiple specific values. For a variable with multiple specific values, enter the substitution order even if multiple
   | specific values are not needed (even if one specific value is enough).
   | The substitution orders for a particular variable with multiple specific values do not need to be consecutive.
   | If they are not consecutive, they are processed with the gaps closed.
   |
   | e.g.) When executing with substitution orders entered for variables with multiple specific values

   #. | In :menuselection:`Ansible-Legacy --> Substitution Value Auto-Registration Settings`, link the setting values of the items registered in the parameter sheet with the variables in the Playbook.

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

.. tip:: | **Output to the host variable file**
   | Only the variables registered in the substitution value auto-registration settings are output to the host variable file at execution.
   | Execution is performed even if a variable used in the Playbook is not registered in the substitution value auto-registration settings, but the execution of Ansible may fail with an undefined variable error.

.. _ansible_legacy_file_and_templete:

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
         :alt: Parameter sheet definition/creation screen

         Parameter sheet definition/creation screen

      .. table:: Contents registered in the sample parameter sheet
         :align: left

         +----------------+------------------------+-----------------+---------------------+
         | **Host name**  | **Operation name**     | **Parameter**                         |
         |                |                        +-----------------+---------------------+
         |                |                        | **File List**   | **Template List**   |
         +================+========================+=================+=====================+
         | test-host      | test-ope               | CPF_test        | TPF_sample          |
         +----------------+------------------------+-----------------+---------------------+

   #. | In :menuselection:`Ansible-Legacy --> Substitution Value Auto-Registration Settings`, link the setting values of the items registered in the parameter sheet of step 2 with the Playbook variables, and execute from :menuselection:`Ansible-Legacy --> Execution`.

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

   #. | With the :guilabel:`Check Substitution Values` button in :menuselection:`Ansible-Legacy --> Check operation status`, you can confirm that '{{ CPF_test }}' and '{{ TPF_sample }}' are reflected in the specific values.

      .. figure:: /images/ja/ansible-legacyrole/assigned_value_management/general_operations_note.png
         :width: 800px
         :alt: Substitution Value List in Check operation status

         Substitution Value List in Check operation status

.. tip::
 For the items subject to linkage in the substitution value auto-registration settings, refer to :ref:`About the items subject to linkage in the substitution value auto-registration settings <About_linkage_target_items_for_substitution_value_auto-registration_setting>`.

.. _ansible_legacy_execution:

Execution
~~~~~~~~~

| Select the target Movement from the Movement List.
| Select the target operation from the Operation List.
| There are three execution types. Clicking the button for the execution type moves to :menuselection:`Ansible-Legacy --> Check operation status`, where the execution is performed.

.. figure:: /images/ja/ansible-legacy/execution/execution_screen_v2_5.gif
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
   | Clicking the :guilabel:`Check parameters` button does not actually perform the provisioning work on the target. Instead, the information linked to the target operation and Movement, from the information registered in :menuselection:`Ansible-Legacy --> Substitution Value Auto-Registration Settings`, is reflected in :menuselection:`Ansible-Legacy --> Substitution Value List` and :menuselection:`Ansible-Legacy --> Target Hosts` so that you can check it.

.. tip:: |  **Specifying a reserved date and time**
   | You can reserve an execution by entering a "Time book".
   | Only a future date and time can be entered for the "Time book".


.. _ansible_legacy_check_operation_status:

Check operation status
~~~~~~~~~~~~~~~~~~~~~~

| Monitor the execution status of the work.

.. figure:: /images/ja/ansible-legacy/check_work_status/check_operation_status_v2_9.png
   :width: 800px
   :alt: Submenu screen (Check operation status)

   Submenu screen (Check operation status)

#. | **Execution status display**
   | The "Status" corresponding to the execution status is displayed.
   | Details of the execution status are also displayed in the execution log and error log.
   | "Execution type" displays "Normal" for execution, "Dry run" for a dry run, and "Check parameters" for a parameter check.
   | If the status ends with an unexpected error, a message is displayed in the error log.
   | "Caller conductor" displays which Conductor executed the work when it was executed from a Conductor. It is blank when executed directly from Ansible-Legacy.

#. | **Check target hosts**
   | The :guilabel:`Check Target Hosts` button displays :menuselection:`Ansible-Legacy --> Target Hosts`, showing the hosts filtered by the target operation and Movement.

#. | **Check substitution values**
   | The :guilabel:`Check Substitution Values` button displays :menuselection:`Ansible-Legacy --> Substitution Value List`, showing the variables and specific values filtered by the target operation and Movement.

#. | **Emergency stop/Cancel reservation**
   | The :guilabel:`Emergency Stop` button stops the provisioning work.
   | For work with a "reserved execution" that has not yet been executed, the :guilabel:`Cancel Reservation` button is displayed. The :guilabel:`Cancel Reservation` button cancels the reserved execution.

#. | **Execution log display**
   | When executed with Ansible Automation Controller, the Playbook is executed per target unit grouped by the item values of :menuselection:`User`, :menuselection:`Password`, :menuselection:`SSH private key file`, :menuselection:`Passphrase`, :menuselection:`Connection type`, and :menuselection:`Instance group` in :menuselection:`Ansible Common --> Device List` of the target, and the Ansible execution log is split.
   | Furthermore, if you specify the number of job slices in :menuselection:`Option parameters` in :menuselection:`Ansible Common --> Interface Information` or :menuselection:`Ansible-Legacy --> Movement List`, the grouped targets are further split by the number of job slices, the Playbook is executed, and the Ansible execution log is also split.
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
   | For the structure of the input data, refer to ":ref:`ansible_legacy_the_linkage_between_the_input_data_used_during_ansible_execution_and_ita_menu`".

#. | **Result data**
   | You can download the execution log, error log, and other files.
   | For the structure of the result data, refer to ":ref:`ansible_legacy_the_linkage_between_the_output_data_used_during_ansible_execution_and_ita_menu`".

#. | **Collection status**
   | The status of the collection function and the collection log are displayed.
   | "Status" displays one of "Collected", "Collected (with notification)", "Not applicable", or "Collection error" depending on the execution status of the collection function.
   | From the link of the log file name displayed in "Collection log", you can download the log of the collection function.
   | For details on the collection function and statuses, refer to ":ref:`about_collect_status`".

.. _ansible_legacy_execution_list:

Execution List
~~~~~~~~~~~~~~

| You can view the history of the work.
| Specify conditions and click the :guilabel:`Filter` button to view the history of matching work.
| The :guilabel:`Details` button moves to :menuselection:`Ansible-Legacy --> Check operation status`, where you can view the details of the execution status.

.. figure:: /images/ja/ansible-legacy/work_management/execution_list_v2_5.png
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
      |                                                                               | :guilabel:`Emergency Stop` button in :menuselection:`Ansible-Legacy -->      |
      |                                                                               | Check operation status`.                                                     |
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
      |                     +                               +-------------------------+------------------------------------------------------------------------------+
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


.. _ansible_legacy_target_host:

Target Hosts
~~~~~~~~~~~~

#. | You can view the target hosts of each execution.

   .. figure:: /images/ja/ansible-legacy/work_taget_host/target_host.png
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


.. _ansible_legacy_substitution_value_list:

Substitution Value List
~~~~~~~~~~~~~~~~~~~~~~~

#. | You can view the specific values of the variables of each execution.


   .. figure:: /images/ja/ansible-legacy/assigned_value_management/substitution_value_list.png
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


.. _ansible_legacy_write_playbook_ansible_legacy:


Writing Playbooks (Ansible-Legacy)
==================================

| The Playbooks uploaded in ":ref:`ansible_legacy_playbook_file_list`" are executed in include format from the master Playbook generated by ITA.
| The master Playbook created by ITA consists of a header section and a tasks section.

Header section
--------------

| The Playbook to be uploaded does not need to include a header section.
| The header section has default values, but they can be changed in :menuselection:`Header section` in :menuselection:`Ansible-Legacy --> Movement List`.
|
| ▼Default values of the header section

.. code-block:: yaml

     - hosts: all
       remote_user: "{{ __loginuser__ }}"
       gather_facts: no
       become: yes
     # "become: yes" is omitted for winrm connections.

tasks section
-------------

| The uploaded Playbooks are executed in include format from the master Playbook generated by ITA.
| For the basic Playbook format, refer to the official Ansible manual.
|
| e.g.) Example of a Playbook to upload

.. code-block:: yaml

   - name: comment
     template:
       src:   "{{ item.src }}"
       dest:  "{{ item.dest }}"
       owner: "{{ item.owner is none |ternary('root', item.owner) }}"
       group: "{{ item.group is none |ternary('bacula', item.group) }}"
       mode:  "{{ item.mode is none |ternary('0654', item.mode) }}"


| The uploaded Playbooks are included according to the :menuselection:`Include order` in :menuselection:`Ansible-Legacy --> Movement playbook link`.

.. figure:: /images/ja/diagram/legacy_session.png
   :align: center
   :width: 8.85417in
   :height: 6.67187in


Appendix
========

.. _ansible_legacy_the_linkage_between_the_input_data_used_during_ansible_execution_and_ita_menu:

Linkage between the input data used during Ansible execution and ITA menus
--------------------------------------------------------------------------

| Information is extracted from each ITA menu to create the input data required for Ansible execution. At this time, the :menuselection:`Password` in :menuselection:`Ansible Common --> Device List` and the specific values of variables whose :menuselection:`Sensitive setting` is set to "True" in :menuselection:`Ansible-Legacy --> Substitution Value List` are encrypted with ansible-vault.
| The "input data" can be downloaded in ZIP format from :menuselection:`Populated data` in :menuselection:`Ansible-Legacy --> Check operation status`.
| By extracting the downloaded input data to a specified directory, you can also run Ansible directly.
|
| The relationship between the various data and ITA menus is as follows.

Ansible-Legacy input data
~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Ansible-Legacy input data
   :widths: 20 20 30 40 20
   :header-rows: 1
   :align: left

   * - Menu group
     - Menu
     - Item
     - Path when extracted to a directory
     - Remarks
   * - Ansible-Legacy
     - Playbook Collection
     - Playbook
     - /child_playbooks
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
   * - Ansible-Legacy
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
   * - Ansible-Legacy
     - Substitution Value List
     - Variable name/Specific value
     - /host_vars
     -
   * - Ansible-Legacy
     - Template List
     - Template embedded variable
     - /host_vars
     -
   * - Ansible-Legacy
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
   * - Ansible-Legacy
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
   * - Ansible-Legacy
     - Movement playbook link
     - Playbook name/Include order
     - /playbook.yml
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

.. _ansible_legacy_the_linkage_between_the_output_data_used_during_ansible_execution_and_ita_menu:

Result data created during Ansible execution
--------------------------------------------

| The result of running the "input data" with Ansible is saved as "result data" in ZIP format.
| The "result data" can be downloaded in ZIP format from :menuselection:`Result data` in :menuselection:`Ansible-Legacy --> Check operation status`.


List of files saved in Legacy result data
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: List of files saved in Ansible-Legacy result data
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
