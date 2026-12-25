=======================
Export/Import
=======================

| In this scenario, you will learn the basic operations of Exastro IT Automation using exporting/importing registered data as a simple example.

Preparation
===========

| In the preparation, you register the data to be exported.
| The work01 workspace is used as the export source workspace and the work02 workspace as the import destination workspace.

.. list-table:: Workspace overview
   :widths: 10 10
   :header-rows: 1

   * - Export source workspace
     - Import destination workspace
   * - :kbd:`work01`
     - :kbd:`work02`

Creating a Parameter Sheet
--------------------------

| First, the work is performed in the work01 workspace.

| Create a parameter sheet to export data.
| From :menuselection:`Parameter sheet create --> Parameter sheet definition and creation`, create a parameter sheet named "Directory Settings".

.. figure:: /images/learn/quickstart/export_import/パラメータシート作成定義.png
   :width: 1200px
   :alt: Creating a parameter sheet

.. list-table:: Setting values for the parameter sheet creation items 1
   :widths: 10 10 10 10 10
   :header-rows: 1

   * - Setting item
     - Item 1 setting value
     - Item 2 setting value
     - Item 3 setting value
     - Item 4 setting value
   * - Item name
     - :kbd:`Path`
     - :kbd:`Owner`
     - :kbd:`Group`
     - :kbd:`Mode`
   * - Item name (for REST API)
     - :kbd:`path`
     - :kbd:`owner`
     - :kbd:`group`
     - :kbd:`mode`
   * - Input method
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
   * - Selection item
     - :kbd:`64`
     - :kbd:`64`
     - :kbd:`64`
     - :kbd:`64`
   * - Regular expression
     -
     -
     -
     -
   * - Default value
     -
     -
     -
     -
   * - Required
     -
     -
     -
     -
   * - Uniqued
     -
     -
     -
     -
   * - Description
     -
     -
     -
     -
   * - Remarks
     -
     -
     -
     -

.. list-table:: Setting values for the parameter sheet creation information
   :widths: 5 10
   :header-rows: 1

   * - Item name
     - Setting value
   * - Item No.
     - (Automatically entered)
   * - Parameter sheet name
     - :kbd:`Directory Settings`
   * - Parameter sheet name (REST)
     - :kbd:`directory_settings`
   * - Target to create
     - :kbd:`Parameter Sheet(Host/Operation)`
   * - Display order
     - :kbd:`1`
   * - Use bundle
     - Do not check "Use" (disabled)
   * - Last update date/time
     - (Automatically entered)
   * - Last updated by
     - (Automatically entered)

Registering a Device
--------------------

| Register the server that is the work target in the device list.

| From :menuselection:`Ansible Common --> Device List`, register the connection information of the server that is the work target.

.. figure:: /images/learn/quickstart/export_import/機器一覧登録設定.gif
   :width: 1200px
   :alt: Device list registration

.. list-table:: Setting values for the device list
   :widths: 10 10 15 10 10 10
   :header-rows: 3

   * - HW device type
     - Hostname
     - IP address
     - Login password
     - ssh key credentials
     - Ansible Dedicated information
   * -
     -
     -
     - User
     - SSH private key file
     - Legacy/Role Dedicated information
   * -
     -
     -
     -
     -
     - Authentication method
   * - :kbd:`SV`
     - :kbd:`server01`
     - :kbd:`192.168.0.1 * Set an appropriate IP address`
     - :kbd:`Connection user name`
     - :kbd:`(Private key file)`
     - :kbd:`Key authentication (no passphrase)`

.. tip::
   | This scenario runs with key authentication, but you can also run it with password authentication.
   | Change the authentication method as appropriate according to how you log in to the target server.

Registering the Work Overview
-----------------------------

| In operation registration, you define the overview of the work to be performed.

| From :menuselection:`Basic Console --> Operation List`, register the work execution date and time and the work name.

.. figure:: /images/learn/quickstart/export_import/オペレーション登録.png
   :width: 1200px
   :alt: Operation registration

.. list-table:: Operation registration details
   :widths: 10 10
   :header-rows: 1

   * - Operation name
     - Scheduled date for execution
   * - :kbd:`OP1`
     - :kbd:`2024/04/01 12:00:00`
   * - :kbd:`OP2`
     - :kbd:`2024/04/02 12:00:00`
   * - :kbd:`OP3`
     - :kbd:`2024/04/03 12:00:00`

Setting Parameters
------------------

| From :menuselection:`Input --> Directory Settings`, register the parameters for Directory Settings.

.. figure:: /images/learn/quickstart/export_import/パラメータ入力1.png
   :width: 1200px
   :alt: Registering parameters for Directory Settings

.. list-table:: Setting values for Directory Settings 1
  :widths: 5 15 5 5 5 5
  :header-rows: 2

  * - Hostname
    - Operation
    - Parameter
    -
    -
    -
  * -
    - Operation name
    - Path
    - Owner
    - Group
    - Mode
  * - :kbd:`server01`
    - :kbd:`2024/04/01 12:00:00_OP1`
    - :kbd:`/tmp/work1`
    - :kbd:`root`
    - :kbd:`root`
    - :kbd:`0644`
  * - :kbd:`server01`
    - :kbd:`2024/04/02 12:00:00_OP2`
    - :kbd:`/tmp/work2`
    - :kbd:`root`
    - :kbd:`root`
    - :kbd:`0644`

Environment Migration Export/Import
===================================

| Export/import has three modes: environment migration, time-specified, and Excel bulk.
| For details, see :doc:`../../../manuals/export_import/menu_export_import`.
| First, run it in environment migration mode.

Running Menu Export (Environment Migration)
-------------------------------------------

| Now, export the menus you created.
| From :menuselection:`Export/Import --> Menu Export`, export the menus.

.. figure:: /images/learn/quickstart/export_import/環境移行メニューエクスポート.gif
   :width: 1200px
   :alt: Environment migration menu export

.. list-table:: Environment migration menu export
  :widths: 5 5 10
  :header-rows: 1

  * - Mode
    - Discarded information
    - Export menu selection
  * - :kbd:`Environment migration`
    - :kbd:`Include discarded`
    - :kbd:`All menus`

Downloading the kym File (Environment Migration)
------------------------------------------------

| Download the exported data.
| From :menuselection:`Export/Import --> Menu export import list --> Filter --> File name`, download the kym file.

.. figure:: /images/learn/quickstart/export_import/環境移行ファイルダウンロード.gif
   :width: 1200px
   :alt: Environment migration kym file download

Running Menu Import (Environment Migration)
-------------------------------------------

| From here, the work is performed in the work02 workspace.

| Import the downloaded kym file.
| From :menuselection:`Export/Import --> Menu Import --> Select File`, upload the exported kym file. For the import menu selection, select all menus.

.. figure:: /images/learn/quickstart/export_import/環境移行メニューインポート.gif
   :width: 1200px
   :alt: Environment migration menu import

Checking Menu Import (Environment Migration)
--------------------------------------------

| When the menu import has completed, check the information of the menu import you ran.
| From :menuselection:`Export/Import --> Menu export import list --> Filter`, confirm that the status of the import you ran is "Completed".

.. figure:: /images/learn/quickstart/export_import/環境移行メニューインポート確認.png
   :width: 1200px
   :alt: Checking environment migration menu import

| Next, check the migrated menus.
| From :menuselection:`Input --> Directory Settings --> Filter`, confirm that the last updated by of Directory Settings is "Menu Export/Import function".

.. figure:: /images/learn/quickstart/export_import/環境移行メニューインポート確認2.gif
   :width: 1200px
   :alt: Checking environment migration menu import

.. list-table:: Checking environment migration menu import
  :widths: 5 10 5 5 5 5 10
  :header-rows: 2

  * - Hostname
    - Operation
    - Parameter
    -
    -
    -
    - Last updated by
  * -
    - Operation name
    - Path
    - Owner
    - Group
    - Mode
    -
  * - :kbd:`server01`
    - :kbd:`2024/04/01 12:00:00_OP1`
    - :kbd:`/tmp/work1`
    - :kbd:`root`
    - :kbd:`root`
    - :kbd:`0644`
    - :kbd:`Menu Export/Import function`
  * - :kbd:`server01`
    - :kbd:`2024/04/02 12:00:00_OP2`
    - :kbd:`/tmp/work2`
    - :kbd:`root`
    - :kbd:`root`
    - :kbd:`0644`
    - :kbd:`Menu Export/Import function`

Time-Specified Export/Import
============================

| Next, run it in time-specified mode.
| For details, see :doc:`../../../manuals/export_import/menu_export_import`.

Updating Parameters
-------------------

| From here, the work is performed in the work01 workspace.

| Next, update the parameters of the export source data.
| From :menuselection:`Input --> Directory Settings --> Filter`, select the parameter you want to update and click Edit.
| Because the export is performed in time-specified mode this time, update OP2 about 2 to 3 minutes after updating the parameters of OP1. After updating the parameters, check the last updated date and time of OP2 from :menuselection:`Input --> Directory Settings --> Filter`.

.. figure:: /images/learn/quickstart/export_import/パラメータ更新2.gif
   :width: 1200px
   :alt: Updating the parameters of Directory Settings

.. figure:: /images/learn/quickstart/export_import/パラメータ更新3.gif
   :width: 1200px
   :alt: Updating the parameters of Directory Settings

.. list-table:: Setting values for Directory Settings 2
  :widths: 5 15 5 5 5 5
  :header-rows: 2

  * - Hostname
    - Operation
    - Parameter
    -
    -
    -
  * -
    - Operation name
    - Path
    - Owner
    - Group
    - Mode
  * - :kbd:`server01`
    - :kbd:`2024/04/01 12:00:00_OP1`
    - :kbd:`/tmp/work11`
    - :kbd:`root`
    - :kbd:`root`
    - :kbd:`0644`
  * - :kbd:`server01`
    - :kbd:`2024/04/02 12:00:00_OP2`
    - :kbd:`/tmp/work22`
    - :kbd:`root`
    - :kbd:`root`
    - :kbd:`0644`

Registering Parameters
----------------------

| Next, register a new parameter.
| From :menuselection:`Input --> Directory Settings`, register the parameters for Directory Settings.

.. figure:: /images/learn/quickstart/export_import/パラメータ登録4.png
   :width: 1200px
   :alt: Registering parameters for Directory Settings

.. list-table:: Setting values for Directory Settings 3
  :widths: 5 15 5 5 5 5
  :header-rows: 2

  * - Hostname
    - Operation
    - Parameter
    -
    -
    -
  * -
    - Operation name
    - Path
    - Owner
    - Group
    - Mode
  * - :kbd:`server01`
    - :kbd:`2024/04/03 12:00:00_OP3`
    - :kbd:`/tmp/work3`
    - :kbd:`root`
    - :kbd:`root`
    - :kbd:`0644`

Running Menu Export (Time-Specified)
------------------------------------

| Now, export the updated menus.
| From :menuselection:`Export/Import --> Menu Export`, export the menus.

.. figure:: /images/learn/quickstart/export_import/時刻指定メニューエクスポート1.gif
   :width: 1200px
   :alt: Time-specified menu export

.. list-table:: Time-specified menu export
  :widths: 5 10 5 10
  :header-rows: 1

  * - Mode
    - yyyy/MM/dd HH:mm
    - Discarded information
    - Export menu selection
  * - :kbd:`Time-specified`
    - :kbd:`Data update date and time of OP2`
    - :kbd:`Include discarded`
    - :kbd:`All menus`

.. tip::
   | For the time specification, specify the data update date and time of OP2. Data from the specified time onward is exported.

Downloading the kym File (Time-Specified)
-----------------------------------------

| Download the exported data.
| From :menuselection:`Export/Import --> Menu export import list --> Filter --> File name`, download the kym file.

.. figure:: /images/learn/quickstart/export_import/時刻指定ファイルダウンロード1.gif
   :width: 1200px
   :alt: Time-specified kym file download

Running Menu Import (Time-Specified)
------------------------------------

| From here, the work is performed in the work02 workspace.

| Import the downloaded kym file.
| From :menuselection:`Export/Import --> Menu Import --> Select File`, upload the exported kym file. For the import menu selection, select all menus.

.. figure:: /images/learn/quickstart/export_import/時刻指定メニューインポート1.gif
   :width: 1200px
   :alt: Time-specified menu import

Checking Menu Import (Time-Specified)
-------------------------------------

| When the menu import has completed, check the information of the menu import you ran.
| From :menuselection:`Export/Import --> Menu export import list --> Filter`, confirm that the status of the import you ran is "Completed".

.. figure:: /images/learn/quickstart/export_import/時刻指定メニューインポート確認1.png
   :width: 1200px
   :alt: Checking time-specified menu import

| Next, check the migrated menus.
| From :menuselection:`Input --> Directory Settings --> Filter`, confirm that the parameters from the specified time onward have been registered and updated. It is fine if the data of OP1 has not been updated, the data of OP2 has been updated, and the data of OP3 has been registered.

.. figure:: /images/learn/quickstart/export_import/時刻指定メニューインポート確認1.gif
   :width: 1200px
   :alt: Checking time-specified menu import

.. list-table:: Checking time-specified menu import
  :widths: 5 10 5 5 5 5 10
  :header-rows: 2

  * - Hostname
    - Operation
    - Parameter
    -
    -
    -
    - Last updated by
  * -
    - Operation name
    - Path
    - Owner
    - Group
    - Mode
    -
  * - :kbd:`server01`
    - :kbd:`2024/04/01 12:00:00_OP1`
    - :kbd:`/tmp/work1`
    - :kbd:`root`
    - :kbd:`root`
    - :kbd:`0644`
    - :kbd:`Menu Export/Import function`
  * - :kbd:`server01`
    - :kbd:`2024/04/02 12:00:00_OP2`
    - :kbd:`/tmp/work22`
    - :kbd:`root`
    - :kbd:`root`
    - :kbd:`0644`
    - :kbd:`Menu Export/Import function`
  * - :kbd:`server01`
    - :kbd:`2024/04/03 12:00:00_OP3`
    - :kbd:`/tmp/work3`
    - :kbd:`root`
    - :kbd:`root`
    - :kbd:`0644`
    - :kbd:`Menu Export/Import function`

Excel Bulk Export/Import
========================

| Next, run it in Excel bulk mode.
| For details, see :doc:`../../../manuals/export_import/excel_export_import`.

Running Excel Bulk Export
-------------------------

| From here, the work is performed in the work01 workspace.

| Now, export the menus.
| From :menuselection:`Export/Import --> Excel Bulk Export`, export the menus.

.. figure:: /images/learn/quickstart/export_import/Excel一括メニューエクスポート1.gif
   :width: 1200px
   :alt: Excel bulk menu export

.. list-table:: Excel bulk menu export
  :widths: 5 5
  :header-rows: 1

  * - Discarded information
    - Export menu selection
  * - :kbd:`All records`
    - :kbd:`All menus`

Downloading the zip File
------------------------

| Download the exported data.
| From :menuselection:`Export/Import --> Bulk excel export import list --> Filter --> File name`, download the zip file.

.. figure:: /images/learn/quickstart/export_import/Excel一括zipファイルダウンロード1.gif
   :width: 1200px
   :alt: Excel bulk zip file download

Editing the Excel File
----------------------

| After downloading the zip file, extract it. In this scenario, you use the Excel bulk export function to register new operations in the operation list.
| Open the extracted file for :menuselection:`Basic Console --> Operation List`, edit it as shown below, and save it by overwriting.

.. figure:: /images/learn/quickstart/export_import/Excel一括ファイル編集.png
   :width: 1200px
   :alt: Editing the Excel bulk file

.. list-table:: Editing the Excel file
  :widths: 5 5 10
  :header-rows: 1

  * - Execution process type
    - Operation name
    - Scheduled date for execution
  * - :kbd:`Register`
    - :kbd:`OP4`
    - :kbd:`2024/04/04 12:00:00`
  * - :kbd:`Register`
    - :kbd:`OP5`
    - :kbd:`2024/04/05 12:00:00`
  * - :kbd:`Register`
    - :kbd:`OP6`
    - :kbd:`2024/04/06 12:00:00`

.. _export_import_create_zipfile:

Compressing the Export Files
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Then, select all of the exported files and compress them into a zip file. Any zip file name is fine.

.. figure:: /images/learn/quickstart/export_import/Excelファイルzip.gif
   :width: 1200px
   :alt: How to zip the Excel files

Running Excel Bulk Import
-------------------------

| From here, the work is performed in the work02 workspace.

| Import the compressed zip file.
| From :menuselection:`Export/Import --> Bulk excel import --> Select File`, upload the zip file created in :ref:`export_import_create_zipfile`. For the import menu selection, select all menus.

.. figure:: /images/learn/quickstart/export_import/Excel一括インポート1.gif
   :width: 1200px
   :alt: Excel bulk import

Checking Excel Bulk Import
--------------------------

| When the import has completed, check the information of the import you ran.
| From :menuselection:`Export/Import --> Bulk excel export import list --> Filter`, confirm that the status of the import you ran is "Completed".
| Then, from :menuselection:`Export/Import --> Bulk excel export import list --> Filter --> Result`, download the result log file. Open the downloaded log file and check the number of registered records.

.. figure:: /images/learn/quickstart/export_import/Excel一括インポート確認1.gif
   :width: 1200px
   :alt: Checking Excel bulk import

.. figure:: /images/learn/quickstart/export_import/Excel一括インポート確認2.png
   :width: 1200px
   :alt: Checking Excel bulk import

| Next, check the contents registered by editing the file.
| From :menuselection:`Basic Console --> Operation List --> Filter`, confirm that the registered operations have been added.

.. figure:: /images/learn/quickstart/export_import/Excel一括インポート確認2.gif
   :width: 1200px
   :alt: Checking Excel bulk import

.. list-table:: Checking Excel bulk import
   :widths: 5 5 10
   :header-rows: 1

   * - Operation name
     - Scheduled date for execution
     - Last updated by
   * - :kbd:`OP1`
     - :kbd:`2024/04/01 12:00:00`
     - :kbd:`Menu Export/Import function`
   * - :kbd:`OP2`
     - :kbd:`2024/04/02 12:00:00`
     - :kbd:`Menu Export/Import function`
   * - :kbd:`OP3`
     - :kbd:`2024/04/03 12:00:00`
     - :kbd:`Menu Export/Import function`
   * - :kbd:`OP4`
     - :kbd:`2024/04/04 12:00:00`
     - :kbd:`User name`
   * - :kbd:`OP5`
     - :kbd:`2024/04/05 12:00:00`
     - :kbd:`User name`
   * - :kbd:`OP6`
     - :kbd:`2024/04/06 12:00:00`
     - :kbd:`User name`

Summary
=======

| In this scenario, you learned the export/import function through a scenario of creating parameter sheets and operations and migrating them to another workspace.
| By using the export/import function, you can create a new workspace and easily migrate existing data to it.
| For more detailed information, see :doc:`../../../manuals/index`.
