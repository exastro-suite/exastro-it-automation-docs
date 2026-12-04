=================================
Parameter Sheet Creation Function
=================================

Introduction
============

| This document describes the functions and operation methods of parameter sheet creation.


Overview of the Parameter Sheet Creation Function
=================================================

| The parameter sheet creation function creates menus that can be operated on ITA.
| The types of menus that can be created are "parameter sheets" and "data sheets".
| Created menus (parameter sheets / data sheets) can be operated from the Web, Excel, and the REST API, just like other menus.
| The number of items, format, size, and input restrictions of a menu (parameter sheet / data sheet) can be designed freely with the parameter sheet creation function.
| By using it as the reference source for items selected from a pull-down list in other menus, you can also prevent inconsistencies in wording.

Parameter sheets
----------------

- | **Manage IaC variable values**
  | You can create parameter sheets that can be configured in the "Substitution Value Auto-Registration Settings" menu of each driver.
  | A menu created by selecting "Parameter Sheet(Host/Operation)" or "Parameter Sheet(Operation)" in the "Target to create" item of the "Basic information" frame in the "Parameter sheet creation info" tab of the "Parameter sheet definition and creation" menu in the "Parameter Sheet Creation" menu group is called a parameter sheet.
  | By configuring the target parameter sheet and IaC variables in the "Substitution Value Auto-Registration Settings" menu of each driver, the values entered in the "Parameter" items of the parameter sheet can be automatically substituted into the IaC variables.

  .. figure:: /images/ja/menu_creation/menu_definition_and_create/paramsheet1m.png
     :width: 6.67391in
     :height: 3.20028in
     :align: left
     :alt: Parameter Sheet(Host/Operation) definition screen

     Parameter Sheet(Host/Operation) definition screen

  .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_done_operation1.gif
     :width: 6.67391in
     :height: 3.20028in
     :align: left
     :alt: Parameter sheet usage example

     Parameter sheet usage example

- | Options available for parameter sheets

  - | **With host/operation**
    | The parameter sheet is created per "host" and "operation".
  - | **With operation**
    | The parameter sheet is created per "operation".
  - | **Use host groups**
    | By working with ":ref:`host_group`", you can manage IaC variable values for host groups.
  - | **Use bundles**
    | When configuring parameters that repeat the same items, you can use bundles to improve visibility.

Data sheets
-----------

- | **Manage data within ITA**
  | You can create data sheets in which items can be created freely. Data sheets cannot be used in the "Substitution Value Auto-Registration Settings" menu of each driver.
  | They can be used when managing information on ITA as a CMDB (Configuration Management Database).
  | Specifically, they can be used as options in the pull-down list of an item.

  .. warning::
     | To use an item as an option in a pull-down list, you must check :menuselection:`Required` and :menuselection:`Unique constraint` for the item to be displayed in the pull-down list.

  .. figure:: /images/ja/menu_creation/menu_definition_and_create/datasheet1m.png
     :width: 6.67391in
     :height: 3.20028in
     :align: left
     :alt: Data sheet definition screen

     Data sheet definition screen

  .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_done_operation2.gif
     :width: 6.67391in
     :height: 3.20028in
     :align: left
     :alt: Data sheet usage example

     Data sheet usage example

Main Functions of the Parameter Sheet Creation Function
=======================================================

| The main functions of the parameter sheet creation function are classified into the following categories.

-  | Web
   | Web content. These are the screens where you can use the parameter sheet creation function provided in the browser.
-  | Backyard
   | Refers to resident processes that run on the server independently of the web content.

Menu Group of the Parameter Sheet Creation Function
===================================================

| The "Parameter Sheet Creation" menu group and the menus that belong to it are as follows.

-  | When you create parameter sheets and data sheets in the "Parameter sheet definition and creation" menu, data is automatically registered in the "Parameter Sheet Definition List", "Column group list", and "Menu Item Creation Info" menus, so you do not need to create data in those menus.
-  | If you want to use a menu that is hidden, restore the target menu in "Role/Menu Link Management".
   | (For the procedure to restore/discard, see :doc:`"Exastro-ITA_User Manual_Management Console" <../it_automation_base/management_console>`.)
   |

   .. table:: Menus belonging to the "Parameter Sheet Creation" menu group
      :align: left

      +--------------------------+--------------------------------------------------+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
      | **Menu Group**           | **Menu**                                         | **Paragraph**                    | **Description**                                                                                                                              |
      +==========================+==================================================+==================================+==============================================================================================================================================+
      | Parameter Sheet Creation | Parameter sheet definition and creation          | \ :ref:`about_operation`\ \      | You can create parameter sheets or data sheets and their associated items.                                                                   |
      |                          |                                                  |                                  |                                                                                                                                              |
      |                          |                                                  |                                  | You can also update parameter sheets or data sheets.                                                                                         |
      +                          +--------------------------------------------------+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
      |                          | Parameter Sheet Definition List                  | \ :ref:`menu_confirmation`\      | You can maintain (view/update/discard/restore) the parameter sheets or data sheets to be created.                                            |
      +                          +--------------------------------------------------+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
      |                          | Parameter Sheet Creation History                 | \ :ref:`checking_status`\        | You can check the status of parameter sheet creation.                                                                                        |
      +                          +--------------------------------------------------+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
      |                          | Column Group Creation Info                       | \ :ref:`registering_column_g`\   | You can maintain (view/update/discard/restore) the column groups of the parameter sheets or data sheets to be created.                       |
      |                          |                                                  |                                  |                                                                                                                                              |
      |                          |                                                  |                                  | Note: This menu is hidden at installation.                                                                                                   |
      +                          +--------------------------------------------------+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
      |                          | Parameter Sheet Item Creation Info               | \ :ref:`registering_menu_items`\ | You can maintain (view/update/discard/restore) the items managed by the parameter sheets or data sheets to be created.                       |
      |                          |                                                  |                                  |                                                                                                                                              |
      |                          |                                                  |                                  | Note: This menu is hidden at installation.                                                                                                   |
      +                          +--------------------------------------------------+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
      |                          | Parameter Sheet Role Creation Info               | \ :ref:`registering_menu_role`\  | You can maintain (view/update/discard/restore) the access-permitted roles of the parameter sheets or data sheets to be created.              |
      |                          |                                                  |                                  |                                                                                                                                              |
      |                          |                                                  |                                  | Note: This menu is hidden at installation.                                                                                                   |
      +                          +--------------------------------------------------+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
      |                          | Unique constraint(Multiple items) creation info  | \-                               | You can maintain (view/update/discard/restore) the unique constraints (multiple items) of the parameter sheets or data sheets to be created. |
      |                          |                                                  |                                  |                                                                                                                                              |
      |                          |                                                  |                                  | Note: This menu is hidden at installation.                                                                                                   |
      +                          +--------------------------------------------------+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
      |                          | Parameter sheet definition table link            | \ :ref:`mapping_menu_table`\     | Displays the links between the created parameter sheets and DB tables.                                                                       |
      |                          |                                                  |                                  |                                                                                                                                              |
      |                          |                                                  |                                  | Note: This menu is hidden at installation.                                                                                                   |
      +                          +--------------------------------------------------+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
      |                          | Other Menu Link                                  | \ :ref:`work_with_other_table`\  | Displays the links between the menu groups, menus, items, and DB tables of the created menus.                                                |
      |                          |                                                  |                                  |                                                                                                                                              |
      |                          |                                                  |                                  | Note: This menu is hidden at installation.                                                                                                   |
      +                          +--------------------------------------------------+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
      |                          | Selection 1                                      | \ :ref:`selection1`\             | A menu that manages the items used for pull-down selection. (For single selection)                                                           |
      |                          |                                                  |                                  |                                                                                                                                              |
      |                          |                                                  |                                  | Note: This menu is hidden at installation.                                                                                                   |
      +                          +--------------------------------------------------+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
      |                          | Selection 2                                      | \ :ref:`selection2`\             | A menu that manages the items used for pull-down selection. (For two-item selection)                                                         |
      |                          |                                                  |                                  |                                                                                                                                              |
      |                          |                                                  |                                  | Note: This menu is hidden at installation.                                                                                                   |
      +                          +--------------------------------------------------+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
      |                          | Reference Item Info                              | \ :ref:`info_item_ro`\           | Displays the items that can be used as reference items.                                                                                      |
      |                          |                                                  |                                  |                                                                                                                                              |
      |                          |                                                  |                                  | Note: This menu is hidden at installation.                                                                                                   |
      +--------------------------+--------------------------------------------------+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+

.. note:: | In the "Parameter sheet definition and creation" menu, you can maintain parameter sheets and data sheets one at a time. If you want to maintain multiple parameter sheets and data sheets at once, you can maintain them in bulk using Excel from each menu in the "Parameter Sheet Creation" menu group.

About Parameter Sheets and Data Sheets
======================================

- | Classification of sheets to be created

  | Select :menuselection:`"Parameter Sheet Creation" menu group --> "Parameter sheet definition and creation" menu`, and in the "Target to create" field in the "Parameter sheet creation info" tab,

  - | Select "Parameter sheet" and execute parameter sheet creation
    | A menu (**parameter sheet**) whose items can be configured in the "Substitution Value Auto-Registration Settings" menu of each driver is created.

  .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_done_operation1.gif
     :width: 5.21378in
     :height: 1.64681in
     :align: left
     :alt: Menu (parameter sheet) created by selecting "Parameter sheet" in the "Target to create" field

     Menu (parameter sheet) created by selecting "Parameter sheet" in the "Target to create" field

  - | Select "Data sheet" and execute parameter sheet creation
    | A menu (**data sheet**) that cannot be used in the "Substitution Value Auto-Registration Settings" menu is created.

  .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_done_operation2.gif
     :width: 5.21378in
     :height: 1.64681in
     :align: left
     :alt: Menu (data sheet) created by selecting "Data sheet" in the "Target to create" field

     Menu (data sheet) created by selecting "Data sheet" in the "Target to create" field

  .. table:: Comparison of parameter sheets and data sheets
     :align: left

     +----------------------------------------+---------------------------------------------------+-----------------------------------------------------------------------+---------------------------------------+
     | **Selected value of Target to create** | **Substitution Value Auto-Registration Settings** | **Menu items**                                                        | **Relationship with host/operation**  |
     +========================================+===================================================+=======================================================================+=======================================+
     | Parameter Sheet(Host/Operation)        | Configurable                                      | Items related to "Hostname " and "Operation" are added automatically. | Linked to a specific "host/operation" |
     |                                        |                                                   |                                                                       |                                       |
     |                                        |                                                   | Other items can be created freely.                                    |                                       |
     +----------------------------------------+---------------------------------------------------+-----------------------------------------------------------------------+---------------------------------------+
     | Parameter Sheet(Operation)             | Configurable                                      | Items related to "Operation" are added automatically.                 | Linked to a specific "operation"      |
     |                                        |                                                   |                                                                       |                                       |
     |                                        |                                                   | Other items can be created freely.                                    |                                       |
     +----------------------------------------+---------------------------------------------------+-----------------------------------------------------------------------+---------------------------------------+
     | Data sheet                             | Not configurable                                  | All items can be created freely.                                      | Not linked to a "host" or "operation" |
     +----------------------------------------+---------------------------------------------------+-----------------------------------------------------------------------+---------------------------------------+

  .. note:: | Data sheets are intended to be used as the reference source for items selected from a pull-down list in other menus, or to centrally manage data on ITA as a CMDB (Configuration Management
            | Database).

  |
- | Parameter sheet creation patterns

  | There are five creation patterns for parameter sheets in total.

  #. | Parameter sheet selected & "Host group" used & "Bundle" used
  #. | Parameter sheet selected & "Host group" used
  #. | Parameter sheet selected & "Bundle" used
  #. | Parameter sheet selected
  #. | Data sheet selected

  | When a parameter sheet is selected, menus (parameter sheets) are created for three menu groups.

  - | A. For input
  - | B. For substitution value auto-registration
  - | C. For reference

  | When a data sheet is selected, a menu (data sheet) is created for one menu group.

  - | A) For input

    | Maintenance (register/update/discard/restore) operations for menus (parameter sheets / data sheets) can be performed only in the "A) For input" menu group; maintenance (register/update/discard/restore) operations cannot be performed in the other menu groups.

    .. table:: Parameter sheet creation patterns
       :align: left

       +-----------------+------------------------------------------+-----------------+
       | **Menu type**   | **Menu group**                           | **Maintenance** |
       +=================+==========================================+=================+
       | Parameter sheet | For input                                | Allowed         |
       +                 +------------------------------------------+-----------------+
       |                 | For substitution value auto-registration | Not allowed     |
       +                 +------------------------------------------+-----------------+
       |                 | For reference                            | Not allowed     |
       +-----------------+------------------------------------------+-----------------+
       | Data sheet      | For input                                | Allowed         |
       +-----------------+------------------------------------------+-----------------+


    - | Using host groups
      | When grouping target hosts using the host group function, using host groups is recommended. For the host group function, see ":ref:`host_group`".

  | When the parameter sheet "Parameter Sheet 1" and the data sheet "Data Sheet 1" are created,
  | how they appear in each of the groups for input, substitution value auto-registration, and reference is as follows.

  .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_3_groups.gif
     :width: 5.09378in
     :height: 1.64681in
     :align: left
     :alt: How they appear in each group

     How they appear in each group

.. _about_operation:

Operation of the "Parameter sheet definition and creation" Menu
===============================================================

| In the "Parameter sheet definition and creation" menu of the "Parameter Sheet Creation" menu group, you can create a parameter sheet and configure its items at the same time.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_definition_m.png
   :width: 6.69236in
   :height: 4.15903in
   :align: left

   "Parameter sheet definition and creation" menu

(A) Configuring items and groups
--------------------------------

| Create the items to configure in the parameter sheet.

.. note:: | The recommended number of items that can be added to one parameter sheet is 100, and the upper limit is 1000.
          | If there are many items, the display and operation of the parameter sheet may be affected.


-  | "Item" button

   Clicking the :guilabel:`Item` button outputs an item so that you can configure it.

   .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_add_item.gif
      :width: 5.90486in
      :height: 1.59306in
      :align: left
      :alt: Adding an item

      Adding an item

   | By entering an item, you can add it to the parameter sheet as an item.

   .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_part_item.png
      :width: 5.90486in
      :height: 1.59306in
      :align: left
      :alt: Item definition

-  | "Group" button
   | Configures a column group.
   | The default is "Group 1". The "/ (slash)" and "\\ (backslash)" characters cannot be used.
   | Dragging and dropping items into the area of the displayed column group lets you configure them.
   | Multiple items can be configured for one group.

   .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_grouping.gif
      :width: 6.08396in
      :height: 1.41856in
      :align: left
      :alt: Creating a column group

   .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_grouping_result.png
      :width: 6.08396in
      :height: 1.41856in
      :align: left
      :alt: Column group in a menu

      Column group in a menu

-  | "Undo" button
   | Reverts the entered or configured items to the previous state.

   .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_cancel.png
      :width: 6.08396in
      :height: 1.41856in
      :align: left
      :alt: Undo button

      Undo button

-  | "Redo" button
   | Returns to the state before the "Undo" button was clicked.

   .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_redo.png
      :width: 6.08396in
      :height: 1.41856in
      :align: left
      :alt: Redo button

      Redo button

-  | Item name definition
   | Enter the name of the item. The default is "Item 1". The "/ (slash)" and "\\ (backslash)" characters cannot be used.

   .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_item_definition1.png
      :width: 3.90486in
      :height: 1.59306in
      :align: left
      :alt: Item definition

      Item name definition

-  | Item name definition (for REST API)
   | Enter the name of the item (for REST API). The default is "item_1".
   | Characters other than half-width alphanumeric characters and -_ (hyphen, underscore) cannot be used.

   .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_item_definition2.png
      :width: 3.90486in
      :height: 1.59306in
      :align: left
      :alt: Item definition (for REST API)

      Item name definition (for REST API)

-  | Selecting the input method
   | Select the input method from the pull-down menu.

   .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_item_definition3.png
      :width: 3.90486in
      :height: 1.59306in
      :align: left
      :alt: Selecting the input method

      Selecting the input method

.. _setting_of_item:
.. table:: Setting items for each input method
   :align: left


   +---------------------------+-------+------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | **Setting item**          |       | **Description / Item created**                                                                                                                                                                        |
   +===========================+=======+============+==========================================================================================================================================================================================+
   | String (single line)      | Single line: A text box that accepts input on a single line only.                                                                                                                                             |
   |                           |                                                                                                                                                                                                               |
   | Multi string              | Multi-line: A text box that accepts input on multiple lines.                                                                                                                                                  |
   |                           +-------+------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   |                           | Input | Max        | Enter the maximum number of bytes.                                                                                                                                                       |
   |                           | item  | bytes      |                                                                                                                                                                                          |
   |                           |       |            | The maximum is 65536 bytes.                                                                                                                                                              |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | For half-width alphanumeric characters, it equals the number of characters.                                                                                                              |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | For full-width characters, number of characters x 3 + 2 bytes are required.                                                                                                              |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | Required when the "Input method" is "String (single line)".                                                                                                                              |
   |                           |       +------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   |                           |       | Regular    | To check the input value with a regular expression, enter the regular expression.                                                                                                        |
   |                           |       | expression |                                                                                                                                                                                          |
   |                           |       |            | Example: For a half-width numeric item of 0 or more bytes: ^[0-9]*$                                                                                                                      |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | For half-width alphanumeric characters of 1 or more bytes: ^[a-zA-Z0-9]+$                                                                                                                |
   |                           |       +------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   |                           |       | Initial    | Enter the value that is entered in the input field by default when registering data from the created parameter sheet.                                                                    |
   |                           |       | value      |                                                                                                                                                                                          |
   |                           |       |            | Values that exceed the "Max bytes" set for the item or do not match the "Regular expression" cannot be entered.                                                                          |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | Also, when data from the created parameter sheet is output to Excel, the value set as the initial value is entered in the blank cells of the item.                                       |
   +---------------------------+-------+------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Integer                   | The input value is checked to see whether it is an integer.                                                                                                                                                   |
   |                           +-------+------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   |                           | Input | Min        | Enter the minimum value.                                                                                                                                                                 |
   |                           | item  | value      |                                                                                                                                                                                          |
   |                           |       |            | Integers from -2147483648 to 2147483647 can be entered.                                                                                                                                  |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | If left blank, it becomes -2147483648.                                                                                                                                                   |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | Enter a minimum value smaller than the maximum value.                                                                                                                                    |
   |                           |       +------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   |                           |       | Max        | Enter the maximum value.                                                                                                                                                                 |
   |                           |       | value      |                                                                                                                                                                                          |
   |                           |       |            | Integers from -2147483648 to 2147483647 can be entered.                                                                                                                                  |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | If left blank, it becomes 2147483647.                                                                                                                                                    |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | Enter a maximum value larger than the minimum value.                                                                                                                                     |
   |                           |       +------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   |                           |       | Initial    | Enter the value that is entered in the input field by default when registering data from the created parameter sheet.                                                                    |
   |                           |       | value      |                                                                                                                                                                                          |
   |                           |       |            | Values below the "Min value" or above the "Max value" set for the item cannot be entered.                                                                                                |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | Also, when data from the created parameter sheet is output to Excel, the value set as the initial value is entered in the blank cells of the item.                                       |
   +---------------------------+-------+------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Decimal                   | The input value is checked to see whether it is a decimal number.                                                                                                                                             |
   |                           +-------+------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   |                           | Input | Min        | Enter the minimum value.                                                                                                                                                                 |
   |                           | item  | value      |                                                                                                                                                                                          |
   |                           |       |            | Decimal numbers from -99999999999999 to 99999999999999, with a total of 14 or fewer digits for the integer and decimal parts, can be entered.                                            |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | If left blank, it becomes -99999999999999.                                                                                                                                               |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | Enter a minimum value smaller than the maximum value.                                                                                                                                    |
   |                           |       +------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   |                           |       | Max        | Enter the maximum value.                                                                                                                                                                 |
   |                           |       | value      |                                                                                                                                                                                          |
   |                           |       |            | Decimal numbers from -99999999999999 to 99999999999999, with a total of 14 or fewer digits for the integer and decimal parts, can be entered.                                            |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | If left blank, it becomes 99999999999999.                                                                                                                                                |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | Enter a maximum value larger than the minimum value.                                                                                                                                     |
   |                           |       +------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   |                           |       | Digits     | Enter the upper limit of the total number of digits of the integer and decimal parts.                                                                                                    |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | Example: 0.123 is 4 digits (1 integer digit, 3 decimal digits)                                                                                                                           |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | 11.1111 is 6 digits (2 integer digits, 4 decimal digits)                                                                                                                                 |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | Integers from 1 to 14 can be entered.                                                                                                                                                    |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | If left blank, it becomes 14.                                                                                                                                                            |
   |                           |       +------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   |                           |       | Initial    | Enter the value that is entered in the input field by default when registering data from the created parameter sheet.                                                                    |
   |                           |       | value      |                                                                                                                                                                                          |
   |                           |       |            | Values below the "Min value", above the "Max value", or exceeding the "Digits" set for the item cannot be entered.                                                                       |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | Also, when data from the created parameter sheet is output to Excel, the value set as the initial value is entered in the blank cells of the item.                                       |
   +---------------------------+-------+------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Date and time             | This item is selected from a calendar.                                                                                                                                                                        |
   |                           +-------+------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   |                           | Input | Initial    | Enter the value that is entered in the input field by default when registering data from the created parameter sheet.                                                                    |
   |                           | item  | value      | You can enter "YYYY-MM-DD hh:mm:ss".                                                                                                                                                     |
   +---------------------------+-------+------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Date                      | This item is selected from a calendar.                                                                                                                                                                        |
   |                           +-------+------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   |                           | Input | Initial    | Enter the value that is entered in the input field by default when registering data from the created parameter sheet.                                                                    |
   |                           | item  | value      | You can enter "YYYY-MM-DD".                                                                                                                                                              |
   +---------------------------+-------+------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Pulldown selection        | This is a pull-down item.                                                                                                                                                                                     |
   |                           +-------+------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   |                           | Input | Selection  | Select the target to be referenced from the created parameter sheet using the pull-down.                                                                                                 |
   |                           | item  | item       | The string in the "Selection item" field is in the form "menu group:menu:item".                                                                                                          |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | Required when the "Input method" is "Pulldown selection ".                                                                                                                               |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | Note: For the targets displayed in "Selection item", see :ref:`target_available`.                                                                                                        |
   |                           |       +------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   |                           |       | Reference  | For the item selected in "Selection item" of "Pulldown selection ", you can display another item that exists in the same parameter sheet side by side.                                   |
   |                           |       | item       |                                                                                                                                                                                          |
   |                           |       |            | Clicking the "Select reference item" button displays a list of items that can be displayed side by side. Check the check boxes and click the "OK" button to specify the targets.         |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | For detailed usage, see :ref:`reference_item`.                                                                                                                                           |
   |                           |       +------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   |                           |       | Initial    | Specify the value that is selected by default when registering data from the created parameter sheet.                                                                                    |
   |                           |       | value      |                                                                                                                                                                                          |
   |                           |       |            | Select from the pull-down the data registered in the "Selection item" set for the item.                                                                                                  |
   |                           |       |            | Also, when data from the created parameter sheet is output to Excel, the value set as the initial value is entered in the blank cells of the item.                                       |
   +---------------------------+-------+------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Password                  | This is an item in which the string being entered is hidden with "*".                                                                                                                                         |
   |                           +-------+------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   |                           | Input | Max        | Enter the maximum number of bytes.                                                                                                                                                       |
   |                           | item  | bytes      |                                                                                                                                                                                          |
   |                           |       |            | The maximum is 8192 bytes.                                                                                                                                                               |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | For half-width alphanumeric characters, it equals the number of characters.                                                                                                              |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | For full-width characters, number of characters x 3 + 2 bytes are required.                                                                                                              |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | Required when the "Input method" is "Password".                                                                                                                                          |
   +---------------------------+-------+------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | File upload               | This item has a button to browse and select a file and a "Pre-upload" button.                                                                                                                                 |
   |                           +-------+------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   |                           | Input | File       | Enter the maximum number of bytes of the file to upload.                                                                                                                                 |
   |                           | item  | max bytes  | The maximum is the value of "ita.organization.common.upload_file_size_limit" set in :ref:`plan`.                                                                                         |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | Required when the "Input method" is "File upload".                                                                                                                                       |
   +---------------------------+-------+------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Link                      | The entered URL is displayed as a link.                                                                                                                                                                       |
   |                           |                                                                                                                                                                                                               |
   |                           | Note: If the input value starts with "Javascript:", it is displayed as a string.                                                                                                                              |
   |                           +-------+------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   |                           | Input | Max        | Enter the maximum number of bytes.                                                                                                                                                       |
   |                           | item  | bytes      |                                                                                                                                                                                          |
   |                           |       |            | The maximum is 8192 bytes.                                                                                                                                                               |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | For half-width alphanumeric characters, it equals the number of characters.                                                                                                              |
   |                           |       |            | For full-width characters, number of characters x 3 + 2 bytes are required.                                                                                                              |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | Required when the "Input method" is "Link".                                                                                                                                              |
   |                           |       +------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   |                           |       | Initial    | Enter the value that is entered in the input field by default when registering data from the created parameter sheet.                                                                    |
   |                           |       | value      |                                                                                                                                                                                          |
   |                           |       |            | Values that exceed the "Max bytes" set for the item cannot be entered.                                                                                                                   |
   |                           |       |            |                                                                                                                                                                                          |
   |                           |       |            | Also, when data from the created parameter sheet is output to Excel, the value set as the initial value is entered in the blank cells of the item.                                       |
   +---------------------------+-------+------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Parameter sheet reference | For an item of a menu created with the target "Parameter Sheet(Operation)      ", this references the value of the data whose operation matches when data is registered.                                      |
   |                           +-------+------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   |                           | Input | Selection  | Select from the pull-down an item of a menu created with the target "Parameter Sheet(Operation)      ".                                                                                  |
   |                           | item  | item       |                                                                                                                                                                                          |
   |                           |       |            | The selectable items are those whose input method is "String (single line)", "Multi string       ", "Integer", "Decimal", "Date and time", "Date", "Password", "File upload", or "Link". |
   +---------------------------+-------+------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

.. tip:: 
 For the items that can be linked in the substitution value auto-registration settings, see :ref:`About the items that can be linked in the substitution value auto-registration settings <About_linkage_target_items_for_substitution_value_auto-registration_setting>`.

.. table:: Setting items common to all input methods
   :align: left

   +-------------------------+--------------------------------------------------------------------+
   | **Setting item**        | **Description**                                                    |
   +=========================+====================================================================+
   | Required                | Set with a check box whether the item is required.                 |
   +-------------------------+--------------------------------------------------------------------+
   | Unique constraint item  | Set with a check box whether the item is a unique constraint item. |
   +-------------------------+--------------------------------------------------------------------+
   | Description             | Enter a description.                                               |
   +-------------------------+--------------------------------------------------------------------+
   | Remarks                 | Enter the remarks field.                                           |
   +-------------------------+--------------------------------------------------------------------+
   | Screen display settings | Configure input control and display color for each item. (Note 1)  |
   +-------------------------+--------------------------------------------------------------------+

| Note 1: The screen display settings are used to configure the display color and input control for each item.

-  | Display color settings
 
   .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_display_setting.png
      :width: 5.90486in
      :height: 1.59306in
      :align: left
      :alt: Display color settings
      
      Display color settings


-  | When "Prohibit editing from the screen" is turned ON, the item can no longer be edited from the edit screen.
     
   .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_display_setting1.png
      :width: 5.90486in
      :height: 1.59306in
      :align: left
      :alt: Screen control settings

      Screen control settings

   .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_display_setting2.gif
      :width: 5.90486in
      :height: 1.59306in
      :align: left
      :alt: Screen control settings (parameter sheet edit screen)

      Screen control settings (parameter sheet edit screen)


   .. note:: | The function that prohibits editing from the screen restricts only operations on the screen. Registration using Excel bulk registration and similar methods is still possible.



(B) "Parameter Sheet Creation Info" tab
---------------------------------------

- | Enter the information required to create a parameter sheet.

  - | "Basic information" frame

    .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_base_info.png
       :width: 4.08396in
       :height: 1.41856in
       :align: left
       :alt: "Basic information" frame

       "Basic information" frame

    .. _setting_of_base_info:

    .. table:: Setting values of the "Basic information" frame
       :align: left


       +-----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
       | **Setting item**      | **Description**                                                                                                                                                                                                                                                                                                                       | **Selected value of Target to create** |
       |                       |                                                                                                                                                                                                                                                                                                                                       +---------------------+------------------+
       |                       |                                                                                                                                                                                                                                                                                                                                       | **Parameter sheet** | **Data sheet**   |
       +=======================+=======================================================================================================================================================================================================================================================================================================================================+=====================+==================+
       | Item No.              | When creating a parameter sheet, "Auto-input" is displayed. When editing an existing menu (parameter sheet / data sheet), the item number of that menu is displayed.                                                                                                                                                                  | Shown               | Shown            |
       +-----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
       | Parameter sheet name  | Enter the name of the parameter sheet to be created. The name "Main menu" cannot be used as a menu name.                                                                                                                                                                                                                              | Shown               | Shown            |
       +-----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
       | Target to create      | Select one of "Parameter Sheet(Host/Operation)      ", "Parameter Sheet(Operation)      ", and "Data sheet" from the pull-down.                                                                                                                                                                                                       | Shown               | Shown            |
       |                       |                                                                                                                                                                                                                                                                                                                                       |                     |                  |
       |                       | When "Data sheet" is selected, the "For input" field is displayed in the "Target menu group" frame.                                                                                                                                                                                                                                   |                     |                  |
       |                       |                                                                                                                                                                                                                                                                                                                                       |                     |                  |
       |                       | When "Parameter Sheet(Host/Operation)      " or "Parameter Sheet(Operation)      " is selected, the "Host group" and "Bundle" check boxes are displayed in the "Basic information" frame, and the "For input", "For substitution value auto-registration", and "For reference" fields are displayed in the "Target menu group" frame. |                     |                  |
       +-----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
       | Display order         | Enter the display order within the menu group. Menus are displayed in ascending order.                                                                                                                                                                                                                                                | Shown               | Shown            |
       +-----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
       | Host group            | When "Parameter Sheet(Host/Operation)      " is selected in the "Target to create" field, the "Host group" field is displayed.                                                                                                                                                                                                        | Shown               | Hidden           |
       |                       |                                                                                                                                                                                                                                                                                                                                       |                     |                  |
       |                       | When the "Use" check box is checked: A parameter sheet that supports host groups is created.                                                                                                                                                                                                                                          |                     |                  |
       |                       |                                                                                                                                                                                                                                                                                                                                       |                     |                  |
       |                       | When the "Use" check box is not checked: A parameter sheet per "host" is created.                                                                                                                                                                                                                                                     |                     |                  |
       +-----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
       | Bundle                | When "Parameter sheet" is selected in the "Target to create" field, the "Bundle" field is displayed.                                                                                                                                                                                                                                  | Shown               | Hidden           |
       |                       |                                                                                                                                                                                                                                                                                                                                       |                     |                  |
       |                       | When the "Use" check box is checked, a parameter sheet that supports bundles is created.                                                                                                                                                                                                                                              |                     |                  |
       +-----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
       | Last update date/time | The initial display is "Auto-input".                                                                                                                                                                                                                                                                                                  | Shown               | Shown            |
       |                       |                                                                                                                                                                                                                                                                                                                                       |                     |                  |
       |                       | Displayed in view and edit modes.                                                                                                                                                                                                                                                                                                     |                     |                  |
       |                       |                                                                                                                                                                                                                                                                                                                                       |                     |                  |
       |                       | If the last updater is the "Parameter sheet creation function" (the user used when the Backyard updates records), the last update date/time of the latest record excluding that record is displayed.                                                                                                                                  |                     |                  |
       +-----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
       | Last updated by       | The initial display is "Auto-input".                                                                                                                                                                                                                                                                                                  | Shown               | Shown            |
       |                       |                                                                                                                                                                                                                                                                                                                                       |                     |                  |
       |                       | Displayed in view and edit modes.                                                                                                                                                                                                                                                                                                     |                     |                  |
       |                       |                                                                                                                                                                                                                                                                                                                                       |                     |                  |
       |                       | If the last updater is the "Parameter sheet creation function" (the user used when the Backyard updates records), the last updater of the latest record excluding that record is displayed.                                                                                                                                           |                     |                  |
       +-----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
       |                                                                                                                                                                                                                                                                                                                                                                                                        |
       +-----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+


    | The following describes the options for Target to create and the patterns available for substitution value auto-registration of each driver.

    .. list-table:: Target to create and targets for substitution value auto-registration of each driver
       :header-rows: 1
       :align: center

       * - |
         - | Parameter sheet
           | (with host/operation)
         - | Parameter sheet
           | (with operation)
         - | Data sheet
       * - | :ref:`ansible_driver`
         - | ○
         - | △
         - | ▲
       * - | :ref:`terraform_driver`
         - | ×
         - | ○
         - | ▲

    .. note::
              - | ○	: Selectable in substitution value auto-registration.
              - | ×	: Not selectable in substitution value auto-registration.
              - | △	: Not selectable in substitution value auto-registration, but values can be used from a parameter sheet that uses parameter sheet reference.
                | 　　A parameter sheet created with :menuselection:`Target to create` set to "Parameter Sheet(Host/Operation)" and the "Parameter sheet reference" input method set for an item

              - | ▲	: Not selectable in substitution value auto-registration, but values can be used from a parameter sheet that uses pull-down reference.
                | 　　A parameter sheet created with :menuselection:`Target to create` set to "Parameter Sheet(Host/Operation) / Parameter Sheet(Operation)" and the "Pulldown selection" input method set for an item

              | * For :menuselection:`Target to create`, see :ref:`setting_of_base_info`.
              | * For "Parameter sheet reference" and "Pulldown selection", see :ref:`setting_of_item`.

    |
  - | "Target menu group" frame
    | Displays the menu groups used when creating the parameter sheet.
    | Clicking the "Select target menu group" button displays the "Target menu group" selection screen, where you can select and configure the menu groups you want to use.

    .. table:: Setting values of the "Target menu group" frame
       :align: left

       +------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
       | **Setting item**                         | **Description**                                                                                                                                                                                         | **Selected value of Target to create** |
       |                                          |                                                                                                                                                                                                         +---------------------+------------------+
       |                                          |                                                                                                                                                                                                         | **Parameter sheet** | **Data sheet**   |
       +==========================================+=========================================================================================================================================================================================================+=====================+==================+
       | For input                                | The initial value is the "For input" menu group.                                                                                                                                                        | Shown               | Shown            |
       |                                          |                                                                                                                                                                                                         |                     |                  |
       |                                          | The menu group name selected in the "For input" column of the "Target menu group" selection screen is displayed.                                                                                        |                     |                  |
       |                                          |                                                                                                                                                                                                         |                     |                  |
       |                                          | Note: This is a required selection item.                                                                                                                                                                |                     |                  |
       +------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
       | For substitution value auto-registration | The initial value is the "For substitution value auto-registration" menu group.                                                                                                                         | Shown               | Hidden           |
       |                                          |                                                                                                                                                                                                         |                     |                  |
       |                                          | When the "Target to create" field is "Parameter sheet", the menu group name selected in the "For substitution value auto-registration" column of the "Target menu group" selection screen is displayed. |                     |                  |
       |                                          |                                                                                                                                                                                                         |                     |                  |
       |                                          | Note: When displayed in the "Target menu group" frame, this is a required selection item.                                                                                                               |                     |                  |
       +------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
       | For reference                            | The initial value is the "For reference" menu group.                                                                                                                                                    | Shown               | Hidden           |
       |                                          |                                                                                                                                                                                                         |                     |                  |
       |                                          | When the "Target to create" field is "Parameter sheet", the menu group name selected in the "For reference" column of the "Target menu group" selection screen is displayed.                            |                     |                  |
       +------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
       |                                                                                                                                                                                                                                                                                             |
       +------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+

    .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_target_group.gif
       :width: 6.29921in
       :height: 3.12575in
       :align: left
       :alt: "Target menu group" selection screen

       "Target menu group" selection screen

    .. note:: | The image shows the case where "Parameter sheet" is selected in the "Target to create" field.

    - | "Target menu group" selection screen

      - | Select the menu groups in which the parameter sheet is to be created.
      - | By default, the "For input", "For substitution value auto-registration", and "For reference" menu groups are selected.
      - | Select the menu groups you want to use and click the "OK" button.
      - | If you click the "OK" button with the defaults, the "For input", "For substitution value auto-registration", and "For reference" menu groups are created automatically. (When "Data sheet" is selected in the "Target to create" field, only the "For input" menu group is created.)
      - | If you do not use the default menu groups, create them in advance in the "Management Console" menu group. (For how to create them, see :doc:`"Exastro-ITA_User Manual_Management Console" <../it_automation_base/management_console>`.)
      - | To return to the "Parameter sheet definition and creation" menu, click the "Cancel" button.


  - | "Unique constraint (multiple items)" frame
    | This function controls the registration of data in the created menu so that the same combination of records cannot be registered for the specified multiple items.

    .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_unique_restriction2.gif
       :width: 5.91544in
       :height: 5.18333in
       :alt: Menu with "Unique constraint (multiple items)" configured

       Menu with "Unique constraint (multiple items)" configured

    | Clicking the "Select unique constraint (multiple items)" button displays the "Unique constraint (multiple items)" settings screen, where you can configure the combinations of items to which the unique constraint is applied.

    - | "Unique constraint (multiple items)" settings screen

      - | Clicking the "Add pattern" button adds one combination pattern. You can configure multiple patterns.
      - | All current items are displayed in each pattern, and you can configure the combination of items for the unique constraint by clicking the items.
      - | You can delete unnecessary patterns by clicking the "Delete" button.
      - | Clicking the "Cancel" button closes the settings screen without applying the settings.
      - | Clicking the "OK" button applies the configured combination patterns.

      .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_unique_restriction.gif
         :width: 6.26679in
         :height: 3.65152in
         :align: left
         :alt: "Unique constraint (multiple items)" settings screen

         "Unique constraint (multiple items)" settings screen

      - | The following patterns result in a validation error.
        | (1) Only one item is selected in a pattern.
        | (2) A pattern with the same combination of items exists.

      .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_unique_restriction_wrong1.png
         :width: 4.23577in
         :height: 1.98283in
         :align: left
         :alt: When only one item is selected in a pattern

         When only one item is selected in a pattern

      .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_unique_restriction_wrong2.png
         :width: 4.23577in
         :height: 1.98283in
         :align: left
         :alt: When a pattern with the same combination of items exists

         When a pattern with the same combination of items exists


  - | "Access-permitted roles" frame

    - | When roles are selected
      | The parameter sheet definition (each menu under the "Parameter Sheet Creation" menu group) can be accessed only from the selected roles.
      | The created menu (parameter sheet / data sheet) can be accessed only by the selected roles, according to the settings in the "Role/Menu Link Management" menu.
    - | When no role is selected
      | The parameter sheet definition (each menu under the "Parameter Sheet Creation" menu group) can be accessed by all roles.
      | The created menu (parameter sheet / data sheet) can be accessed only by the system administrator role and the roles to which the creating user belongs, according to the settings in the "Role/Menu Link Management" menu.

      .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_access_control.gif
         :width: 6.26679in
         :height: 3.65152in
         :align: left
         :alt: "Access-permitted roles" settings screen

         "Access-permitted roles" settings screen

(C) "Preview"
-------------

- | "Preview" tab
  | The items being entered are displayed in a table format.

  .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_preview.png
     :width: 6.08396in
     :height: 1.41856in
     :align: left
     :alt: "Preview" tab

     "Preview" tab

- | "Log" tab
  | Displays the result of the creation execution after the "Create" button is clicked.

.. _create_menu:

(D) "Create"
------------

- | "Create" button
  | Clicking it after entering the required items creates the parameter sheet.

  .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_creation_button.gif
     :width: 6.08396in
     :height: 1.41856in
     :align: left
     :alt: "Create" button

     "Create" button

  | After creation, use the "Parameter Sheet Creation History" button at the top of the screen to go to the "Parameter Sheet Creation History" menu and check that the parameter sheet was created successfully.

  .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_history_button.png
     :width: 6.08396in
     :height: 1.41856in
     :align: left
     :alt: Parameter sheet creation history

     Parameter sheet creation history

  | When a parameter sheet is created in the "Parameter sheet definition and creation" menu,
  | data is automatically entered into the "Parameter Sheet Definition List", "Column group list", "Parameter Sheet Item Creation Info", "Unique constraint(Multiple items) creation info", and "Parameter Sheet Role Creation Info" menus.

How to use the "Parameter sheet definition and creation" menu after a parameter sheet creation request is accepted
------------------------------------------------------------------------------------------------------------------

| After creating a new parameter sheet in the "Parameter sheet definition and creation" menu, you can edit or initialize the created parameter sheet, or create a new one by reusing the created parameter sheet as a template.

- | View screen

  .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_after_creation.gif
     :width: 6.08396in
     :height: 1.41856in
     :align: left
     :alt: View screen

     View screen

  | After a new parameter sheet is created, the screen transitions as shown above.
  | You cannot edit or create parameter sheets on the view screen.
  | You can edit or create by clicking the "Edit", "Initialize", and "Reuse as new" buttons displayed on the screen.
  | If the "Create (new)" button is displayed instead of the "Edit" and "Initialize" buttons, the Backyard process of the parameter sheet creation function has not yet completed the parameter sheet creation.
  | After parameter sheet creation completes, refreshing the browser screen displays the "Edit" and "Initialize" buttons.
  | You can check the status of parameter sheet creation in the "Parameter Sheet Creation History" menu, which you can reach from the "Parameter Sheet Creation History" button.

  .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_button_on_browse1.png
     :width: 3.07895in
     :height: 0.69767in
     :align: left
     :alt: Button layout when the Backyard process has not completed

     Button layout when the Backyard process has not completed

  |

  .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_button_on_browse2.png
     :width: 3.07895in
     :height: 0.69767in
     :align: left
     :alt: Button layout when the Backyard process has completed

     Button layout when the Backyard process has completed

  - | "Create (new)" button (before the Backyard process completes)
    | Clicking the "Create (new)" button transitions from the view screen to the edit screen. On the edit screen, you can add or delete items while retaining the data registered from the "For input" menu group. Edit and click the "Create (edit)" button to edit the parameter sheet.
  - | "Create (edit)" button (after the Backyard process completes)
    | Clicking the "Create (edit)" button transitions from the view screen to the edit screen. On the edit screen, you can add or delete items while retaining the data registered from the "For input" menu group.
    | (The settings of existing items and the basic information cannot be modified, except for some parts.)
    | Edit and click the "Create (edit)" button to edit the parameter sheet.

  - | "Initialize" button
    | Clicking the "Initialize" button transitions from the view screen to the initialization screen. On the initialization screen, edit the values and click the "Create (initialize)" button to re-create the parameter sheet. When it is re-created, the data registered from the "For input" menu group is deleted.
  - | "Reuse as new" button
    | Clicking the "Reuse as new" button transitions to a screen for creating a new parameter sheet using the parameter sheet displayed on the view screen as a template. Enter a new parameter sheet name and display order.
    | Use a parameter sheet name that is different from existing menu names.
  - | "Parameter Sheet Creation History" button
    | Transitions to the "Parameter Sheet Creation History" menu for the parameter sheet displayed on the view screen.
    |
    |

- | Edit screen

  .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_not_editable.png
     :width: 5.20712in
     :height: 2.76691in
     :align: left
     :alt: Edit screen

     Edit screen

  | On the edit screen, you can edit the parameter sheet while retaining the data registered in the "For input" menu group.
  | For existing items, you can freely change the settings of "Item name", "Regular expression", "Description", and "Remarks".
  | The settings of "Max bytes", "Min value", "Max value", "Digits", and "File max bytes" can only be changed to a value larger than the original value.
  | If you change the "Regular expression", the data is retained even if the registered data becomes inconsistent with the changed "Regular expression".
  | If you delete an existing item, the data entered in that item is deleted.
  | If you add a new item, the item is added with empty records.
  | Even if you check "Required" or "Unique constraint", the records remain empty, so inconsistencies may arise in the registered data.
  | If you change the target menu group, the menus created in the menu group selected before the change are discarded and newly registered in the menu group after the change. (The registered data is retained in this case as well.)
  | The settings of "Parameter sheet name", "Target to create", "Use host groups", and "Use bundles" in the "Basic information" cannot be changed.
  | If you update item data from the "Parameter Sheet Item Creation Info" menu and execute "Create (edit)", inconsistencies may occur in the created parameter sheet.

  - | "Create (edit)" button
    | Edits the parameter sheet displayed on the edit screen while retaining the data.

    .. note:: | When editing an existing parameter sheet, item names cannot be swapped between items, so changing item names may cause an error during creation.

  - | "Reload" button
    | Discards the edits and returns to the state of the registered content.
  - | "Cancel" button
    | Returns to the state before the "Edit" button was clicked.

  .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_edit_button.png
     :width: 5.20712in
     :height: 2.76691in
     :align: left
     :alt: Buttons on the edit screen

     Buttons on the edit screen

- | Initialization screen

  .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_not_editable2.png
     :width: 4.85375in
     :height: 2.58022in
     :align: left
     :alt: Initialization screen

     Initialization screen

  | On the initialization screen, you can edit the parameter sheet displayed on the screen.
  | If you change the target menu group, the menus created in the menu group selected before the change are discarded and newly registered in the menu group after the change.
  | The "Parameter sheet name" in the "Basic information" cannot be changed.

  | There are no restrictions on editing anything other than the "Parameter sheet name", but all data registered in the "For input" menu group is deleted.

  - | "Create (initialize)" button
    | Re-creates the parameter sheet displayed on the edit screen.

  .. note:: | When editing an existing parameter sheet, item names cannot be swapped between items, so changing item names may cause an error during creation.

  - | "Reload" button
    | Discards the edits and returns to the state of the registered content.
  - | "Cancel" button
    | Returns to the state before the "Edit" button was clicked.

    .. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_init_button.png
       :width: 4.85375in
       :height: 2.58022in
       :align: left
       :alt: Buttons on the initialization screen

       Buttons on the initialization screen

.. _menu_confirmation:

Checking parameter sheets in the "Parameter Sheet Definition List" menu
-----------------------------------------------------------------------

| The following checks and tasks are possible in the "Parameter Sheet Definition List" menu.

- | Displaying a list of created parameter sheets
- | Maintaining (viewing/updating/discarding/restoring) created parameter sheets

| You can maintain (view/update/discard/restore) parameter sheets.
| Clicking the "Parameter Sheet Definition List" menu in the left menu list displays the following screen.

.. figure:: /images/ja/menu_creation/menu_definition_list/menu_list.gif
   :width: 6.69236in
   :height: 2.95903in
   :align: left
   :alt: "Parameter Sheet Definition List" menu

   "Parameter Sheet Definition List" menu

Clicking the :guilabel:`Filter button` displays a list of the created parameter sheets.

.. figure:: /images/ja/menu_creation/menu_definition_list/menu_definition_filter.png
   :width: 4.69236in
   :height: 2.95903in
   :align: left
   :alt: Filter button

   Filter button

Clicking the :guilabel:`Parameter sheet definition and creation button` transitions to the view screen of the "Parameter sheet definition and creation" menu.

.. figure:: /images/ja/menu_creation/menu_definition_list/menu_list_items_for_entry.png
   :width: 4.69236in
   :height: 2.95903in
   :align: left
   :alt: Parameter sheet edit screen

   Parameter sheet edit screen

Clicking the :guilabel:`Register button` transitions to the screen for defining a new parameter sheet.

.. figure:: /images/ja/menu_creation/menu_definition_list/menu_definition_reg.png
   :width: 4.69236in
   :height: 2.95903in
   :align: left
   :alt: Menu edit screen

   Menu edit screen

| You can narrow down the definition list by setting arbitrary values for the items in the "Parameter Sheet Definition List" as filter conditions.

.. table:: Setting values of the "Parameter Sheet Definition List" menu
   :align: left

   +---------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
   | **Setting item**                                        | **Description**                                                                                                                          | **Selected value of Target to create** |
   |                                                         |                                                                                                                                          +---------------------+------------------+
   |                                                         |                                                                                                                                          | **Parameter sheet** | **Data sheet**   |
   +=========================================================+==========================================================================================================================================+=====================+==================+
   | Parameter sheet definition and creation                 | Clicking the button on each row transitions to the edit screen of the target parameter sheet.                                            | Shown               | Shown            |
   +---------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
   | Parameter sheet name (ja)                               | Enter the name of the parameter sheet to be created. The name "Main menu" cannot be used.                                                | Shown               | Shown            |
   |                                                         |                                                                                                                                          |                     |                  |
   |                                                         | It cannot be changed when the "Parameter sheet create done status" is "Created".                                                         |                     |                  |
   +---------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
   | Parameter sheet name (en)                               | Enter the name of the parameter sheet to be created. The name "Main menu" cannot be used.                                                | Shown               | Shown            |
   |                                                         |                                                                                                                                          |                     |                  |
   |                                                         | It cannot be changed when the "Parameter sheet create done status" is "Created".                                                         |                     |                  |
   +---------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
   | Parameter sheet name (rest)                             | Enter the REST name of the parameter sheet to be created.                                                                                | Shown               | Shown            |
   |                                                         |                                                                                                                                          |                     |                  |
   |                                                         | It cannot be changed when the "Parameter sheet create done status" is "Created".                                                         |                     |                  |
   +---------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
   | Sheet type                                              | Enter the "Target to create" of the parameter sheet to be created.                                                                       | Shown               | Shown            |
   |                                                         |                                                                                                                                          |                     |                  |
   |                                                         | Select one of "Parameter Sheet(Host/Operation)      ", "Parameter Sheet(Operation)      ", and "Data sheet" from the pull-down.          |                     |                  |
   +---------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
   | Display order                                           | Enter the display order within the menu group. Menus are displayed in ascending order.                                                   | Shown               | Shown            |
   +---------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
   | Bundle                                                  | When "Parameter sheet" is selected in the "Target to create" field, "Bundle" can be set to True.                                         | Shown               | Hidden           |
   |                                                         |                                                                                                                                          |                     |                  |
   |                                                         | When True is selected, a parameter sheet that supports bundles is created.                                                               |                     |                  |
   +---------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
   | Host group                                              | When "Parameter Sheet(Host/Operation)      " is selected in the "Target to create" field, "Host group" can be set to True.               | Shown               | Hidden           |
   |                                                         |                                                                                                                                          |                     |                  |
   |                                                         | When True is selected, a parameter sheet that supports host groups is created.                                                           |                     |                  |
   +---------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
   | Menu group for input (*)                                | Select from the pull-down the menu group in which the parameter sheet and data sheet for input are created.                              | Shown               | Shown            |
   +---------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
   | Menu group for substitution value auto-registration (*) | When the "Target to create" field is "Parameter sheet", the "Menu group for substitution value auto-registration" field can be selected. | Shown               | Hidden           |
   |                                                         |                                                                                                                                          |                     |                  |
   |                                                         | Select from the pull-down the menu group in which the parameter sheet for substitution value auto-registration is created.               |                     |                  |
   +---------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
   | Menu group for reference (*)                            | When the "Target to create" field is "Parameter sheet", the "Menu group for reference" field can be selected.                            | Shown               | Hidden           |
   |                                                         |                                                                                                                                          |                     |                  |
   |                                                         | Select from the pull-down the menu group in which the parameter sheet for reference is created.                                          |                     |                  |
   +---------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
   | Parameter sheet create done status                      | A flag indicating whether parameter sheet creation has been executed.                                                                    | Shown               | Shown            |
   |                                                         |                                                                                                                                          |                     |                  |
   |                                                         | If it has been created even once, "Created" is displayed. If it has not been created, "Not created" is displayed.                        |                     |                  |
   |                                                         |                                                                                                                                          |                     |                  |
   |                                                         | When "Created", the "Parameter sheet name" can no longer be changed.                                                                     |                     |                  |
   +---------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
   | Description (ja)                                        | Enter the content to be displayed in the description field of the menu screen. (For Japanese)                                            | Shown               | Shown            |
   +---------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
   | Description (en)                                        | Enter the content to be displayed in the description field of the menu screen. (For English)                                             | Shown               | Shown            |
   +---------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
   | Remarks                                                 | A free-description field.                                                                                                                | Shown               | Shown            |
   +---------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+
   |                                                                                                                                                                                                                                             |
   |                                                                                                                                                                                                                                             |
   |                                                                                                                                                                                                                                             |
   |                                                                                                                                                                                                                                             |
   |                                                                                                                                                                                                                                             |
   +---------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------+---------------------+------------------+

.. note:: | If you do not use the default menu groups, create them in advance in the "Management Console" menu group. (For how to create them, see :doc:`"Exastro-ITA_User Manual_Management Console" <../it_automation_base/management_console>`.)

.. tip:: | About discarding records in the parameter sheet definition list
 | :menuselection:`Parameter Sheet Definition List` holds the configuration information for creating parameter sheets.
 | Even if you discard a parameter sheet record in :menuselection:`Parameter Sheet Definition List`, no change occurs to the menus (created parameter sheets) in :menuselection:`Management Console --> Menu List`.
 | To discard a created parameter sheet, see :ref:`delete_restore_parameter_sheet`.

.. _checking_status:

Checking the creation status in the "Parameter Sheet Creation History" menu
---------------------------------------------------------------------------

| Check the status of parameter sheet creation.

.. figure:: /images/ja/menu_creation/menu_creation_history/menu_history.gif
   :width: 5.90718in
   :height: 2.82691in
   :align: left
   :alt: "Parameter Sheet Creation History" menu

   "Parameter Sheet Creation History" menu

| The Backyard monitors data with the status "Not executed". Based on the unexecuted data, the Backyard creates the configuration files of the menu (parameter sheet / data sheet), executes SQL to create tables, and places and registers the menu (parameter sheet / data sheet) screen programs.
| When the status becomes "Completed" (after several tens of seconds), the menu (parameter sheet / data sheet) is added to the menu group.

.. table:: Items of the "Parameter Sheet Creation History" menu
   :align: left

   +----------------------+-----------------------------------------------------------------+
   | **Item name**        | **Description**                                                 |
   +======================+=================================================================+
   | Parameter sheet name | The name of the parameter sheet to be created.                  |
   +----------------------+-----------------------------------------------------------------+
   | Status               | The status of parameter sheet creation.                         |
   |                      |                                                                 |
   |                      | Not executed:                                                   |
   |                      | State before parameter sheet creation                           |
   |                      |                                                                 |
   |                      | Executing:                                                      |
   |                      | The Backyard is executing parameter sheet creation              |
   |                      |                                                                 |
   |                      | Completed:                                                      |
   |                      | Parameter sheet creation completed normally                     |
   |                      |                                                                 |
   |                      | Completed (error):                                              |
   |                      | State in which parameter sheet creation ended with an error     |
   +----------------------+-----------------------------------------------------------------+
   | Creation type        | The type of parameter sheet creation.                           |
   |                      |                                                                 |
   |                      | New creation: When a parameter sheet is newly created           |
   |                      |                                                                 |
   |                      | Initialization: When an existing parameter sheet is initialized |
   |                      |                                                                 |
   |                      | Edit: When an existing parameter sheet is edited                |
   +----------------------+-----------------------------------------------------------------+
   | Remarks              | A free-description field.                                       |
   +----------------------+-----------------------------------------------------------------+

Checking created parameter sheets
---------------------------------

| This section describes the parameter sheets of patterns (1) to (3) below, which are created depending on the values selected in the "Parameter Sheet Creation" menu group > "Parameter sheet definition and creation" menu > "Parameter Sheet Creation Info" tab > "Basic information" frame.

#. | **Data sheet**
   | A. Menu group for input

#. | **Parameter sheet**
   | A. Menu group for input
   | B. Menu group for substitution value auto-registration
   | C. Menu group for reference
#. | **Parameter sheet & use bundles**
   | A. Menu group for input
   | B. Menu group for substitution value auto-registration
   | C. Menu group for reference

#. | **Parameter sheet & use host groups**
   | A. Menu group for input
   | B. Menu group for substitution value auto-registration
   | C. Menu group for reference

.. figure:: /images/ja/menu_creation/menu_definition_and_create/selection_of_basic_information_frame.png
   :width: 9.68725in
   :height: 6.43354in
   :align: left
   :alt: Selection in the "Basic information" frame

   Selection in the "Basic information" frame

1. When "Data sheet" is selected in the "Target to create" field
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When "Data sheet" is selected in the "Target to create" field of the "Parameter sheet definition and creation" menu (or the "Parameter Sheet Definition List" menu) when creating a parameter sheet, a data sheet is created.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/data_sheet_creation.png
   :width: 9.54048in
   :height: 6.28686in
   :align: left
   :alt: Data sheet creation

   Data sheet creation

| Check that the data sheet has been added to the menu group specified in the "For input (menu group)" field.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_group_for_input.png
   :width: 9.29401in
   :height: 6.7088in
   :align: left
   :alt: "For input" menu group

   "For input" menu group

A) Menu group for input (data sheet)
************************************
A data sheet that can be maintained (registered/updated/discarded/restored) is created.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/data_sheet_for_input.png
   :width: 9.90718in
   :height: 6.76682in
   :align: left
   :alt: Data sheet created under the menu group for input

   Data sheet created under the menu group for input

The list of items is as follows.

.. table:: List of items ("Data sheet" menu for input)
    :widths: 1 1 1 4 1 1 1
    :align: left

    +-----------+---+-----------------+---------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+
    | **Item**                        | **Description**                                                           | **Required**                                    | **Input method**                                | **Constraints**                                 |
    +===========+===+=================+===========================================================================+=================================================+=================================================+=================================================+
    | Parameter | [Created item name] | The items created in "Parameter sheet definition and                      | Determined by the settings of the created item. | Determined by the settings of the created item. | Determined by the settings of the created item. |
    |           |                     | creation" are displayed.                                                  |                                                 |                                                 |                                                 |
    +-----------+---+-----------------+---------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+
    | Remarks                         | A free-description field.                                                 | \-                                              | Manual input                                    | Max length 4000 bytes                           |
    +-----------+---+-----------------+---------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+

.. note:: | Data sheets are not linked to a specific host/operation, so the host/operation items are not displayed.

.. note:: | Data sheets are not created in the "For substitution value auto-registration" and "For reference" menu groups.


2. When "Parameter Sheet(Host/Operation)" is selected in the "Target to create" field
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When "Parameter Sheet(Host/Operation)" is selected in the "Target to create" field of the "Parameter sheet definition and creation" menu (or the "Parameter Sheet Definition List" menu) when creating a parameter sheet, a parameter sheet is created.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/parametersheet_with_host_operation_creation.png
   :width: 9.16042in
   :height: 6.37986in
   :align: left
   :alt: Parameter sheet creation

   Parameter sheet creation

| Check that the parameter sheets have been added to the menu groups specified in the "For input (menu group)", "For substitution value auto-management (menu group)", and "For reference (menu group)" fields.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_group_for_input_sub_ref.png
   :width: 9.66197in
   :height: 6.38541in
   :align: left
   :alt: "For input", "For substitution value auto-registration", and "For reference" menu groups

   "For input", "For substitution value auto-registration", and "For reference" menu groups

A) Menu group for input (with host/operation)
*********************************************

A parameter sheet that can be maintained (registered/updated/discarded/restored) per host and operation is created.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/parameter_sheet_for_input.gif
   :width: 9.06711in
   :height: 6.9135in
   :align: left
   :alt: Parameter sheet created under the menu group for input

   Parameter sheet created under the menu group for input

The list of items is as follows.

.. table:: List of items ("Parameter Sheet(Host/Operation)" menu for input)
    :widths: 1 1 1 4 1 1 1
    :align: left

    +-----------+---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+
    | **Item**                             | **Description**                                                                                                                                                                     | **Required**                                    | **Input method**                                | **Constraints**                                 |
    +===========+===+======================+=====================================================================================================================================================================================+=================================================+=================================================+=================================================+
    | Hostname                             | Select a host name registered in Ansible Common                                                                                                                                     | ○                                               | List selection                                  | \-                                              |
    |                                      | --> Device List.                                                                                                                                                                    |                                                 |                                                 |                                                 |
    +-----------+---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+
    | Operation | Operation name           | Select an operation name registered in Basic Console                                                                                                                                | ○                                               | List selection                                  | \-                                              |
    |           |                          | --> Operation List.                                                                                                                                                                 |                                                 |                                                 |                                                 |
    |           +---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+
    |           | Base date/time           | If the selected operation has a value in "Last run date           ", the "Last run date           " is entered; if it has no value, the "Scheduled date for execution " is entered. | \-                                              | \-                                              | Entered automatically based on the operation.   |
    |           +---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+
    |           | Scheduled execution date | The scheduled execution date of the selected operation is entered.                                                                                                                  | \-                                              | \-                                              | Entered automatically based on the operation.   |
    |           +---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+
    |           | Last run date            | The last execution date/time of the selected operation is entered.                                                                                                                  | \-                                              | \-                                              | Entered automatically based on the operation.   |
    +-----------+---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+
    | Parameter | [Created item name]      | The items created in "Parameter sheet definition and creation" are displayed.                                                                                                       | Determined by the settings of the created item. | Determined by the settings of the created item. | Determined by the settings of the created item. |
    +-----------+---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+
    | Remarks                              | A free-description field.                                                                                                                                                           | \-                                              | Manual input                                    | Max length 4000 bytes                           |
    +-----------+---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+

B) Menu group for substitution value auto-registration (with host/operation)
****************************************************************************

A view-only menu. The content registered in the menu group for input is displayed in the "List" submenu.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/parameter_sheet_for_substitution_value_automatic_registration.png
   :width: 9.36046in
   :height: 6.50022in
   :align: left
   :alt: Parameter sheet created under the menu group for substitution value auto-registration

   Parameter sheet created under the menu group for substitution value auto-registration

C) Menu group for reference (with host/operation)
*************************************************

A view-only menu. The "List" submenu displays the settings that are valid as of the date/time specified in the "Operation: Base date/time" field of the "Display filter" submenu.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/parameter_sheet_for_reference.png
   :width: 6.85384in
   :height: 6.91359in
   :align: left
   :alt: Parameter sheet created under the menu group for reference

   Parameter sheet created under the menu group for reference

.. note:: | For "Parameter Sheet(Host/Operation)", if you click the "Filter" button with the "Operation: Base date/time" field of the "Display filter" submenu left blank, only the latest data by "Base date/time" is displayed per host name in the "List" submenu.
          |
          | * "Base date/time" is the "Last run date" of the operation if it has a value, or the "Scheduled date for execution" if the "Last run date" has no value.

3. When "Parameter Sheet(Operation)" is selected in the "Target to create" field
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When "Parameter Sheet(Operation)" is selected in the "Target to create" field of the "Parameter sheet definition and creation" menu (or the "Parameter Sheet Definition List" menu) when creating a parameter sheet, a parameter sheet is created.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/parametersheet_with_operation_creation.png
   :width: 9.16042in
   :height: 6.37986in
   :align: left
   :alt: Parameter sheet creation

   Parameter sheet creation

| Check that the parameter sheets have been added to the menu groups specified in the "For input (menu group)", "For substitution value auto-management (menu group)", and "For reference (menu group)" fields.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_group_for_input_sub_ref.png
   :width: 9.66197in
   :height: 6.38541in
   :align: left
   :alt: "For input", "For substitution value auto-registration", and "For reference" menu groups

   "For input", "For substitution value auto-registration", and "For reference" menu groups

A) Menu group for input (with operation)
****************************************

A parameter sheet that can be maintained (registered/updated/discarded/restored) per operation is created.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/parameter_sheet_for_operation_input.gif
   :width: 9.06711in
   :height: 6.9135in
   :align: left
   :alt: Parameter sheet created under the menu group for input

   Parameter sheet created under the menu group for input

The list of items is as follows.

.. table:: List of items ("Parameter Sheet(Operation)" menu for input)
    :widths: 1 1 1 4 1 1 1
    :align: left

    +-----------+---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+
    | **Item**                             | **Description**                                                                                                                                                                     | **Required**                                    | **Input method**                                | **Constraints**                                 |
    +===========+===+======================+=====================================================================================================================================================================================+=================================================+=================================================+=================================================+
    | Operation | Operation name           | Select an operation name registered in Basic Console                                                                                                                                | ○                                               | List selection                                  | \-                                              |
    |           |                          | --> Operation List.                                                                                                                                                                 |                                                 |                                                 |                                                 |
    |           +---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+
    |           | Base date/time           | If the selected operation has a value in "Last run date           ", the "Last run date           " is entered; if it has no value, the "Scheduled date for execution " is entered. | \-                                              | \-                                              | Entered automatically based on the operation.   |
    |           +---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+
    |           | Scheduled execution date | The scheduled execution date of the selected operation is entered.                                                                                                                  | \-                                              | \-                                              | Entered automatically based on the operation.   |
    |           +---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+
    |           | Last run date            | The last execution date/time of the selected operation is entered.                                                                                                                  | \-                                              | \-                                              | Entered automatically based on the operation.   |
    +-----------+---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+
    | Parameter | [Created item name]      | The items created in "Parameter sheet definition and creation" are displayed.                                                                                                       | Determined by the settings of the created item. | Determined by the settings of the created item. | Determined by the settings of the created item. |
    +-----------+---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+
    | Remarks                              | A free-description field.                                                                                                                                                           | \-                                              | Manual input                                    | Max length 4000 bytes                           |
    +-----------+---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+

B) Menu group for substitution value auto-registration (with operation)
***********************************************************************

A view-only menu. The content registered in the menu group for input is displayed in the "List" submenu.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/parameter_sheet_for_operation_substitution_value_automatic_registration.png
   :width: 9.36046in
   :height: 6.50022in
   :align: left
   :alt: Parameter sheet created under the menu group for substitution value auto-registration

   Parameter sheet created under the menu group for substitution value auto-registration

C) Menu group for reference (with operation)
********************************************

A view-only menu. The "List" submenu displays the settings that are valid as of the date/time specified in the "Operation: Base date/time" field of the "Display filter" submenu.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/parameter_sheet_for_operation_reference.png
   :width: 6.85384in
   :height: 6.91359in
   :align: left
   :alt: Parameter sheet created under the menu group for reference

   Parameter sheet created under the menu group for reference

.. note:: | For "Parameter Sheet(Operation)", if you click the "Filter" button with the "Operation: Base date/time" field of the "Display filter" submenu left blank, only the latest data by "Base date/time" is displayed in the "List" submenu.
          |
          | * "Base date/time" is the "Last run date" of the operation if it has a value, or the "Scheduled date for execution" if the "Last run date" has no value.

4. When "Parameter sheet" is selected in the "Target to create" field and the "Use bundles" check box is checked
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
When "Parameter Sheet(Host/Operation)" or "Parameter Sheet(Operation)" is selected in the "Target to create" field of the "Parameter sheet definition and creation" menu (or the "Parameter Sheet Definition List" menu) when creating a parameter sheet, and the "Use" check box in the "Use bundles" field is checked, a parameter sheet with bundle display is created.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/parameter_sheet_create_as_vertical_menu.png
   :width: 9.16042in
   :height: 6.37986in
   :align: left
   :alt: Parameter sheet (using bundles) creation

   Parameter sheet (using bundles) creation

Check that the parameter sheets have been added to the menu groups specified in the "For input (menu group)", "For substitution value auto-management (menu group)", and "For reference (menu group)" fields.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_group_for_input_sub_ref.png
   :width: 9.66197in
   :height: 6.38541in
   :align: left
   :alt: "For input", "For substitution value auto-registration", and "For reference" menu groups

   "For input", "For substitution value auto-registration", and "For reference" menu groups

A) Menu group for input (using bundles)
***************************************

| A parameter sheet that can be maintained (registered/updated/discarded/restored) is created.
| With "Parameter Sheet(Host/Operation)", you can set multiple parameters for a registered combination of "Hostname" and "Operation" by entering the "Substitution order" field.
| With "Parameter Sheet(Operation)", you can set multiple parameters for a registered "Operation" by entering the "Substitution order" field.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/parameter_sheet_for_input_2.gif
   :width: 9.06711in
   :height: 6.9135in
   :align: left
   :alt: Parameter sheet created under the menu group for input

   Parameter sheet created under the menu group for input

The list of items is as follows.

.. table:: List of items ("Parameter sheet (using bundles)" menu for input)
    :widths: 1 1 1 4 1 1 1
    :align: left

    +-----------+---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+---------------------------------------------------------------------+
    | **Item**                             | **Description**                                                                                                                                                                     | **Required**                                    | **Input method**                                | **Constraints**                                                     |
    +===========+===+======================+=====================================================================================================================================================================================+=================================================+=================================================+=====================================================================+
    | Hostname                             | Select a host name registered in Ansible Common                                                                                                                                     | ○                                               | List selection                                  | Not displayed when created with "Parameter Sheet(Operation)      ". |
    |                                      | --> Device List.                                                                                                                                                                    |                                                 |                                                 |                                                                     |
    +-----------+---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+---------------------------------------------------------------------+
    | Operation | Operation name           | Select an operation name registered in Basic Console                                                                                                                                | ○                                               | List selection                                  | \-                                                                  |
    |           |                          | --> Operation List.                                                                                                                                                                 |                                                 |                                                 |                                                                     |
    |           +---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+---------------------------------------------------------------------+
    |           | Base date/time           | If the selected operation has a value in "Last run date           ", the "Last run date           " is entered; if it has no value, the "Scheduled date for execution " is entered. | \-                                              | \-                                              | Entered automatically based on the operation.                       |
    |           +---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+---------------------------------------------------------------------+
    |           | Scheduled execution date | The scheduled execution date of the selected operation is entered.                                                                                                                  | \-                                              | \-                                              | Entered automatically based on the operation.                       |
    |           +---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+---------------------------------------------------------------------+
    |           | Last run date            | The last execution date/time of the selected operation is entered.                                                                                                                  | \-                                              | \-                                              | Entered automatically based on the operation.                       |
    +-----------+---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+---------------------------------------------------------------------+
    | Substitution order                   | Enter the value that determines the substitution order.                                                                                                                             | \-                                              | Manual input                                    | Max length 4000 bytes                                               |
    +-----------+---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+---------------------------------------------------------------------+
    | Parameter | [Created item name]      | The items created in "Parameter sheet definition and creation" are displayed.                                                                                                       | Determined by the settings of the created item. | Determined by the settings of the created item. | Determined by the settings of the created item.                     |
    +-----------+---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+---------------------------------------------------------------------+
    | Remarks                              | A free-description field.                                                                                                                                                           | \-                                              | Manual input                                    | Max length 4000 bytes                                               |
    +-----------+---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+---------------------------------------------------------------------+


Example) When attempting the above registration without using bundles (1)
  | You cannot set multiple parameters for a registered combination of "Hostname" and "Operation".

.. figure:: /images/ja/menu_creation/menu_definition_and_create/parameter_sheet_for_input_3.gif
   :width: 9.06711in
   :height: 6.9135in
   :align: left
   :alt: Parameter sheet created under the menu group for input

   Parameter sheet created under the menu group for input

.. note:: | If "11.11.11.11" and "test1.com" are already set for the combination of "host1" and "ope_sample1", attempting to set "22.22.22.22" and "test2.com" in the same way results in a duplication error.

Example) When attempting the above registration without using bundles (2)
  | To set multiple parameters for a registered combination of "Hostname" and "Operation", you can do so by increasing the number of items, but the parameter sheet becomes wide and visibility worsens.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_defination_creation_menu.png
   :width: 9.16042in
   :height: 6.37986in
   :align: left
   :alt: "Parameter sheet definition and creation" menu

   "Parameter sheet definition and creation" menu

.. note:: | You can set as many parameters as the number of items created in the "Parameter Sheet Creation" menu group > "Parameter sheet definition and creation" menu.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/parameter_sheet_for_input_4.gif
   :width: 9.06711in
   :height: 6.9135in
   :align: left
   :alt: Parameter sheet created under the menu group for input

   Parameter sheet created under the menu group for input

.. note:: | In the above case, items are created up to "IP address_3" and "Domain_3", and no items exist beyond that.
 | Also, because the items do not exist, you cannot register the content corresponding to "IP address_4" and "Domain_4" ("44.44.44.44" and "test4.com") for the same combination of "Hostname" and "Operation".

When creating a parameter sheet that repeats the same items, using bundles is recommended. (Bundles cannot be used with data sheets.)

B) Menu group for substitution value auto-registration (using bundles)
**********************************************************************

A view-only menu. The content registered in the menu group for input is displayed in the "List" submenu.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/parameter_sheet_for_substitution_value_automatic_registration_2.png
   :width: 9.36046in
   :height: 6.50022in
   :align: left
   :alt: Parameter sheet created under the menu group for substitution value auto-registration

   Parameter sheet created under the menu group for substitution value auto-registration

C) Menu group for reference (using bundles)
*******************************************

| A view-only menu.
| The "List" submenu displays the settings that are valid as of the date/time specified in the "Operation: Base date/time" field of the "Display filter" submenu.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/parameter_sheet_for_reference_2.png
   :width: 9.85384in
   :height: 6.91359in
   :align: left
   :alt: Parameter sheet created under the menu group for reference

   Parameter sheet created under the menu group for reference

.. note:: | For "Parameter Sheet(Host/Operation)", if you click the "Filter" button with the "Operation: Base date/time" field of the "Display filter" submenu left blank, only the latest data by "Base date/time" is displayed per host name in the "List" submenu.
          | For "Parameter Sheet(Operation)", if you click the "Filter" button with the "Operation: Base date/time" field of the "Display filter" submenu left blank, only the latest data by "Base date/time" is displayed in the "List" submenu.
          |
          | * "Base date/time" is the "Last run date" of the operation if it has a value, or the "Scheduled date for execution" if the "Last run date" has no value.


5. When "Parameter sheet" is selected in the "Target to create" field and the "Use host groups" check box is checked
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When "Parameter Sheet(Host/Operation)" is selected in the "Target to create" field of the "Parameter sheet definition and creation" menu (or the "Parameter Sheet Definition List" menu) when creating a parameter sheet,
and the "Use" check box in the "Use host groups" field is checked, a parameter sheet that supports host groups is created.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/parameter_sheet_create_as_hostgroup.png
   :width: 9.16042in
   :height: 6.37986in
   :align: left
   :alt: Parameter sheet creation (using host groups)



   Parameter sheet creation (using host groups)

| Check that the parameter sheets have been added to the menu groups specified in the "For input (menu group)", "For substitution value auto-management (menu group)", and "For reference (menu group)" fields.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/menu_group_for_input_sub_ref.png
   :width: 9.66197in
   :height: 6.38541in
   :align: left
   :alt: "For input", "For substitution value auto-registration", and "For reference" menu groups

   "For input", "For substitution value auto-registration", and "For reference" menu groups

A) Menu group for input (using host groups)
*******************************************

A parameter sheet that can be maintained (registered/updated/discarded/restored) per host group and host name is created.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/parameter_sheet_as_hostgroup_for_input.gif
   :width: 9.06711in
   :height: 6.9135in
   :align: left
   :alt: Parameter sheet (using host groups) created under the menu group for input

   Parameter sheet (using host groups) created under the menu group for input

.. figure:: /images/ja/menu_creation/menu_definition_and_create/parametersheet_hg_pulldown.png
   :align: left
   :alt: Pull-down values of the host item when host groups are used

   Pull-down values of the host item when host groups are used

The list of items is as follows.

.. table:: List of items ("Parameter sheet (using bundles)" menu for input)
    :widths: 1 1 1 4 1 1 1
    :align: left

    +-----------+---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+
    | **Item**                             | **Description**                                                                                                                                                                     | **Required**                                    | **Input method**                                | **Constraints**                                 |
    +===========+===+======================+=====================================================================================================================================================================================+=================================================+=================================================+=================================================+
    | Hostname                             | Select a host name registered in Ansible Common                                                                                                                                     | ○                                               | List selection                                  |                                                 |
    |                                      | --> Device List, or a host group name registered in HostGroup management                                                                                                            |                                                 |                                                 |                                                 |
    |                                      | --> HostGroup management .                                                                                                                                                          |                                                 |                                                 |                                                 |
    |                                      |                                                                                                                                                                                     |                                                 |                                                 |                                                 |
    |                                      | [H] is prefixed to the beginning of host names, and [HG] to the beginning of host group names, in the list selection.                                                               |                                                 |                                                 |                                                 |
    +-----------+---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+
    | Operation | Operation name           | Select an operation name registered in Basic Console                                                                                                                                | ○                                               | List selection                                  | \-                                              |
    |           |                          | --> Operation List.                                                                                                                                                                 |                                                 |                                                 |                                                 |
    |           +---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+
    |           | Base date/time           | If the selected operation has a value in "Last run date           ", the "Last run date           " is entered; if it has no value, the "Scheduled date for execution " is entered. | \-                                              | \-                                              | Entered automatically based on the operation.   |
    |           +---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+
    |           | Scheduled execution date | The scheduled execution date of the selected operation is entered.                                                                                                                  | \-                                              | \-                                              | Entered automatically based on the operation.   |
    |           +---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+
    |           | Last run date            | The last execution date/time of the selected operation is entered.                                                                                                                  | \-                                              | \-                                              | Entered automatically based on the operation.   |
    +-----------+---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+
    | Parameter | [Created item name]      | The items created in "Parameter sheet definition and creation" are displayed.                                                                                                       | Determined by the settings of the created item. | Determined by the settings of the created item. | Determined by the settings of the created item. |
    +-----------+---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+
    | Remarks                              | A free-description field.                                                                                                                                                           | \-                                              | Manual input                                    | Max length 4000 bytes                           |
    +-----------+---+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------+-------------------------------------------------+-------------------------------------------------+

.. note:: | In "Parameter Sheet(Host/Operation)", when "Use host groups" is selected, host groups can be selected in the host name.
          | The host group name is displayed with [HG] at the beginning of the name. The host name is displayed with [H] at the beginning of the name.


B) Menu group for substitution value auto-registration (using host groups)
**************************************************************************

A view-only menu. The content registered in the menu group for input is displayed in the "List" submenu.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/parameter_sheet_for_substitution_value_automatic_registration.png
   :width: 9.36046in
   :height: 6.50022in
   :align: left
   :alt: Parameter sheet created under the menu group for substitution value auto-registration

   Parameter sheet created under the menu group for substitution value auto-registration

.. note:: | In "Parameter Sheet(Host/Operation)", when "Use host groups" is selected, you can check the data split from host groups into individual hosts by ":ref:`host_group`".

C) Menu group for reference (using host groups)
***********************************************

A view-only menu. The "List" submenu displays the settings that are valid as of the date/time specified in the "Operation: Base date/time" field of the "Display filter" submenu.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/parameter_sheet_for_reference.png
   :width: 6.85384in
   :height: 6.91359in
   :align: left
   :alt: Parameter sheet created under the menu group for reference

   Parameter sheet created under the menu group for reference

.. note:: | For "Parameter Sheet(Host/Operation)", if you click the "Filter" button with the "Operation: Base date/time" field of the "Display filter" submenu left blank, only the latest data by "Base date/time" is displayed per host name in the "List" submenu.
          | In "Parameter Sheet(Host/Operation)", when "Use host groups" is selected, you can check the data split into individual hosts by ":ref:`host_group`".
          |
          | * "Base date/time" is the "Last run date" of the operation if it has a value, or the "Scheduled date for execution" if the "Last run date" has no value.

Menus of the "Parameter Sheet Creation" Menu Group Hidden at Installation
=========================================================================

.. _registering_column_g:

Registering column groups in the "Column group list" menu
---------------------------------------------------------------

| The "Column group list" menu is hidden at installation. You can maintain (view/update/discard/restore) the column groups of the parameter sheets to be created.

.. figure:: /images/ja/menu_creation/calam_group_creation_list/column_group_list_menu.png
   :width: 9.5739in
   :height: 6.92692in
   :align: left
   :alt: "Column group list" menu

   "Column group list" menu

| A column group is a group that visually combines the heading portions of the items of a parameter sheet.
| With the parameter sheet creation function, you can create column groups for the items to be created.
| The part surrounded by the red frame below is an example of a column group.

.. figure:: /images/ja/menu_creation/calam_group_creation_list/column_group_for_input.png
   :width: 9.78717in
   :height: 6.74024in
   :align: left
   :alt: Parameter sheet created under the menu group for input

   Parameter sheet created under the menu group for input

.. table:: Setting values of the "Column group list" menu
   :align: left

   +-----------------------------+-------------------------------------------------------------------------------------------------------+
   | **Setting item**            | **Description**                                                                                       |
   +=============================+=======================================================================================================+
   | Parent column group ID      | Select the parent column group from the pull-down.                                                    |
   |                             |                                                                                                       |
   |                             | Note: Displayed in the "Update" button of the "List/Update" submenu and in the "Register" submenu     |
   +-----------------------------+-------------------------------------------------------------------------------------------------------+
   | Column group name (ja)      | Enter the Japanese column group name. The "/ (slash)" and "\\ (backslash)" characters cannot be used. |
   |                             |                                                                                                       |
   |                             | Note: Displayed in the "Update" button of the "List/Update" submenu and in the "Register" submenu     |
   +-----------------------------+-------------------------------------------------------------------------------------------------------+
   | Column group name (en)      | Enter the English column group name. The "/ (slash)" and "\\ (backslash)" characters cannot be used.  |
   |                             |                                                                                                       |
   |                             | Note: Displayed in the "Update" button of the "List/Update" submenu and in the "Register" submenu     |
   +-----------------------------+-------------------------------------------------------------------------------------------------------+
   | Full column group name (ja) | The Japanese parent column group name and column group name are displayed joined by "/".              |
   |                             |                                                                                                       |
   |                             | Note: Displayed in the "List/Update" submenu                                                          |
   |                             |                                                                                                       |
   |                             | Note: Has "Update" and "Discard/Restore" buttons                                                      |
   +-----------------------------+-------------------------------------------------------------------------------------------------------+
   | Full column group name (en) | The English parent column group name and column group name are displayed joined by "/".               |
   |                             |                                                                                                       |
   |                             | Note: Displayed in the "List/Update" submenu                                                          |
   |                             |                                                                                                       |
   |                             | Note: Has "Update" and "Discard/Restore" buttons                                                      |
   +-----------------------------+-------------------------------------------------------------------------------------------------------+
   | Remarks                     | A free-description field.                                                                             |
   +-----------------------------+-------------------------------------------------------------------------------------------------------+

| The following checks are performed when updating or discarding.

#. | The data itself cannot be selected as its own parent column group.
#. | It cannot be discarded if it is specified as the parent group of other data.
#. | A parent-child relationship that forms a loop cannot be set.
   | (If the parent-child relationship is A => B => C, C cannot be specified as the parent of A.)

.. _registering_menu_items:

Registering items in the "Parameter Sheet Item Creation Info" menu
------------------------------------------------------------------

| The "Parameter Sheet Item Creation Info" menu is hidden at installation.
| You can maintain (view/update/discard/restore) the items managed in the menu of a parameter sheet or data sheet.

.. figure:: /images/ja/menu_creation/menu_item_creation_info/menu_item_creation_information_menu.png
   :width: 9.25388in
   :height: 6.76691in
   :align: left
   :alt: "Parameter Sheet Item Creation Info" menu

   "Parameter Sheet Item Creation Info" menu

.. table:: Setting values of the "Parameter Sheet Item Creation Info" menu
   :align: left

   +----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | **Setting item**     | **Description**                                                                                                                                                                                                                 |
   +======================+=================================================================================================================================================================================================================================+
   | Parameter sheet name | Select from the pull-down the parameter sheet to which the item is linked.                                                                                                                                                      |
   +----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Item name (ja)       | Enter the item name to be displayed in the parameter sheet (Japanese).                                                                                                                                                          |
   |                      |                                                                                                                                                                                                                                 |
   |                      | The "/ (slash)" and "\\ (backslash)" characters cannot be used in the item name.                                                                                                                                                |
   +----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Item name (en)       | Enter the item name to be displayed in the parameter sheet (English).                                                                                                                                                           |
   |                      |                                                                                                                                                                                                                                 |
   |                      | The "/ (slash)" and "\\ (backslash)" characters cannot be used in the item name.                                                                                                                                                |
   +----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Item name (rest)     | Enter the item name for use in the REST API.                                                                                                                                                                                    |
   |                      |                                                                                                                                                                                                                                 |
   |                      | Only half-width alphanumeric characters and "_-" can be used.                                                                                                                                                                   |
   +----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Description (ja)     | Enter the description displayed when the mouse hovers over the item name in Japanese.                                                                                                                                           |
   +----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Description (en)     | Enter the description displayed when the mouse hovers over the item name in English.                                                                                                                                            |
   +----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Column group         | Select the column group to which the item belongs from the pull-down.                                                                                                                                                           |
   +----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Column class         | Select from "SingleTextColumn", "MultiTextColumn", "NumColumn", "FloatColumn", "DateTimeColumn", "DateColumn", "IDColumn", "PasswordColumn", "FileUploadColumn", "HostInsideLinkTextColumn", and "ParameterSheetReference".     |
   |                      |                                                                                                                                                                                                                                 |
   |                      | When "SingleTextColumn" is selected, the item is a text box that accepts input on a single line only.                                                                                                                           |
   |                      |                                                                                                                                                                                                                                 |
   |                      | When "MultiTextColumn" is selected, the item is a text box that accepts input on multiple lines.                                                                                                                                |
   |                      |                                                                                                                                                                                                                                 |
   |                      | When "NumColumn" is selected, the item is a text box in which a check that the value is an integer is performed.                                                                                                                |
   |                      |                                                                                                                                                                                                                                 |
   |                      | When "FloatColumn" is selected, the item is a text box in which a check that the value is a decimal number is performed.                                                                                                        |
   |                      |                                                                                                                                                                                                                                 |
   |                      | When "DateTimeColumn" or "DateColumn" is selected, the item is selected from a calendar.                                                                                                                                        |
   |                      |                                                                                                                                                                                                                                 |
   |                      | When "IDColumn" is selected, the item is a pull-down item. Also, with "Reference item", the record of the same row selected in "Pulldown selection " can be displayed side by side.                                             |
   |                      |                                                                                                                                                                                                                                 |
   |                      | When "PasswordColumn" is selected, the item is a text box in which the string being entered is hidden with "*". (The entered string is displayed only while the eye icon in the frame is pressed.)                              |
   |                      |                                                                                                                                                                                                                                 |
   |                      | When "FileUploadColumn" is selected, the item has a button to browse and select a file, and files can be uploaded.                                                                                                              |
   |                      | When "FileUploadColumn" is selected, the item is a text box in which the entered URL is displayed as a link.                                                                                                                    |
   |                      |                                                                                                                                                                                                                                 |
   |                      | When "HostInsideLinkTextColumn" is selected, the item is a text box in which the entered URL is displayed as a link.                                                                                                            |
   |                      |                                                                                                                                                                                                                                 |
   |                      | When "ParameterSheetReference" is selected, an item of a menu created with the target "Parameter Sheet(Operation)      " is selected, and when data is registered, the value of the data whose operation matches is referenced. |
   +----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Display order        | Enter the order of the columns displayed in the menu. They are displayed in ascending order from the left.                                                                                                                      |
   +----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Required             | To make the item required, select "True" from the pull-down.                                                                                                                                                                    |
   +----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Unique constraint    | To make the item a unique constraint item, select "True" from the pull-down.                                                                                                                                                    |
   +----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Remarks              | A free-description field.                                                                                                                                                                                                       |
   +----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

.. _About_linkage_target_items_for_substitution_value_auto-registration_setting:

.. tip:: | **About the items that can be linked in the substitution value auto-registration settings**
 | In the Ansible driver, "String (single line)", "Multi string", "Integer", "Decimal", "Password", "Link", and "File upload" are linked. "Date and time", "Date", and "Pulldown selection" in which "Date and time" or "Date" is selected are not linked.
 | In the Terraform driver, "String (single line)", "Multi string", "Integer", "Decimal", "Password", and "Link" are linked. "Date and time", "Date", "File upload", and "Pulldown selection" in which "Date and time" or "Date" is selected are not linked.

Registering unique constraints (multiple items) in the "Unique constraint(Multiple items) creation info" menu
--------------------------------------------------------------------------------------------------------------

| The "Unique constraint(Multiple items) creation info" menu is hidden at installation.
| You can maintain (view/update/discard/restore) the unique constraint (multiple items) creation information of the parameter sheets to be created.

.. figure:: /images/ja/menu_creation/unique_constraint_creation_info/unique_constraint_multiple_items_creation_information_menu.png
   :width: 9.16154in
   :height: 6.98153in
   :align: left
   :alt: "Unique constraint(Multiple items) creation info" menu

   "Unique constraint(Multiple items) creation info" menu

.. table:: Setting values of the "Unique constraint(Multiple items) creation info" menu
   :align: left

   +------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+
   | **Setting item**                   | **Description**                                                                                                                                    |
   +====================================+====================================================================================================================================================+
   | Parameter sheet name               | Select from the pull-down the parameter sheet for which the unique constraint (multiple items) is set.                                             |
   +------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+
   | Unique constraint (multiple items) | Enter the combinations of items to which the unique constraint is applied for the selected parameter sheet.                                        |
   |                                    |                                                                                                                                                    |
   |                                    | Describe the item names (rest) that exist in the parameter sheet selected in "Parameter sheet name", in list format according to the combinations. |
   |                                    |                                                                                                                                                    |
   |                                    | Example: To set unique constraints (multiple items) for "item_1 and item_2" and "item_3 and item_4".                                               |
   |                                    |                                                                                                                                                    |
   |                                    |  [["item_1", "item_2"], ["item_3", "item_4"]]                                                                                                      |
   +------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+



Registering roles in the "Parameter Sheet Role Creation Info" menu
------------------------------------------------------------------

| The "Parameter Sheet Role Creation Info" menu is hidden at installation.
| You can maintain (view/update/discard/restore) the parameter sheet role creation information of the parameter sheets to be created.

.. _registering_menu_role:

.. figure:: /images/ja/menu_creation/menu_role_creation_info/menu_role_information_menu.png
   :width: 9.16154in
   :height: 6.98153in
   :align: left
   :alt: "Parameter Sheet Role Creation Info" menu

   "Parameter Sheet Role Creation Info" menu

.. table:: Setting values of the "Parameter Sheet Role Creation Info" menu
   :align: left

   +----------------------+---------------------------------------------------------------------------------------------------------------+
   | **Setting item**     | **Description**                                                                                               |
   +======================+===============================================================================================================+
   | Parameter sheet name | Select from the pull-down the parameter sheet for which the parameter sheet role creation information is set. |
   +----------------------+---------------------------------------------------------------------------------------------------------------+
   | Role                 | Select from the pull-down the role to be linked to the selected parameter sheet.                              |
   +----------------------+---------------------------------------------------------------------------------------------------------------+

Appendix
========

.. _mapping_menu_table:

Parameter sheet definition table link
------------------------------------------------

| A menu that displays the links between the created parameter sheets and DB tables.
| This menu is hidden at installation.
| It is used by the Backyard and is not operated by users.
| Even if you change the links directly after creating a parameter sheet, this menu is not changed accordingly.

.. figure:: /images/ja/menu_creation/menu_definition_table_link/menu_table_link.png
   :width: 9.69236in
   :height: 6.09931in
   :align: left
   :alt: Parameter sheet definition table link

   Parameter sheet definition table link

.. table:: List of setting items
   :align: left

   +-----------------------------+--------------------------------------------------------+
   | **Item name**               | **Description**                                        |
   +=============================+========================================================+
   | Parameter sheet name        | The name of the parameter sheet linked to the DB.      |
   +-----------------------------+--------------------------------------------------------+
   | Parameter sheet name (rest) | The rest name of the parameter sheet linked to the DB. |
   +-----------------------------+--------------------------------------------------------+
   | Table name                  | The name of the created table.                         |
   +-----------------------------+--------------------------------------------------------+
   | Primary key                 | The primary key of the created table.                  |
   +-----------------------------+--------------------------------------------------------+
   | History table name          | The name of the created history table.                 |
   +-----------------------------+--------------------------------------------------------+
   | Remarks                     | A free-description field.                              |
   +-----------------------------+--------------------------------------------------------+

.. _work_with_other_table:

Other Menu Link
---------------

| Displays the links between the default menus, and the menu groups, menus, items, and DB tables of the created parameter sheets.
| This menu is hidden at installation.
| It is used by the Backyard and is not operated by users.
| Even if you change the links directly after creating a parameter sheet, this menu is not changed accordingly.

.. figure:: /images/ja/menu_creation/other_menu_link/link_with_other_menus.png
   :width: 9.69236in
   :height: 6.84583in
   :align: left
   :alt: Other Menu Link

   Other Menu Link

.. table:: List of setting items
   :align: left

   +------------------------------------------+------------------------------------------------------------------+
   | **Item name**                            | **Description**                                                  |
   +==========================================+==================================================================+
   | Menu group name                          | The name of the menu group linked to the DB.                     |
   +------------------------------------------+------------------------------------------------------------------+
   | Menu name                                | The menu name of the created parameter sheet or data sheet.      |
   +------------------------------------------+------------------------------------------------------------------+
   | Menu name rest                           | The rest name of the created menu name.                          |
   +------------------------------------------+------------------------------------------------------------------+
   | Item name (ja)                           | The item name (Japanese) of the created menu name.               |
   +------------------------------------------+------------------------------------------------------------------+
   | Item name (en)                           | The item name (English) of the created menu name.                |
   +------------------------------------------+------------------------------------------------------------------+
   | Menu group name:Menu name:Item name (ja) | The created menu group name:menu name:item name (Japanese).      |
   +------------------------------------------+------------------------------------------------------------------+
   | Menu group name:Menu name:Item name (en) | The created menu group name:menu name:item name (English).       |
   +------------------------------------------+------------------------------------------------------------------+
   | ID link table                            | The name of the link destination table.                          |
   +------------------------------------------+------------------------------------------------------------------+
   | ID link key column name                  | The PK of the link destination table.                            |
   +------------------------------------------+------------------------------------------------------------------+
   | ID link item name                        | The item name of the link destination.                           |
   +------------------------------------------+------------------------------------------------------------------+
   | ID link column name rest                 | The item name (rest) of the link destination.                    |
   +------------------------------------------+------------------------------------------------------------------+
   | ID link sort condition                   | The sort condition of the ID link.                               |
   +------------------------------------------+------------------------------------------------------------------+
   | ID link multilingual support             | True if the link destination is subject to multilingual support. |
   +------------------------------------------+------------------------------------------------------------------+
   | Parameter sheet creation target flag     | True if it is a target of parameter sheet creation.              |
   +------------------------------------------+------------------------------------------------------------------+
   | Remarks                                  | A free-description field.                                        |
   +------------------------------------------+------------------------------------------------------------------+

.. _selection1:

Selection 1
-----------

| A menu that manages the items used for pull-down selection. (For single selection)
| This menu is hidden at installation.
| It is not operated by users.

.. figure:: /images/ja/menu_creation/selection_1/selection_1.png
   :width: 9.69236in
   :height: 6.36597in
   :align: left
   :alt: Selection 1

   Selection 1

.. table:: List of items
   :align: left

   +---------------+-----------------------------------------------+
   | **Item name** | **Description**                               |
   +===============+===============================================+
   | \*-(blank)    | An item for using "*" in pull-down selection. |
   +---------------+-----------------------------------------------+

.. _selection2:

Selection 2
-----------

| A menu that manages the items used for pull-down selection. (For two-item selection)
| This menu is hidden at installation.
| It is not operated by users.

.. figure:: /images/ja/menu_creation/selection_2/selection_2.png
   :width: 9.69236in
   :height: 6.3125in
   :align: left
   :alt: Selection 2

   Selection 2

.. table:: List of items
   :align: left

   +---------------+-------------------------------------------------------------+
   | **Item name** | **Description**                                             |
   +===============+=============================================================+
   | Yes-No        | An item for using "Yes" or "No" in pull-down selection.     |
   +---------------+-------------------------------------------------------------+
   | True-False    | An item for using "True" or "False" in pull-down selection. |
   +---------------+-------------------------------------------------------------+

.. _target_available:

Targets that can be used in "Selection item" of "Pulldown selection"
---------------------------------------------------------------------

| The targets that can be used in "Selection item" of the "Pulldown selection" item are as follows.

.. table:: List of items
   :align: left

   +--------------------------+---------------------+---------------------------------+-------------+
   | **Menu Group**           | **Menu**            | **Item**                        | **Remarks** |
   +==========================+=====================+=================================+=============+
   | Management Console       | Menu Management     | Menu group name + menu name     | \-          |
   +--------------------------+---------------------+---------------------------------+-------------+
   | Basic Console            | Operation List      | Operation name                  | \-          |
   +                          +---------------------+---------------------------------+-------------+
   |                          | Movement List       | Movement name                   | \-          |
   +--------------------------+---------------------+---------------------------------+-------------+
   | Ansible Common           | Device List         | Hostname                        | \-          |
   +                          +---------------------+---------------------------------+-------------+
   |                          | File list           | File embedded variable name     | \-          |
   +                          +---------------------+---------------------------------+-------------+
   |                          | Template Management | Template embedded variable name | \-          |
   +--------------------------+---------------------+---------------------------------+-------------+
   | Conductor                | Conductor List      | Conductor name                  | \-          |
   +--------------------------+---------------------+---------------------------------+-------------+
   | Parameter Sheet Creation | Selection 1         | \*-(blank)                      | \-          |
   +--------------------------+---------------------+---------------------------------+-------------+
   | Parameter Sheet Creation | Selection 2         | True-False                      | \-          |
   +--------------------------+---------------------+---------------------------------+-------------+
   | Parameter Sheet Creation | Selection 2         | Yes-No                          | \-          |
   +--------------------------+---------------------+---------------------------------+-------------+


| In addition to the above, items of menus (parameter sheets / data sheets) created with the functions of the "Parameter Sheet Creation" menu group whose column class is any of "String (single line)", "Multi string", "Integer", "Decimal", "Date and time", "Date", and "Link", and which are both "Required" and "Unique constraint", are also targets.

.. _reference_item:

About "Reference item" when using "Pulldown selection"
-------------------------------------------------------

| When using "Pulldown selection" for an item, you can display other items in the same menu side by side based on the value selected in "Pulldown selection".
| When "Pulldown selection" is set for an item in the "Parameter sheet definition and creation" menu of the "Parameter Sheet Creation" menu group, clicking the "Select reference item" button displays a screen where you can select other items in the menu of the "Selection item".
| Check the items you want to display side by side and click "OK" to insert the values into "Reference item".

.. figure:: /images/ja/menu_creation/menu_definition_and_create/reference_items_when_using_pulldown_selection.gif
   :width: 9.40859in
   :height: 6.05379in
   :align: left
   :alt: "Reference item" when using "Pulldown selection"

   "Reference item" when using "Pulldown selection"

| The items that can be selected as "Reference item" are as follows.

.. table:: List of items
   :align: left

   +------------------------------------------------+-----------------+------------------+----------------------+-------------+
   | **Selection item**                             | **Menu**        | **Item name**    | **Item name (rest)** | **Remarks** |
   +================================================+=================+==================+======================+=============+
   | Management Console: Menu Management: Menu name | Menu Management | Menu name rest   | menu_name_rest       | \-          |
   +------------------------------------------------+-----------------+------------------+----------------------+-------------+
   | Ansible Common: Device List: Hostname          | Device List     | DNS host name    | host_dns_name        | \-          |
   +                                                +                 +------------------+----------------------+-------------+
   |                                                |                 | IP address       | ip_address           | \-          |
   +                                                +                 +------------------+----------------------+-------------+
   |                                                |                 | User             | login_user           | \-          |
   +                                                +                 +------------------+----------------------+-------------+
   |                                                |                 | Password         | login_password       | \-          |
   +------------------------------------------------+-----------------+------------------+----------------------+-------------+

| In addition to the above, when the "Selection item" is a menu created with the functions of the "Parameter Sheet Creation" menu group, other items of the parameter sheet selected in "Selection item" whose column class is any of "String (single line)", "Multi string", "Integer", "Decimal", "Date and time", "Date", "Password", "File upload", and "Link" are also targets.
| When you create a parameter sheet with "Reference item" set for "Pulldown selection", for the parameter sheet created in the "For input" menu group, only the "Pulldown selection" item field is displayed from "Register", but in "List/Update", the records in the same row as the value set in "Pulldown selection" are displayed side by side.

.. figure:: /images/ja/menu_creation/menu_definition_and_create/reference_items_when_using_pulldown_selection_2.gif
   :width: 9.75315in
   :height: 6.85225in
   :align: left
   :alt: "Reference item" when using "Pulldown selection"

   "Reference item" when using "Pulldown selection"

| When displaying "List" in the menus created in the "For substitution value auto-registration" menu group and the "For reference" menu group as well, the values of "Reference item" are displayed side by side.
| The "Reference item" displayed in the menu created in the "For substitution value auto-registration" menu group can be used in the "Substitution Value Auto-Registration Settings" of each driver in the same way as normal values.

.. _info_item_ro:

Reference Item Info
-------------------

| Displays the information on the reference items that can be used in pull-down selection in "Parameter sheet definition and creation".
| This menu is hidden at installation.
| It is used by the Backyard and is not operated by users.

.. figure:: /images/ja/menu_creation/refeerence_item_info/reference_item_info_menu.png
   :width: 9.68058in
   :height: 6.52697in
   :align: left
   :alt: Reference item information that can be used in pull-down selection in "Parameter sheet definition and creation"

   Reference item information that can be used in pull-down selection in "Parameter sheet definition and creation"

.. table:: List of items
   :align: left

   +--------------------------------------+---------------------------------------------------------------------------------+
   | **Item name**                        | **Description**                                                                 |
   +======================================+=================================================================================+
   | ID of other menu link                | The ID of the menu to be referenced.                                            |
   +--------------------------------------+---------------------------------------------------------------------------------+
   | Menu group name                      | The name of the menu group to be referenced.                                    |
   +--------------------------------------+---------------------------------------------------------------------------------+
   | Menu name                            | The name of the menu to be referenced.                                          |
   +--------------------------------------+---------------------------------------------------------------------------------+
   | Display order                        | The display order when selecting reference items. Displayed in ascending order. |
   +--------------------------------------+---------------------------------------------------------------------------------+
   | Column class                         | The column class of the target to be referenced.                                |
   +--------------------------------------+---------------------------------------------------------------------------------+
   | Item name (ja)                       | The item name (Japanese) of the target to be referenced.                        |
   +--------------------------------------+---------------------------------------------------------------------------------+
   | Item name (en)                       | The item name (English) of the target to be referenced.                         |
   +--------------------------------------+---------------------------------------------------------------------------------+
   | Item name (rest)                     | The item name (rest) of the target to be referenced.                            |
   +--------------------------------------+---------------------------------------------------------------------------------+
   | Column group                         | The column group to which the target to be referenced belongs.                  |
   +--------------------------------------+---------------------------------------------------------------------------------+
   | ID link table                        | The name of the table to be referenced.                                         |
   +--------------------------------------+---------------------------------------------------------------------------------+
   | ID link key column name              | The PK of the table to be referenced.                                           |
   +--------------------------------------+---------------------------------------------------------------------------------+
   | ID link item name                    | The item name of the table to be referenced.                                    |
   +--------------------------------------+---------------------------------------------------------------------------------+
   | ID link column name rest             | The item name (REST) of the table to be referenced.                             |
   +--------------------------------------+---------------------------------------------------------------------------------+
   | ID link sort condition               | The sort condition of the ID link.                                              |
   +--------------------------------------+---------------------------------------------------------------------------------+
   | ID link multilingual support         | True if the reference source is subject to multilingual support.                |
   +--------------------------------------+---------------------------------------------------------------------------------+
   | Sensitive setting                    | True if the target to be referenced is "Password".                              |
   +--------------------------------------+---------------------------------------------------------------------------------+
   | Parameter sheet creation target flag | True if it is a target of parameter sheet creation.                             |
   +--------------------------------------+---------------------------------------------------------------------------------+
   | Description (ja)                     | The description of the target to be referenced.                                 |
   +--------------------------------------+---------------------------------------------------------------------------------+
   | Description (en)                     | The description of the target to be referenced.                                 |
   +--------------------------------------+---------------------------------------------------------------------------------+
   | Remarks                              | A free-description field.                                                       |
   +--------------------------------------+---------------------------------------------------------------------------------+

.. _input_curly_braces_parameter_sheet:

Note when entering a value starting with ``{{`` in a parameter sheet
--------------------------------------------------------------------
| Be careful when entering a value starting with ``{{`` in a parameter sheet value, such as a File Management variable ( ``{{ CPF_xxx }}`` ) or a Template Management variable ( ``{{ TPF_xxx }}`` ).

| ITA generates a host_vars file (YAML format) based on the values entered in the parameter sheet.
| In YAML, a ``{`` at the beginning of a value is regarded as the start of a dictionary (mapping).
| Therefore, if you enter a value starting with ``{{`` as is, the format of the host_vars file becomes invalid, and ``YAML parsing failed`` occurs during work execution.

Input examples and execution results
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| The following explains the case of referencing the variable ``VAR_sample`` as an example.

.. list-table::
   :header-rows: 1
   :widths: 45 50

   * - Value entered in the parameter sheet
     - Result of work execution
   * - ``{{ VAR_sample }}``
     - ❌ YAML parsing failed
   * - ``"{{ VAR_sample }}"``
     - ✅ ``"<variable value>"``
   * - ``'{{ VAR_sample }}'``
     - ✅ ``"<variable value>"``
   * - ``["{{ VAR_sample }}","hello world"]``
     - ❌ YAML parsing failed
   * - ``['{{ VAR_sample }}','hello world']``
     - ✅ ``["<variable value>", "hello world"]``
   * - ``hello world``
     - ✅ ``"hello world"`` (values that do not start with ``{{`` are not a problem)

Input rules
~~~~~~~~~~~

| Enclose a value starting with ``{{`` in quotes as follows.

- | For a single value: Enclose it in double quotes ( ``"`` ) or single quotes ( ``'`` )
  | Example: ``"{{ VAR_sample }}"`` or ``'{{ VAR_sample }}'``

- | For a list format: Enclose each element in single quotes ( ``'`` )
  | Example: ``['{{ VAR_sample }}','hello world']``


.. _delete_restore_parameter_sheet:

Discarding (logical deletion) / restoring created parameter sheets
------------------------------------------------------------------

| This section describes the procedure for discarding (logically deleting) / restoring created parameter sheets.

#. Go to the :menuselection:`Management Console --> Menu Management` screen.

#. Click the :guilabel:`Filter` button and search for the target parameter sheet using the following items.

   - :menuselection:`Menu name (ja)`
   - :menuselection:`Menu name (en)`
   - :menuselection:`Menu name rest`

#. Click the :guilabel:`Edit` button and discard or restore the target parameter sheet.


The targets to discard or restore must be menus belonging to the menu groups specified when the parameter sheet was created.

:menuselection:`Parameter Sheet Creation --> Parameter sheet definition and creation --> Target menu group`

.. figure:: /images/ja/menu_creation/discard_restore_menu/menu_create_menu_groups_v2-4.drawio.png
   :width: 9.68058in
   :height: 6.52697in
   :align: left
   :alt: Target parameter sheet and menu groups

.. tabs::

   .. tab:: Discard

      Select the target parameter sheet from :menuselection:`Management Console --> Menu Management` and execute discard.

      .. figure:: /images/ja/menu_creation/discard_restore_menu/menu_list_discard_v2-4.drawio.png
         :width: 9.68058in
         :height: 6.52697in
         :align: left
         :alt: Discarding a parameter sheet

   .. tab:: Restore

      Select the target parameter sheet from :menuselection:`Management Console --> Menu Management` and execute restore.

      .. figure:: /images/ja/menu_creation/discard_restore_menu/menu_list_restore_v2-4.drawio.png
         :width: 9.68058in
         :height: 6.52697in
         :align: left
         :alt: Restoring a parameter sheet


.. figure:: /images/ja/menu_creation/discard_restore_menu/parametersheet_list_1_v2-4.drawio.png
   :width: 9.68058in
   :height: 6.52697in
   :align: left
   :alt: Menus after discarding a parameter sheet


.. warning::
   | Note that a discarded parameter sheet can no longer be used.
   | If it is used in a pull-down item or reference item of a parameter sheet, ID conversion fails (X).
   | If it is used in :menuselection:`Substitution Value Auto-Registration` of each driver, ID conversion fails (X).
   | The same applies to other menu items that reference the menu name or item name of the discarded parameter sheet.
