========================
Excel Bulk Export/Import
========================

Introduction
============

| This document describes the functions and operation methods of ITA Excel Bulk Export/Import.

Overview of Excel Bulk Export/Import
====================================

| This chapter describes Excel Bulk Export/Import.

Details of Excel Bulk Export/Import
-----------------------------------

About the function
^^^^^^^^^^^^^^^^^^

| Excel Bulk Export/Import exports and imports, in bulk, the downloadable Excel files of each menu, packaged together in a zip file. For the downloadable files, see \ :ref:`Management Console<management_console_download_all_and_edit_file_uploads>`\.
| The only menus that can be exported are those whose "Link" item is "View only" or "Maintainable" in the :menuselection:`Role/Menu Link Management` menu and that have an Excel file for editing.
| The only menus that can be imported are those whose "Link" item is "Maintainable" in the :menuselection:`Role/Menu Link Management` menu and that have an Excel file for editing.

Menus and screen layout of Excel Bulk Export/Import
===================================================

| This chapter describes the menus and screen layout of Excel Bulk Export/Import.

Menu list
---------

| The menus of Excel Bulk Export/Import are shown below.

.. list-table:: ITA menu list
   :header-rows: 1
   :align: left

   * - No
     - Menu / Screen
     - Description
   * - 1
     - Excel Bulk Export
     - Packages the downloadable files of each menu into a zip and exports them.
   * - 2
     - Bulk excel import
     - Imports a zip that packages downloadable files.
   * - 3
     - Bulk excel export import list
     - Manages the status of exports executed in the :menuselection:`Excel Bulk Export` menu and imports executed in the :menuselection:`Bulk excel import` menu.

Description of functions and operation methods
==============================================

Excel Bulk Export
-----------------

| Packages the downloadable files of each menu into a zip and exports them.

| (1) Select the discard information to export.
| The list of discard information is shown below.

.. list-table:: Discard information list
   :header-rows: 1
   :align: left

   * - Name
     - Description
   * - All records
     - Exports all data.
   * - Excluding discarded
     - Exports data excluding discarded data.
   * - Discarded only
     - Exports only discarded data.

| (2) Select the menus to export.
| The only menus displayed are those whose "Link" item is "Maintainable" or "View only" in the :menuselection:`Role/Menu Link Management` menu and that have an Excel file for editing.

.. figure:: /images/ja/export_import/excel_export_menu_list.png
   :width: 800px
   :alt: Excel Bulk Export menu list
   :align: center

   Excel Bulk Export screen

| (3) After selecting menus, click the [Export] button.
| The execution No. of the export process is displayed, so check the status of the process in the :menuselection:`Bulk excel export import list` menu.

.. figure:: /images/ja/export_import/excel_export_execute.gif
   :width: 800px
   :alt: Excel Bulk Export execution
   :align: center

   Excel Bulk Export screen (2)

| (4) The contents of the exported file are as follows.

.. code-block::
   :name: Export file structure

   ITA_FILES_YYYYMMDDhhmmss.zip …(1)
   ├─ MENU_LIST.txt …(2)
   └─ 101_Management Console …(3)
       └─ System Settings_20210708235959.xlsx …(4)

.. list-table:: Export file structure
   :header-rows: 1
   :align: left

   * - No
     - Name
     - Extension
     - Description
   * - 1
     - File name
     - File
     - The file name is "ITA_FILES_YYYYMMDDhhmmss.zip".
   * - 2
     - MENU_LIST.txt
     - txt
     - A list of the REST names and file names of the exported menus is output.
   * - 3
     - Menu group folder
     - Folder
     - | Generated for each menu group.
       | The folder name is "menu group ID_menu group name".
       | If the folder name exceeds 200 characters, only the first 200 characters are output.
   * - 4
     - Downloaded file
     - xlsx
     - | Output as Excel.
       | Placed under the menu group folder it belongs to.


Bulk excel import
-----------------

| Edit the data exported in the :menuselection:`Excel Bulk Export` menu and import it.

1. Editing the zip file

   #. | Create the list of files to import.
      | You can edit the list of files to import by editing MENU_LIST.txt in the zip exported in the :menuselection:`Excel Bulk Export` menu.
      | MENU_LIST.txt contains the menu REST names and file names as of the time of export.
      | Lines starting with "#" can be entered as comments.
      | The format is as follows.
      | menu REST name:file name

      .. code-block::
         :name: MENU_LIST.txt

         #Management Console
         system_settings:System Settings_20230425162004.xlsx
         #Basic Console
         operation_list:Operation List_20230425162005.xlsx

      | * You can also select the menus to import in the :menuselection:`Bulk excel import` menu.

   #. Edit the files to import.

   #. | Package the edited files into a zip.
      | The files required for import are as follows.
      | - MENU_LIST.txt
      | - The files to import

   #. | The contents of the file to import are as follows.

      .. code-block::
         :name: Import file structure

         ITA_FILES_YYYYMMDDhhmmss.zip …(1)
         ├─ MENU_LIST.txt …(2)
         └─ 101_Management Console …(3)
             └─ System Settings_20210708235959.xlsx …(4)

      .. list-table:: Import file structure
         :header-rows: 1
         :align: left

         * - No
           - Name
           - Extension
           - Description
         * - 1
           - File name
           - File
           - The file name is arbitrary.
         * - 2
           - MENU_LIST.txt
           - txt
           - Describe the REST names and file names of the menus to import.
         * - 3
           - Menu group folder
           - Folder
           - | Create one for each menu group.
             | The folder name is "menu group ID_menu group name".
         * - 4
           - Excel file for editing
           - xlsx
           - Place the Excel file for editing under the menu group folder.

2. Import process

   #. | Click the [Select File] button and upload the zip to import.

      .. figure:: /images/ja/export_import/excel_upload_execute.gif
         :width: 800px
         :alt: Bulk excel import upload execution
         :align: center

         Bulk excel import screen (1)

   #. | A list of the menus in the imported file is displayed. Select the menus to import and click the [Import] button.
      | Menus whose check box is checked are imported.
      | Uncheck any menus that do not need to be imported.
      | The execution No. of the import process is displayed, so check the status of the process in the :menuselection:`Bulk excel export import list` menu.

      .. figure:: /images/ja/export_import/excel_import_menu_list.png
         :width: 800px
         :alt: Bulk excel import menu list
         :align: center

         Bulk excel import screen (2)

      | In the following cases, an error occurs and the check box is disabled.
      | 1. Two or more identical menu REST names are specified in MENU_LIST.txt.
      | 2. The same file name is specified for two or more different menus in MENU_LIST.txt.
      | 3. MENU_LIST.txt contains a line that does not follow the format.
      | 4. A menu REST name that does not exist is described in MENU_LIST.txt.
      | 5. A file that does not exist in the imported zip is specified in MENU_LIST.txt.
      | 6. Two or more files with the same name exist in different folders.
      | 7. MENU_LIST.txt is not included.
      | 8. A menu group folder name is not in the form "menu group ID_menu group name".
      | 9. The logged-in user does not have "Maintainable" permission for the target menu.

Bulk excel export import list
-----------------------------

| Manages the status of exports executed in the :menuselection:`Excel Bulk Export` menu and imports executed in the :menuselection:`Bulk excel import` menu.

.. figure:: /images/ja/export_import/excel_export_import_list.png
   :width: 800px
   :alt: Bulk excel export import list
   :align: center

   Bulk excel export import list screen

.. list-table:: List screen items (Menu export import list)
   :header-rows: 1
   :align: left

   * - Item
     - Description
   * - Execution No.
     - A unique ID is assigned automatically.
   * - Status
     - | Transitions in the order [Not executed], [Executing], [Completed].
       | If an error occurs, it becomes [Completed (error)].
   * - Process type
     - | Export: Excel Bulk Export
       | Import: Bulk excel import
   * - Discard information
     - [All records], [Excluding discarded], or [Discarded only] is displayed.
   * - Execution user
     - The user who executed the export or import process is displayed.
   * - File name
     - | For an export, the exported data is displayed when the status becomes [Completed]; download it for use.
       | For an import, the imported data is displayed.
   * - Language
     - | The language used by the logged-in user is displayed.
       | Files are exported in this language.
   * - Result
     - | A text file describing the import result is displayed.
       | Download it for use.

| A sample result file is shown below.
| Results are output for each imported file.

.. code-block::

   101_Management Console:10101_System Settings
   Input file: System Settings_20230425155441.xlsx

   Registered: 0
   Updated: 2
   Discarded: 1
   Restored: 1
   Errors: 0

   202_Ansible-Legacy:20201_Movement List
   Input file: Movement List_20230425155442.xlsx

   Registered: 0
   Updated: 0
   Discarded: 0
   Restored: 0
   Errors: 1
   movement_name: ['This is a required item.:(row 12)']

   202_Ansible-Legacy:20202_Playbook files
   Input file: Playbook files_20230425155443.xlsx
   This is not the Excel file for editing this menu.
