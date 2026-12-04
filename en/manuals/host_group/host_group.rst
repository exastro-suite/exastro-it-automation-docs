.. _host_group:

====================
Host Group Function
====================

Introduction
============

| This document describes the host group function of Exastro IT Automation and how to operate it.

Overview and Benefits of Host Groups
====================================

Overview of Host Groups
-----------------------

| A host group is a group in which hosts are organized into logical units (by function or role).
| The conceptual diagram of host groups is shown below.

.. figure:: /images/ja/host_group/overview_base.drawio.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Host group overview diagram

   Host group overview diagram

| The diagram above consists of the following elements.

| ■ Host group
| Shown as rectangles with a single-line border in the diagram. These are all, dc1, dc3, zabbix1, and zabbix3.


| ■ Target host
| A host that represents the target device.
| Shown as rounded rectangles in the diagram. These are host11, host12, host31, and host32.

| A higher-level host group is called a parent host group, and a lower-level host group is called a child host group. They are in a parent-child relationship.
| The lowest-level host groups at the ends are linked to target hosts.
| In the example above, the child host group of dc1 is zabbix1, and the parent host group of zabbix1 is dc1.


| Hierarchy levels are counted as follows: one host group is one level, and one parent-child pair is two levels. You can define up to 15 levels from the top host group to the lowest host group.
| In the example above, tracing from all to zabbix1 gives three levels.


Benefits of Host Groups
-----------------------

Inheritance of Parameters Between Host Groups
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Parameters set in a parent host group are inherited by its child host groups.

| In the example below, the parameters set in dc1 (for example, a user password) are also inherited by zabbix1 as the same parameter settings.
| However, if there is no specific value, the parameter is not inherited.

.. figure:: /images/ja/host_group/overview_inheritance_1.drawio.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Host group overview diagram (parameter inheritance between host groups 1)

   Host group overview diagram (parameter inheritance between host groups 1)

| By localizing the settings in this way, you can simplify the work of assigning and changing settings.

| Parameter settings are also inherited automatically when a child host group is added.
| In the example below, when one zabbix server is added, zabbix12 is linked to zabbix1.
| As a result, zabbix12 inherits the settings of zabbix1, in the same way as zabbix11.

.. figure:: /images/ja/host_group/overview_inheritance_2.drawio.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Host group overview diagram (parameter inheritance between host groups 2)

   Host group overview diagram (parameter inheritance between host groups 2)

| A child host group can be linked to multiple parent host groups. This section explains parameter inheritance when there are multiple parent host groups.
| In the example below, zabbix11 and zabbix12 belong to both zabbix1 and virtualserver.

.. figure:: /images/ja/host_group/overview_inheritance_3.drawio.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Host group overview diagram (parameter inheritance between host groups 3)

   Host group overview diagram (parameter inheritance between host groups 3)


| If the same parameter is defined in multiple host groups, the one from the lowest-level host group is applied.
| In the example above, if the same parameter is set in both dcx and zabbix1, zabbix11 and zabbix12 inherit the parameter of the lower-level zabbix1, not that of dcx.

| If the same parameter is defined at the same level, it is inherited from the parent host group with the higher priority.
| In the example above, if the same parameter is set in both virtualserver and zabbix1, and the priority of virtualserver is 1 and the priority of zabbix1 is 2, zabbix1 has the larger priority value, so the child host groups inherit the parameter of zabbix1.
| How to set the priority is described in ":ref:`hostgroup_register`".


Main Functions of the Host Group Function
=========================================

| This function manages host group settings and splits records of a parameter sheet that are per host group into per-host records.
|
| ■ The following operations execute the split process for all parameter sheets.
| - Register/update/discard/restore in each menu related to host groups.
|   - :menuselection:`HostGroup management`
|   - :menuselection:`HostGroup parent_child link list`
|   - :menuselection:`Host link list`
|
| ■ The following operations execute the split process only for the relevant parameter sheet.
| - Register/update/discard/restore a parameter sheet (using host groups).
| - Create, edit, or initialize a parameter sheet for which host group usage is selected in :menuselection:`Parameter sheet definition and creation`.

Menu Groups of the Host Group Function
======================================

| The menu group of :menuselection:`Host Group Function` and the menus that belong to it are as follows.


.. list-table:: Host group function
   :header-rows: 1
   :align: left


   * - | No
     - | Menu group
     - | Menu/screen
     - | Description
   * - | 1
     - | HostGroup management
     - | HostGroup management
     - | Registers host groups.
   * - | 2
     - | HostGroup management
     - | HostGroup parent_child link list
     - | Links host groups in parent-child relationships.
   * - | 3
     - | HostGroup management
     - | Host link list
     - | Links host groups, operations, and target hosts.
   * - | 4
     - | HostGroup management
     - | HostGroup split target
     - | Manages the information of the parameter sheets to be split from per-host-group to per-host, and the status of the split process.

About the Menu Group "HostGroup management"
--------------------------------------------

| :menuselection:`HostGroup management`, :menuselection:`HostGroup parent_child link list`, and :menuselection:`Host link list` are the menus required to register host groups and to define which hosts are the work targets in which operations.
| The operation details are described in ":ref:`hostunit_setting`".

.. _hostunit_setting:

Splitting Records from Host Groups into Per-Host Records, and Each Task
=======================================================================

| The flow of registering host groups with each menu and setting per-host information for work execution is shown in the table below.
| The details of each task are described in each section.

.. _hostgroup_workflows:

.. list-table:: Task contents and target menus for each task
   :widths: 5 10 5 10 10 10
   :header-rows: 1
   :align: left
   :name: Task contents and target menus for each task

   * - No
     - Task
     - User operation
     - Menu group used
     - Menu used
     - Remarks
   * - 1
     - :ref:`para_create`
     - Yes
     - Parameter sheet create
     - | Parameter sheet definition and creation
     - \-
   * - 2
     - :ref:`hostgroup_register`
     - Yes
     - HostGroup management
     - HostGroup management
     - \-
   * - 3
     - :ref:`hostgroup_definition`
     - Yes
     - HostGroup management
     - HostGroup parent_child link list
     - \-
   * - 4
     - :ref:`host_tie`
     - Yes
     - HostGroup management
     - Host link list
     - \-
   * - 5
     - :ref:`para_register`
     - Yes
     - Note 2
     - The menu created in ":ref:`para_create`"
     - \-
   * - 6
     - :ref:`hosted`
     - | No
       | Note 1
     - Note 2
     - The menu created in ":ref:`para_create`"
     - Manual registration/update is not possible.
   * - 7
     - :ref:`setvalue_tie`
     - Yes
     - Note 2
     - Substitution Value Auto-Registration Settings
     - | For substitution value auto-registration settings, see the following.
       | ":doc:`../create_param/menu_creation`"
       | ":doc:`../ansible-driver/index`"
   * - 8
     - :ref:`host_reflection`
     - | No
       | Note 1
     - Note 3
     - Target Host
     - | For target hosts, see the following.
       | ":doc:`../ansible-driver/index`"
   * - 9
     - :ref:`value_reflect`
     - | No
       | Note 1
     - Note 3
     - Substitution value list
     - | For Substitution value list, see the following.
       | ":doc:`../ansible-driver/index`"

.. note:: | Note 1: This is executed by internal processing, so no user operation is required. The processing result can be checked on the menu screen.
          | Note 2: This is the menu group specified as the destination in :menuselection:`Parameter sheet definition and creation`.
          | Note 3: This is the menu group in which :menuselection:`Substitution Value Auto-Registration Settings` can be performed. For the record image for each task, see :ref:`hostgroup_workflows_image` below.


.. _hostgroup_workflows_image:

Task Contents and Record Images
-------------------------------

| These are the record images of the menus for each task listed by No in :ref:`hostgroup_workflows`.
| For the details of each task, see :ref:`hostgroup_workflows_details`.

#. | :ref:`para_create`

   .. list-table::
      :header-rows: 1
      :align: left

      * - | Target host
          | or
          | Host group
        - Operation
        - Item 1
        - Item 2
      * - \_
        -
        -
        -
      * - \_
        -
        -
        -


#. | :ref:`hostgroup_register`

   .. list-table::
      :header-rows: 1
      :align: left

      * - Host group
      * - HG_1
      * - HG_2
      * - hg_1a
      * - hg_1b
      * - hg_2a
      * - hg_2b


#. | :ref:`hostgroup_definition`

   .. list-table::
      :header-rows: 1
      :align: left

      * - HostGroup Parent
        - HostGroup Child
      * - HG_1
        - hg_1a
      * - HG_1
        - hg_1b
      * - HG_2
        - hg_2a
      * - HG_2
        - hg_2b


#. | :ref:`host_tie`

   .. list-table::
      :header-rows: 1
      :align: left

      * - Host group
        - Operation
        - Target host
      * - hg_1a
        - OP1
        - host_1a
      * - hg_1b
        - OP1
        - host_1b
      * - hg_2a
        - OP1
        - host_2a
      * - hg_2b
        - OP1
        - host_2b


#. | :ref:`para_register`

   .. list-table::
      :header-rows: 1
      :align: left

      * - | Target host
          | or
          | Host group
        - Operation
        - Item 1
        - Item 2
      * - HG_1
        - 2023/01/01 00:00_OP1
        - 111
        - AAA
      * - HG_2
        - 2023/01/01 00:00_OP1
        - \-
        - BBB


#. | :ref:`hosted`

   .. list-table::
      :header-rows: 1
      :align: left

      * - Target host
        - Operation
        - Scheduled execution
        - Item 1
        - Item 2
      * - host_1a
        - OP1
        - 2023/01/01 00:00:00
        - 111
        - AAA
      * - host_1b
        - OP1
        - 2023/01/01 00:00:00
        - 111
        - AAA
      * - host_2a
        - OP1
        - 2023/01/01 00:00:00
        - \-
        - BBB
      * - host_2b
        - OP1
        - 2023/01/01 00:00:00
        - \-
        - BBB


#. | :ref:`setvalue_tie`

   .. list-table::
      :header-rows: 1
      :align: left

      * - Menu group:Menu name:Item name
        - Movement
        - Variable name
      * - For substitution value auto-registration:HG parameter management:Item 1
        - Movement1
        - VAR_variable_1
      * - For substitution value auto-registration:HG parameter management:Item 2
        - Movement2
        - VAR_variable_2


#. | :ref:`host_reflection`

   .. list-table::
      :header-rows: 1
      :align: left

      * - Operation
        - Movement
        - Target host
      * - OP1
        - Movement1
        - host_1a
      * - OP1
        - Movement1
        - host_1b
      * - OP1
        - Movement2
        - host_1a
      * - OP1
        - Movement2
        - host_1b
      * - OP1
        - Movement2
        - host_2a
      * - OP1
        - Movement2
        - host_2b


#. | :ref:`value_reflect`

   .. list-table::
      :header-rows: 1
      :align: left

      * - Operation
        - Movement
        - Target host
        - Variable name
        - Specific value
      * - 2023/01/01 00:00_OP1
        - Movement1
        - host_1a
        - VAR_variable 1
        - 111
      * - 2023/01/01 00:00_OP1
        - Movement1
        - host_1b
        - VAR_variable 1
        - 111
      * - 2023/01/01 00:00_OP1
        - Movement2
        - host_1a
        - VAR_variable 2
        - AAA
      * - 2023/01/01 00:00_OP1
        - Movement2
        - host_1b
        - VAR_variable 2
        - AAA
      * - 2023/01/01 00:00_OP1
        - Movement2
        - host_2a
        - VAR_variable 2
        - BBB
      * - 2023/01/01 00:00_OP1
        - Movement2
        - host_2b
        - VAR_variable 2
        - BBB


.. _hostgroup_workflows_details:

Details of Each Task
--------------------

|  Based on :ref:`hostgroup_workflows`, this section explains the details of each task.
| For the record images of each task, see :ref:`hostgroup_workflows_image`.

.. _para_create:

Creating a Parameter Sheet
^^^^^^^^^^^^^^^^^^^^^^^^^^

| Create a parameter sheet menu by using the parameter sheet creation function.
| For details of the parameter sheet creation function, see ":doc:`../create_param/menu_creation`".

.. _hostgroup_register:

Registering Host Groups
^^^^^^^^^^^^^^^^^^^^^^^

| Register host groups by using the :menuselection:`HostGroup management` menu.

.. figure:: /images/ja/host_group/hostgroup_management_register.png
   :alt: Registering host groups
   :width: 6.4939in
   :height: 4.56706in

.. list-table:: Registering in the HostGroup management
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Required
     - | Input format
     - | Constraints
   * - | Hostgroup name
     - | Enter the name of the host group.
     - | ○
     - | Manual input
     - | Maximum length is 255 bytes.
   * - | Priority
     - | Enter the priority.
     - |
     - | Manual input
     - | The input range is 0 to 2,147,483,647.

.. tip::
         | If you do not enter a priority and there are multiple host groups at the same level, the order of the host group given priority is random.


.. _hostgroup_definition:


Defining Host Group Parent-Child Relationships
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Define the parent-child relationships of host groups by using the :menuselection:`HostGroup parent_child link list` menu.

.. figure:: /images/ja/host_group/hostgroup_parent_child_link_list_register.png
   :alt: HostGroup parent_child link list
   :width: 6.33388in
   :height: 4.82042in

.. list-table:: Registering in the HostGroup parent_child link list
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Required
     - | Input format
     - | Constraints
   * - | HostGroup Parent
     - | Select the name of the host group to be the parent.
     - | ○
     - | List selection
     - |
   * - | HostGroup Child
     - | Select the name of the child host group to be linked to the host group.
     - | ○
     - | List selection
     - |

.. tip:: | If there is a host group whose parent-child relationship forms a loop, an error is displayed at registration or update.
         | In the example below, the parent-child relationships "HG1 (parent) and HG2 (child)" and "HG2 (parent) and HG3 (child)" are already defined, but the reverse relationship "HG3 (parent) and HG1 (child)" is also defined, so the parent-child relationship forms a loop.

.. figure:: /images/ja/host_group/hostgroup_parent_child_link_list_error_loop.png
   :alt: List/update: error (parent-child relationship loop)
   :width: 5.22863in
   :height: 0.99251in

   List/update: error (parent-child relationship loop)


.. _host_tie:

Linking Host Groups, Operations, and Target Hosts
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Use the :menuselection:`Host link list` menu to register the target hosts linked to host groups and operations.

.. figure:: /images/ja/host_group/host_link_list_register.png
   :alt: HostGroup management
   :width: 5.92051in
   :height: 4.22037in

.. list-table:: Host link list
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Required
     - | Input format
     - | Constraints
   * - | Hostgroup name
     - | Select the host group.
     - | ○
     - | List selection
     - |
   * - | Operation
     - | Select the operation.
     - |
     - | List selection
     - | Note 1
   * - | Hostname
     - | Select the target host.
     - | ○
     - | List selection
     - |

.. tip:: | Note 1: In :menuselection:`Host link list`, :menuselection:`Operation` can be left empty. If it is left empty, the link is valid for all operations.


| By linking host groups, operations, and target hosts, you can select target hosts within a host group as shown in the figures below.

- | Example 1
  | When you want all hosts belonging to a host group to be target hosts

.. figure:: /images/ja/diagram/ホストグループ_作業対象ホスト1.png
   :alt: Target hosts
   :width: 4.72721in
   :height: 4.6604in

- | Example 2
  | When you want only some of the hosts to be target hosts

.. figure:: /images/ja/diagram/ホストグループ_作業対象ホスト2.png
   :alt: Target hosts
   :width: 4.72721in
   :height: 4.6604in

- | Example 3
  | A combination of the patterns in Example 2

.. figure:: /images/ja/diagram/ホストグループ_作業対象ホスト3.png
   :alt: Target hosts
   :width: 4.72721in
   :height: 4.6604in


- |  Example of operation settings in :menuselection:`Host link list`

.. figure:: /images/ja/host_group/hostgroup_parent_child_link_list_ex1.png
   :alt: HostGroup parent_child link list (example 1)
   :width: 6.22721in
   :height: 4.6604in

.. figure:: /images/ja/host_group/host_link_list_ex1.png
   :alt: Host link list (example 1)
   :width: 6.29388in
   :height: 2.78024in

| In the example above, the links of the host groups zabbix1 and zabbix2, for which the operation was left empty, are valid for all operations.
| On the other hand, the link of the host group zabbix3, for which an operation was registered, is valid only for the registered operation "OP10".

- | Host group links in the operation "OP10"

.. figure:: /images/ja/host_group/overview_inheritance_ex1_op1.drawio.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Host group links in the operation "OP1"

- | Host group links in operations other than "OP10"

.. figure:: /images/ja/host_group/overview_inheritance_ex1_op10.drawio.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Host group links in operations other than "OP1"


.. _para_register:

Registering to the Parameter Sheet
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| In the parameter sheet menu for host groups created in ":ref:`para_create`", register the specific value for each operation in the items held by the target host or host group.
| After registration, you can view, update, discard, and restore the records.

.. figure:: /images/ja/host_group/parameter_sheet_as_hostgroup_register.png
   :alt: Parameter sheet (using host groups)
   :width: 5.36046in
   :height: 4.67374in

.. list-table:: Parameter sheet (using host groups)
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Required
     - | Input format
     - | Constraints
   * - | Hostname
     - | Select a target host or host group.
       | The prefix [H] indicates a target host, and [HG] indicates a host group.
     - | ○
     - | List selection
     - |
   * - | Operation name
     - | Select the operation.
     - | ○
     - | List selection
     - |
   * - | Base date and time
     - | The base date and time is displayed.
     - | -
     - | -
     - | The base date and time of the selected operation is displayed.
   * - | Scheduled execution date
     - | The scheduled execution date is displayed.
     - | -
     - | -
     - | The scheduled execution date of the selected operation is displayed.
   * - | Last run date
     - | The last execution date and time is displayed.
     - | -
     - | -
     - | The last execution date and time of the selected operation is displayed.
   * - | Target items of the parameter sheet
     - | Enter the specific value of the item. In ":ref:`value_reflect`", it is reflected as the specific value of the variable linked to the operation, Movement, and
       | target host.
     - | Note
     - | Note
     - | Note: The item names and item settings are those defined in the parameter sheet creation.

| The combination of ":menuselection:`Hostname`" and ":menuselection:`Operation`" must be registered uniquely.
| Even for the same host, it can be registered if combined with a different operation.


.. _hosted:

Host Conversion
^^^^^^^^^^^^^^^

|  The information registered in ":ref:`para_register`" is consolidated for each operation by the internal process "host group splitting function", and then inherited down to the target host level according to the host group links.
| The information inherited per target host can be viewed in the parameter sheet menu for hosts created in ":ref:`para_create`".
| This is a menu that belongs to the menu group for substitution value auto-registration. It is view-only; registration/update/discard/restore is not possible.

.. figure:: /images/ja/host_group/parameter_sheet_as_hg_subst_filter_0.png
   :alt: Host conversion (menu for substitution value auto-registration)
   :width: 6.45389in
   :height: 4.55373in


| An example of the flow of host conversion is explained below.

#. | Assume that the items registered in the parameter sheet menu are as follows.
   | (Information registered in ":ref:`para_register`")

   .. list-table:: Information registered in ":ref:`para_register`"
      :widths: 10 10 5 5
      :header-rows: 1
      :align: left

      * - Target host or host group
        - Operation
        - Item 1
        - Item 2
      * - HG_1
        - 2023/01/01_00:00_OP1
        - 111
        - AAA
      * - HG_2
        - 2023/01/01_00:00_OP1
        - \-
        - BBB
      * - host_1a
        - 2023/01/01_00:00_OP1
        - 222
        - \-

#. | Assume that the parent-child relationships of the host groups are as follows.
   | (Information registered in ":ref:`hostgroup_definition`")

   .. list-table:: Parent-child relationships of host groups
      :widths: 10 10
      :header-rows: 1
      :align: left

      * - HostGroup Parent
        - HostGroup Child
      * - HG_1
        - hg_1a
      * - HG_1
        - hg_1b
      * - HG_2
        - hg_2a
      * - HG_2
        - hg_2b


#. | Assume that the link information of :menuselection:`Host group`, :menuselection:`Operation`, and :menuselection:`Target host` is as follows.
   | (Information registered in ":ref:`host_tie`")

   .. list-table:: Link information of target hosts
      :widths: 10 10 10
      :header-rows: 1
      :align: left

      * - Host group
        - Operation
        - Target host
      * - hg_1a
        - 2023/01/01_00:00_OP1
        - host_1a
      * - hg_1b
        - 2023/01/01_00:00_OP1
        - host_1b
      * - hg_2a
        - 2023/01/01_00:00_OP1
        - host_2a
      * - hg_2b
        - 2023/01/01_00:00_OP1
        - host_2b


#. | When host conversion is performed with the information registered in (1) to (3), the records are as follows, and you can see that the information is set per target host belonging to the host groups.

.. figure:: /images/ja/host_group/parameter_sheet_as_hg_filter.png
   :alt: Host conversion (input menu)
   :width: 6.45389in
   :height: 4.55373in

.. figure:: /images/ja/host_group/parameter_sheet_as_hg_subst_filter.png
   :alt: Host conversion (menu for substitution value auto-registration)
   :width: 6.45389in
   :height: 4.55373in


.. note::
   | When items are registered for both a host group and a target host, the items of the target host take priority. Therefore, "222" registered in host_1a is applied.
   | The items of the target host take priority, but if they are empty, they are inherited from the higher level. Item 2 of host_1a was empty, so "AAA" of its parent host group HG_1 is inherited.
   | Item 1 of host_2a and host_2b is empty because Item 1 of HG_2 is empty.

.. _setvalue_tie:

Linking Item Setting Values for Each Operation and Target Host
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

|  Link the menus and items made linkage targets in the :menuselection:`Substitution Value Auto-Registration Settings` menu screen to the variables of Movements. Registration/update/discard/restore is possible.
| The registered information is reflected by internal processing in the ":menuselection:`Substitution value list`" menu screen and the ":menuselection:`Target Host`" menu screen.
| For details, see ":ref:`para_create`".

.. _host_reflection:

Reflecting Target Hosts Linked to Operations
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| The target hosts associated with operations are reflected automatically.
| You can check the reflection result in the ":menuselection:`Target Host`" menu screen.
| For details, see ":ref:`para_create`".

.. _value_reflect:

Reflecting Substitution Values
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| For each operation, the specific values to be assigned to the variables in the Playbooks and template files used by the target Movement are reflected automatically.
| The specific values here are the specific values entered in ":ref:`para_register`".
| You can check the reflection result in the ":menuselection:`Substitution value list`" menu screen.
| For details, see ":ref:`para_create`".
