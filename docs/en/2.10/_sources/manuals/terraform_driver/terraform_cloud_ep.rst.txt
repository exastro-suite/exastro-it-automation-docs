=========================
Terraform Cloud/EP driver
=========================

Introduction
============
| This document describes the functions and operation methods of the Terraform Cloud/EP driver.
| For an overview of Terraform and the Terraform driver, and for functions common to the Terraform CLI driver, see :doc:`./terraform_common`.

Console menu structure
======================

| This chapter describes the menu structure used by the Terraform Cloud/EP driver.

Menu / screen list
------------------

#. | **Basic Console menu**
   | The following lists the Basic Console menu used by the Terraform Cloud/EP driver.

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


#. | **Terraform Cloud/EP driver menu**
   | The following lists the Terraform Cloud/EP driver menu.

   .. table::  Terraform Cloud/EP driver menu / screen list
      :widths: 1 2 2 5
      :align: left

      +--------+----------------+----------------------+------------------------------------------------+
      | **No** | **Menu group** | **Menu / screen**    | **Description**                                |
      +========+================+======================+================================================+
      | 1      | Terraform      | Interface            | Manages the information of the Terraform       |
      |        | Cloud/EP       | Information          | linked with ITA.                               |
      +--------+                +----------------------+------------------------------------------------+
      | 2      |                | Organization         | Manages the information of the Organizations   |
      |        |                | list                 | used by Terraform.                             |
      +--------+                +----------------------+------------------------------------------------+
      | 3      |                | Workspace list       | Manages the information of the Workspaces used |
      |        |                |                      | by Terraform.                                  |
      +--------+                +----------------------+------------------------------------------------+
      | 4      |                | Movement List        | Manages the Movement list.                     |
      +--------+                +----------------------+------------------------------------------------+
      | 5      |                | Module Materials     | Manages Module files.                          |
      +--------+                +----------------------+------------------------------------------------+
      | 6      |                | Policy list          | Manages Policy files.                          |
      +--------+                +----------------------+------------------------------------------------+
      | 7      |                | Policy set           | Manages Policy sets. By linking a Policy set   |
      |        |                | list                 | with Policies and Workspaces, the Policies are |
      |        |                |                      | enabled for the target Workspaces at work      |
      |        |                |                      | execution.                                     |
      +--------+                +----------------------+------------------------------------------------+
      | 8      |                | Policy Set-Policy    | Manages the links between Policy sets and      |
      |        |                | Link                 | Policies.                                      |
      +--------+                +----------------------+------------------------------------------------+
      | 9      |                | Policy Set-Workspace | Manages the links between Policy sets and      |
      |        |                | Link                 | Workspaces.                                    |
      +--------+                +----------------------+------------------------------------------------+
      | 10     |                | Movement-Module Link | Manages the links between Movements and Module |
      |        |                |                      | materials.                                     |
      +--------+                +----------------------+------------------------------------------------+
      | 11     |                | Nested variable      | Manages the Maximum iteration count of         |
      |        |                | list                 | member variables when the type of a variable   |
      |        |                |                      | defined in a tf file registered in Module      |
      |        |                |                      | Materials is list or set, and list, set,       |
      |        |                |                      | tuple, or object is defined within that        |
      |        |                |                      | variable.                                      |
      +--------+                +----------------------+------------------------------------------------+
      | 12     |                | Substitution Value   | Manages the Movements and variables to which   |
      |        |                | Auto-Registration    | the items and values for each Operation        |
      |        |                | Settings             | registered in the parameter sheet menus are    |
      |        |                |                      | linked.                                        |
      +--------+                +----------------------+------------------------------------------------+
      | 13     |                | Work Execution       | Select a Movement and an Operation to execute  |
      |        |                |                      | and instruct execution.                        |
      +--------+                +----------------------+------------------------------------------------+
      | 14     |                | Execution list       | Manages the work execution history.            |
      +--------+                +----------------------+------------------------------------------------+
      | 15     |                | Check operation      | Displays the work execution status.            |
      |        |                | status               |                                                |
      +--------+                +----------------------+------------------------------------------------+
      | 16     |                | Substitution value   | Manages the substitution values of variables.  |
      |        |                | list                 |                                                |
      +--------+                +----------------------+------------------------------------------------+
      | 17     |                | Linked Terraform     | Lists and deletes the Organizations,           |
      |        |                | Management           | Workspaces, Policies, and Policy Sets          |
      |        |                |                      | registered in the Terraform linked with ITA.   |
      +--------+                +----------------------+------------------------------------------------+
      | 18     |                | Module-Variable Link | Manages the links between Module variables and |
      |        |                | (\*1)                | Module materials.                              |
      +--------+                +----------------------+------------------------------------------------+
      | 19     |                | Member Variable      | Manages member variables.                      |
      |        |                | Management (\*1)     |                                                |
      +--------+                +----------------------+------------------------------------------------+
      | 20     |                | Movement-Variable    | Manages the links between Movements and        |
      |        |                | Link (\*1)           | variables.                                     |
      +--------+                +----------------------+------------------------------------------------+
      | 21     |                | Movement-Member      | Manages the links between Movements and member |
      |        |                | Variable Link (\*1)  | variables.                                     |
      +--------+----------------+----------------------+------------------------------------------------+

   .. note::
      | \*1 Hidden menus are menus in which data is registered and updated by internal functions.
      | They are set as menus that are not displayed when the Terraform Cloud/EP driver function is installed.
      | To display hidden menus, perform the restore process for each menu in :menuselection:`Management Console-->Role/Menu Link Management`. For details, see :doc:`../it_automation_base/management_console`.


Usage procedures
================

| This section describes the usage procedures for each Terraform Cloud/EP menu.

Terraform Cloud/EP work flow
----------------------------

| The standard work flow for each menu of the Terraform Cloud/EP driver is as follows.
| Details of each task are described in the following sections.

.. figure:: /images/ja/terraform_cloud_ep_driver/common/work_flow.png
   :align: left
   :width: 600px
   :alt: Work flow

-  **Work flow details and references**

   #. | **Register the input Operation name**
      | From the Operation List screen of the Basic Console, register the input Operation name for the work.
      | For details, see :ref:`terraform_cloud_ep_operation_list`.

   #. | **Set the interface information**
      | Register the information of the Terraform linked with ITA.
      | For details, see :ref:`terraform_cloud_ep_interface_information`.

   #. | **Register and link an Organization**
      | Register the information of the Organization used by Terraform and link it with Terraform.
      | For details, see :ref:`terraform_cloud_ep_organization_list`.

   #. | **Register and link a Workspace**
      | Register the information of the Workspace used by Terraform and link it with Terraform.
      | For details, see :ref:`terraform_cloud_ep_workspace_list`.

   #. | **Register a Movement**
      | Register a Movement for the work.
      | For details, see :ref:`terraform_cloud_ep_movement_list`.

   #. | **Register Module materials**
      | Register the Module files to be executed in the work.
      | For details, see :ref:`terraform_cloud_ep_module_list`.

   #. | **Register a Policy (as necessary)**
      | Register the Policy files to be executed in the PolicyCheck performed before work execution.
      | For details, see :ref:`terraform_cloud_ep_policy_list`.

   #. | **Register a Policy set (as necessary)**
      | Register a Policy set to link the Policy with the Workspace to which it is applied.
      | For details, see :ref:`terraform_cloud_ep_policyset_list`.

   #. | **Link a Policy to the Policy set (as necessary)**
      | Register the link between the Policy set and the Policy.
      | For details, see :ref:`terraform_cloud_ep_policyset_policy_link`.

   #. | **Link a Workspace to the Policy set (as necessary)**
      | Register the link between the Policy set and the Workspace.
      | For details, see :ref:`terraform_cloud_ep_policyset_workspace_link`.

   #. | **Specify Module materials for the Movement**
      | Specify Module materials for the registered Movement.
      | For details, see :ref:`terraform_cloud_ep_movement_module_link`.

   #. | **Set the Maximum iteration count (as necessary)**
      | Set the Maximum iteration count of variables and member variables.
      | For details, see :ref:`terraform_cloud_ep_nested_variable`.

   #. | **Create a parameter sheet (as necessary)**
      | From the "Parameter sheet definition and creation" screen of Parameter sheet create, create a parameter sheet for registering the data used to configure the target servers of the work.
      | This is required when setting specific values for the variables defined in the Module materials.
      | For details, see :doc:`../create_param/menu_creation`.

   #. | **Register data in the parameter sheet (as necessary)**
      | From the parameter sheet screen created in the previous step in the Menu group for input, register the data used to configure the target servers of the work.
      | This is required when setting specific values for the variables defined in the Module materials.
      | For details, see :doc:`../create_param/menu_creation`.

   #. | **Substitution value auto-registration settings (as necessary)**
      | From the Substitution Value Auto-Registration Settings screen, link the setting values of the items for each Operation registered in the parameter sheet with the variables of the Movement.
      | This is required when setting specific values for the variables defined in the Module materials.
      | For details, see :ref:`terraform_cloud_ep_substitution_value_auto_registration_setting`.

   #. | **Execute the work**
      | From the Work Execution screen, select a Movement and an input Operation and execute the process.
      | For details, see :ref:`terraform_cloud_ep_execution`.

   #. | **Check operation status**
      | From the Check operation status screen, the status of the executed work is displayed in real time. You can also perform an emergency stop of the work and monitor the execution log and the error log.
      | For details, see :ref:`terraform_cloud_ep_check_operation_status`.

   #. | **Check the work history**
      | From the Execution list screen, a list of executed work is displayed and you can check the history.
      | For details, see :ref:`terraform_cloud_ep_execution_list`.


Applying a Policy
=================

About linking Policy / PolicySet / Workspace
--------------------------------------------
| **To use the Policy function, the linked Terraform must be Terraform Enterprise, or Terraform Cloud with a plan in which the "Policy & Security" function is enabled.**
|
| To apply a Policy, you must register the Policy-related settings and then configure the links.

| First, link the Policy registered in :ref:`terraform_cloud_ep_policy_list` and the Policy set registered in :ref:`terraform_cloud_ep_policyset_list`
| in :ref:`terraform_cloud_ep_policyset_policy_link`.

| Next, link the Terraform Workspace registered in :ref:`terraform_cloud_ep_workspace_list` and the Policy set registered in :ref:`terraform_cloud_ep_policyset_list`
| in :ref:`terraform_cloud_ep_policyset_workspace_link`.

| At work execution, the Policy set and the Policies linked to it are applied to the Workspace linked to the Movement.

.. figure:: /images/ja/terraform_cloud_ep_driver/common/policy_setting.png
   :align: left
   :width: 800px
   :alt: Applying a Policy


Description of functions and operation methods
==============================================

| This chapter describes the functions of each menu used by the Terraform Cloud/EP driver.

Basic Console
-------------

| This section describes operations in the Basic Console.
| For this task, refer to :doc:`../it_automation_base/basic_console` and perform the task within the Basic Console screens.

.. _terraform_cloud_ep_operation_list:

Operation List
**************

| In :menuselection:`Basic Console-->Operation List`, you manage the Operations executed by the orchestrator. Select the task from the menu within the Basic Console.
| For details on the registration method, see :doc:`../it_automation_base/basic_console` in the related manuals.

.. figure:: /images/ja/basic_console/operation_list/register.png
   :width: 800px
   :alt: Submenu screen (Operation List)

   Submenu screen (Operation List)


Terraform Cloud/EP menu
-----------------------

| This section describes operations in the Terraform Cloud/EP driver menu.

.. _terraform_cloud_ep_interface_information:

Interface Information
*********************

#. | In :menuselection:`Terraform Cloud/EP-->Interface Information`, you can maintain (view / update) the information of the Terraform linked with ITA.
   | The Hostname of the Terraform to be linked and the User Token issued by the Terraform user are required.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/interface_information_menu.png
      :width: 800px
      :alt: Submenu screen (Interface Information)

      Submenu screen (Interface Information)

#. | Register the interface information with the :guilabel:`Edit` button.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/interface_information_register.gif
      :width: 800px
      :alt: Registration screen (Interface Information)

      Registration screen (Interface Information)

#. | The items on the Interface Information screen are as follows.
   | If work is executed while the interface information is not registered, or while multiple records are registered, the work execution results in an unexpected error.

   .. table:: Registration screen item list (Interface Information)
      :widths: 1 1 1 4 1 1 1
      :align: left

      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      | **Item**                             | **Description**                                          | **Required** | **Input method**   | **Constraints**      |
      +================+==========+==========+==========================================================+==============+====================+======================+
      | Linked         | Protocol            | Enter either http or https as the protocol of the        | ○            | Manual input       | \-                   |
      | Terraform      |                     | Terraform that ITA links with. It is normally https.     |              |                    |                      |
      +                +----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      |                | Hostname            | Enter the Hostname of the Terraform that ITA links with. | ○            | Manual input       | Maximum length 256   |
      |                |                     |                                                          |              |                    | bytes                |
      +                +----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      |                | Port                | Enter the Port of the Terraform that ITA links with. It  | \-           | Manual input       | Minimum value 1      |
      |                |                     | is normally left blank.                                  |              |                    | Maximum value 65535  |
      +                +----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      |                | User Token          | Enter the User Token issued from the Terraform User      | \-           | Manual input       | Maximum length 1024  |
      |                |                     | Settings.                                                |              |                    | bytes                |
      |                |                     |                                                          |              |                    |                      |
      |                |                     | For how to issue a User Token, see                       |              |                    |                      |
      |                |                     | :ref:`configuration_terraform_cloud_ep_initial_setting`  |              |                    |                      |
      |                |                     | in the Terraform Cloud/EP section of the Configuration   |              |                    |                      |
      |                |                     | and Construction Guide.                                  |              |                    |                      |
      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      | Proxy          | Address             | Enter the address of the proxy server. If ITA is in a    | \-           | Manual input       | \-                   |
      |                |                     | proxy environment, this setting may be required for      |              |                    |                      |
      |                |                     | connectivity to Terraform.                               |              |                    |                      |
      +                +----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      |                | Port                | Enter the port of the proxy server.                      | \-           | Manual input       | \-                   |
      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      | NULL linkage                         | Sets whether, when the specific value in the parameter   | ○            | List selection     | \-                   |
      |                                      | sheet is NULL (blank) in the substitution value          |              |                    |                      |
      |                                      | auto-registration settings, the registration to          |              |                    |                      |
      |                                      | Substitution value list is performed with a NULL         |              |                    |                      |
      |                                      | (blank) value. This value is applied when "NULL linkage" |              |                    |                      |
      |                                      | in the Substitution Value Auto-Registration Settings     |              |                    |                      |
      |                                      | menu is blank.                                           |              |                    |                      |
      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      | Status monitoring interval (unit:    | Enter the refresh interval of the logs displayed in      | ○            | Manual input       | Minimum value 1000   |
      | milliseconds)                        | :ref:`terraform_cloud_ep_check_operation_status`. About  |              |                    | milliseconds         |
      |                                      | 1000 milliseconds is normally recommended.               |              |                    |                      |
      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      | Number of progress display digits    | Enter the maximum number of lines of the progress log    | ○            | Manual input       | \-                   |
      |                                      | and error log displayed in                               |              |                    |                      |
      |                                      | :ref:`terraform_cloud_ep_check_operation_status`.        |              |                    |                      |
      |                                      |                                                          |              |                    |                      |
      |                                      | When the status is [Not executed], [Preparing],          |              |                    |                      |
      |                                      | [Running], or [Running (delayed)], the logs are output   |              |                    |                      |
      |                                      | with the specified number of lines.                      |              |                    |                      |
      |                                      |                                                          |              |                    |                      |
      |                                      | When the status is [Completed], [Completed (error)],     |              |                    |                      |
      |                                      | [Unexpected error], [Emergency stop], [Not executed      |              |                    |                      |
      |                                      | (reserved)], or [Reservation cancelled], all logs are    |              |                    |                      |
      |                                      | output regardless of the specified number of lines.      |              |                    |                      |
      |                                      |                                                          |              |                    |                      |
      |                                      | Tuning is required for each environment, but about 1000  |              |                    |                      |
      |                                      | lines is normally recommended.                           |              |                    |                      |
      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      | Remarks                              | Free description field.                                  | \-           | Manual input       | Maximum length 4000  |
      |                                      |                                                          |              |                    | bytes                |
      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+

.. _terraform_cloud_ep_organization_list:

Organization list
***********************

#. | In :menuselection:`Terraform Cloud/EP-->Organization list`, you maintain (view / register / update / discard) the Organizations used by Terraform.
   | You can also link (register / update / delete) the Organizations registered in ITA to Terraform.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/organization_list_menu.png
      :width: 800px
      :alt: Submenu screen (Organization list)

      Submenu screen (Organization list)

#. | Register the Organization information with the :guilabel:`+ Register` button.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/organization_list_register.gif
      :width: 800px
      :alt: Registration screen (Organization list)

      Registration screen (Organization list)

#. | After "registering" an Organization, clicking the "Status check" button lets you check the linkage status with the Terraform registered in :ref:`terraform_cloud_ep_interface_information`.
   | Clicking the "Register", "Update", and "Delete" buttons in the column group "Terraform association" registers, updates, and deletes the Organization in the linked Terraform.
   | If work is executed while the Organization is not linked (registered) to Terraform, \ **the work execution results in an unexpected error**\ .

   | If the "Hostname" or "UserToken" registered in "6.2.1 Interface Information" is incorrect, the linkage with Terraform fails and the following message is displayed in the linkage status.
   | "Failed to connect to Terraform. Check the interface information."

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/organization_list_terraform_link.gif
      :width: 800px
      :alt: Terraform association (Organization list)

      Terraform association (Organization list)

#. | The items on the Organization list screen are as follows.

   .. table:: Registration screen item list (Organization list)
      :widths: 1 1 1 4 1 1 1
      :align: left

      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      | **Item**                             | **Description**                                          | **Required** | **Input method**   | **Constraints**      |
      +================+==========+==========+==========================================================+==============+====================+======================+
      | Organization name                    | Enter the name of the Organization.                      | ○            | Manual input       | Maximum length 40    |
      |                                      |                                                          |              |                    | bytes                |
      |                                      | Only single-byte alphanumeric characters and the symbols |              |                    |                      |
      |                                      | _ and - (underscore and hyphen) can be used.             |              |                    |                      |
      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      | Email address                        | Enter the Email address of the Organization.             | ○            | Manual input       | Maximum length 128   |
      |                                      |                                                          |              |                    | bytes                |
      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      | Terraform      | Status check        | Checks the linkage status between the target             | \-           | Button             | \-                   |
      | linkage        |                     | Organization and the linked Terraform.                   |              |                    |                      |
      |                |                     |                                                          |              |                    |                      |
      |                |                     | After the button is pressed, the status is displayed in  |              |                    |                      |
      |                |                     | a pop-up message.                                        |              |                    |                      |
      +                +----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      |                | Register            | A button that registers the Organization in the linked   | \-           | Button             | \-                   |
      |                |                     | Terraform.                                               |              |                    |                      |
      +                +----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      |                | Update              | A button that updates an Organization already registered | \-           | Button             | \-                   |
      |                |                     | in the linked Terraform when its Email address has been  |              |                    |                      |
      |                |                     | changed.                                                 |              |                    |                      |
      +                +----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      |                | Delete              | A button that deletes an Organization already registered | \-           | Button             | \-                   |
      |                |                     | in the linked Terraform.                                 |              |                    |                      |
      |                |                     |                                                          |              |                    |                      |
      |                |                     | \* A deleted Organization cannot be restored. The        |              |                    |                      |
      |                |                     | Workspaces under the Organization are also deleted.      |              |                    |                      |
      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+


.. _terraform_cloud_ep_workspace_list:

Workspace list
********************

#. | In :menuselection:`Terraform Cloud/EP-->Workspace list`, you maintain (view / register / update / discard) the Workspaces used by Terraform.
   | You can also link the Workspaces registered in ITA to Terraform (register / update / delete) and execute resource deletion (terraform destroy).

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/workspace_list_menu_v2-8.png
      :width: 800px
      :alt: Submenu screen (Workspace list)

      Submenu screen (Workspace list)

#. | Register the Workspace information with the :guilabel:`+ Register` button.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/workspace_list_register_v2-8.gif
      :width: 800px
      :alt: Registration screen (Workspace list)

      Registration screen (Workspace list)

#. | After "registering" a Workspace, clicking the "Status check" button lets you check the linkage status with the Terraform registered in :ref:`terraform_cloud_ep_interface_information`.
   | Clicking the "Register", "Update", and "Delete" buttons in the column group "Terraform association" registers, updates, and deletes the Workspace in the linked Terraform.
   | If work is executed while the Workspace is not linked (registered) to Terraform, \ **the work execution results in an unexpected error**\ .

   | If the "Hostname" or "UserToken" registered in "6.2.1 Interface Information" is incorrect, the linkage with Terraform fails and the following message is displayed in the linkage status.
   | "Failed to connect to Terraform. Check the interface information."
   | The same message is also displayed when the selected Organization is not linked (registered) to Terraform.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/workspace_list_terraform_link_v2-8.gif
      :width: 800px
      :alt: Terraform association (Workspace list)

      Terraform association (Workspace list)

#. | Clicking the "Delete resources" button moves to :ref:`terraform_cloud_ep_check_operation_status`, and resource deletion (terraform destroy) is executed for the target Workspace.

#. | The items on the Workspace list screen are as follows.

   .. table:: Registration screen item list (Workspace list)
      :widths: 1 1 1 4 1 1 1
      :align: left

      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      | **Item**                             | **Description**                                          | **Required** | **Input method**   | **Constraints**      |
      +================+==========+==========+==========================================================+==============+====================+======================+
      | Organization name                    | Select the Organization name registered in               | ○            | List selection     | Maximum length 40    |
      |                                      | :ref:`terraform_cloud_ep_organization_list`.             |              |                    | bytes                |
      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      | Project name                         | Enter the name of the Project.                           | \-           | Manual input       | Maximum length 40    |
      |                                      |                                                          |              |                    | bytes                |
      |                                      | If left blank, it is linked to "Default Project".        |              |                    |                      |
      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      | Workspace name                       | Enter the name of the Workspace.                         | ○            | Manual input       | Maximum length 90    |
      |                                      |                                                          |              |                    | bytes                |
      |                                      | Only single-byte alphanumeric characters and the symbols |              |                    |                      |
      |                                      | _ and - (underscore and hyphen) can be used.             |              |                    |                      |
      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      | Terraform version                    | Enter the version of Terraform. If left blank, the       | ○            | Manual input       | Maximum length 128   |
      |                                      | latest version is applied automatically at linkage       |              |                    | bytes                |
      |                                      | (registration).                                          |              |                    |                      |
      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      | Terraform      | Status check        | Checks the linkage status between the target Workspace   | \-           | Button             | \-                   |
      | linkage        |                     | and the linked Terraform.                                |              |                    |                      |
      |                |                     |                                                          |              |                    |                      |
      |                |                     | After the button is pressed, the status is displayed in  |              |                    |                      |
      |                |                     | a pop-up message.                                        |              |                    |                      |
      +                +----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      |                | Register            | A button that registers the Workspace in the linked      | \-           | Button             | \-                   |
      |                |                     | Terraform.                                               |              |                    |                      |
      +                +----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      |                | Update              | A button that updates a Workspace already registered in  | \-           | Button             | \-                   |
      |                |                     | the linked Terraform when its Terraform version has been |              |                    |                      |
      |                |                     | changed.                                                 |              |                    |                      |
      +                +----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      |                | Delete              | A button that deletes a Workspace already registered in  | \-           | Button             | \-                   |
      |                |                     | the linked Terraform.                                    |              |                    |                      |
      |                |                     |                                                          |              |                    |                      |
      |                |                     | \* If you delete a Workspace, resource deletion can no   |              |                    |                      |
      |                |                     | longer be executed. A deleted Workspace cannot be        |              |                    |                      |
      |                |                     | restored.                                                |              |                    |                      |
      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      | Work execution | Delete resources    | A button that deletes the resources configured and       | \-           | Button             | \-                   |
      |                |                     | managed per Workspace.                                   |              |                    |                      |
      |                |                     |                                                          |              |                    |                      |
      |                |                     | Clicking it displays a confirmation dialog, and clicking |              |                    |                      |
      |                |                     | [OK] moves to                                            |              |                    |                      |
      |                |                     | :ref:`terraform_cloud_ep_check_operation_status`, where  |              |                    |                      |
      |                |                     | the resources configured and managed for the target      |              |                    |                      |
      |                |                     | Workspace are deleted.                                   |              |                    |                      |
      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      | Remarks                              | Free description field.                                  | \-           | Manual input       | Maximum length 4000  |
      |                                      |                                                          |              |                    | bytes                |
      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+

.. _terraform_cloud_ep_movement_list:

Movement List
*************

#. | In :menuselection:`Terraform Cloud/EP-->Movement List`, you maintain (view / register / update / discard) Movement names.
   | A Movement must be linked to an Organization:Workspace as Terraform Dedicated information, so the targets must first be registered in :ref:`terraform_cloud_ep_organization_list` and :ref:`terraform_cloud_ep_workspace_list`.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/movement_list_menu.png
      :width: 800px
      :alt: Submenu screen (Movement List)

      Submenu screen (Movement List)

#. | Register the Movement information with the :guilabel:`+ Register` button.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/movement_list_register.gif
      :width: 800px
      :alt: Registration screen (Movement List)

      Registration screen (Movement List)

#. | The items on the Movement List screen are as follows.

   .. table:: Registration screen item list (Movement List)
      :widths: 2 2 4 1 1 1
      :align: left

      +--------------+--------------------------+--------------------------------------------------+--------------+------------------+----------------------+
      | Item                                    | Description                                      | Required     | Input method     | Constraints          |
      +==============+==========================+==================================================+==============+==================+======================+
      | Movement name                           | Enter the name of the Movement.                  | ○            | Manual input     | Maximum length 256   |
      |                                         |                                                  |              |                  | bytes                |
      +--------------+--------------------------+--------------------------------------------------+--------------+------------------+----------------------+
      | Orchestrator                            | "Terraform Cloud/EP" is entered automatically.   | \-           | Automatic input  | \-                   |
      +--------------+--------------------------+--------------------------------------------------+--------------+------------------+----------------------+
      | Delay timer                             | Enter the specified period (1 or more, unit:     | \-           | Manual input     | \-                   |
      |                                         | minutes) if you want a warning to be displayed   |              |                  |                      |
      |                                         | with the status Delayed when the Movement is     |              |                  |                      |
      |                                         | delayed for the specified period.                |              |                  |                      |
      |                                         |                                                  |              |                  |                      |
      |                                         | If left blank, no warning is displayed.          |              |                  |                      |
      +--------------+--------------------------+--------------------------------------------------+--------------+------------------+----------------------+
      | Terraform    | Organization:Workspace   | Select the Workspace (linked to an Organization) | ○            | List selection   |                      |
      | usage        |                          | registered in                                    |              |                  |                      |
      | information  |                          | :ref:`terraform_cloud_ep_workspace_list`.        |              |                  |                      |
      +--------------+--------------------------+--------------------------------------------------+--------------+------------------+----------------------+
      | Remarks                                 | Free description field.                          | \-           | Manual input     | Maximum length 4000  |
      |                                         |                                                  |              |                  | bytes                |
      +--------------+--------------------------+--------------------------------------------------+--------------+------------------+----------------------+


.. _terraform_cloud_ep_module_list:

Module Materials
****************

#. | In :menuselection:`Terraform Cloud/EP-->Module Materials`, you maintain (view / register / update / discard) the Modules created by the user.
   | For how to write Modules, see :ref:`terraform_common_module_description`.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/module_list_menu.png
      :width: 800px
      :alt: Submenu screen (Module Materials)

      Submenu screen (Module Materials)

#. | Register the Module material information with the :guilabel:`+ Register` button.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/module_list_register.gif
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
   | Once extracted, specific values can be registered for the variables in :ref:`terraform_cloud_ep_substitution_value_auto_registration_setting`.
   | The extraction does not happen in real time, so it **may take time** before the variables can be handled in :ref:`terraform_cloud_ep_substitution_value_auto_registration_setting`.

.. _terraform_cloud_ep_policy_list:

Policy list
*****************

#. | In :menuselection:`Terraform Cloud/EP-->Policy list`, you maintain (view / register / update / discard) the Policies created by the user.
   | For how to write Policies, see :ref:`terraform_common_policy_description`.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/policy_list_menu.png
      :width: 800px
      :alt: Submenu screen (Policy list)

      Submenu screen (Policy list)

#. | Register a Policy with the :guilabel:`+ Register` button.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/policy_list_register.gif
      :width: 800px
      :alt: Registration screen (Policy list)

      Registration screen (Policy list)

#. | The items of Policy list are as follows.

   .. list-table:: Registration screen item list (Policy list)
      :widths: 2 4 1 1 2
      :header-rows: 1
      :align: left

      * - Item
        - Description
        - Required
        - Input method
        - Constraints
      * - Policy name
        - | Enter the name of the Policy managed in ITA.
          | Only single-byte alphanumeric characters and the symbols _ and - (underscore and hyphen) can be used.
        - ○
        - Manual input
        - Maximum length 255 bytes
      * - Policy material
        - Upload the created Policy file.
        - ○
        - File selection
        - Maximum size 100 megabytes
      * - Remarks
        - Free description field.
        - \-
        - Manual input
        - Maximum length 4000 bytes

.. _terraform_cloud_ep_policyset_list:

Policy set list
*********************

#. | In :menuselection:`Terraform Cloud/EP-->Policy set list`, you maintain (view / register / update / discard) Policy sets.
   | By linking a Policy Set with Policies and Workspaces in :ref:`terraform_cloud_ep_policyset_policy_link` and :ref:`terraform_cloud_ep_policyset_workspace_link`, the Policies are applied to the Workspaces at work execution.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/policyset_list_menu.png
      :width: 800px
      :alt: Submenu screen (Policy set list)

      Submenu screen (Policy set list)

#. | Register a Policy set with the :guilabel:`+ Register` button.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/policyset_list_register.gif
      :width: 800px
      :alt: Registration screen (Policy set list)

      Registration screen (Policy set list)

#. | The items of Policy set list are as follows.

   .. list-table:: Registration screen item list (Policy set list)
      :widths: 2 4 1 1 2
      :header-rows: 1
      :align: left

      * - Item
        - Description
        - Required
        - Input method
        - Constraints
      * - Policy set name
        - | Enter the name of the Policy set managed in ITA.
          | Only single-byte alphanumeric characters and the symbols _ and - (underscore and hyphen) can be used.
        - ○
        - Manual input
        - Maximum length 255 bytes
      * - Remarks
        - Free description field.
        - \-
        - Manual input
        - Maximum length 4000 bytes

.. _terraform_cloud_ep_policyset_policy_link:

Policy Set-Policy Link
**********************

#. | In :menuselection:`Terraform Cloud/EP-->Policy Set-Policy Link`, you maintain (view / register / update / discard) the links between the Policy sets registered in :ref:`terraform_cloud_ep_policyset_list` and the Policies registered in :ref:`terraform_cloud_ep_policy_list`.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/policyset_policy_link_menu.png
      :width: 800px
      :alt: Submenu screen (Policy Set-Policy Link)

      Submenu screen (Policy Set-Policy Link)

#. | Register the Policy set-Policy link with the :guilabel:`+ Register` button.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/policyset_policy_link_register.gif
      :width: 800px
      :alt: Registration screen (Policy Set-Policy Link)

      Registration screen (Policy Set-Policy Link)

#. | The items of Policy Set-Policy Link are as follows.

   .. list-table:: Registration screen item list (Policy Set-Policy Link)
      :widths: 2 4 1 1 2
      :header-rows: 1
      :align: left

      * - Item
        - Description
        - Required
        - Input method
        - Constraints
      * - Policy set name
        - | Select the Policy set name registered in :ref:`terraform_cloud_ep_policyset_list`.
        - ○
        - List selection
        - \-
      * - Policy name
        - | Select the Policy name registered in :ref:`terraform_cloud_ep_policy_list`.
        - ○
        - List selection
        - \-
      * - Remarks
        - Free description field.
        - \-
        - Manual input
        - Maximum length 4000 bytes

.. _terraform_cloud_ep_policyset_workspace_link:

PolicySet-Workspace Link
************************

#. | In :menuselection:`Terraform Cloud/EP-->Policy Set-Workspace Link`, you maintain (view / register / update / discard) the links between the Policy sets registered in :ref:`terraform_cloud_ep_policyset_list` and the Workspaces registered in :ref:`terraform_cloud_ep_workspace_list`.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/policyset_workspace_link_menu.png
      :width: 800px
      :alt: Submenu screen (Policy Set-Workspace Link)

      Submenu screen (Policy Set-Workspace Link)

#. | Register the Policy set-Workspace link with the :guilabel:`+ Register` button.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/policyset_workspace_link_register.gif
      :width: 800px
      :alt: Registration screen (Policy Set-Workspace Link)

      Registration screen (Policy Set-Workspace Link)

#. | The items of Policy Set-Workspace Link are as follows.

   .. list-table:: Registration screen item list (Policy Set-Workspace Link)
      :widths: 2 4 1 1 2
      :header-rows: 1
      :align: left

      * - Item
        - Description
        - Required
        - Input method
        - Constraints
      * - Policy set name
        - | Select the Policy set name registered in :ref:`terraform_cloud_ep_policyset_list`.
        - ○
        - List selection
        - \-
      * - Workspace name
        - | Select the Workspace name (linked to an Organization) registered in :ref:`terraform_cloud_ep_workspace_list`.
        - ○
        - List selection
        - \-
      * - Remarks
        - Free description field.
        - \-
        - Manual input
        - Maximum length 4000 bytes

.. _terraform_cloud_ep_movement_module_link:

Movement-Module Link
********************

#. | In :menuselection:`Terraform Cloud/EP-->Movement-Module Link`, you maintain (view / register / update / discard) the links between the Movements registered in :ref:`terraform_cloud_ep_movement_list` and the Module materials registered in :ref:`terraform_cloud_ep_module_list`.
   | When the Movement is executed, the linked Module materials are applied.
   | Multiple Module materials can be linked to a Movement.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/movement_module_link_menu.png
      :width: 800px
      :alt: Submenu screen (Movement-Module Link)

      Submenu screen (Movement-Module Link)

#. | Register the Movement-Module link with the :guilabel:`+ Register` button.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/movement_module_link_register.gif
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
        - | Select the Movement name registered in :ref:`terraform_cloud_ep_movement_list`.
        - ○
        - List selection
        - \-
      * - Module material
        - | Select the Module material registered in :ref:`terraform_cloud_ep_module_list`.
        - ○
        - List selection
        - \-
      * - Remarks
        - Free description field.
        - \-
        - Manual input
        - Maximum length 4000 bytes

.. _terraform_cloud_ep_nested_variable:

Nested variable list
************************

#. | In :menuselection:`Terraform Cloud/EP-->Nested variable list`, when the type of a variable defined in a tf file registered in Module Materials is list or set, and list, set, tuple, or object is defined within that variable, you can view and update the Maximum iteration count of the member variables.
   | Because this menu is managed by internal functions based on Module Materials, records cannot be registered, discarded, or restored.
   | For an example of the Nested variable list flow, see :ref:`terraform_nested_example`.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/nested_variable_list_menu.png
      :width: 800px
      :alt: Submenu screen (Nested variable list)

      Submenu screen (Nested variable list)

#. | Update the Maximum iteration count with the :guilabel:`+ Update` button.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/nested_variable_list_register.gif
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
        - The variables used in the Module materials registered in :ref:`terraform_cloud_ep_module_list` are displayed.
        - \-
        - Cannot be entered
        - \-
      * - Member variable name (with repetition)
        - If the target of Nested variable list is a member variable, the member variable name is displayed. The member variable name is displayed by joining the variables of each level with ".".
        - \-
        - Cannot be entered
        - \-
      * - Maximum iteration count
        - | Enter the Maximum iteration count of the array in the range of 1 to 1024.
          | The upper limit of the Maximum iteration count can be changed within the range of 1 to 1024 with the setting value of the identification ID "MAXIMUM_ITERATION_TERRAFORM-CLOUD-EP" in "Management Console - :ref:`system_setting`".
          | The initial value is set to the number of repetitions obtained from the value described in the default of the tf file.
          | If there is no default in the tf file, 1 is set.
          | If "Last updated by" is not "Terraform Cloud/EP variable update function", the value is not changed by updates of the Module material.
        - ○
        - Manual input
        - Input value 1 to 1,024 (varies depending on the setting value in :ref:`system_setting`)
      * - Remarks
        - Free description field.
        - \-
        - Manual input
        - Maximum length 4000 bytes

.. warning::
    | \* The initial registration and the update of the number of repetitions do not happen in real time, so it **may take time** before the variables can be handled in :ref:`terraform_cloud_ep_substitution_value_auto_registration_setting`.

.. _terraform_cloud_ep_substitution_value_auto_registration_setting:

Substitution Value Auto-Registration Settings
*********************************************

#. | In :menuselection:`Terraform Cloud/EP-->Substitution Value Auto-Registration Settings`, you link the Parameter Sheet(Operation) created with the parameter sheet creation function to the variables of Movements.
   | The registered information is reflected in :ref:`terraform_cloud_ep_substitution_value_list` at work execution by internal processing.


   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/substitution_value_auto_registration_menu.png
      :width: 800px
      :alt: Submenu screen (Substitution Value Auto-Registration Settings)

      Submenu screen (Substitution Value Auto-Registration Settings)

#. | Register the substitution value auto-registration settings with the :guilabel:`+ Register` button.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/substitution_value_auto_registration_register.gif
      :width: 800px
      :alt: Registration screen (Substitution Value Auto-Registration Settings)

      Registration screen (Substitution Value Auto-Registration Settings)

#. | The items on the registration screen are as follows.

   .. table:: Registration screen item list (Substitution Value Auto-Registration Settings)
      :widths: 1 1 1 4 1 1 1
      :align: left

      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      | **Item**                             | **Description**                                          | **Required** | **Input method**   | **Constraints**      |
      +================+==========+==========+==========================================================+==============+====================+======================+
      | Parameter      | Menu                | The items of the Parameter Sheet(Operation)              | ○            | List selection     | \-                   |
      | sheet(From)    | group:Menu:Item     | created with the parameter sheet creation function are   |              |                    |                      |
      |                |                     | displayed.                                               |              |                    |                      |
      |                |                     |                                                          |              |                    |                      |
      |                |                     | Select the target item.                                  |              |                    |                      |
      |                |                     |                                                          |              |                    |                      |
      |                |                     | The selectable parameter sheets are the items of the     |              |                    |                      |
      |                |                     | parameter sheets created as Parameter Sheet(Operation)   |              |                    |                      |
      |                |                     | in :menuselection:`Parameter sheet create --> Parameter  |              |                    |                      |
      |                |                     | sheet definition and creation --> Target to create`.     |              |                    |                      |
      +                +----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      |                | Substitution order  | When the bundle of the Parameter Sheet(Operation)        | \*1          | Manual input       | Integer from 1 to    |
      |                |                     | created with the parameter sheet creation function is    |              |                    | 2147483647           |
      |                |                     | enabled, enter the substitution order registered in the  |              |                    |                      |
      |                |                     | parameter sheet.                                         |              |                    |                      |
      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      | Registration method                  | Value type: Select when the setting value of the item is | ○            | List selection     | \-                   |
      |                                      | to be the specific value of the linked variable.         |              |                    |                      |
      |                                      |                                                          |              |                    |                      |
      |                                      | Key type: Select when the name of the item is to be the  |              |                    |                      |
      |                                      | specific value of the linked variable.                   |              |                    |                      |
      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      | Movement name                        | The Movements registered in                              | ○            | List selection     | \-                   |
      |                                      | :ref:`terraform_cloud_ep_movement_list` are displayed.   |              |                    |                      |
      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      | IaC variable   | Movement            | The variables used in the materials registered in        | ○            | List selection     | \-                   |
      | (To)           | name:Variable name  | :ref:`terraform_cloud_ep_movement_module_link` are       |              |                    |                      |
      |                |                     | displayed.                                               |              |                    |                      |
      |                |                     |                                                          |              |                    |                      |
      |                |                     | Select the variable to link to the specific value.       |              |                    |                      |
      +                +----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      |                | HCL setting         | Select "False" or "True".                                | ○            | List selection     | If the selected      |
      |                |                     |                                                          |              |                    | variable is of map   |
      |                |                     | By setting the HCL setting to "True", the input value    |              |                    | type, it must be set |
      |                |                     | (specific value) of the parameter sheet can be set 1:1   |              |                    | to "True".           |
      |                |                     | regardless of the variable type.                         |              |                    |                      |
      |                |                     |                                                          |              |                    | If the Operation,    |
      |                |                     | When the HCL setting is "True", "Member variable" and    |              |                    | Movement, and        |
      |                |                     | "Substitution order" cannot be entered.                  |              |                    | variable name match  |
      |                |                     |                                                          |              |                    | those of other       |
      |                |                     | The selected value is carried over when it is reflected  |              |                    | records, the HCL     |
      |                |                     | in :ref:`terraform_cloud_ep_substitution_value_list` by  |              |                    | setting value must   |
      |                |                     | internal processing.                                     |              |                    | be the same.         |
      +                +----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      |                | Movement            | Member variables are displayed according to the format   | \*2          | List selection     | \-                   |
      |                | name:Variable       | of the variables used in the materials registered in     |              |                    |                      |
      |                | name:Member         | :ref:`terraform_cloud_ep_movement_module_link`.          |              |                    |                      |
      |                | variable            |                                                          |              |                    |                      |
      |                |                     | Select the member variable to link to the specific       |              |                    |                      |
      |                |                     | value.                                                   |              |                    |                      |
      +                +----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      |                | Substitution order  | Required only for variable names and member variables to | \*3          | Manual input       | Blank, or an integer |
      |                |                     | which multiple specific values can be set.               |              |                    | from 1 to 2147483647 |
      |                |                     |                                                          |              |                    |                      |
      |                |                     | Enter the substitution order (1 or more) of the specific |              |                    |                      |
      |                |                     | values. They are substituted in ascending order of the   |              |                    |                      |
      |                |                     | entered values.                                          |              |                    |                      |
      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      | NULL linkage                         | Sets whether, when the specific value in the parameter   | \-           | List selection     | \-                   |
      |                                      | sheet is NULL (blank), the registration to Substitution  |              |                    |                      |
      |                                      | Value Management is performed with a NULL (blank) value. |              |                    |                      |
      |                                      |                                                          |              |                    |                      |
      |                                      | - If "Enabled", registration to Substitution Value       |              |                    |                      |
      |                                      |   Management is performed regardless of the value in the |              |                    |                      |
      |                                      |   parameter sheet.                                       |              |                    |                      |
      |                                      |                                                          |              |                    |                      |
      |                                      | - If "Disabled", registration to Substitution Value      |              |                    |                      |
      |                                      |   Management is performed only when a value is entered   |              |                    |                      |
      |                                      |   in the parameter sheet.                                |              |                    |                      |
      |                                      |                                                          |              |                    |                      |
      |                                      | - If blank, the "NULL linkage" value set in              |              |                    |                      |
      |                                      |   :ref:`terraform_cloud_ep_interface_information` is     |              |                    |                      |
      |                                      |   applied.                                               |              |                    |                      |
      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+
      | Remarks                              | Free description field.                                  | \-           | Manual input       | Maximum length 4000  |
      |                                      |                                                          |              |                    | bytes                |
      +----------------+----------+----------+----------------------------------------------------------+--------------+--------------------+----------------------+

| \*1: Required only when the bundle of the parameter sheet is enabled.
| \*2: Required only when the selected "Movement name:Variable name" has member variables and "HCL setting" is "False".
| \*3: Required only when the selected "Movement name:Variable name" and "Movement Name:Member variable name" are in a format that requires a substitution order.

.. note:: | **For parameter sheets with the bundle enabled**
   | When linking an item of a parameter sheet with the bundle enabled to a variable of a Movement, you must enter the substitution order of the Parameter sheet(From) in :menuselection:`Terraform Cloud/EP-->Substitution Value Auto-Registration Settings`.
   | The following diagram shows the relationship between a parameter sheet with the bundle enabled and the substitution value auto-registration settings.

   .. figure:: /images/ja/diagram/parameter_no_host.png
      :width: 600px
      :alt: How to register substitution value auto-registration settings when using a parameter sheet with the bundle enabled

      How to register substitution value auto-registration settings when using a parameter sheet with the bundle enabled

.. note:: | **About the member variable of IaC variable(To)**
   | It must be set when the variable type is object or tuple.
   | When you set a member variable, also set the specific values of all the member variables within the same variable.
   | Default values are not used even for other member variables for which no substitution value is set.
   | For details and specific examples, see "\*1 ... Member variable target" in :ref:`terraform_common_variable_type`.

.. note:: | **About the substitution order of IaC variable(To)**
   | It must be set when the variable type is list or set.
   | For details and specific examples, see "\*2 ... Substitution order target" in :ref:`terraform_common_variable_type`.

.. tip:: 
 For the items that can be linked in the substitution value auto-registration settings, see :ref:`About the linkage target items for the substitution value auto-registration settings <About_linkage_target_items_for_substitution_value_auto-registration_setting>`.

.. _terraform_cloud_ep_execution:

Work Execution
**************

| In :menuselection:`Terraform Cloud/EP-->Work Execution`, you instruct work execution.
| Select a Movement from the Movement list and an Operation from the Operation list with the radio buttons, then press the :guilabel:`Execute work` button to move to :ref:`terraform_cloud_ep_check_operation_status` and execute the work.

.. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/execution_menu.gif
   :width: 800px
   :alt: Submenu screen (Work Execution)

   Submenu screen (Work Execution)

#. | **Specifying the reservation date and time**
   | By entering the "Time book", you can reserve execution or Plan confirmation.
   | Only future dates and times can be registered in "Time book".

#. | **Specifying the Movement**
   | Select the Movement registered in :ref:`terraform_cloud_ep_movement_list`.

#. | **Specifying the Operation**
   | Select the Operation registered in :ref:`terraform_cloud_ep_operation_list`.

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

.. _terraform_cloud_ep_check_operation_status:

Check operation status
**********************

| In :menuselection:`Terraform Cloud/EP-->Check operation status`, you monitor the execution status of work.

.. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/operation_status_menu.png
   :width: 800px
   :alt: Submenu screen (Check operation status)

   Submenu screen (Check operation status)


#. | **Execution status display**
   | The status is displayed according to the execution state.
   | Details of the execution state are displayed in the execution log and the error log.
   | "Execution type" shows "Confirm Plan" for Plan confirmation, "Delete resources" for deletion of the resources configured and managed per Workspace (executed from :ref:`terraform_cloud_ep_workspace_list`), and "Normal" in all other cases.
   | If the status ends with an unexpected error, a message is displayed in the error log when the cause is an incomplete registration in :ref:`terraform_cloud_ep_interface_information`, a missing linkage (registration) with Terraform in :ref:`terraform_cloud_ep_organization_list` or :ref:`terraform_cloud_ep_workspace_list`, or an incomplete registration in other web content.
   | For other errors, no message is displayed in the error log. In this case, the error information is recorded in the application log. Check the application log as necessary.
   | "Caller conductor" shows which Conductor executed the work. It is blank when the work was executed directly from the Terraform Cloud/EP driver.
   | "Execution user" shows the logged-in user who pressed the "Execute" button in the Work Execution menu.
   | The "RUN-ID" shown in "Terraform Dedicated information" is the execution management ID managed on the Terraform side, and is used by internal functions when processing the linkage with Terraform.

   | \* When "Execution type" is "Delete resources", the following items are not set.

   - Caller conductor
   - Movement
   - Operation
   - Populated data

#. | **Check substitution values**
   | The :guilabel:`Check substitution values` button displays :ref:`terraform_cloud_ep_substitution_value_list`, narrowed down to the substitution values of the target Operation and Movement of the work.


#. | **Emergency stop / cancel reservation**
   | The :guilabel:`Emergency stop` button can stop the construction work.
   | For work with a "reserved execution" that has not yet started, the :guilabel:`Cancel reservation` button is displayed. The :guilabel:`Cancel reservation` button cancels the reserved execution.

#. | **Execution log display**
   | The following three types of log file names are shown in the execution log pull-down.
   | plan.log: Execution log of Terraform Plan
   | policyCheck.log: Execution log of Terraform Policy Check
   | apply.log: Execution log of Terraform Apply

#. | **Log search**
   | The execution log and error log can be filtered.
   | Enter the string to search for in the filter text box of each log and check the "Show matching lines only" check box to display only the matching lines.
   | The refresh interval and the maximum number of displayed lines of the execution log and error log can be set with "Status monitoring interval (unit: milliseconds)" and "Number of progress display lines" in :ref:`terraform_cloud_ep_interface_information`.


#. | **Populated data**
   | You can download a zip file that contains files, in JSON format, listing the executed Module materials, Policy materials, and the substitution values that were set.
   | The stored files are as follows.

   .. list-table:: Files stored in the Populated data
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
        - | (Input Policy file name)
        - | All input Module material files are stored directly under the zip file.
      * - variables
        - | variables.json
        - | A file in JSON format containing the setting values of "variable name (key)", "specific value (value)", "HCL setting", and "Sensitive setting" for each substitution value that was set.
          | If the Sensitive setting is ON (true), null is set as the specific value.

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
        - | plan.log
        - | A log file containing the contents output to the execution log (plan.log).
      * - \-
        - | policyCheck.log
        - | A log file containing the contents output to the execution log (policyCheck.log).
      * - \-
        - | apply.log
        - | A log file containing the contents output to the execution log (apply.log).
      * - \-
        - | error.log
        - | A log file containing the contents output to the error log.
      * - \-
        - | sv-XXXXXX.tfstate
        - | The state file generated by Terraform. The file name is created by Terraform, so it differs for each execution.
          | It is saved in an encrypted state for backup purposes.

.. _terraform_cloud_ep_execution_list:

Execution list
***************

#. | In :menuselection:`Terraform Cloud/EP-->Execution list`, you can view the history of work.
   | Specify conditions and click the :guilabel:`Filter` button to display the work list table.
   | The :guilabel:`Details` button moves to :ref:`terraform_cloud_ep_check_operation_status`, where you can see the details of the execution state.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/execution_list_menu.png
      :width: 800px
      :alt: Submenu screen (Execution list)

      Submenu screen (Execution list)

#. | The items on the Execution list screen are as follows.

   .. table:: Screen item list (Execution list)
      :widths: 1 1 1 4
      :align: left

      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+
      | **Item**                                                     | **Description**                                                            |
      +==================+================+==========================+============================================================================+
      | Execution No.                                                | A 36-character string automatically assigned at work execution is          |
      |                                                              | displayed.                                                                 |
      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+
      | Details                                                      | Pressing the button moves to                                               |
      |                                                              | :ref:`terraform_cloud_ep_check_operation_status`, where you can check the  |
      |                                                              | details of the execution state.                                            |
      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+
      | Execution type                                               | The execution type at work execution is displayed.                         |
      |                                                              |                                                                            |
      |                                                              | There are "Normal", "Confirm Plan", and "Confirm Parameter Sheet".         |
      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+
      | Status                                                       | The status of the work execution is displayed.                             |
      |                                                              |                                                                            |
      |                                                              | There are "Not executed", "Not executed (reserved)", "Preparing",          |
      |                                                              | "Running", "Running (delayed)", "Completed", "Completed (error)",          |
      |                                                              | "Unexpected error", "Emergency stop", and "Reservation cancelled".         |
      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+
      | Execution user                                               | The name of the user who executed the work is displayed.                   |
      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+
      | Register time                                                | The date and time when the work was registered are displayed.              |
      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+
      | Movement         | ID                                        | The ID of the Movement is displayed.                                       |
      +                  +----------------+--------------------------+----------------------------------------------------------------------------+
      |                  | Name                                      | The name of the Movement is displayed.                                     |
      +                  +----------------+--------------------------+----------------------------------------------------------------------------+
      |                  | Delay timer                               | The value of the delay timer set for the Movement is displayed.            |
      +                  +----------------+--------------------------+----------------------------------------------------------------------------+
      |                  | Terraform      | Workspace ID             | The ID of the Terraform Workspace set for the Movement is displayed.       |
      +                  + usage          +--------------------------+----------------------------------------------------------------------------+
      |                  | information    | Organization:Workspace   | The name of the Terraform Workspace (linked to a Terraform Organization)   |
      |                  |                |                          | set for the Movement is displayed.                                         |
      +                  +                +--------------------------+----------------------------------------------------------------------------+
      |                  |                | RUN-ID                   | The ID of the RUN managed by the linked Terraform is displayed.            |
      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+
      | Operation        | No.                                       | The No. of the Operation is displayed.                                     |
      +                  +----------------+--------------------------+----------------------------------------------------------------------------+
      |                  | Name                                      | The name of the Operation is displayed.                                    |
      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+
      | Populated data                                               | The set of Populated data can be downloaded as a zip file.                 |
      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+
      | Result data                                                  | The set of result data can be downloaded as a zip file.                    |
      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+
      | Operation status | Time book                                 | If the work was executed with a reservation, the reservation date and time |
      |                  |                                           | are displayed.                                                             |
      +                  +----------------+--------------------------+----------------------------------------------------------------------------+
      |                  | Time start                                | The start date and time of the work are displayed.                         |
      +                  +----------------+--------------------------+----------------------------------------------------------------------------+
      |                  | Time end                                  | The end date and time of the work are displayed.                           |
      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+
      | Remarks                                                      | Free description field.                                                    |
      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+

.. _terraform_cloud_ep_substitution_value_list:

Substitution value list
*****************************

#. | In :menuselection:`Terraform Cloud/EP-->Substitution value list`, you can view the specific values substituted for the variables of the Module materials used by the Movement linked to an Operation.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/substitution_value_list_menu.png
      :width: 800px
      :alt: Submenu screen (Substitution value list)

      Submenu screen (Substitution value list)


#. | The items on the Substitution value list screen are as follows.

   .. table:: Screen item list (Substitution value list)
      :widths: 1 1 1 4
      :align: left

      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+
      | **Item**                                                     | **Description**                                                            |
      +==================+================+==========================+============================================================================+
      | Execution No.                                                | A 36-character string automatically assigned at work execution is          |
      |                                                              | displayed.                                                                 |
      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+
      | Operation                                                    | The Operation selected at work execution is displayed.                     |
      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+
      | Movement name                                                | The Movement selected at work execution is displayed.                      |
      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+
      | Movement name:Variable name                                  | The name of the variable attached to the Movement selected in              |
      |                                                              | :ref:`terraform_cloud_ep_substitution_value_auto_registration_setting` is  |
      |                                                              | displayed.                                                                 |
      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+
      | HCL setting                                                  | The HCL setting "False" or "True" selected in                              |
      |                                                              | :ref:`terraform_cloud_ep_substitution_value_auto_registration_setting` is  |
      |                                                              | displayed.                                                                 |
      |                                                              |                                                                            |
      |                                                              | A hierarchical variable for which "Member variable" and "Substitution      |
      |                                                              | order" were entered is "True".                                             |
      |                                                              |                                                                            |
      |                                                              | If "True", the HCL setting of the Variables registered in the linked       |
      |                                                              | Terraform is enabled.                                                      |
      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+
      | Movement Name:Member variable name                           | The name of the member variable attached to the Movement selected in       |
      |                                                              | :ref:`terraform_cloud_ep_substitution_value_auto_registration_setting` is  |
      |                                                              | displayed.                                                                 |
      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+
      | Substitution order                                           | The substitution order for the variable name and member variable attached  |
      |                                                              | to the Movement selected in                                                |
      |                                                              | :ref:`terraform_cloud_ep_substitution_value_auto_registration_setting` is  |
      |                                                              | displayed.                                                                 |
      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+
      | Specific value   | Sensitive setting                         | "True" or "False" is displayed.                                            |
      |                  |                                           |                                                                            |
      |                  |                                           | If "True", the Sensitive setting of the Variables registered in the linked |
      |                  |                                           | Terraform is enabled.                                                      |
      +                  +----------------+--------------------------+----------------------------------------------------------------------------+
      |                  | Value                                     | The specific value of the variable used by the Operation / Movement is     |
      |                  |                                           | displayed.                                                                 |
      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+
      | Remarks                                                      | Free description field.                                                    |
      +------------------+----------------+--------------------------+----------------------------------------------------------------------------+


.. _terraform_cloud_ep_linked_terraform_management:

Linked Terraform Management
***************************

#. | In :menuselection:`Terraform Cloud/EP-->Linked Terraform Management`, ITA connects to Terraform based on the information registered in :ref:`terraform_cloud_ep_interface_information` and can display lists of the Organizations / Workspaces / Policies / Policy sets registered in Terraform.
   | From the displayed lists, targets registered in ITA can be deleted from Terraform.
   | You can execute deletion of the resources configured and managed per Workspace.
   | You can also release the links of Workspaces and Policies linked to a Policy set.
   | \* Operations on this page do not affect the registered targets on the ITA side.

   .. figure:: /images/ja/terraform_cloud_ep_driver/operation_method_explanation/linked_terraform_management.gif
      :width: 800px
      :alt: Submenu screen (Linked Terraform Management)

      Submenu screen (Linked Terraform Management)

#. | The items displayed by retrieving each list are as follows.

   .. list-table:: Item list (Organization registration management)
      :widths: 2 8
      :header-rows: 1
      :align: left

      * - Item
        - Description
      * - Organization Name
        - The name of the Organization registered in Terraform.
      * - Email address
        - The Email address registered in the Organization.
      * - Registration status in ITA
        - "Registered" is displayed if the target Organization Name is registered in :ref:`terraform_cloud_ep_organization_list`. "Unregistered" is displayed if it is not registered.
      * - Delete
        - | Clicking the button displays a confirmation dialog, and clicking [OK] deletes the target Organization from the linked Terraform.
          | \* A deleted Organization cannot be restored.

   .. list-table:: Item list (Workspace registration management)
      :widths: 2 8
      :header-rows: 1
      :align: left

      * - Item
        - Description
      * - Organization Name
        - The name of the Organization linked to the target Workspace.
      * - Workspace Name
        - The name of the Workspace registered in Terraform.
      * - Registration status in ITA
        - "Registered" is displayed if the target Organization Name is registered in :ref:`terraform_cloud_ep_workspace_list`. "Unregistered" is displayed if it is not registered.
      * - Delete resources
        - | Clicking the button displays a confirmation dialog, and clicking [OK] moves to :ref:`terraform_cloud_ep_check_operation_status`, where the resources configured and managed for the target Workspace are deleted.
          | \* Deleted resources cannot be restored.
      * - Delete
        - | Clicking the button displays a confirmation dialog, and clicking [OK] deletes the target Workspace from the linked Terraform.
          | \* If you delete a Workspace, resource deletion can no longer be executed. A deleted Workspace cannot be restored.

   .. list-table:: Item list (Policy registration management)
      :widths: 2 8
      :header-rows: 1
      :align: left

      * - Item
        - Description
      * - Organization Name
        - The name of the Organization linked to the target Policy.
      * - Policy Name
        - The name of the Policy registered in Terraform.
      * - Registration status in ITA
        - "Registered" is displayed if the target Policy Name is registered in :ref:`terraform_cloud_ep_policy_list`. "Unregistered" is displayed if it is not registered.
      * - Download Policy Code
        - Clicking the button lets you download the PolicyCode file of the target Policy.
      * - Delete
        - | Clicking the button displays a confirmation dialog, and clicking [OK] deletes the target Policy from Terraform.
          | \* A deleted Policy cannot be restored.

   .. table:: Item list (PolicySet registration management)
      :widths: 1 1 1 7
      :align: left

      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | **Item**                                             | **Description**                                                      |
      +==================+================+==================+======================================================================+
      | Organization Name                                    | The name of the Organization linked to the target PolicySet.         |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Policy Set Name                                      | The name of the target PolicySet.                                    |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Linked Workspace | Workspace Name                    | The name of the Workspace linked to the target Policy set.           |
      +                  +----------------+------------------+----------------------------------------------------------------------+
      |                  | Registration status in ITA        | "Registered" is displayed if the target Policy Set Name and          |
      |                  |                                   | Workspace Name are registered in                                     |
      |                  |                                   | :ref:`terraform_cloud_ep_policyset_workspace_link`. "Unregistered"   |
      |                  |                                   | is displayed if they are not registered.                             |
      +                  +----------------+------------------+----------------------------------------------------------------------+
      |                  | Release link                      | Clicking the button displays a confirmation dialog, and clicking     |
      |                  |                                   | [OK] releases the link between the target Policy set and Workspace.  |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Linked Policy    | Policy Name                       | The name of the Policy linked to the target Policy set.              |
      +                  +----------------+------------------+----------------------------------------------------------------------+
      |                  | Registration status in ITA        | "Registered" is displayed if the target Policy Set Name and Policy   |
      |                  |                                   | Name are registered in                                               |
      |                  |                                   | :ref:`terraform_cloud_ep_policyset_policy_link`. "Unregistered" is   |
      |                  |                                   | displayed if they are not registered.                                |
      +                  +----------------+------------------+----------------------------------------------------------------------+
      |                  | Release link                      | Clicking the button displays a confirmation dialog, and clicking     |
      |                  |                                   | [OK] releases the link between the target Policy set and Policy.     |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Registration status in ITA                           | "Registered" is displayed if the target Policy Set Name is           |
      |                                                      | registered in :ref:`terraform_cloud_ep_policyset_list`.              |
      |                                                      | "Unregistered" is displayed if it is not registered.                 |
      +------------------+----------------+------------------+----------------------------------------------------------------------+
      | Delete                                               | Clicking the button displays a confirmation dialog, and clicking     |
      |                                                      | [OK] deletes the target Policy set from the linked Terraform.        |
      |                                                      |                                                                      |
      |                                                      | \* A deleted Policy set cannot be restored.                          |
      +------------------+----------------+------------------+----------------------------------------------------------------------+

