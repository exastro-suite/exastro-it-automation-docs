#. | Log in to the Exastro system as a system administrator.

#. | From the menu, click :menuselection:`System Status Settings`.

   .. image:: /images/ja/manuals/platform/settings_running_state/settings_running_state_menu.png
      :width: 200px
      :align: left

#. | The current maintenance mode settings are displayed on the :menuselection:`System Status List` screen. Switch the maintenance mode setting you want to change, and click :guilabel:`Register`.

   .. figure:: /images/ja/manuals/platform/settings_running_state/settings_running_state_maintenancemode.png
      :width: 600px
      :align: left

   .. list-table::
      :widths: 40 200
      :header-rows: 1
      :align: left

      * - Item name
        - Description
      * - Stop server-side jobs
        - | When turned ON, server-side jobs are stopped.
      * - Read-only mode
        - | When turned ON, the system enters read-only mode and data writing is stopped.
          | While ON, log level changes are not applied.
