====================
Parameter Collection
====================

Introduction
============

| This document describes the functions and operation methods of the ITA Parameter Collection.

Overview of Parameter Collection
================================

| This chapter describes the functions and operation methods of Parameter Collection.

Details of Parameter Collection
-------------------------------

About the function
^^^^^^^^^^^^^^^^^^

| Parameter Collection lets you retrieve multiple parameter sheets created with the :menuselection:`Parameter sheet create` menu based on search conditions, and register data to the parameter sheets.

Menus and screen layout of Parameter Collection
===============================================

| This chapter describes the menus and screen layout of Parameter Collection.

Menu list
---------

| The menu of Parameter Collection is shown below.

.. list-table:: ITA menu list
   :header-rows: 1
   :align: left

   * - No
     - Menu / Screen
     - Description
   * - 1
     - Parameter Collection
     - Retrieves multiple created parameter sheets based on search conditions, or registers data to the parameter sheets.


Description of functions and operation methods
==============================================

Displaying parameters
---------------------

| Retrieves parameter sheets based on search conditions.

.. figure:: /images/ja/parameter_collection/initial_display.png
   :width: 800px
   :alt: Parameter Collection initial display
   :align: center

   Parameter Collection initial display

| (1) Select the parameter mode in (1).
| The list of parameter modes is shown below.

.. list-table:: Parameter mode list
   :header-rows: 1
   :align: left

   * - Name
     - Description
   * - Host
     - Select one host linked to the parameter sheets, and retrieve the data of multiple operations of the parameter sheets based on that host.
   * - Operation
     - Select one operation linked to the parameter sheets, and retrieve the data of multiple hosts of the parameter sheets based on that operation.

| (2) Select operations in (2).
| Select operations from the operation timeline.
| When the parameter mode is Host, select one or more operations.
| When the parameter mode is Operation, select only one operation.

| (3) Select the target parameters in (3).
| Click the :guilabel:`Select` button and select from the parameter sheet list.
| The only selectable parameter sheets are those whose "Link" item is "Maintainable" or "View only" in the :menuselection:`Role/Menu Link Management` menu.
| For parameter sheets that use host groups, select the parameter sheet for automatic registration of substitution values.
| You can change the order of the selected parameter sheets by dragging them.
| Clicking the :guilabel:`Clear` button deselects the selected parameter sheets.

| (4) Select the target hosts in (4).
| Click the :guilabel:`Select` button and select the target hosts from the host list.
| When the parameter mode is Host, select only one target host (including "no host") from the selected hosts.
| When the parameter mode is Operation, the selected hosts become retrieval targets, and you choose whether to include "no host" as a retrieval target.
| The target hosts are displayed in the list in the order they were selected.
| The only selectable hosts are those registered in the parameter sheets.
| Clicking the :guilabel:`Clear` button deselects the selected hosts.

| (5) Execute parameter display in (5).
| Click the :guilabel:`Display Parameters` button to execute parameter display.
| When the parameter mode is Host, the value of each item of the parameter sheets is displayed for each operation.
| When the parameter mode is Operation, the value of each item of the parameter sheets is displayed for each host.
| The display order is the same as the order of the target parameters.
| When the parameter mode is Operation, hosts are displayed in the same order as the target hosts (with "no host" last).

.. note::
   | Parameter display is executed automatically under the following search conditions.
   | (1) Selecting target hosts when the parameter mode and target parameters are already selected
   | (2) Selecting target parameters when the parameter mode and target hosts are already selected
   | (3) Changing the operation when the parameter mode is Operation and the target parameters and target hosts are already selected

.. figure:: /images/ja/parameter_collection/mode_host_execute.png
   :width: 800px
   :alt: Parameter display execution when the parameter mode is Host
   :align: center

   Parameter display execution when the parameter mode is Host

.. figure:: /images/ja/parameter_collection/mode_operation_execute.png
   :width: 800px
   :alt: Parameter display execution when the parameter mode is Operation
   :align: center

   Parameter display execution when the parameter mode is Operation

Setting the parameter item display direction
--------------------------------------------

| (1) You can select the display direction of the items of the parameter sheets.
| Click the :guilabel:`Display Settings` button and select the item display direction from "Horizontal" or "Vertical".

.. figure:: /images/ja/parameter_collection/display_setting.gif
   :width: 800px
   :alt: Setting the parameter item display direction
   :align: center

   Setting the parameter item display direction

Registering presets
-------------------

| (1) You can register search conditions as a preset.
| Click the :guilabel:`Register Preset` button.
| After entering a name, click the :guilabel:`Register Preset` button to save the current search conditions as a preset.
| Selecting a registered preset redisplays the screen with the registered search conditions.
| Registered presets can be updated, renamed, and deleted.
| Presets are registered per workspace.

.. figure:: /images/ja/parameter_collection/preset.gif
   :width: 800px
   :alt: Registering a preset
   :align: center

   Registering a preset

Setting the operation timeline display
--------------------------------------

| (1) You can show or hide the operation timeline.
| Click the :guilabel:`Operation Timeline` button to toggle between showing and hiding it.

.. figure:: /images/ja/parameter_collection/operation_timeline.gif
   :width: 800px
   :alt: Screen when the operation timeline is hidden
   :align: center

   Screen when the operation timeline is hidden

Maintaining parameter sheets (register / update / discard / restore)
--------------------------------------------------------------------

| (1) You can maintain the data of the parameter sheets (register / update / discard / restore).
| After executing parameter display, click the :guilabel:`Edit Parameters` button.
| A filter based on the search conditions used at the initial display is applied.
| Users whose "Link" item is "View only" in the :menuselection:`Role/Menu Link Management` menu cannot edit.
| For parameter sheets that use host groups, the parameter sheet for input is displayed.

.. figure:: /images/ja/parameter_collection/parameter_maintanance.gif
   :width: 800px
   :alt: Parameter sheet edit screen
   :align: center

   Parameter sheet edit screen

Printing the parameter display result
-------------------------------------
| (1) You can print the parameter display result.
| After executing parameter display, click the Print tab.

.. figure:: /images/ja/parameter_collection/print.png
   :width: 800px
   :alt: Print tab
   :align: center

   Print tab

.. note::
   | Depending on the parameter display result, the width may be cut off.
   | For the workaround, see :ref:`parameter_collection_print`.

Exporting the parameter display result to Excel
-----------------------------------------------
| (1) You can export the parameter display result to Excel.
| After executing parameter display, click the Excel Download tab.
| One sheet is output per parameter sheet.
| The sheets are output in the display order of the parameter display result.

.. figure:: /images/ja/parameter_collection/excel_download.png
   :width: 800px
   :alt: Excel Download tab
   :align: center

   Excel Download tab


Appendix
========

.. _parameter_collection_print:

When the width of the parameter display result is cut off
---------------------------------------------------------

| There are four workarounds, as follows.

1. Change the layout orientation
2. Change the paper size
3. Change the margins
4. Set the scale to custom and change the value

.. figure:: /images/ja/parameter_collection/parameter_collection_print.png
   :width: 400px
   :alt: The width of the parameter display result is cut off
   :align: center

   The width of the parameter display result is cut off

1. Change the layout orientation

   1.	Click :guilabel:`Portrait` in Layout and select Landscape.

.. figure:: /images/ja/parameter_collection/parameter_collection_print_beside.png
   :width: 600px
   :alt: Setting the layout orientation to landscape
   :align: center

   Setting the layout orientation to landscape

2. Change the paper size

   1.  Click :guilabel:`More settings`.

   2. Click :guilabel:`A4` in Paper size and select a paper size larger than A4, such as A3.

.. figure:: /images/ja/parameter_collection/parameter_collection_print_size.png
   :width: 400px
   :alt: Changing the paper size to A3
   :align: center

   Changing the paper size to A3

3. Change the margins

   1.  Click :guilabel:`More settings`.

   2. Click :guilabel:`Default` in Margins and select an option with smaller margins, such as None.

.. figure:: /images/ja/parameter_collection/parameter_collection_print_margin.png
   :width: 400px
   :alt: Changing the margins to None
   :align: center

   Changing the margins to None

4. Set the scale to custom and change the value

   1.  Click :guilabel:`More settings`.

   2. Click :guilabel:`Default` in Scale and select Custom.

   3. Then change the value to a number smaller than 100, such as 90.

.. figure:: /images/ja/parameter_collection/parameter_collection_print_magnification.png
   :width: 400px
   :alt: Setting the scale to custom and changing the value to 90
   :align: center

   Setting the scale to custom and changing the value to 90
