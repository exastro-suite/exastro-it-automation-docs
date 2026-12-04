=====================
Main Menu (Dashboard)
=====================


Introduction
============
| This document describes the ITA main menu (Dashboard).

About the Main Menu
===================

| Widgets are displayed in the main menu.
| You can customize the contents and layout of the widgets individually.
| The customized Dashboard configuration is saved on the system for each user, so the customized settings are available even when you log in from a different environment.

1. | Screen layout

   | Widgets No. 1 to 5 are displayed by default.
   | Widgets No. 6 to 9 are not displayed by default. (You can add them by clicking :guilabel:`Edit Dashboard` -> :guilabel:`Add widget`.)

.. figure:: /images/ja/dashboard/dashboard_base.drawio.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Various widgets

   Various widgets


.. list-table:: Widget list (No. 1 to 9)
   :header-rows: 1
   :align: left

   * - No
     - Widget name
     - Description
     - Default
   * - 1
     - Menu group
     - | A panel for each menu group is displayed.
       | Click a panel to go to the main menu of the specified menu group.
       | Only the installed drivers are displayed.
       | The "Menu group" widget cannot be deleted.
     - Displayed
   * - 2
     - Movement
     - | The number of Movements registered in each orchestration is displayed as a pie chart.
       | Click the number in the "SUM" column or the chart to go to the "Movement list" menu of each driver.
     - Displayed
   * - 3
     - Work status
     - | The number of Conductor work items for each work status is displayed as a pie chart.
       | Click the number in the "CON" column to go to the "Conductor history" menu of the "Conductor" menu group.
     - Displayed
   * - 4
     - Work result
     - | The number of Conductor work items for each work result status is displayed as a pie chart.
       | Click the number in the "CON" column to go to the "Conductor history" menu of the "Conductor" menu group.
     - Displayed
   * - 5
     - Work history
     - | The daily results of the Conductor history are displayed as a bar chart.
       | Place the cursor on a bar and click it to display the details of the count.
       | Click the number in the "CON" column to go to the "Conductor history" menu of the "Conductor" menu group.
     - Displayed
   * - 6
     - Menu set
     - You can create a set of menu groups separately from the main menu.
     - Hidden
   * - 7
     - Link
     - You can create a list of links.
     - Hidden
   * - 8
     - Reserved work check
     - | Displays the list of Conductors whose status is "Not executed (reserved)".
       | You can check the instance ID, Conductor name, operation name, Time book, and the time remaining until the Time book.
       | Click an instance ID to go to the work check screen of the target.
     - Hidden
   * - 9
     - Image
     - You can paste an image.
     - Hidden

Editing and Operating the Dashboard
===================================

Editing the Dashboard
---------------------

| Click the :guilabel:`Edit Dashboard` button at the upper right of the screen to switch to the edit screen.

.. figure:: /images/ja/dashboard/dashboard_edit.drawio.png
   :width: 6.67391in
   :height: 3.20028in
   :alt: Edit Dashboard button

   Edit Dashboard button

| The following operations are available while editing.

- | Add widget
  | See ":ref:`add_widget`".
- | Edit or delete widget
  | See ":ref:`edit_widget`".
- | Apply edits
  | Use :guilabel:`Apply edits` to apply the changes made to the widgets.
- | Reset
  | Use :guilabel:`Reset` to reset the changes made to the widgets. This restores the initial state.
- | Cancel edits
  | Use :guilabel:`Cancel edits` to cancel the changes made to the widgets. This restores the state before the changes.

.. _add_widget:

Adding a Widget
^^^^^^^^^^^^^^^

#. | Select :guilabel:` Add widget` to display the widget selection.
   | Select the widget that you want to add and click :guilabel:`Apply` to add the selected widget.

   .. figure:: /images/ja/dashboard/dashboard_add_widget.gif
      :width: 6.67391in
      :height: 3.20028in
      :align: left
      :alt: Adding a widget

      Adding a widget

.. tip:: | About Blank
         | When you place the cursor above or below an existing widget, the :guilabel:`+Blank` button is displayed.
         | After you click :guilabel:`+Blank`, one row of Blank is added.
         | If no widget is placed in the row, click the Blank to delete that row of Blank.

         .. figure:: /images/ja/dashboard/dashboard_blank.gif
            :width: 6.67391in
            :height: 3.20028in
            :align: left
            :alt: Adding and deleting Blank

            Adding and deleting Blank

.. tip:: | About the menu set
         | You can move a panel from the "Menu group" widget to the "Menu set" widget by drag and drop.

         .. figure:: /images/ja/dashboard/dashboard_edit_menuset.gif
            :width: 6.67391in
            :height: 3.20028in
            :align: left
            :alt: Adding a menu set panel

            Adding a menu set panel

.. _edit_widget:

Editing and Deleting a Widget
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| You can edit or delete a widget by using the buttons displayed at the upper right of each widget.

- |  : Displays the widget edit settings. See below for the items that can be edited for each widget.
- |  : Deletes the widget.

.. figure:: /images/ja/dashboard/dashboard_widget_edit_del.gif
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Editing and deleting a widget

   Editing and deleting a widget

| The common widget settings and the settings specific to each widget are as follows.

.. tabs::
   .. tab:: Common settings

      | The basic settings common to all widgets are as follows.

      .. figure:: /images/ja/dashboard/dashboard_widget_setting_common.png
         :width: 3.67391in
         :height: 3.20028in
         :align: left
         :alt: Common widget settings

         Common widget settings

      .. list-table:: Basic widget settings
         :header-rows: 1
         :align: left

         * - No
           - Item name
           - Description
           - Input item
         * - 1
           - Name
           - Changes the name of the widget.
           - Manual input
         * - 2
           - Horizontal span
           - Changes the number of horizontally merged cells.
           - | Manual input
             | Select with the slider
         * - 3
           - Vertical span
           - Changes the number of vertically merged cells.
           - | Manual input
             | Select with the slider
         * - 4
           - Widget display
           - Changes whether the border and background are displayed or hidden.
           - | Select
             | - Display
             | - Do not display
         * - 5
           - Title bar
           - Changes whether the border and background are displayed or hidden.
           - | Select
             | - Display
             | - Do not display
         * - 6
           - Border and background
           - Changes whether the border and background are displayed or hidden.
           - | Select
             | - Display
             | - Do not display

   .. tab:: Menu group

      | The individual settings for the menu group are as follows.

      .. figure:: /images/ja/dashboard/dashboard_widget_setting_menugroup.png
         :width: 3.67391in
         :height: 3.20028in
         :align: left
         :alt: Widget-specific settings (Menu group)

         Widget-specific settings (Menu group)

      .. list-table:: Widget-specific settings (Menu group)
         :header-rows: 1
         :align: left

         * - No
           - Item name
           - Description
           - Input item
         * - 1
           - Items per row
           - Changes the number of items per row.
           - | Manual input
             | Select with the slider
         * - 2
           - Display format
           - Changes the display format.
           - | Select
             | - Icon
             | - List
         * - 3
           - Menu group name
           - Changes whether the menu group name is displayed or hidden.
           - | Select
             | - Display
             | - Do not display
         * - 4
           - Page navigation
           - Changes how page navigation is performed.
           - | Select
             | - Same tab
             | - New tab
             | - New window

   .. tab:: Movement registrations

      | The individual settings for the number of Movement registrations are as follows.

      .. figure:: /images/ja/dashboard/dashboard_widget_setting_movement.png
         :width: 3.67391in
         :height: 3.20028in
         :align: left
         :alt: Widget-specific settings (Movement registrations)

         Widget-specific settings (Movement registrations)

      .. list-table:: Widget-specific settings (Movement registrations)
         :header-rows: 1
         :align: left

         * - No
           - Item name
           - Description
           - Input item
         * - 1
           - Page navigation
           - Changes how page navigation is performed.
           - | Select
             | - Same tab
             | - New tab
             | - New window

   .. tab:: Conductor work status

      | The individual settings for the Conductor work status are as follows.

      .. figure:: /images/ja/dashboard/dashboard_widget_setting_conductor_status.png
         :width: 3.67391in
         :height: 3.20028in
         :align: left
         :alt: Widget-specific settings (Conductor work status)

         Widget-specific settings (Conductor work status)

      .. list-table:: Widget-specific settings (Conductor work status)
         :header-rows: 1
         :align: left

         * - No
           - Item name
           - Description
           - Input item
         * - 1
           - Page navigation
           - Changes how page navigation is performed.
           - | Select
             | - Same tab
             | - New tab
             | - New window

   .. tab:: Conductor work result

      | The individual settings for the Conductor work result are as follows.

      .. figure:: /images/ja/dashboard/dashboard_widget_setting_conductor_result.png
         :width: 3.67391in
         :height: 3.20028in
         :align: left
         :alt: Widget-specific settings (Conductor work result)

         Widget-specific settings (Conductor work result)

      .. list-table:: Widget-specific settings (Conductor work result)
         :header-rows: 1
         :align: left

         * - No
           - Item name
           - Description
           - Input item
         * - 1
           - Page navigation
           - Changes how page navigation is performed.
           - | Select
             | - Same tab
             | - New tab
             | - New window

   .. tab:: Conductor history

      | The individual settings for the Conductor history are as follows.

      .. figure:: /images/ja/dashboard/dashboard_widget_setting_conductor_history.png
         :width: 3.67391in
         :height: 3.20028in
         :align: left
         :alt: Widget-specific settings (Conductor history)

         Widget-specific settings (Conductor history)

      .. list-table:: Widget-specific settings (Conductor history)
         :header-rows: 1
         :align: left

         * - No
           - Item name
           - Description
           - Input item
         * - 1
           - Period
           - Changes the period.
           - | Manual input
             | Select with the slider
         * - 2
           - Page navigation
           - Changes how page navigation is performed.
           - | Select
             | - Same tab
             | - New tab
             | - New window

   .. tab:: Menu set

      | The individual settings for the menu set are as follows.

      .. figure:: /images/ja/dashboard/dashboard_widget_setting_menugroup.png
         :width: 3.67391in
         :height: 3.20028in
         :align: left
         :alt: Widget-specific settings (Menu set)

         Widget-specific settings (Menu set)

      .. list-table:: Widget-specific settings (Menu set)
         :header-rows: 1
         :align: left

         * - No
           - Item name
           - Description
           - Input item
         * - 1
           - Items per row
           - Changes the number of items per row.
           - | Manual input
             | Select with the slider
         * - 2
           - Display format
           - Changes the display format.
           - | Select
             | - Icon
             | - List
         * - 3
           - Menu group name
           - Changes whether the menu group name is displayed or hidden.
           - | Select
             | - Display
             | - Do not display
         * - 4
           - Page navigation
           - Changes how page navigation is performed.
           - | Select
             | - Same tab
             | - New tab
             | - New window

   .. tab:: Link list

      | The individual settings for the link list are as follows.

      .. figure:: /images/ja/dashboard/dashboard_widget_setting_link_list.png
         :width: 3.67391in
         :height: 3.20028in
         :align: left
         :alt: Widget-specific settings (Link list)

         Widget-specific settings (Link list)

      .. list-table:: Widget-specific settings (Link list)
         :header-rows: 1
         :align: left

         * - No
           - Item name
           - Description
           - Input item
         * - 1
           - Items per row
           - Changes the number of items per row.
           - | Manual input
             | Select with the slider
         * - 2
           - Page navigation
           - Changes how page navigation is performed.
           - | Select
             | - Same tab
             | - New tab
             | - New window
         * - 3
           - Items
           - | Sets the items.
             | Use :guilabel:`Add item` to add input fields.
             | You can change the display order and delete items.
           - | Manual input
             | - Name
             | - Link URL

   .. tab:: Conductor reserved work check

      | The individual settings for the Conductor reserved work check are as follows.

      .. figure:: /images/ja/dashboard/dashboard_widget_setting_conductor_reserve.png
         :width: 3.67391in
         :height: 3.20028in
         :align: left
         :alt: Widget-specific settings (Conductor reserved work check)

         Widget-specific settings (Conductor reserved work check)

      .. list-table:: Widget-specific settings (Conductor reserved work check)
         :header-rows: 1
         :align: left

         * - No
           - Item name
           - Description
           - Input item
         * - 1
           - Period
           - Changes the period.
           - | Manual input
             | Select with the slider
         * - 2
           - Page navigation
           - Changes how page navigation is performed.
           - | Select
             | - Same tab
             | - New tab
             | - New window

   .. tab:: Image

      | The individual settings for the image are as follows.

      .. figure:: /images/ja/dashboard/dashboard_widget_setting_image.png
         :width: 3.67391in
         :height: 3.20028in
         :align: left
         :alt: Widget-specific settings (Image)

         Widget-specific settings (Image)

      .. list-table:: Widget-specific settings (Image)
         :header-rows: 1
         :align: left

         * - No
           - Item name
           - Description
           - Input item
         * - 1
           - Image URL
           - Sets the image URL.
           - | Manual input
         * - 2
           - Link URL
           - Sets the link URL.
           - | Manual input
         * - 3
           - Page navigation
           - Changes how page navigation is performed.
           - | Select
             | - Same tab
             | - New tab
             | - New window
