==================
Management Console
==================

.. _management_console_introduction:

Introduction
============

| This document describes the overview and operation of the management console of the ITA system.

Overview
========

| In the management console, in addition to the initial menus, when a user department wants to manage its own information in the ITA database, you can create individual menus appropriate to the management level.
| To register, change, or delete individual menus, contact product support.

.. table:: Web Content Menu/Screen List
   :align: left

   +----------+------------------------+-----------------------------------+
   | **No.**  | **Menu group**         |  **Menu/Screen**                  |
   |          |                        |                                   |
   +==========+========================+===================================+
   | 1        | Management Console     | Main Menu                         |
   +----------+                        +-----------------------------------+
   | 2        |                        | System Settings                   |
   +----------+                        +-----------------------------------+
   | 3        |                        | Menu group list                   |
   +----------+                        +-----------------------------------+
   | 4        |                        | Menu list                         |
   +----------+                        +-----------------------------------+
   | 5        |                        | Role-Menu Link Management         |
   +----------+                        +-----------------------------------+
   | 6        |                        | Operation delete list             |
   +----------+                        +-----------------------------------+
   | 7        |                        | File delete list                  |
   +----------+------------------------+-----------------------------------+


Screen Description
==================

| This section describes the screens of the management console.

How to Access the Management Console
------------------------------------

| After a successful login, ITA moves to the main menu.
| You can move to the management console by selecting the management console from the DashBoard of the main menu.
| You can also move to a specific menu in the management console by selecting the management console from the menu group tab on the left.

.. figure:: /images/ja/management_console/menu_group_list/MainMenu.gif
   :alt: Main Menu
   :width: 800px
   :align: center

.. _menu_unique_operation:

Information for Each Menu
=========================

| This section describes the information for each individual menu.

.. _system_setting:

System Settings
---------------

| Updates various information that should be set when introducing and operating the ITA system.

.. table:: System Settings
   :align: Left

   +---------+-------------------+----------------------------------------+
   | **No.** | **Item name**     | **Description**                        |
   +=========+===================+========================================+
   | 1       | Identification ID | ID for identifying the system setting. |
   +---------+-------------------+----------------------------------------+
   | 2       | Item name         | Item name of the system setting.       |
   +---------+-------------------+----------------------------------------+
   | 3       | Setting value     | Setting value of the system setting.   |
   +---------+-------------------+----------------------------------------+
   | 4       | Notes             | Describes the item.                    |
   +---------+-------------------+----------------------------------------+

.. danger::
   | Do not change the "Identification ID". Operation of ITA is not guaranteed if it is changed.


Menu group list
---------------------

| A menu (child) belongs to a menu group (parent). On this screen, you register, update, and discard the parent menu groups.

.. table:: Menu group list
   :align: Left

   +---------+--------------------------+-------------------------------------------------------------------------+
   | **No.** | **Item name**            | **Description**                                                         |
   +=========+==========================+=========================================================================+
   | 1       | Menu group ID            | ID of the menu group.                                                   |
   +---------+--------------------------+-------------------------------------------------------------------------+
   | 2       | Parent menu group        | You can set the parent menu group.                                      |
   +---------+--------------------------+-------------------------------------------------------------------------+
   | 3       | Menu group name (ja)     | You can set the menu group name in Japanese.                            |
   +---------+--------------------------+-------------------------------------------------------------------------+
   | 4       | Menu group name (en)     | You can set the menu group name in English.                             |
   +---------+--------------------------+-------------------------------------------------------------------------+
   | 5       | Image for panel          | You can set the panel image of the menu group.                          |
   +---------+--------------------------+-------------------------------------------------------------------------+
   | 6       | Parameter sheet creation | You can set a flag indicating whether the menu group can be used as the |
   |         | use flag                 | "Target menu group" of the Create Parameter Sheet function.             |
   +---------+--------------------------+-------------------------------------------------------------------------+
   | 7       | Display order            | You can set the display order of the menu group on the DashBoard.       |
   +---------+--------------------------+-------------------------------------------------------------------------+
   | 8       | Notes                    | Free-form field.                                                        |
   +---------+--------------------------+-------------------------------------------------------------------------+

.. warning::
   - | Because this is a data update operation, log in as the system administrator.
   - | Menu group names must be \ **unique**\ .
   - | Menu group names cannot be registered more than once.
   - | Menu groups are displayed in the main menu in ascending order of "Display order". If the "Display order" is the same, they are displayed in ascending order of "Menu group ID".
   - | Only \ **PNG files**\  can be used for the "Image for panel".

.. note::
   | "Notes" is optional.

.. _menu_list:

Menu list
---------------

| On this screen, you register, update, and discard content functions (menus).

.. table:: Menu list
   :align: Left

   +---------+------------------------------------+------------------------------------------------------------------------------------------------------------------+
   | **No.** | **Item name**                      | **Description**                                                                                                  |
   +=========+====================================+==================================================================================================================+
   | 1       | Menu ID                            | ID of the menu.                                                                                                  |
   +---------+------------------------------------+------------------------------------------------------------------------------------------------------------------+
   | 2       | Menu group                         | You can set the parent menu group.                                                                               |
   +---------+------------------------------------+------------------------------------------------------------------------------------------------------------------+
   | 3       | Menu name (ja)                     | You can set the menu name in Japanese.                                                                           |
   +---------+------------------------------------+------------------------------------------------------------------------------------------------------------------+
   | 4       | Menu name (en)                     | You can set the menu name in English.                                                                            |
   +---------+------------------------------------+------------------------------------------------------------------------------------------------------------------+
   | 5       | Menu name rest                     | You can set the menu name used in REST.                                                                          |
   +---------+------------------------------------+------------------------------------------------------------------------------------------------------------------+
   | 6       | Display order within               | You can set the order in which the menu is displayed as a submenu of the menu group.                             |
   |         | menu group                         |                                                                                                                  |
   +---------+------------------------------------+------------------------------------------------------------------------------------------------------------------+
   | 7       | Auto filter check                  | You can set whether the "Auto filter" checkbox is checked when the menu is displayed.                            |
   +---------+------------------------------------+------------------------------------------------------------------------------------------------------------------+
   | 8       | Initial filter                     | You can set whether the menu is displayed with "Filter" already clicked (expanded).                              |
   +---------+------------------------------------+------------------------------------------------------------------------------------------------------------------+
   | 9       | Custom menu item                   | You can register a ZIP file for displaying a custom menu.                                                        |
   +---------+------------------------------------+------------------------------------------------------------------------------------------------------------------+
   | 10      | Maximum rows displayed on the web  | You can set the maximum number of rows displayed in the "List".                                                  |
   +---------+------------------------------------+------------------------------------------------------------------------------------------------------------------+
   | 11      | Rows to confirm before web display | You can set the maximum number of rows for which a confirmation dialog is displayed before output to the "List". |
   +---------+------------------------------------+------------------------------------------------------------------------------------------------------------------+
   | 12      | Maximum rows for Excel output      | You can set the maximum number of rows for Excel output.                                                         |
   +---------+------------------------------------+------------------------------------------------------------------------------------------------------------------+
   | 13      | Sort key                           | You can set the sort order displayed in the "List".                                                              |
   +---------+------------------------------------+------------------------------------------------------------------------------------------------------------------+
   | 14      | Export permission check            | You can set whether to check the permissions of the role-menu link during menu export/import.                    |
   +---------+------------------------------------+------------------------------------------------------------------------------------------------------------------+
   | 15      | Menu display                       | You can set whether the menu is displayed or hidden.                                                             |
   |         |                                    |                                                                                                                  |
   |         |                                    | | - true or blank -> displayed                                                                                   |
   |         |                                    | | - false -> hidden                                                                                              |
   +---------+------------------------------------+------------------------------------------------------------------------------------------------------------------+

.. warning::
   - | Menu names must be \ **unique**\ .
   - | The sort key must be set in JSON format.
   - | Normally, use the export permission check in its initial state. For the effect of changing it, see :ref:`menu_export_import_permission`.

.. note::
   - | Even if a menu is hidden, its permission settings are retained.
   - | If a menu is hidden, it can no longer be referenced from the screen, but the hidden menu can still be accessed by entering its URL.

.. note::
   - | The maximum rows for Excel output can be set from 0 to 1048576.
   - | For the sort key, enter ASC/DESC as the item name and the key column name as the value. Example: {"ASC":"display_order"}
   - | "Notes" is optional.

| "Maximum rows displayed on the web" and "Rows to confirm before web display" are related as follows.

.. figure:: /images/ja/diagram/Web表示最大行数の処理概要.png
   :alt:  Processing overview of the maximum rows displayed on the web
   :align: center
   :width: 6in

   Processing overview of the maximum rows displayed on the web

| If the "list of each menu item" or the "total number of history entries of each menu item list" exceeds the "Maximum rows for Excel output",
| downloading an Excel-format file on the "Download All / Bulk Upload Files" tab is canceled.
| JSON-format files can still be downloaded.
| Downloading the entire change history at the bottom of the screen is for output and checking purposes, and does not support upload.

Overview of the "Custom menu item" Function
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| This is the material used when a menu is registered directly in the :menuselection:`Menu Management` menu.
| It is not used even if registered for existing menus or menus created with the Create Parameter Sheet function.
| Compress the HTML, JavaScript, CSS, etc. that you want to display on the menu into a ZIP file and register it.
| The file name of the main HTML to be displayed is fixed as "main.html".
| File names used within "main.html" are arbitrary.
| All files in the ZIP must be placed directly under the folder.
| If "Custom menu material" is not registered for a newly created menu, nothing is displayed when that menu is shown.
| To display a custom menu, after registering the "Custom menu material", you must grant the "Maintainable" or "View only" permission to the menu you want to display in the :menuselection:`Role-Menu Link Management` menu.

For how to use Custom menu item and samples, see :ref:`custom_menu_sample`.


.. _role_menu_link:

Role-Menu Link Management
-------------------------

| Registers, updates, and discards the association between each menu and role.

| The roles registered in Exastro Platform "Role Management" and the menus registered in ":ref:`menu_list`" are displayed in list boxes (① and ② in the figure below). Select each of them, and then select the link type (③ in the figure below).

.. figure:: /images/ja/management_console/role_menu_link_list/ロール・メニュー紐付管理_設定画面.png
   :alt:  Group menu permission setting screen (Role-Menu Link Management)
   :align: center
   :width: 5in

.. warning::
   | Menu screens that are not linked to a role are not displayed in the menu group.

.. table:: Role-Menu Link Management
   :align: Left

   +---------+---------------+-------------------------------------------------------------------------+
   | **No.** | **Item name** | **Description**                                                         |
   +=========+===============+=========================================================================+
   | 1       | UUID          | ID of the Role-Menu Link Management.                                    |
   +---------+---------------+-------------------------------------------------------------------------+
   | 2       | Role name     | You can set the role to link.                                           |
   +---------+---------------+-------------------------------------------------------------------------+
   | 3       | Menu          | You can set the menu to link.                                           |
   +---------+---------------+-------------------------------------------------------------------------+
   | 4       | Link          | You can set whether the menu is maintainable or view-only for the role. |
   +---------+---------------+-------------------------------------------------------------------------+
   | 5       | Notes         | Free-form field.                                                        |
   +---------+---------------+-------------------------------------------------------------------------+

.. note::
   | "Notes" is optional.


Operation delete list
-----------------------------

For details, see ":doc:`../maintenance/operation_autoclean`" in Maintenance.

File delete list
------------------------

For details, see ":doc:`../maintenance/file_autoclean`" in Maintenance.

Custom Menus
============

.. _custom_menu_sample:

How to Use Custom Menus
-----------------------

Procedure
^^^^^^^^^

| (1) Register the "Custom menu material" in the :menuselection:`Menu Management` menu and create a new menu.
| Create the "Custom menu material" to register by referring to :ref:`sample_file`.

.. figure:: /images/ja/management_console/custom_menu/sample1_menu_regist.png
   :alt: Register a new menu
   :width: 800px
   :align: center

   Register a new menu

| (2) In the :menuselection:`Role-Menu Link Management` menu, grant the "Maintainable" or "View only" permission to the registered menu.

.. figure:: /images/ja/management_console/custom_menu/sample1_role_regist.png
   :alt: Register Role-Menu Link Management
   :width: 800px
   :align: center

   Register Role-Menu Link Management

| (3) Display the registered menu.

.. _sample_file:

Custom menu item Samples
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Sample 1
| Displays one image and a :guilabel:`Hello` button. Clicking the button displays a "Hello" alert.
| :download:`Sample 1 material <../../files/sample.zip>`

.. figure:: /images/ja/management_console/custom_menu/sample_menu1.png
   :alt: Sample 1
   :width: 800px
   :align: center

   Sample 1

| Sample 2
| Displays a menu similar to other ITA menus.
| :download:`Sample 2 material <../../files/sample2.zip>`

.. figure:: /images/ja/management_console/custom_menu/sample_menu2.png
   :alt: Sample 2
   :width: 800px
   :align: center

   Sample 2

| Sample 3
| When a menu created without registering "Custom menu material" is displayed

.. figure:: /images/ja/management_console/custom_menu/sample_menu3.png
   :alt: Sample 3
   :width: 800px
   :align: center

   Sample 3

JavaScript Library Information
------------------------------

The JavaScript libraries and other components used in ITA are as follows.

jQuery
^^^^^^
A library that makes it easier to write JavaScript code.

+--------------+----------------------------------+
| URL          | https://jquery.com/              |
+--------------+----------------------------------+
| GitHub       | https://github.com/jquery/jquery |
+--------------+----------------------------------+
| License      | MIT license                      |
+--------------+----------------------------------+
| Version used | 3.5.1                            |
+--------------+----------------------------------+

.. code-block::

 <script src="/_/ita/lib/jquery/jquery.js"></script>

select2
^^^^^^^
A jQuery library that makes select boxes more convenient. jQuery must be loaded separately.

+--------------+----------------------------------+
| URL          | https://select2.org/             |
+--------------+----------------------------------+
| GitHub       | https://github.com/jquery/jquery |
+--------------+----------------------------------+
| License      | MIT license                      |
+--------------+----------------------------------+
| Version used | 4.0.13                           |
+--------------+----------------------------------+

.. code-block::

 <script defer src="/_/ita/lib/select2/select2.min.js"></script>
 <link rel="stylesheet" href="/_/ita/lib/select2/select2.min.css">

Ace
^^^
A high-performance text editor for the web.

+--------------+----------------------------------------+
| URL          | https://ace.c9.io/                     |
+--------------+----------------------------------------+
| GitHub       | https://github.com/ajaxorg/ace-builds/ |
+--------------+----------------------------------------+
| License      | BSD license                            |
+--------------+----------------------------------------+
| Version used | v1.5.0                                 |
+--------------+----------------------------------------+
| Modes        | json,python,terraform,text,yaml        |
+--------------+----------------------------------------+
| Themes       | chrome,monokai                         |
+--------------+----------------------------------------+

.. code-block::

 <script defer src="/_/ita/lib/ace/ace.js"></script>

ExcelJS
^^^^^^^
Reads and manipulates spreadsheet data and styles, and writes to XLSX and JSON.

+--------------+------------------------------------+
| GitHub       | https://github.com/exceljs/exceljs |
+--------------+------------------------------------+
| License      | MIT license                        |
+--------------+------------------------------------+
| Version used | 4.3.0                              |
+--------------+------------------------------------+

.. code-block::

 <script src="/_/ita/lib/exceljs/exceljs.js"></script>

diff2html
^^^^^^^^^
Generates HTML diffs from git diff or unified diff.

+--------------+----------------------------------------+
| URL          | https://diff2html.xyz/                 |
+--------------+----------------------------------------+
| GitHub       | https://github.com/rtfpessoa/diff2html |
+--------------+----------------------------------------+
| License      | MIT license                            |
+--------------+----------------------------------------+
| Version used | v2.11.3                                |
+--------------+----------------------------------------+

.. code-block::

 <script src="/_/ita/lib/diff2html/diff2html.min.js"></script>
 <link rel="stylesheet" href="/_/ita/lib/diff2html/diff2html.css">

IT Automation JavaScript/CSS Information
----------------------------------------
This describes the JavaScript/CSS used in ITA. You can use it when you want to display screens similar to those of ITA when creating a custom menu.

When using it, jQuery and the language file must be loaded separately.

.. code-block::

 <script src="/_/ita/lib/jquery/jquery.js"></script>
 <script>let getMessage;</script>
 <script type="module">
     import {messageid_ja} from '/_/ita/js/messageid_ja.js';
     getMessage = messageid_ja();
 </script>

common.js
^^^^^^^^^
A collection of basic functions in the variable fn. It is required when using other ITA JavaScript.

.. code-block::

 <script src="/_/ita/js/common.js"></script>

The main functions are as follows.

fn.fetch
""""""""

Sends a request to the ITA API.

.. code-block:: javascript

 const result = await fn.fetch( URL, TOKEN, METHOD, BODY );

+--------+-------------------------------------------------------------------------------------------------------+
| URL    | API endpoint. Omit "/api/{organization_id}/workspaces/{workspace_id}/ita".                            |
+--------+-------------------------------------------------------------------------------------------------------+
| TOKEN  | Basically specify null. When using it inside a Worker, etc., obtain the token separately and pass it. |
+--------+-------------------------------------------------------------------------------------------------------+
| METHOD | Method such as POST or GET. If omitted, GET is used.                                                  |
+--------+-------------------------------------------------------------------------------------------------------+
| BODY   | Body data for POST. Optional.                                                                         |
+--------+-------------------------------------------------------------------------------------------------------+

**Usage example**

Retrieves the operation list.

.. code-block:: javascript

 async function operationList(){
     const result = await fn.fetch('/menu/operation_list/filter/', null, 'POST', {"discard": {"NORMAL": "0"}});
     console.log( result );
 }

fn.xhr
""""""

Registers data.

Note: Data can also be registered with fn.fetch, but this function is specialized for data registration and displays the progress during registration.

.. code-block:: javascript

 const result = await fn.xhr( URL, FORMDATA );

+----------+---------------------------------------------------------+
| URL      | API endpoint. "/menu/{menu_name_rest}/maintenance/all/" |
+----------+---------------------------------------------------------+
| FORMDATA | Convert the registration data to form data and pass it. |
+----------+---------------------------------------------------------+

**Usage example**

Registers one operation.

.. code-block:: javascript

 window.addEventListener('DOMContentLoaded', () => {
     registerOperation();
 });

 async function registerOperation(){
     // Form data
     const formData = new FormData();

     // Data to register
     const regsterData = [
         {
             parameter: {
                 discard: '0',
                 operation_name: 'Operation name',
                 scheduled_date_for_execution: '2024/12/31 00:00:00'
             },
             file: {},
             type: 'Register'
         }
     ];

     // Add the parameters to the form data (convert regsterData to a string)
     formData.append('json_parameters', JSON.stringify( regsterData ) );

     // Register
     const result = await fn.xhr('/menu/operation_list/maintenance/all/', formData );

     console.log( result );
 }

common.css
^^^^^^^^^^
The styles of the basic ITA screens. It must be loaded when using ITA JavaScript.

.. code-block::

 <link rel="stylesheet" href="/_/ita/css/common.css">

ui.js
^^^^^
Generates the basic ITA screens.

.. code-block::

 <script defer src="/_/ita/js/ui.js"></script>

**Usage example**

Creates a screen with three tabs.

.. code-block:: html

 <div id="content"></div>

.. code-block:: javascript

 window.addEventListener('DOMContentLoaded', () => {
     // Target
     const $content = $('#content');

     // ui.js
     const ui = new CommonUi();

     // Menu information
     ui.info = {
         menu_info: {
             menu_name: 'Tab menu sample',
             menu_info: 'This is a tab menu sample.'
         }
     };

     // HTML inside the tabs
     ui.tab1 = function(){ return 'Tab1 Contents'};
     ui.tab2 = function(){ return 'Tab2 Contents'};

     // Tab definitions
     // The function set above is called by name. It also becomes the tab ID.
     // title is displayed on the tab.
     // Specifying type: 'blank' creates an empty tab.
     const tabs = [
       { name: 'tab1', title: 'Tab 1'},
       { name: 'tab2', title: 'Tab 2'},
       { name: 'tab3', title: 'Tab 3', type: 'blank'}
     ];

     // Create the tab HTML
     const tabHtml = ui.contentTab( tabs );

     // Menu title and description
     const menuHtml = ui.commonContainer( ui.info.menu_info.menu_name, ui.info.menu_info.menu_info, tabHtml );

     // Set the tabContent class on the target and set the HTML
     $content.addClass('tabContent').html( menuHtml );

     // Tab 3 was created as blank, so set its HTML separately
     $('#tab3').find('.sectionBody').html('Tab3 Contents');

     // Set the tab events. Specify the name of the tab to open first as the argument.
     ui.contentTabEvent('#tab1');

     // Set the menu details button events
     ui.setCommonEvents();
 });

table.js
^^^^^^^^
Displays and edits the table of a specified parameter sheet.

.. code-block::

 <script defer src="/_/ita/js/table.js"></script>

.. code-block:: javascript

 const table = new DataTable( ID, MODE, INFO, PARAMS );
 const $table = table.setup();

+--------+-------------------------------------------------------------------------------------+
| ID     | Specify a unique ID.                                                                |
+--------+-------------------------------------------------------------------------------------+
| MODE   | view (basic) or history (history display).                                          |
+--------+-------------------------------------------------------------------------------------+
| INFO   | Menu information. Pass the information obtained from "/menu/{menuNanmeRest}/info/". |
+--------+-------------------------------------------------------------------------------------+
| PARAMS | Required parameters. See the usage example below for details.                       |
+--------+-------------------------------------------------------------------------------------+

**Usage example**

Displays the operation list.

.. code-block:: html

 <div id="content"></div>

.. code-block:: javascript

 window.addEventListener('DOMContentLoaded', async () => {
     // Target
     const $content = $('#content');

     // Operation list menu name (REST)
     const menuNanmeRest = 'operation_list';

     // Get the menu information
     const info = await fn.fetch(`/menu/${menuNanmeRest}/info/`);

     // Get the required parameters
     const params = fn.getCommonParams();
     params.menuNameRest = menuNanmeRest;

     // Create the table
     // table.setup() returns the jQuery object of the table.
     const table = new DataTable('operationList', 'view', info, params );
     $content.html( table.setup() );
 });

dialog.js
^^^^^^^^^
Displays a dialog.

.. code-block::

 <script defer src="/_/ita/js/dialog.js"></script>
 <link rel="stylesheet" href="/_/ita/css/dialog.css">

.. code-block:: javascript

 const dialog = new Dialog( CONFIG, FUNCTIONS );
 dialog.open( CONTENTS );

+-----------+----------------------------------------------------+
| CONFIG    | Dialog configuration information.                  |
+-----------+----------------------------------------------------+
| FUNCTIONS | Functions for when the dialog buttons are clicked. |
+-----------+----------------------------------------------------+
| CONTENTS  | Dialog body HTML                                   |
+-----------+----------------------------------------------------+

**Usage example**

Displays Hello world in a dialog, and branches the processing between OK and Close.

.. code-block:: javascript

 window.addEventListener('DOMContentLoaded', async () => {
     const flag = await helloWorld();
     if ( flag ) {
         console.log('OK!');
     } else {
         console.log('CLOSE!!')
     }
 });

 function helloWorld(){
     return new Promise(function( resolve ){
         // Behavior when a button is clicked
         const functions = {
             // Function when OK is clicked
             ok: function(){
                 this.close();
                 resolve( true );
             },
             // Function when Close is clicked
             close: function(){
                 this.close();
                 resolve( false );
             }
         };
         // Dialog display definition
         const config = {
             // Modal position: top or center
             position: 'center',
             // Header information
             header: {
                 title: 'Dialog test'
             },
             // Width
             width: '640px',
             // Footer information
             footer: {
                 // Button information
                 button: {
                     // Linked by the same key name as functions.
                     // text: Display text.
                     // action: Role of the button (positive,restore,duplicat,warning,danger,history,normal,negative). Only the color changes.
                     // style: Specify the style.
                     ok: { text: 'OK', action: 'default', style: 'width:160px;'},
                     close: { text: 'Close', action: 'normal'}
                 }
             }
         };
         const dialog = new Dialog( config, functions );
         dialog.open('<div style="padding:24px;text-align:center;font-size:24px;">Hello World</div>');
     });
 }
