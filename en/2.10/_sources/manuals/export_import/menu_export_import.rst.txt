.. _menu_export_import:

==================
Menu Export/Import
==================

Introduction
============

| This document describes the functions and operation methods of ITA Menu Export/Import.

Overview of Menu Export/Import
==============================

| This chapter describes Menu Export/Import.

Details of Menu Export/Import
-----------------------------

About the function
^^^^^^^^^^^^^^^^^^

| Menu Export/Import lets you select the ITA menus you want to migrate and migrate their data on a per-menu basis by overwriting.

.. figure:: /images/ja/export_import/overview/export_import_simple_diagram.png
  :width: 600px
  :align: center

About the modes
^^^^^^^^^^^^^^^

| The Menu Export function has two modes.

1. Environment migration

| Exports all data of the specified menus. All data at the import destination is replaced.

.. figure:: /images/ja/export_import/overview/environmental_transition_diagram.png
  :width: 600px
  :align: center

2. Time specification

| Exports only the data from the specified time onward. If a unique item (ID, No, etc.) duplicates data at the import destination, the exported data takes priority at import.

| Example: When 17:00 on January 2, 2023 is specified

.. figure:: /images/ja/export_import/overview/time_designation_transition_diagram.png
  :width: 720px
  :align: center

3. History

| For the history data of the data to be exported, select "With history" or "Without history" and export. If a unique item (ID, No, etc.) duplicates data at the import destination, the exported data takes priority at import.

.. tabs::

   .. tab:: When "With history" is specified

     .. figure:: /images/ja/export_import/overview/jnl_1_diagram.drawio.png
       :width: 720px
       :align: center

   .. tab:: When "Without history" is specified

     .. figure:: /images/ja/export_import/overview/jnl_2_diagram.drawio.png
       :width: 720px
       :align: center

Usage examples
^^^^^^^^^^^^^^

| This function is intended to be used with two environments, Workspace A and Workspace B, as follows.

| **Pattern 1: Replicating an environment**

| Replicate all data registered in Workspace A to Workspace B.

| [Procedure]

#. Export all data of Workspace A in environment migration mode.
#. Import the data exported in step 1 into Workspace B.

| * After the environment migration, you can register and update data in Workspace B. However, migrating data from Workspace A again afterwards may cause inconsistencies, so this is not recommended.
| * Migrating data in both directions may cause data inconsistencies, so this is not recommended.

.. figure:: /images/ja/export_import/overview/environment_replication.png
  :width: 1000px
  :align: center

| **Pattern 2: Separating the workspace where data is entered from the workspace where work is executed**

| This applies when you prepare two workspaces: one for entering data and testing, and one used only for executing work.

| [Procedure]

#. Export all data of Workspace A in environment migration mode.
#. Import the file exported in step 1 into Workspace B.
#. Each time data is updated in Workspace A, migrate the differential data to Workspace B in time specification mode.

| * If you plan to migrate data multiple times, registering or updating data in Workspace B may cause data inconsistencies, so this is not recommended. There is no impact if you only execute work.
| * When migrating data while work is being executed in Workspace B, migrate only the differential data in time specification mode so that the data being used for execution is not affected.
| * Migrating data in both directions may cause data inconsistencies, so this is not recommended.

.. figure:: /images/ja/export_import/overview/separate_servers.png
  :width: 1000px
  :align: center


.. _menu_export_import_permission:

Permissions required for Menu Export/Import
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| To execute Menu Export/Import, you need the following permissions for the target menus in :menuselection:`Role/Menu Link Management`.

- | Menu Export: "Maintainable + Deletable", "Maintainable", or "View only"
- | Menu Import: "Maintainable + Deletable" or "Maintainable"

| Menus for which you do not have permission are not displayed in the Menu Export list. Also, you cannot execute an import that includes menus for which you do not have permission.
| The same permissions are also required to download the result files in :menuselection:`Menu export import list`.

.. note::
   | The following menus are not subject to the permission check.

   - | Menus used internally by ITA (Menu-Table link list, Menu-Column link list, etc.)
     | These are menus whose "Export permission check" in the :menuselection:`Menu Management` menu is "False".
   - | Menus that do not exist at the import destination (such as newly created parameter sheets)
     | These are not subject to the permission check at import.

   | If you export in environment migration mode with "Exclude discarded" selected as the discard information, the menus used internally by ITA will no longer be displayed in the Menu Export list in the workspace at the import destination.
   | If you want to perform another environment migration from the import destination workspace, do one of the following.

   - | In the source workspace, export with "Include discarded" selected as the discard information, and import again.
   - | In :menuselection:`Role/Menu Link Management` of the import destination, register a link between the role that performs the export and the menus used internally by ITA, and then discard it.

.. warning::
   | Normally, use the "Export permission check" setting in the :menuselection:`Menu Management` menu in its initial state.
   | If you change it, be aware of the following effects.

   - | When changed from "False" to "True"
     | The menus used internally by ITA have links that are "View only" or in the discarded state, so they can no longer be exported or imported, and environment migration cannot be performed correctly.
   - | When changed from "True" to "False"
     | Even a role that only has a "View only" or discarded link can export and import that menu.

.. note::
   | For the permissions required for Excel Bulk Export/Import, see ":doc:`./excel_export_import`".


Resource limits for Menu Export/Import processing
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Resources during Menu Export/Import are controlled by the :menuselection:`Resource Plan`.
| For how to configure and apply it, see :ref:`plan`.

.. tip:: | About resource control during Menu Export/Import processing

 According to the resource plan values, resources are controlled by splitting the input/output of the backyard processing of Menu Export/Import.
 Increasing the following resource plan setting value shortens the processing time, but increases the amount of resources used.

 - ita.organization.menu_export_import.buffer_size


Availability of export/import by environment
============================================

About environment differences (ITA version and installed drivers)
-----------------------------------------------------------------

| This section describes the execution patterns when there is an environment difference (ITA version and installed drivers) between the export environment and the import environment,
| and the ITA environments to which an exported KYM file can be applied.

.. warning::
   | A KYM file is backward compatible if the following conditions are met.
   | - The KYM file was exported by ITA version 2.5.0 or later.
   | - The ITA version of the import destination is newer than the ITA version that performed the export.
   | - The drivers installed in the exporting ITA are also installed in the importing ITA.


| The following uses the example of exporting in Environment A and importing into Environment B.

.. _export_import_environment_and_drivers:

.. list-table:: Availability of export/import by environment
   :header-rows: 1
   :align: left

   * - Case
     - Environment A version
     - Environment A drivers
     - Environment B version
     - Environment B drivers
     - | Environment difference
       | (version / drivers)
     - | Import from
       | Environment A to B
     - Remarks
   * - A
     - 2.5.X
     - | CI/CD for IaC
       | OASE
     - 2.5.X
     - | CI/CD for IaC
       | OASE
     - No environment difference
     - Yes
     -
   * - B
     - 2.5.X
     - | CI/CD for IaC
     - 2.5.X
     - | CI/CD for IaC
       | OASE
     - Driver difference
     - Yes
     -
   * - C
     - 2.5.X
     - | CI/CD for IaC
       | OASE
     - 2.5.Y
     - | CI/CD for IaC
       | OASE
     - Version difference
     - Yes
     -
   * - D
     - 2.5.X
     - | CI/CD for IaC
       |
     - 2.5.Y
     - | CI/CD for IaC
       | OASE
     - | Version difference (A:2.5.X < B:2.5.Y)
       | Driver difference
     - Yes
     -
   * - E
     - 2.5.X
     - | CI/CD for IaC
       | OASE
     - 2.5.X
     - | CI/CD for IaC
       |
     - Driver difference
     - Conditional (*)
     -
   * - F
     - 2.5.X
     - | CI/CD for IaC
       | OASE
     - 2.5.Y
     - | CI/CD for IaC
       |
     - | Version difference (A:2.5.X < B:2.5.Y)
       | Driver difference
     - Conditional (*)
     -
   * - G
     - 2.5.Y
     - | CI/CD for IaC
       | OASE
     - 2.5.X
     - | CI/CD for IaC
       | OASE
     - | Version difference (A:2.5.Y > B:2.5.X)
     - No
     -
   * - H
     - 2.5.Y
     - | CI/CD for IaC
       |
     - 2.5.X
     - | CI/CD for IaC
       | OASE
     - | Version difference (A:2.5.Y > B:2.5.X)
       | Driver difference
     - No
     -
   * - I
     - 2.5.Y
     - | CI/CD for IaC
       | OASE
     - 2.5.X
     - | CI/CD for IaC
       |
     - | Version difference (A:2.5.Y > B:2.5.X)
       | Driver difference
     - No
     -

.. tabs::

   .. tab:: Case A (import possible)

      .. figure:: /images/ja/export_import/export_import_ptn_A.drawio.png
         :alt: Export/Import (Case A)
         :align: center
         :width: 800px

   .. tab:: Case B (import possible)

      .. figure:: /images/ja/export_import/export_import_ptn_B.drawio.png
         :alt: Export/Import (Case B)
         :align: center
         :width: 800px

   .. tab:: Case C (import possible)

      .. figure:: /images/ja/export_import/export_import_ptn_C.drawio.png
         :alt: Export/Import (Case C)
         :align: center
         :width: 800px

   .. tab:: Case D (import possible)

      .. figure:: /images/ja/export_import/export_import_ptn_D.drawio.png
         :alt: Export/Import (Case D)
         :align: center
         :width: 800px
   .. tab:: Case E (import possible (*))

      .. figure:: /images/ja/export_import/export_import_ptn_E.drawio.png
         :alt: Export/Import (Case E)
         :align: center
         :width: 800px

      .. warning:: | You can perform the import by using the driver install/uninstall function ( :ref:`organization_edit` )
         | to align the driver installation state and bring it to the state of "Case A" or "Case B".

   .. tab:: Case F (import possible (*))

      .. figure:: /images/ja/export_import/export_import_ptn_F.drawio.png
         :alt: Export/Import (Case F)
         :align: center
         :width: 800px

      .. warning:: | You can perform the import by using the driver install/uninstall function ( :ref:`organization_edit` )
         | to align the driver installation state and bring it to the state of "Case C" or "Case D".


   .. tab:: Case G (import not possible)

      .. figure:: /images/ja/export_import/export_import_ptn_G.drawio.png
         :alt: Export/Import (Case G)
         :align: center
         :width: 800px

   .. tab:: Case H (import not possible)

      .. figure:: /images/ja/export_import/export_import_ptn_H.drawio.png
         :alt: Export/Import (Case H)
         :align: center
         :width: 800px

   .. tab:: Case I (import not possible)

      .. figure:: /images/ja/export_import/export_import_ptn_I.drawio.png
         :alt: Export/Import (Case I)
         :align: center
         :width: 800px


Menus and screen layout of Menu Export/Import
=============================================

| This chapter describes the menus and screen layout of Menu Export/Import.

Menu list
---------

| The menus of Menu Export/Import are shown below.

.. table:: ITA menu list
   :align: left

   +--------+----------------+-------------------------------+------------------------------------------------------------------------------------------------------------------+
   | **No** | **Menu Group** | **Menu / Screen**             | **Description**                                                                                                  |
   +========+================+===============================+==================================================================================================================+
   | 1      | Export/Import  | Menu Export                   | Exports the data of menus.                                                                                       |
   +--------+                +-------------------------------+------------------------------------------------------------------------------------------------------------------+
   | 2      |                | Menu Import                   | Imports the data of menus.                                                                                       |
   +--------+                +-------------------------------+------------------------------------------------------------------------------------------------------------------+
   | 3      |                | Menu export import list       | Manages the status of exports executed in the [Menu Export] menu and imports executed in the [Menu Import] menu. |
   +--------+----------------+-------------------------------+------------------------------------------------------------------------------------------------------------------+


Description of functions and operation methods
==============================================

Menu Export
-----------

| Exports the data registered in the ITA system for each menu.

.. note::
   | When moving data to another ITA environment, the data consistency may be broken unless you move all menus.

| Some menus are excluded from export. The excluded menus are as follows.

.. table::
   :align: left

   +--------+--------------------------+-----------------------------------------+
   | **No** | **Menu Group**           | **Menu / Screen**                       |
   +========+==========================+=========================================+
   | 1      | Export/Import            | Menu Export                             |
   +--------+                          +-----------------------------------------+
   | 2      |                          | Menu Import                             |
   +--------+                          +-----------------------------------------+
   | 3      |                          | Menu export import list                 |
   +--------+                          +-----------------------------------------+
   | 4      |                          | Bulk excel export                       |
   +--------+                          +-----------------------------------------+
   | 5      |                          | Excel Bulk Import                       |
   +--------+                          +-----------------------------------------+
   | 6      |                          | Excel Bulk Export/Import Management     |
   +--------+--------------------------+-----------------------------------------+
   | 7      | Conductor                | Conductor class edit/execute            |
   +--------+                          +-----------------------------------------+
   | 8      |                          | Conductor history                       |
   +--------+                          +-----------------------------------------+
   | 9      |                          | Conductor confirmation                  |
   +--------+                          +-----------------------------------------+
   | 10     |                          | Conductor Instance List                 |
   +--------+                          +-----------------------------------------+
   | 11     |                          | Conductor Node Instance List            |
   +--------+--------------------------+-----------------------------------------+
   | 12     | Parameter Sheet Creation | Parameter sheet definition and creation |
   +--------+                          +-----------------------------------------+
   | 13     |                          | Parameter Sheet Creation History        |
   +--------+                          +-----------------------------------------+
   | 14     |                          | Selection 1                             |
   +--------+                          +-----------------------------------------+
   | 15     |                          | Selection 2                             |
   +--------+--------------------------+-----------------------------------------+
   | 16     | Comparison               | Compare execute                         |
   +--------+--------------------------+-----------------------------------------+
   | 17     | Ansible-Legacy           | Target Hosts                            |
   +--------+                          +-----------------------------------------+
   | 18     |                          | Substitution value list                 |
   +--------+                          +-----------------------------------------+
   | 19     |                          | Execution                               |
   +--------+                          +-----------------------------------------+
   | 20     |                          | Check operation status                  |
   +--------+                          +-----------------------------------------+
   | 21     |                          | Execution list                          |
   +--------+--------------------------+-----------------------------------------+
   | 22     | Ansible-Pioneer          | Target Hosts                            |
   +--------+                          +-----------------------------------------+
   | 23     |                          | Substitution value list                 |
   +--------+                          +-----------------------------------------+
   | 24     |                          | Execution                               |
   +--------+                          +-----------------------------------------+
   | 25     |                          | Check operation status                  |
   +--------+                          +-----------------------------------------+
   | 26     |                          | Execution list                          |
   +--------+--------------------------+-----------------------------------------+
   | 27     | Ansible-LegacyRole       | Target Hosts                            |
   +--------+                          +-----------------------------------------+
   | 28     |                          | Substitution value list                 |
   +--------+                          +-----------------------------------------+
   | 29     |                          | Execution                               |
   +--------+                          +-----------------------------------------+
   | 30     |                          | Check operation status                  |
   +--------+                          +-----------------------------------------+
   | 31     |                          | Execution list                          |
   +--------+--------------------------+-----------------------------------------+
   | 32     | Terraform-Cloud/EP       | Execution                               |
   +--------+                          +-----------------------------------------+
   | 33     |                          | Check operation status                  |
   +--------+                          +-----------------------------------------+
   | 34     |                          | Execution Check                         |
   +--------+                          +-----------------------------------------+
   | 35     |                          | Substitution value list                 |
   +--------+                          +-----------------------------------------+
   | 36     |                          | Linked Terraform Management             |
   +--------+--------------------------+-----------------------------------------+
   | 37     | Terraform-CLI            | Execution                               |
   +--------+                          +-----------------------------------------+
   | 38     |                          | Check operation status                  |
   +--------+                          +-----------------------------------------+
   | 39     |                          | Execution list                          |
   +--------+                          +-----------------------------------------+
   | 40     |                          | Substitution value list                 |
   +--------+--------------------------+-----------------------------------------+

| (1) Select the mode and discard information to export.
| The list of modes and the list of discard information are shown below.

.. table:: Mode list
   :align: left

   +-----------------------+------------------------------------------------------------------------------------------------------------------------------------+
   | **Name**              | **Description**                                                                                                                    |
   +=======================+====================================================================================================================================+
   | Environment migration | At import, deletes all existing data and overwrites it with the imported data.                                                     |
   +-----------------------+------------------------------------------------------------------------------------------------------------------------------------+
   | Time specification    | At import, inserts or overwrites the data entered after the specified time, based on the unique items (ID, No, etc.) of each menu. |
   +-----------------------+------------------------------------------------------------------------------------------------------------------------------------+


.. table:: Discard information list
   :align: left

   +-------------------+----------------------------------------------------------+
   | **Name**          | **Description**                                          |
   +===================+==========================================================+
   | Include discarded | Exports all data, including data in the discarded state. |
   +-------------------+----------------------------------------------------------+
   | Exclude discarded | Exports data excluding data in the discarded state.      |
   +-------------------+----------------------------------------------------------+


.. list-table:: History
   :header-rows: 1
   :align: left

   * - No
     - Menu / Screen
     - Description
   * - 1
     - With history
     - Exports including the history records.
   * - 2
     - Without history
     - Exports without the history records.


| (2) Select the menus to export and click the [Export] button.
| The list shows only the menus that the logged-in user can export. For the conditions under which menus are displayed, see :ref:`menu_export_import_permission`.

.. figure:: /images/ja/export_import/overview/menu_export_1_v2-5.drawio.png
   :width: 1000px
   :alt: Menu Export screen (1)
   :align: center

   Menu Export screen (1)

.. note::
   | For the first environment migration, or when you have created menus by creating new parameter sheets, make sure to include the following menus in the export targets.
   | If you export and import without including them, the import ends as "Completed (error)".
   | - Menu Management
   | - Menu-Table link list
   | - Menu-Column link list
   | - Role-Menu link list

| (3) A confirmation pop-up screen for the export is displayed. Check the contents and click the [Start Export] button.

.. figure:: /images/ja/export_import/overview/menu_export_2_v2-5.drawio.png
   :width: 1000px
   :alt: Menu Export screen (2)
   :align: center

   Menu Export screen (2)

| (4) After selecting menus, click the [Export] button.
| The screen automatically transitions to the Menu export import list screen, so check the status of the export process.

.. figure:: /images/ja/export_import/overview/menu_export_3.png
   :width: 1000px
   :alt: Menu export import list screen
   :align: center

   Menu export import list screen


.. _menu_import:

Menu Import
-----------

| Imports the data exported in the [Menu Export] menu.

| (1) Click the [Select File] button, select the file to import, and click the [Open] button.

.. figure:: /images/ja/export_import/overview/menu_import_1.png
   :width: 1000px
   :alt: Menu Import screen (1)
   :align: center

   Menu Import screen (1)

.. figure:: /images/ja/export_import/overview/menu_import_2.png
   :width: 1000px
   :alt: Menu Import screen (2)
   :align: center

   Menu Import screen (2)

| (2) A list of the menus in the imported file is displayed. Select the menus to import and click the [Import] button.
| Menus whose check box is checked are subject to import.
| Uncheck any menus that do not need to be imported.

.. note::
   | If the menus existing at the import destination include menus for which you do not have "Maintainable + Deletable" or "Maintainable" permission, an error occurs when the import is executed.
   | Uncheck those menus, or grant the permission before executing. For details, see :ref:`menu_export_import_permission`.

.. figure:: /images/ja/export_import/overview/menu_import_3_v2-5.drawio.png
   :width: 1000px
   :alt: Menu Import screen (3)
   :align: center

   Menu Import screen (3)

| (3) A confirmation pop-up screen for the import is displayed. Check the contents and click the [Start Import] button.

.. figure:: /images/ja/export_import/overview/menu_import_4_v2-5.drawio.png
   :width: 1000px
   :alt: Menu Import screen (4)
   :align: center

   Menu Import screen (4)

| (4) The screen automatically transitions to [Menu export import list], where you can check the status of the import.

.. warning::
   | If you perform another operation (such as refreshing the screen or moving to another menu) immediately while the import status is "Executing",
   | a system error may occur depending on the timing because the data is being replaced, so wait a little before operating.

.. figure:: /images/ja/export_import/overview/menu_import_5.png
   :width: 1000px
   :alt: Menu export import list screen
   :align: center

   Menu export import list screen

Menu export import list
-----------------------------

| Manages the status of exports executed in the [Menu Export] menu and imports executed in the [Menu Import] menu.

.. figure:: /images/ja/export_import/overview/menu_export_import_1_v2-5.drawio.png
   :width: 1000px
   :alt: Menu export import list screen
   :align: center

   Menu export import list screen

.. table::  List screen items (Menu export import list)
   :align: left

   +---------------------+------------------------------------------------------------------------------------------------------------------------------+
   | **Item**            | **Description**                                                                                                              |
   +=====================+==============================================================================================================================+
   | Execution No.       | A unique ID is assigned automatically.                                                                                       |
   +---------------------+------------------------------------------------------------------------------------------------------------------------------+
   | Status              | | Transitions in the order [Not executed], [Executing], [Completed].                                                         |
   |                     |                                                                                                                              |
   |                     | | If an error occurs, it becomes [Completed (error)].                                                                        |
   |                     |                                                                                                                              |
   |                     | | If an import becomes [Completed (error)], a rollback is performed and the data is returned to its state before the import. |
   +---------------------+------------------------------------------------------------------------------------------------------------------------------+
   | Process type        | | Export: Menu Export                                                                                                        |
   |                     | | Import: Menu Import                                                                                                        |
   +---------------------+------------------------------------------------------------------------------------------------------------------------------+
   | Mode                | [Environment migration] or [Time specification] is displayed.                                                                |
   +---------------------+------------------------------------------------------------------------------------------------------------------------------+
   | Discard information | [Include discarded] or [Exclude discarded] is displayed.                                                                     |
   +---------------------+------------------------------------------------------------------------------------------------------------------------------+
   | History information | [With history] or [Without history] is displayed.                                                                            |
   +---------------------+------------------------------------------------------------------------------------------------------------------------------+
   | Specified time      | Displayed only when the mode is [Time specification].                                                                        |
   +---------------------+------------------------------------------------------------------------------------------------------------------------------+
   | File name           | | For an export, the exported data is displayed when the status becomes [Completed]; download it for use.                    |
   |                     |                                                                                                                              |
   |                     | | For an import, the imported data is displayed.                                                                             |
   +---------------------+------------------------------------------------------------------------------------------------------------------------------+
   | Execution user      | | The user who executed the export or import process is displayed.                                                           |
   +---------------------+------------------------------------------------------------------------------------------------------------------------------+
   | Language            | | The language information of the logged-in user at the time of import is displayed.                                         |
   |                     | | It is registered automatically and cannot be edited.                                                                       |
   +---------------------+------------------------------------------------------------------------------------------------------------------------------+
   | Execution log       | | A link to the log file is displayed when the status of the export or import                                                |
   |                     | | process is "Completed (error)".                                                                                            |
   +---------------------+------------------------------------------------------------------------------------------------------------------------------+


.. note::
   | When the :menuselection:`Status` becomes "Completed (error)" in :menuselection:`Menu export import list`, a link to a file is displayed in :menuselection:`Execution Log`.

   .. figure:: /images/ja/export_import/overview/menu_export_import_2_v2-4.drawio.png
      :width: 1000px
      :alt: Menu export import list screen: Completed (error)
      :align: center

      Menu export import list screen: Completed (error)

   .. code-block:: bash
     :caption: Example: Execution log when the structure inside the KYM file is defective

     # import_9ceea0bd-b193-4245-b1e5-a2d3e93b8e49.log
     The corresponding file does not exist in the KYM file. (T_COMN_MENU_TABLE_LINK_DATA)
