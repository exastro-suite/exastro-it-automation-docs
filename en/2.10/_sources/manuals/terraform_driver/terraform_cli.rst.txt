====================
Terraform CLI driver
====================

Introduction
============

| This document describes the functions and operation methods of the Terraform CLI driver.
| For an overview of Terraform and the Terraform driver, and for functions common to the Terraform Cloud/EP driver, see :doc:`./terraform_common`.

Console menu structure
======================

| This chapter describes the menu structure used by the Terraform CLI driver.

Menu / screen list
------------------

#. | **Basic Console menu**
   | The following lists the Basic Console menu used by the Terraform CLI driver.

   .. list-table:: Basic Console menu / screen list
      :widths: 1 2 2 5
      :header-rows: 1
      :align: left

      * - No
        - Menu group
        - Menu / screen
        - Description
      * - 1
        - Basic Console
        - Operation List
        - You can maintain (view / register / update / discard) the Operation List.


#. | **Terraform CLI driver menu**
   | The following lists the Terraform CLI driver menu.

   .. table::  Terraform CLI driver menu / screen list
      :widths: 1 2 2 5
      :align: left

      +--------+----------------+-------------------------+----------------------------------------------+
      | **No** | **Menu group** | **Menu / screen**       | **Description**                              |
      +========+================+=========================+==============================================+
      | 1      | Terraform CLI  | Interface               | Manages the information for work execution.  |
      |        |                | Information             |                                              |
      +--------+                +-------------------------+----------------------------------------------+
      | 2      |                | Workspace list          | Manages the information of the Workspaces    |
      |        |                |                         | used by Terraform.                           |
      +--------+                +-------------------------+----------------------------------------------+
      | 3      |                | Movement List           | Manages the Movement list.                   |
      +--------+                +-------------------------+----------------------------------------------+
      | 4      |                | Module Materials        | Manages Module files.                        |
      +--------+                +-------------------------+----------------------------------------------+
      | 5      |                | Movement-Module Link    | Manages the links between Movements and      |
      |        |                |                         | Module materials.                            |
      +--------+                +-------------------------+----------------------------------------------+
      | 6      |                | Nested variable         | Manages the maximum number of repetitions of |
      |        |                | list                    | member variables when the type of a variable |
      |        |                |                         | defined in a tf file registered in Module    |
      |        |                |                         | Materials is list or set, and list, set,     |
      |        |                |                         | tuple, or object is defined within that      |
      |        |                |                         | variable.                                    |
      +--------+                +-------------------------+----------------------------------------------+
      | 7      |                | Substitution Value      | Manages the Movements and variables to which |
      |        |                | Auto-Registration       | the items and values for each Operation      |
      |        |                | Settings                | registered in the parameter sheet menus are  |
      |        |                |                         | linked.                                      |
      +--------+                +-------------------------+----------------------------------------------+
      | 8      |                | Work Execution          | Select a Movement and an Operation to        |
      |        |                |                         | execute and instruct execution.              |
      +--------+                +-------------------------+----------------------------------------------+
      | 9      |                | Execution list          | Manages the work execution history.          |
      +--------+                +-------------------------+----------------------------------------------+
      | 10     |                | Check operation status  | Displays the work execution status.          |
      +--------+                +-------------------------+----------------------------------------------+
      | 11     |                | Substitution value      | Manages the substitution values of           |
      |        |                | list                    | variables.                                   |
      +--------+                +-------------------------+----------------------------------------------+
      | 12     |                | Module-Variable Link    | Manages the links between Module variables   |
      |        |                | (\*1)                   | and Module materials.                        |
      +--------+                +-------------------------+----------------------------------------------+
      | 13     |                | Member Variable         | Manages member variables.                    |
      |        |                | Management (\*1)        |                                              |
      +--------+                +-------------------------+----------------------------------------------+
      | 14     |                | Movement-Variable       | Manages the links between Movements and      |
      |        |                | Link (\*1)              | variables.                                   |
      +--------+                +-------------------------+----------------------------------------------+
      | 15     |                | Movement-Member         | Manages the links between Movements and      |
      |        |                | Variable Link (\*1)     | member variables.                            |
      +--------+----------------+-------------------------+----------------------------------------------+

   .. note::
      | \*1 Hidden menus are menus in which data is registered and updated by internal functions.
      | They are set as menus that are not displayed when the Terraform CLI driver function is installed.
      | To display hidden menus, perform the restore process for each menu in :menuselection:`Management Console-->Role/Menu Link Management`. For details, see :doc:`../it_automation_base/management_console`.


Usage procedures
================

| This section describes the usage procedures for each Terraform CLI menu.

Terraform CLI work flow
-----------------------

| The standard work flow for each Terraform CLI menu is as follows.
| Details of each task are described in the following sections.

.. figure:: /images/ja/terraform_cli_driver/common/work_flow.png
   :align: left
   :width: 600px
   :alt: Work flow

-  **Work flow details and references**

   #. | **Register the input Operation name**
      | From the Operation List screen of the Basic Console, register the input Operation name for the work.
      | For details, see :ref:`terraform_cli_operation_list`.

   #. | **Register interface information**
      | Set the information for work execution.
      | For details, see :ref:`terraform_cli_interface_information`.

   #. | **Register and link a Workspace**
      | Register the information of the Workspace used by Terraform.
      | For details, see :ref:`terraform_cli_workspace_list`.

   #. | **Register a Movement**
      | Register a Movement for the work.
      | For details, see :ref:`terraform_cli_movement_list`.

   #. | **Register Module materials**
      | Register the Module files to be executed in the work.
      | For details, see :ref:`terraform_cli_module_list`.

   #. | **Specify Module materials for the Movement**
      | Specify Module materials for the registered Movement.
      | For details, see :ref:`terraform_cli_movement_module_link`.

   #. | **Set the maximum number of repetitions (as necessary)**
      | Set the maximum number of repetitions of member variables.
      | For details, see :ref:`terraform_cli_nested_variable`.

   #. | **Create a parameter sheet**
      | From the "Parameter sheet definition and creation" screen of Parameter sheet create, create a parameter sheet for registering the data used to configure the target servers of the work.
      | For details, see :doc:`../create_param/menu_creation`.

   #. | **Register data in the parameter sheet**
      | From the parameter sheet screen created in the previous step in the Menu group for input, register the data used to configure the target servers of the work.
      | For details, see :doc:`../create_param/menu_creation`.

   #. | **Substitution value auto-registration settings**
      | From the Substitution Value Auto-Registration Settings screen, link the setting values of the items for each Operation registered in the parameter sheet with the variables of the Movement.
      | For details, see :ref:`terraform_cli_substitution_value_auto_registration_setting`.

   #. | **Execute the work**
      | From the Work Execution screen, select a Movement and an input Operation and execute the process.
      | For details, see :ref:`terraform_cli_execution`.

   #. | **Check the work status**
      | From the Check operation status screen, the status of the executed work is displayed in real time. You can also perform an emergency stop of the work and monitor the execution log and the error log.
      | For details, see :ref:`terraform_cli_check_operation_status`.

   #. | **Check the work history**
      | From the Execution list screen, a list of executed work is displayed and you can check the history.
      | For details, see :ref:`terraform_cli_execution_list`.


Description of functions and operation methods
==============================================

| This chapter describes the functions of each menu used by the Terraform CLI driver.

Basic Console
-------------

| This section describes operations in the Basic Console.
| For this task, refer to :doc:`../it_automation_base/basic_console` and perform the task within the Basic Console screens.

.. _terraform_cli_operation_list:

Operation List
**************

| In :menuselection:`Basic Console-->Operation List`, you manage the Operations executed by the orchestrator. Select the task from the menu within the Basic Console.
| For details on the registration method, see :doc:`../it_automation_base/basic_console` in the related manuals.

.. figure:: /images/ja/basic_console/operation_list/register.png
   :width: 800px
   :alt: Submenu screen (Operation List)

   Submenu screen (Operation List)


Terraform CLI driver menu
-------------------------

| This section describes operations in the Terraform CLI driver menu.

.. _terraform_cli_interface_information:

Interface Information
*********************

#. | In :menuselection:`Terraform CLI-->Interface Information`, you can maintain (view / update) the information for work execution.

   .. figure:: /images/ja/terraform_cli_driver/operation_method_explanation/interface_information_menu.png
      :width: 800px
      :alt: Submenu screen (Interface Information)

      Submenu screen (Interface Information)

#. | Register the interface information with the :guilabel:`Edit` button.

   .. figure:: /images/ja/terraform_cli_driver/operation_method_explanation/interface_information_register.gif
      :width: 800px
      :alt: Registration screen (Interface Information)

      Registration screen (Interface Information)

#. | The items on the Interface Information screen are as follows.
   | If work is executed while the interface information is not registered, or while multiple records are registered, the work execution results in an unexpected error.

   .. list-table:: Registration screen item list (Interface Information)
         :widths: 1 6 1 1 1
         :header-rows: 1
         :align: left

         * - Item
           - Description
           - Required
           - Input method
           - Constraints
         * - NULL linkage
           - | Sets whether, when the specific value in the parameter sheet is NULL (blank) in the substitution value auto-registration settings, the registration to Substitution value list is performed with a NULL (blank) value.
             | This value is applied when "NULL linkage" in the Substitution Value Auto-Registration Settings menu is blank.
             | If "Enabled", registration to Substitution value list is performed regardless of the value in the parameter sheet.
             | If "Disabled", registration to Substitution value list is performed only when a value is entered in the parameter sheet.
           - ○
           - List selection
           - \-
         * - Status monitoring interval (unit: milliseconds)
           - | Enter the refresh interval of the logs displayed in :ref:`terraform_cli_check_operation_status`.
             | About 3000 milliseconds is normally recommended.
           - ○
           - Manual input
           - Minimum value 1000 milliseconds
         * - Number of progress display lines
           - | Enter the maximum number of lines of the progress log and error log displayed in :ref:`terraform_cli_check_operation_status`.
             | When the status is [Not executed], [Preparing], [Running], or [Running (delayed)], the logs are output with the specified number of lines.
             | When the status is [Completed], [Completed (error)], [Unexpected error], [Emergency stop], [Not executed (reserved)], or [Reservation cancelled], all logs are output regardless of the specified number of lines.
             | Tuning is required for each environment, but about 1000 lines is normally recommended.
           - ○
           - Manual input
           - \-
         * - Remarks
           - Free description field.
           - \-
           - Manual input
           - Maximum length 4000 bytes

.. _terraform_cli_workspace_list:

Workspace list
********************

#. | In :menuselection:`Terraform CLI-->Workspace list`, you maintain (view / register / update / delete resources of discarded items) the Workspaces used by Terraform.
   | A Workspace is used as the directory in which Terraform commands are executed.
   | When work is executed for the same Workspace, the state file generated by Terraform is managed per Workspace, which maintains idempotency.

   .. figure:: /images/ja/terraform_cli_driver/operation_method_explanation/workspace_list_menu.png
      :width: 800px
      :alt: Submenu screen (Workspace list)

      Submenu screen (Workspace list)

#. | Register the Workspace information with the :guilabel:`+ Register` button.

   .. figure:: /images/ja/terraform_cli_driver/operation_method_explanation/workspace_list_register.gif
      :width: 800px
      :alt: Registration screen (Workspace list)

      Registration screen (Workspace list)

#. | Clicking the "Delete resources" button moves to :ref:`terraform_cli_check_operation_status`, and resource deletion (terraform destroy) is executed for the target Workspace.

#. | The items on the Workspace list screen are as follows.

   .. table:: Registration screen item list (Workspace list)
      :widths: 1 1 1 4 1 1 1
      :align: left

      +----------------+----------+----------+------------------------------------------------+--------------+----------------+--------------------+
      | **Item**                             | **Description**                                | **Required** | **Input        | **Constraints**    |
      |                                      |                                                |              | method**       |                    |
      +================+==========+==========+================================================+==============+================+====================+
      | Workspace name                       | Enter the name of the Workspace.               | ○            | Manual input   | Maximum length 90  |
      |                                      |                                                |              |                | bytes              |
      |                                      | Only single-byte alphanumeric characters and   |              |                |                    |
      |                                      | the symbols _ and - (underscore and hyphen)    |              |                |                    |
      |                                      | can be used.                                   |              |                |                    |
      +----------------+----------+----------+------------------------------------------------+--------------+----------------+--------------------+
      | Work execution | Delete resources    | A button that deletes the resources configured | \-           | Button         | \-                 |
      |                |                     | and managed per Workspace.                     |              |                |                    |
      |                |                     |                                                |              |                |                    |
      |                |                     | Clicking it displays a confirmation dialog,    |              |                |                    |
      |                |                     | and clicking [OK] moves to                     |              |                |                    |
      |                |                     | :ref:`terraform_cli_check_operation_status`,   |              |                |                    |
      |                |                     | where the resources configured and managed for |              |                |                    |
      |                |                     | the target Workspace are deleted.              |              |                |                    |
      +----------------+----------+----------+------------------------------------------------+--------------+----------------+--------------------+
      | Remarks                              | Free description field.                        | \-           | Manual input   | Maximum length     |
      |                                      |                                                |              |                | 4000 bytes         |
      +----------------+----------+----------+------------------------------------------------+--------------+----------------+--------------------+

.. _terraform_cli_movement_list:

Movement List
*************

#. | In :menuselection:`Terraform CLI-->Movement List`, you maintain (view / register / update / discard) Movement names.
   | A Movement must be linked to a Workspace as Terraform Dedicated information, so the target must first be registered in :ref:`terraform_cli_workspace_list`.

   .. figure:: /images/ja/terraform_cli_driver/operation_method_explanation/movement_list_menu.png
      :width: 800px
      :alt: Submenu screen (Movement List)

      Submenu screen (Movement List)

#. | Register the Movement information with the :guilabel:`+ Register` button.

   .. figure:: /images/ja/terraform_cli_driver/operation_method_explanation/movement_list_register.gif
      :width: 800px
      :alt: Registration screen (Movement List)

      Registration screen (Movement List)

#. | The items on the Movement List screen are as follows.

   .. table:: Registration screen item list (Movement List)
      :widths: 2 1 4 1 1 1
      :align: left

      +--------------+--------------+----------------------------------------------+--------------+----------------+----------------------+
      | Item                        | Description                                  | Required     | Input method   | Constraints          |
      +==============+==============+==============================================+==============+================+======================+
      | Movement name               | Enter the name of the Movement.              | ○            | Manual input   | Maximum length 256   |
      |                             |                                              |              |                | bytes                |
      +--------------+--------------+----------------------------------------------+--------------+----------------+----------------------+
      | Orchestrator                | "Terraform CLI" is entered automatically.    | \-           | Automatic      | \-                   |
      |                             |                                              |              | input          |                      |
      +--------------+--------------+----------------------------------------------+--------------+----------------+----------------------+
      | Delay timer                 | Enter the specified period (1 or more, unit: | \-           | Manual input   | \-                   |
      |                             | minutes) if you want a warning to be         |              |                |                      |
      |                             | displayed with the status Delayed when the   |              |                |                      |
      |                             | Movement is delayed for the specified        |              |                |                      |
      |                             | period.                                      |              |                |                      |
      |                             |                                              |              |                |                      |
      |                             | If left blank, no warning is displayed.      |              |                |                      |
      +--------------+--------------+----------------------------------------------+--------------+----------------+----------------------+
      | Terraform    | Workspace    | Select the Workspace registered in           | ○            | List selection |                      |
      | usage        |              | :ref:`terraform_cli_workspace_list`.         |              |                |                      |
      | information  |              |                                              |              |                |                      |
      +--------------+--------------+----------------------------------------------+--------------+----------------+----------------------+
      | Remarks                     | Free description field.                      | \-           | Manual input   | Maximum length 4000  |
      |                             |                                              |              |                | bytes                |
      +--------------+--------------+----------------------------------------------+--------------+----------------+----------------------+


.. _terraform_cli_module_list:

Module Materials
****************

#. | In :menuselection:`Terraform CLI-->Module Materials`, you maintain (view / register / update / discard) the Modules created by the user.
   | For how to write Modules, see :ref:`terraform_common_module_description`.

   .. figure:: /images/ja/terraform_cli_driver/operation_method_explanation/module_list_menu.png
      :width: 800px
      :alt: Submenu screen (Module Materials)

      Submenu screen (Module Materials)

#. | Register the Module material information with the :guilabel:`+ Register` button.

   .. figure:: /images/ja/terraform_cli_driver/operation_method_explanation/module_loist_register.gif
      :width: 800px
      :alt: Registration screen (Module Materials)

      Registration screen (Module Materials)

#. | The items of Module Materials are as follows.

   .. list-table:: Registration screen item list (Module Materials)
      :widths: 2 4 1 1 2
      :header-rows: 1
      :align: left

      * - Item
        - Description
        - Required
        - Input method
        - Constraints
      * - Module material name
        - Enter the name of the Module material managed in ITA.
        - ○
        - Manual input
        - Maximum length 255 bytes
      * - Module material
        - Upload the created Module material.
        - ○
        - File selection
        - Maximum size 100 megabytes
      * - Remarks
        - Free description field.
        - \-
        - Manual input
        - Maximum length 4000 bytes

.. warning:: | **Timing of extracting the variables defined in Module files (files with the .tf extension)**
   | By internal processing, the variables defined in the registered Module files (files with the .tf extension) are extracted.
   | Once extracted, specific values can be registered for the variables in :ref:`terraform_cli_substitution_value_auto_registration_setting`.
   | The extraction does not happen in real time, so it **may take time** before the variables can be handled in :ref:`terraform_cli_substitution_value_auto_registration_setting`.


.. _terraform_cli_movement_module_link:

Movement-Module Link
********************

#. | In :menuselection:`Terraform CLI-->Movement-Module Link`, you maintain (view / register / update / discard) the links between the Movements registered in :ref:`terraform_cli_movement_list` and the Module materials registered in :ref:`terraform_cli_module_list`.
   | When the Movement is executed, the linked Module materials are applied.
   | Multiple Module materials can be linked to a Movement.

   .. figure:: /images/ja/terraform_cli_driver/operation_method_explanation/movement_module_link_menu.png
      :width: 800px
      :alt: Submenu screen (Movement-Module Link)

      Submenu screen (Movement-Module Link)

#. | Register the Movement-Module link with the :guilabel:`+ Register` button.

   .. figure:: /images/ja/terraform_cli_driver/operation_method_explanation/movement_module_link_register.gif
      :width: 800px
      :alt: Registration screen (Movement-Module Link)

      Registration screen (Movement-Module Link)

#. | The items of Movement-Module Link are as follows.

   .. list-table:: Registration screen item list (Movement-Module Link)
      :widths: 2 4 1 1 2
      :header-rows: 1
      :align: left

      * - Item
        - Description
        - Required
        - Input method
        - Constraints
      * - Movement name
        - | Select the Movement name registered in :ref:`terraform_cli_movement_list`.
        - ○
        - List selection
        - \-
      * - Module material
        - | Select the Module material registered in :ref:`terraform_cli_module_list`.
        - ○
        - List selection
        - \-
      * - Remarks
        - Free description field.
        - \-
        - Manual input
        - Maximum length 4000 bytes

.. _terraform_cli_nested_variable:

Nested variable list
************************
#. | In :menuselection:`Terraform CLI-->Nested variable list`, when the type of a variable defined in a tf file registered in Module Materials is list or set, and list, set, tuple, or object is defined within that variable, you can view and update the maximum number of repetitions of the member variables.
   | Because this menu is managed by internal functions based on Module Materials, records cannot be registered, discarded, or restored.
   | For an example of the variable nest management flow, see :ref:`terraform_nested_example`.

   .. figure:: /images/ja/terraform_cli_driver/operation_method_explanation/nested_variable_list_menu.png
      :width: 800px
      :alt: Submenu screen (Nested variable list)

      Submenu screen (Nested variable list)

#. | Update the maximum number of repetitions with the :guilabel:`+ Update` button.

   .. figure:: /images/ja/terraform_cli_driver/operation_method_explanation/nested_variable_list_register.gif
      :width: 800px
      :alt: Registration screen (Nested variable list)

      Registration screen (Nested variable list)

#. | The items of Nested variable list are as follows.

   .. list-table:: Registration screen item list (Nested variable list)
      :widths: 2 4 1 1 2
      :header-rows: 1
      :align: left

      * - Item
        - Description
        - Required
        - Input method
        - Constraints
      * - Variable name
        - The variables used in the Module materials registered in :ref:`terraform_cli_module_list` are displayed.
        - \-
        - Cannot be entered
        - \-
      * - Member variable name (with repetition)
        - If the target of variable nest management is a member variable, the member variable name is displayed. The member variable name is displayed by joining the variables of each level with ".".
        - \-
        - Cannot be entered
        - \-
      * - Maximum iteration count
        - | Enter the maximum number of repetitions of the array in the range of 1 to 1024.
          | The upper limit of the maximum number of repetitions can be changed within the range of 1 to 1024 with the setting value of the identification ID "MAXIMUM_ITERATION_TERRAFORM-CLI" in "Management Console - :ref:`system_setting`".
          | The initial value is set to the number of repetitions obtained from the value described in the default of the tf file.
          | If there is no default in the tf file, 1 is set.
          | If the Last updated by is not "Terraform CLI variable update function", the value is not changed by updates of the Module material.
        - ○
        - Manual input
        - Input value 1 to 1,024 (varies depending on the setting value in :ref:`system_setting`)
      * - Remarks
        - Free description field.
        - \-
        - Manual input
        - Maximum length 4000 bytes

.. warning::
    | \* The initial registration and the update of the number of repetitions do not happen in real time, so it **may take time** before the variables can be handled in :ref:`terraform_cli_substitution_value_auto_registration_setting`.

.. _terraform_cli_substitution_value_auto_registration_setting:

Substitution Value Auto-Registration Settings
*********************************************

#. | In :menuselection:`Terraform CLI-->Substitution Value Auto-Registration Settings`, you link the Parameter Sheet(Operation) sheets created with the parameter sheet creation function to the variables of Movements.
   | The registered information is reflected in :ref:`terraform_cli_substitution_value_list` at work execution by internal processing.


   .. figure:: /images/ja/terraform_cli_driver/operation_method_explanation/substitution_value_auto_registration_menu.png
      :width: 800px
      :alt: Submenu screen (Substitution Value Auto-Registration Settings)

      Submenu screen (Substitution Value Auto-Registration Settings)

#. | Register the substitution value auto-registration settings with the :guilabel:`+ Register` button.

   .. figure:: /images/ja/terraform_cli_driver/operation_method_explanation/substitution_value_auto_registration_register.gif
      :width: 800px
      :alt: Registration screen (Substitution Value Auto-Registration Settings)

      Registration screen (Substitution Value Auto-Registration Settings)

#. | The items on the registration screen are as follows.

   .. table:: Registration screen item list (Substitution Value Auto-Registration Settings)
      :widths: 1 1 1 4 1 1 1
      :align: left

      +----------------+----------+----------+------------------------------------------------+--------------+----------------+----------------------+
      | **Item**                             | **Description**                                | **Required** | **Input        | **Constraints**      |
      |                                      |                                                |              | method**       |                      |
      +================+==========+==========+================================================+==============+================+======================+
      | Parameter      | Menu                | The items of the parameter sheets (with        | ○            | List selection | \-                   |
      | sheet (From)   | group:Menu:Item     | Operation) created with the parameter sheet    |              |                |                      |
      |                |                     | creation function are displayed.               |              |                |                      |
      |                |                     |                                                |              |                |                      |
      |                |                     | Select the target item.                        |              |                |                      |
      |                |                     |                                                |              |                |                      |
      |                |                     | The selectable parameter sheets are the items  |              |                |                      |
      |                |                     | of the parameter sheets created as parameter   |              |                |                      |
      |                |                     | sheets (with Operation) in                     |              |                |                      |
      |                |                     | :menuselection:`Parameter sheet create -->     |              |                |                      |
      |                |                     | Parameter sheet definition and creation -->    |              |                |                      |
      |                |                     | Target to create`.                             |              |                |                      |
      +                +----------+----------+------------------------------------------------+--------------+----------------+----------------------+
      |                | Substitution order  | When the bundle of the parameter sheet (with   | \*1          | Manual input   | Integer from 1 to    |
      |                |                     | Operation) created with the parameter sheet    |              |                | 2147483647           |
      |                |                     | creation function is enabled, enter the        |              |                |                      |
      |                |                     | substitution order registered in the parameter |              |                |                      |
      |                |                     | sheet.                                         |              |                |                      |
      +----------------+----------+----------+------------------------------------------------+--------------+----------------+----------------------+
      | Registration method                  | Value type: Select when the setting value of   | ○            | List selection | \-                   |
      |                                      | the item is to be the specific value of the    |              |                |                      |
      |                                      | linked variable.                               |              |                |                      |
      |                                      |                                                |              |                |                      |
      |                                      | Key type: Select when the name of the item is  |              |                |                      |
      |                                      | to be the specific value of the linked         |              |                |                      |
      |                                      | variable.                                      |              |                |                      |
      +----------------+----------+----------+------------------------------------------------+--------------+----------------+----------------------+
      | Movement name                        | The Movements registered in                    | ○            | List selection | \-                   |
      |                                      | :ref:`terraform_cli_movement_list` are         |              |                |                      |
      |                                      | displayed.                                     |              |                |                      |
      +----------------+----------+----------+------------------------------------------------+--------------+----------------+----------------------+
      | IaC variable   | Movement            | The variables used in the materials registered | ○            | List selection | \-                   |
      | (To)           | name:Variable name  | in :ref:`terraform_cli_movement_module_link`   |              |                |                      |
      |                |                     | are displayed.                                 |              |                |                      |
      |                |                     |                                                |              |                |                      |
      |                |                     | Select the variable to link to the specific    |              |                |                      |
      |                |                     | value.                                         |              |                |                      |
      +                +----------+----------+------------------------------------------------+--------------+----------------+----------------------+
      |                | HCL setting         | Select "False" or "True".                      | ○            | List selection | If the selected      |
      |                |                     |                                                |              |                | variable is of map   |
      |                |                     | By setting the HCL setting to "True", the      |              |                | type, it must be set |
      |                |                     | input value (specific value) of the parameter  |              |                | to "True".           |
      |                |                     | sheet can be set 1:1 regardless of the         |              |                |                      |
      |                |                     | variable type.                                 |              |                | If the Operation,    |
      |                |                     |                                                |              |                | Movement, and        |
      |                |                     | When the HCL setting is "True", "Member        |              |                | variable name match  |
      |                |                     | variable" and "Substitution order" cannot be   |              |                | those of other       |
      |                |                     | entered.                                       |              |                | records, the HCL     |
      |                |                     |                                                |              |                | setting value must   |
      |                |                     | The selected value is carried over when it is  |              |                | be the same.         |
      |                |                     | reflected in                                   |              |                |                      |
      |                |                     | :ref:`terraform_cli_substitution_value_list`   |              |                |                      |
      |                |                     | by internal processing.                        |              |                |                      |
      +                +----------+----------+------------------------------------------------+--------------+----------------+----------------------+
      |                | Movement            | Member variables are displayed according to    | \*2          | List selection | \-                   |
      |                | name:Variable       | the format of the variables used in the        |              |                |                      |
      |                | name:Member         | materials registered in                        |              |                |                      |
      |                | variable            | :ref:`terraform_cli_movement_module_link`.     |              |                |                      |
      |                |                     |                                                |              |                |                      |
      |                |                     | Select the member variable to link to the      |              |                |                      |
      |                |                     | specific value.                                |              |                |                      |
      +                +----------+----------+------------------------------------------------+--------------+----------------+----------------------+
      |                | Substitution order  | Required only for variable names and member    | \*3          | Manual input   | Blank, or an integer |
      |                |                     | variables to which multiple specific values    |              |                | from 1 to 2147483647 |
      |                |                     | can be set.                                    |              |                |                      |
      |                |                     |                                                |              |                |                      |
      |                |                     | Enter the substitution order (1 or more) of    |              |                |                      |
      |                |                     | the specific values. They are substituted in   |              |                |                      |
      |                |                     | ascending order of the entered values.         |              |                |                      |
      +----------------+----------+----------+------------------------------------------------+--------------+----------------+----------------------+
      | NULL linkage                         | Sets whether, when the specific value in the   | \-           | List selection | \-                   |
      |                                      | parameter sheet is NULL (blank), the           |              |                |                      |
      |                                      | registration to Substitution value list        |              |                |                      |
      |                                      | is performed with a NULL (blank) value.        |              |                |                      |
      |                                      |                                                |              |                |                      |
      |                                      | - If "Enabled", registration to Substitution   |              |                |                      |
      |                                      |   Value Management is performed regardless of  |              |                |                      |
      |                                      |   the value in the parameter sheet.            |              |                |                      |
      |                                      |                                                |              |                |                      |
      |                                      | - If "Disabled", registration to Substitution  |              |                |                      |
      |                                      |   Value Management is performed only when a    |              |                |                      |
      |                                      |   value is entered in the parameter sheet.     |              |                |                      |
      |                                      |                                                |              |                |                      |
      |                                      | - If blank, the "NULL linkage" value set in    |              |                |                      |
      |                                      |   :ref:`terraform_cli_interface_information`   |              |                |                      |
      |                                      |   is applied.                                  |              |                |                      |
      +----------------+----------+----------+------------------------------------------------+--------------+----------------+----------------------+
      | Remarks                              | Free description field.                        | \-           | Manual input   | Maximum length 4000  |
      |                                      |                                                |              |                | bytes                |
      +----------------+----------+----------+------------------------------------------------+--------------+----------------+----------------------+

| \*1: Required only when the bundle of the parameter sheet is enabled.
| \*2: Required only when the selected "Movement name:Variable name" has member variables and "HCL setting" is "False".
| \*3: Required only when the selected "Movement name:Variable name" and "Movement Name:Member variable name" are in a format that requires a substitution order.

.. note:: | **For parameter sheets with the bundle enabled**
   | When linking an item of a parameter sheet with the bundle enabled to a variable of a Movement, you must enter the substitution order of the Parameter sheet(From) in :menuselection:`Terraform CLI-->Substitution Value Auto-Registration Settings`.
   | The following diagram shows the relationship between a parameter sheet with the bundle enabled and the substitution value auto-registration settings.

   .. figure:: /images/ja/diagram/parameter_no_host.png
      :width: 600px
      :alt: How to register substitution value auto-registration settings when using a parameter sheet with the bundle enabled

      How to register substitution value auto-registration settings when using a parameter sheet with the bundle enabled

.. note:: | **About the member variable of IaC variable (To)**
   | It must be set when the variable type is object or tuple.
   | When you set a member variable, also set the specific values of all the member variables within the same variable.
   | Default values are not used even for other member variables for which no substitution value is set.
   | For details and specific examples, see "\*1 ... Member variable target" in :ref:`terraform_common_variable_type`.

.. note:: | **About the substitution order of IaC variable (To)**
   | It must be set when the variable type is list or set.
   | For details and specific examples, see "\*2 ... Substitution order target" in :ref:`terraform_common_variable_type`.

.. note:: | **About the HCL setting**
   | By setting the HCL setting to True, the input value (specific value) of the parameter sheet can be set 1:1 regardless of the variable type.
   | Also, when the variable type is map, registration is possible only with True.

.. tip:: 
 For the items that can be linked in the substitution value auto-registration settings, see :ref:`About the linkage target items for the substitution value auto-registration settings <About_linkage_target_items_for_substitution_value_auto-registration_setting>`.

.. _terraform_cli_execution:

Work Execution
**************

| In :menuselection:`Terraform CLI-->Work Execution`, you instruct work execution.
| Select a Movement from the Movement list and an Operation from the Operation list with the radio buttons, then press the :guilabel:`Execute work` button to move to :ref:`terraform_cli_check_operation_status` and execute the work.

.. figure:: /images/ja/terraform_cli_driver/operation_method_explanation/execution_menu.gif
   :width: 800px
   :alt: Submenu screen (Work Execution)

   Submenu screen (Work Execution)

#. | **Specifying the reservation date and time**
   | By entering the "Time book", you can reserve execution or Plan confirmation.
   | Only future dates and times can be registered in "Time book".

#. | **Specifying the Movement**
   | Select the Movement registered in :ref:`terraform_cli_movement_list`.

#. | **Specifying the Operation**
   | Select the Operation registered in :ref:`terraform_cli_operation_list`.

#. | **Execute**
   | Clicking the "Execute" button moves to "5.2.10 Check operation status" and the work is executed.
   | Terraform Apply is executed automatically after Terraform Plan is completed.

#. | **Confirm Plan**
   | Clicking the "Confirm Plan" button starts work execution in the same way as the "Execute" button, but only Terraform Plan is executed and Terraform Apply is not executed.

#. | **Confirm parameters**
   | Clicking the "Confirm parameters" button lets you check the values of the parameters to be input. Neither Terraform Plan nor Terraform Apply is executed.

.. tip:: | **About the Output block**
   | When work using a Module material that contains an Output block is executed from a Conductor, the contents written in the Output block are saved as a JSON file in the Conductor work directory path.
   | By using this file, a value output by Terraform in one Movement of the same Conductor can be used in another Movement.

   | **File path**
   | [Conductor work directory path]/[Conductor instance ID]/terraform_output_[Execution No.].json
   | Conductor work directory path ... The Conductor work directory path in the data linkage of Ansible ITA-specific variables
   | Conductor instance ID ... The Conductor instance ID in :ref:`conductor_conductor_job_list`
   | Execution No. ... The Execution No. in :ref:`terraform_cloud_ep_execution_list`

   | Description example

   +----------------------------------+
   | variable "VAR_sample" {          |
   |                                  |
   |   type = string                  |
   |                                  |
   |   default = "sample_string"      |
   |                                  |
   | }                                |
   |                                  |
   | output "output_sample" {         |
   |                                  |
   |   value = "${var.VAR_sample}"    |
   |                                  |
   | }                                |
   +----------------------------------+

   | Output example

   +----------------------------------+
   | {                                |
   |                                  |
   |   "output_sample": {             |
   |                                  |
   |     "sensitive": false,          |
   |                                  |
   |     "type": "string",            |
   |                                  |
   |     "value": "sample_string"     |
   |                                  |
   |   }                              |
   |                                  |
   | }                                |
   +----------------------------------+


.. _terraform_cli_check_operation_status:

Check operation status
**********************

| In :menuselection:`Terraform CLI-->Check operation status`, you monitor the execution status of work.

.. figure:: /images/ja/terraform_cli_driver/operation_method_explanation/operation_status_menu.png
   :width: 800px
   :alt: Submenu screen (Check operation status)

   Submenu screen (Check operation status)

#. | **Execution status display**
   | The status is displayed according to the execution state.
   | Details of the execution state are displayed in the execution log and the error log.
   | "Execution type" shows "Confirm Plan" for Plan confirmation, "Delete resources" for deletion of the resources configured and managed per Workspace (executed from :ref:`terraform_cli_workspace_list`), and "Normal" in all other cases.
   | If the status ends with an unexpected error, a message is displayed in the error log when the cause is an incomplete registration in :ref:`terraform_cli_interface_information` or in other web content.
   | For other errors, no message is displayed in the error log. In this case, the error information is recorded in the application log. Check the application log as necessary.

   | "Caller conductor" shows which Conductor executed the work. It is blank when the work was executed directly from the Terraform CLI driver.
   | "Execution user" shows the logged-in user who pressed the "Execute" button in the Work Execution menu.
   | \* When "Execution type" is "Delete resources", the following items are not set.

   - Caller conductor
   - Movement
   - Operation
   - Populated data

#. | **Check substitution values**
   | The :guilabel:`Check substitution values` button displays :ref:`terraform_cli_substitution_value_list`, narrowed down to the substitution values of the target Operation and Movement of the work.

#. | **Emergency stop / cancel reservation**
   | The :guilabel:`Emergency stop` button can stop the construction work.
   | For work with a "reserved execution" that has not yet started, the :guilabel:`Cancel reservation` button is displayed. The :guilabel:`Cancel reservation` button cancels the reserved execution.

#. | **Execution log display**
   | The following three types of log file names are shown in the execution log pull-down.
   | init.log: Execution log of Terraform Init
   | plan.log: Execution log of Terraform Plan
   | apply.log: Execution log of Terraform Apply

#. | **Log search**
   | The execution log and error log can be filtered.
   | Enter the string to search for in the filter text box of each log and check the "Show matching lines only" check box to display only the matching lines.
   | The refresh interval and the maximum number of displayed lines of the execution log and error log can be set with "Status monitoring interval (unit: milliseconds)" and "Number of progress display lines" in :ref:`terraform_cli_interface_information`.


#. | **Populated data**
   | You can download a zip file that contains files, in JSON format, listing the executed Module materials and the substitution values that were set.
   | The stored files are as follows.

   .. list-table:: Files stored in the input data
      :widths: 2 2 6
      :header-rows: 1
      :align: left

      * - Folder name
        - File name
        - Description
      * - \-
        - | (Input Module material file name)
        - | All input Module material files are stored directly under the zip file.
      * - \-
        - | terraform.tfvars
        - | A file that lists the "variable name (key)" and "specific value (value)" of each substitution value that was set.
          | Items whose Secure setting is True are not listed.

#. | **Result data**
   | You can download a zip file that contains the execution log, the error log, and the state file generated by Terraform.
   | The stored files are as follows.

   .. list-table:: Files stored in the result data
      :widths: 2 2 6
      :header-rows: 1
      :align: left

      * - Folder name
        - File name
        - Description
      * - \-
        - | init.log
        - | A log file containing the contents output to the execution log (init.log).
      * - \-
        - | plan.log
        - | A log file containing the contents output to the execution log (plan.log).
      * - \-
        - | apply.log
        - | A log file containing the contents output to the execution log (apply.log).
      * - \-
        - | error.log
        - | A log file containing the contents output to the error log.
      * - \-
        - | result.txt
        - | A file that records the progress used by internal functions during work execution.
      * - \-
        - | .terraform.lock.hcl
        - | A file generated by Terraform. Information about providers and modules is recorded in it.
      * - \-
        - | terraform.tfstate
        - | The state file generated by Terraform.
          | It is saved in an encrypted state.
      * - \-
        - | terraform.tfstate.backup
        - | A backup of the state file generated by Terraform.
          | It is saved in an encrypted state.

.. _terraform_cli_execution_list:

Execution list
***************

#. | In :menuselection:`Terraform CLI-->Execution list`, you can view the history of work.
   | Specify conditions and click the :guilabel:`Filter` button to display the work list table.
   | The :guilabel:`Details` button moves to :ref:`terraform_cli_check_operation_status`, where you can see the details of the execution state.

   .. figure:: /images/ja/terraform_cli_driver/operation_method_explanation/execution_list_menu.png
      :width: 800px
      :alt: Submenu screen (Execution list)

      Submenu screen (Execution list)

#. | The items on the Execution list screen are as follows.

   .. table:: Screen item list (Execution list)
      :widths: 1 1 1 4
      :align: left

      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | **Item**                                             | **Description**                                                      |
      +==================+================+==================+======================================================================+
      | Execution No.                                        | A 36-character string automatically assigned at work execution is    |
      |                                                      | displayed.                                                           |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Details                                              | Pressing the button moves to                                         |
      |                                                      | :ref:`terraform_cli_check_operation_status`, where you can check the |
      |                                                      | details of the execution state.                                      |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Execution type                                       | The execution type at work execution is displayed.                   |
      |                                                      |                                                                      |
      |                                                      | There are "Normal", "Confirm Plan", and "Confirm Parameter Sheet".   |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Status                                               | The status of the work execution is displayed.                       |
      |                                                      |                                                                      |
      |                                                      | There are "Not executed", "Not executed (reserved)", "Preparing",    |
      |                                                      | "Running", "Running (delayed)", "Completed", "Completed (error)",    |
      |                                                      | "Unexpected error", "Emergency stop", and "Reservation cancelled".   |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Execution user                                       | The name of the user who executed the work is displayed.             |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Register time                                        | The date and time when the work was registered are displayed.        |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Movement         | ID                                | The ID of the Movement is displayed.                                 |
      +                  +----------------+------------------+----------------------------------------------------------------------+
      |                  | Name                              | The name of the Movement is displayed.                               |
      +                  +----------------+------------------+----------------------------------------------------------------------+
      |                  | Delay timer                       | The value of the delay timer set for the Movement is displayed.      |
      +                  +----------------+------------------+----------------------------------------------------------------------+
      |                  | Terraform      | Workspace ID     | The ID of the Terraform Workspace set for the Movement is displayed. |
      +                  + usage          +------------------+----------------------------------------------------------------------+
      |                  | information    | Workspace Name   | The name of the Terraform Workspace set for the Movement is          |
      |                  |                |                  | displayed.                                                           |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Operation        | No.                               | The No. of the Operation is displayed.                               |
      +                  +----------------+------------------+----------------------------------------------------------------------+
      |                  | Name                              | The name of the Operation is displayed.                              |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Populated data                                       | The set of input data can be downloaded as a zip file.               |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Result data                                          | The set of result data can be downloaded as a zip file.              |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Operation status | Time book                         | If the work was executed with a reservation, the reservation date    |
      |                  |                                   | and time are displayed.                                              |
      +                  +----------------+------------------+----------------------------------------------------------------------+
      |                  | Time start                        | The start date and time of the work are displayed.                   |
      +                  +----------------+------------------+----------------------------------------------------------------------+
      |                  | Time end                          | The end date and time of the work are displayed.                     |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Remarks                                              | Free description field.                                              |
      +------------------+----------------+------------------+----------------------------------------------------------------------+

.. _terraform_cli_substitution_value_list:

Substitution value list
*****************************

#. | In :menuselection:`Terraform CLI-->Substitution value list`, you can view the specific values substituted for the variables of the Module materials used by the Movement linked to an Operation.

   .. figure:: /images/ja/terraform_cli_driver/operation_method_explanation/substitution_value_list_menu.png
      :width: 800px
      :alt: Submenu screen (Substitution value list)

      Submenu screen (Substitution value list)


#. | The items on the Substitution value list screen are as follows.

   .. table:: Screen item list (Substitution value list)
      :widths: 1 1 1 4
      :align: left

      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | **Item**                                             | **Description**                                                      |
      +==================+================+==================+======================================================================+
      | Execution No.                                        | A 36-character string automatically assigned at work execution is    |
      |                                                      | displayed.                                                           |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Operation                                            | The Operation selected at work execution is displayed.               |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Movement name                                        | The Movement selected at work execution is displayed.                |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Movement name:Variable name                          | The name of the variable attached to the Movement selected in        |
      |                                                      | :ref:`terraform_cli_substitution_value_auto_registration_setting` is |
      |                                                      | displayed.                                                           |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | HCL setting                                          | The HCL setting "False" or "True" selected in                        |
      |                                                      | :ref:`terraform_cli_substitution_value_auto_registration_setting` is |
      |                                                      | displayed.                                                           |
      |                                                      |                                                                      |
      |                                                      | A hierarchical variable for which "Member variable" and              |
      |                                                      | "Substitution order" were entered is "True".                         |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Movement Name:Member variable name                   | The name of the member variable attached to the Movement selected in |
      |                                                      | :ref:`terraform_cli_substitution_value_auto_registration_setting` is |
      |                                                      | displayed.                                                           |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Substitution order                                   | The substitution order for the variable name and member variable     |
      |                                                      | attached to the Movement selected in                                 |
      |                                                      | :ref:`terraform_cli_substitution_value_auto_registration_setting` is |
      |                                                      | displayed.                                                           |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Specific value   | Sensitive setting                 | "True" or "False" is displayed.                                      |
      |                  |                                   |                                                                      |
      |                  |                                   | If "True", the value is not stored in the input data that can be     |
      |                  |                                   | obtained in :ref:`terraform_cli_check_operation_status`.             |
      +                  +----------------+------------------+----------------------------------------------------------------------+
      |                  | Value                             | The specific value of the variable used by the Operation / Movement  |
      |                  |                                   | is displayed.                                                        |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Remarks                                              | Free description field.                                              |
      +------------------+----------------+------------------+----------------------------------------------------------------------+



