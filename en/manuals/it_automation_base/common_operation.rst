=================
Common Operations
=================

Introduction
============

| This document describes how to use the parts of the ITA menus that are common to all menus.

Overview
========

This document explains the common parts of the screens provided by ITA and how to operate them.

Screen Description
==================

| This section describes the common screen of the ITA menus.

Screen Layout
-------------

| Each menu screen provided by the ITA system is basically composed of the same elements.
| The components are as follows.

.. figure:: /images/ja/diagram/画面構成_v2-3.png
   :alt: Screen layout
   :align: center
   :width: 800px

   Screen layout


.. list-table:: Screen layout list
   :header-rows: 1
   :align: left

   * - No.
     - Screen name
     - Description
   * - 1
     - Menu name
     - | The name of the menu currently displayed is shown.
       | Click :guilabel:`︙` to display the description of the menu.
   * - 2
     - Menu
     - | The menu groups that you can operate or view are displayed as a list.
       | The menus that you can operate or view in the current menu group are also displayed as a list.
   * - 3
     - Submenu
     - | The area where you perform registration, settings, and so on for each menu.
       | Note: Details are described later.
   * - 4
     - Workspace information
     - | The current workspace and the list of workspaces that you have access permission for are displayed.
       | Click it to perform the following operations.
       | 　- Switch workspaces
       | 　- Go to the workspace list screen
   * - 5
     - Login information
     - | The name of the account currently logged in is displayed.
       | Click it to perform the following operations.
       | 　- Check the roles you belong to
       | 　- Screen settings
       | 　- Check the versions of the installed ITA and drivers
       | 　- Log out



Operations Common to All Menus
==============================

| This section explains how to use the operation parts common to all menus.
| For information specific to each menu, refer to the manual of each function.

List Tab
--------

| You can check registered items and register, update, discard, and restore them.

- | **Register**
  | Registers a new item in each menu.
  | The registration contents differ for each menu, so refer to each usage procedure manual.
  | For bulk registration using an Excel or JSON file, see ":ref:`management_console_download_all_and_edit_file_uploads`".

  .. figure:: /images/ja/management_console/menu_group_list/menu_register.gif
     :alt: Main menu
     :width: 800px
     :align: center

  #. Click \ :guilabel:`Register`\  at the top of the "List" tab to go to the register/edit screen.
  #. Enter the required information, and then click \ :guilabel:`Confirm edit`\  at the top of the "List" tab to display the edit confirmation screen.
  #. Click \ :guilabel:`Apply edit`\  to update.

  .. note:: | **About the buttons for registration**

              - | \ :guilabel:`Add`\
                | A record for new registration is added.
                | Use this when you want to register multiple records at once.
              - | \ :guilabel:`Duplicate`\
                | The checked records are duplicated.
                | For the procedure, see ":ref:`Duplicate<duplicate>`".
              - | \ :guilabel:`Delete`\
                | The checked records are deleted.

  .. note:: | **About input items with a pull-down**
            | For input items at registration/update that can be selected from a pull-down, the following specifications apply.

            .. figure:: /images/ja/management_console/menu_group_list/プルダウンによる入力項目.gif
               :alt:  Input item with a pull-down
               :align: center
               :width: 6in

            #. | A search box is displayed.
               | You can narrow down the choices by entering the word you want to search for.
               | The search is a partial-match search, and case and full-width/half-width differences are corrected.
            #. | The choices are displayed.

  .. tip:: | **About file upload items**
            | For input items at registration/update that allow file upload, the following specifications apply.

            .. figure:: /images/ja/management_console/common_operation/fileupload_operation_edit.gif
               :alt:  Input item for file upload
               :align: center
               :width: 6in

            #. | :guilabel:`+` : You can select a file and upload it.
            #. | :guilabel:`` : You can create and edit a text file.
               | In the edit state, the following operations are available.
               | - :guilabel:`Update` : Applies the edits to the file. (They are not saved to the record.)
               | - :guilabel:`Download` : You can download the edited content.
            #. | :guilabel:`` : You can delete the file.
               | After clicking :guilabel:``, the deletion is reflected in the record after :menuselection:`Confirm edit --> Apply edit`.
            #. | In "Management Console - :ref:`system_setting`", you can set the file extensions for which upload is prohibited by using the setting value of the identification ID "FORBIDDEN_UPLOAD".

               .. warning::
                  Allowing more of the prohibited upload extensions may create a security hole.
            
            #. | Only for the following extensions (or when there is no extension), :guilabel:`` is displayed, and you can check the contents of the file by clicking it.

               .. list-table:: 
                  :widths: 5 20
                  :header-rows: 1
                  :align: left

                  * - File type
                    - Extension
                  * - Image
                    - gif, jpe, jpg, jpeg, png, svg, webp, bmp, ico, avif
                  * - Text
                    - txt, yaml, yml, json, hc, hcl, tf, sentinel, py, j2, css, html, htm, js


- | **Display filter**
  | Specifies the search conditions for displaying the items registered in each menu.
  | The search conditions and search items differ for each menu. This section describes the common functions.
  | You can toggle between showing and hiding the filter by clicking \ :guilabel:`Filter | Open/Close`\  at the upper right of the "List" tab.

  .. figure:: /images/ja/management_console/menu_group_list/表示フィルタ画面.gif
     :alt: Display filter screen
     :align: center
     :width: 800px

  #. | Discard column
     | By default, "Exclude discarded" is set.
     | You can also select "All records" or "Discarded only" to specify the display method you want.
     | **You must select one of them.**
  #. | Search conditions
     | Specifies the conditions to search for.
     | - When conditions are specified for multiple items, the search uses an AND condition.
     | - For items where you can specify characters, you can filter by "fuzzy search" or "pull-down search".
     | - If you filter the same item by both "fuzzy search" and "pull-down search", the search uses an OR condition.
     | - For file upload items, the search targets the file name.
     | - For items where you can enter an integer, decimal, date, or date and time, you can filter the search value by "greater than or equal to", "less than or equal to", or "range".
  #. | Auto filter
     | If you check auto filter, the list matching the filter conditions is displayed automatically each time you select a filter condition.
     | Whether it is checked when the screen is displayed can be set with "Auto filter check" in "Menu list" in the Management Console.
  #. | Column description (Description)
     | When you place the cursor on it, the description of the corresponding column is displayed in a pop-up.
  #. | Filter
     | Enter the search conditions manually or select them from the pull-down menus, and then press the Enter key or click \ :guilabel:`Filter`\  to display the registered information.
  #. | Excel download
     | You can download the list of items that match the search conditions in Excel format.
  #. | JSON download / JSON download (without files)
     | You can download the list of items that match the search conditions in JSON format.
     | If the list contains file upload items, the file data is downloaded in base64 format.
     | Note: If you select :guilabel:`JSON download (without files)`, the data is downloaded without the file data.

  .. note::
            | The Excel and JSON files downloaded from the display filter can be used in ":ref:`management_console_download_all_and_edit_file_uploads`".

  .. tip:: | **About file upload items**
            | For items that allow file upload, the following specifications apply in the list.

            .. figure:: /images/ja/management_console/common_operation/fileupload_operation_filter.gif
               :alt:  Input item for file upload (list)
               :align: center
               :width: 6in

            #. | File name : You can download the file by selecting the file name link.
            #. | :guilabel:`` : You can preview a text file.
               | In the preview state, the following operations are available.
               | - :guilabel:`Download` : You can download the file.

- | **Edit**
  | Updates registered items.
  | The editing contents differ for each menu, so refer to each usage procedure manual.

  .. figure:: /images/ja/management_console/menu_group_list/menu_update.gif
     :alt: Edit operation
     :align: center
     :width: 800px

  #. | Click \ :guilabel:`…`\  > \ :guilabel:`Edit`\  of the target item in order to go to the register/edit screen.
     | Alternatively, check the target item and click \ :guilabel:`Edit`\  at the top of the "List" tab.
     | If you click \ :guilabel:`Edit`\  at the top of the "List" tab without checking any item, all displayed items become the editing target.
  #. | Enter the information to update, and then click \ :guilabel:`Confirm edit`\  at the top of the "List" tab to display the edit confirmation screen.
  #. | Click \ :guilabel:`Apply edit`\  to update.

  .. note:: | **About the buttons for editing**

              - | \ :guilabel:`Add`\
                | A record for new registration is added.
                | Use this when you want to register multiple records at once.
              - | \ :guilabel:`Duplicate`\
                | The checked records are duplicated.
                | For the procedure, see ":ref:`Duplicate<duplicate>`".
              - | \ :guilabel:`Delete`\
                | The checked records are deleted.
              - | \ :guilabel:`Discard`\
                | The discard flag of the checked records is set to True.
                | The records are discarded after the update.

.. _Duplicate:

- | **Duplicate**
  | You can register a new item by reusing the information of a registered item.

  #. | Click \ :guilabel:`…`\  > \ :guilabel:`Duplicate`\  of the target item in order to go to the register/edit screen.
     | Alternatively, check the target item and click \ :guilabel:`Edit`\  at the top of the "List" tab.
     | After going to the register/edit screen, click \ :guilabel:`Duplicate`\ .
  #. | A record for new registration with the values of the target item reflected is displayed.

  .. figure:: /images/ja/management_console/menu_group_list/menu_copy.gif
     :alt: Duplicate operation
     :align: center
     :width: 800px

  .. warning:: - | If the target item is a password item, it is not duplicated.


- | **Table settings**
  | You can change the table settings.
  | The changed settings are stored on the server, so the table settings are applied as they are even when you access from another terminal, browser, or environment.

  - | Common settings: Applied to the common part of the submenus of all menus.
  - | Individual settings: Applied only to the menu for which they are set. If the common setting is selected for an item, the one selected in the common settings is applied.

.. figure:: /images/ja/management_console/common_operation/table_setting_individual_v2-6.png
   :alt: Table settings - individual settings
   :width: 300px
   :align: center

   Table settings - individual settings

.. figure:: /images/ja/management_console/common_operation/table_setting_common.png
   :alt: Table settings - common settings
   :width: 300px
   :align: center

   Table settings - common settings

.. list-table:: Table settings: individual settings
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Setting value
     - | Remarks
   * - | Item display direction
     - | Sets the display direction of items.
     - | Select from the following.
       | - Common settings
       | - Vertical
       | - Horizontal
     - |
   * - | Filter display position
     - | Sets the display position of the filter.
       | If the item display direction is horizontal, the position is fixed to outside.
     - | Select from the following.
       | - Common settings
       | - Inside
       | - Outside
     - |
   * - | Item menu display
     - | Sets how the item menu is displayed.
     - | Select from the following.
       | - Common settings
       | - Omit
       | - Show
     - |
   * - | Show/hide items, fix left/right
     - | Sets whether each item is shown or hidden.
       | Sets the items to be fixed on the left or right during horizontal scrolling.
     - | Select the target items.
     - |


.. list-table:: Table settings: common settings
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Setting value
     - | Remarks
   * - | Item display direction
     - | Sets the display direction of items.
     - | Select from the following.
       | - Vertical
       | - Horizontal
     - |
   * - | Filter display position
     - | Sets the display position of the filter.
       | If the item display direction is horizontal, the position is fixed to outside.
     - | Select from the following.
       | - Inside
       | - Outside
     - |
   * - | Item menu display
     - | Sets how the item menu is displayed.
     - | Select from the following.
       | - Omit
       | - Show
     - |

.. note:: | **About the display according to the setting of each item**
          | Item display direction: The display direction is switched.

          .. figure:: /images/ja/management_console/common_operation/filter_vertical.png
              :alt: Menu group (item display direction: vertical)
              :width: 300px
              :align: center

              Menu group (item display direction: vertical)

          .. figure:: /images/ja/management_console/common_operation/filter_horizontal.png
              :alt: Menu group (item display direction: horizontal)
              :width: 300px
              :align: center

              Menu group (item display direction: horizontal)

          | Filter display position: The display position is switched.

          .. figure:: /images/ja/management_console/common_operation/filter_vertical.png
              :alt: Menu group (filter display position: inside)
              :width: 300px
              :align: center

              Menu group (filter display position: inside)

          .. figure:: /images/ja/management_console/common_operation/filter_vertical_outside.png
              :alt: Menu group (filter display position: outside)
              :width: 300px
              :align: center

              Menu group (filter display position: outside)

          | Item menu display: When "Omit" is selected, the item menu is displayed by selecting :guilabel:`` of each record.

          .. figure:: /images/ja/management_console/common_operation/filter_vertical_omit.png
              :alt: Menu group (item menu display: omit)
              :width: 300px
              :align: center

              Menu group (item menu display: omit)

          .. figure:: /images/ja/management_console/common_operation/filter_vertical_show.png
              :alt: Menu group (item menu display: show)
              :width: 300px
              :align: center

              Menu group (item menu display: show)

Change History Tab
------------------
| In each menu, you can display the change history of the registered items.

- | **Checking the change history**

  #. | By specifying the primary key of each menu, you can display the change history of the corresponding item.
     | Alternatively, click \ :guilabel:`…`\  > \ :guilabel:`History`\  of the target item in the "List" tab in order to display the change history.
  #. | The history is listed in order of change date and time, newest first, and the changes from the previous version are shown in orange bold text.

  .. figure:: /images/ja/management_console/menu_group_list/変更履歴操作.gif
     :alt: Change history operation
     :width: 800px
     :align: center

- | **Change history when a Pulldown selection is included**
  | When the reference source of a "Pulldown selection" is changed, the value on the referencing side is also changed automatically.
  | The "Change history" shows the values at the time the value was edited (registered/updated/discarded/restored).
  | This is explained below using an example.

  | Example: The item "paramB" of the parameter sheet "param001" refers to the item "master" of "master001"

  #. | As preparation, create the following data sheet and parameter sheet in the Parameter sheet create menu group > Parameter sheet definition and creation menu.

     - | Data sheet "master001"

       .. figure:: /images/ja/menu_creation/menu_definition_and_create/データシート「マスタ001」.png
          :alt: Data sheet created in the "Parameter sheet definition and creation" menu
          :align: center
          :width: 6in

          Data sheet created in the "Parameter sheet definition and creation" menu

     - | Parameter sheet "param001"

       .. figure:: /images/ja/management_console/menu_group_list/パラメータシート「ぱらむ001」.png
          :alt: Parameter sheet created in the "Parameter sheet definition and creation" menu
          :align: center
          :width: 6in

          Parameter sheet created in the "Parameter sheet definition and creation" menu

  #. | From the Menu group for input > master001 menu, register the value "mas1-1" for the parameter "master".
  #. | From the Menu group for input > param001 menu, register one record.
  #. | From the Menu group for input > master001 menu, edit the value of the parameter "master" and update it to "mas1-2".
  #. | From the Menu group for input > master001 menu, edit the value of the parameter "master" and update it to "mas1-3".
  #. | From the Menu group for input > param001 menu, edit the target "paramA" registered earlier, and update it.

     .. figure:: /images/ja/management_console/menu_group_list/プルダウン選択を含んだ変更履歴の操作.gif
        :alt: Change history operation including a pull-down selection
        :align: center
        :width: 800px

  #. | From the Menu group for input > master001 menu, edit the value of the parameter "master" and update it to "mas1-4".
  #. | From the Menu group for input > master001 menu, edit the value of the parameter "master" and update it to "mas1-5".
  #. | From the Menu group for input > param001 menu, edit the target "paramA" registered earlier, and update it.

  #. | The result is as follows.

  .. figure:: /images/ja/management_console/menu_group_list/マスタ001変更履歴.png
     :alt:  Change history of the data sheet "master001"
     :align: center
     :width: 5in

     Change history of the data sheet "master001"

  .. figure:: /images/ja/management_console/menu_group_list/ぱらむ001変更履歴.png
     :alt:  Change history of the parameter sheet "param001"
     :align: center
     :width: 5in

     Change history of the parameter sheet "param001"

.. _management_console_download_all_and_edit_file_uploads:

Download All and Bulk Register Files
------------------------------------
| You can download all the information registered in each menu screen in Excel or JSON format.
| You can also register information in bulk using a file in the same format.

.. tabs::

   .. tab:: Excel

      .. figure:: /images/ja//management_console/menu_group_list/file_all_register.gif
         :alt: Bulk file registration operation (Excel)
         :align: center
         :width: 800px

      #. | Download the file that suits your purpose.

         - | To update, discard, or restore registered information, click \ :guilabel:`Download all (Excel)`\  and download the file.
         - | To register new information, click \ :guilabel:`Download for new registration (Excel)`\  and download the file.
      #. | Edit the downloaded file and save it.
         | The editing contents differ for each menu, so refer to each usage procedure manual.
      #. | Click \ :guilabel:`Bulk file registration`\  that matches the file format you created, select the target file, and click \ :guilabel:`Start bulk registration`\ .

      .. warning:: |  The file downloaded from \ :guilabel:`Download all change history (Excel)`\  cannot be used for bulk registration.
         | If "Execution type" is not selected or the correct execution type is not selected, the registration is not executed.

   .. tab:: JSON

      .. figure:: /images/ja//management_console/menu_group_list/json_register.gif
         :alt: Bulk file registration operation (JSON)
         :align: center
         :width: 800px

      #. | Download the file that suits your purpose.

         - | To update, discard, or restore registered information, click \ :guilabel:`Download all (JSON)`\  and download the file.
         - | To register new information as well, click \ :guilabel:`Download all (JSON)`\  and download the file.
      #. | Edit the downloaded file and save it.
         | The editing contents differ for each menu, so refer to each usage procedure manual.
      #. | Click \ :guilabel:`Bulk file registration`\  that matches the file format you created, select the target file, and click \ :guilabel:`Start bulk registration`\ .
