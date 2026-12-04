=========================
Physical Deletion of Data
=========================

Purpose
=======
| Deleting data that is no longer needed reduces resource usage and improves performance.
| Depending on the resource to be deleted, you can also strengthen security through complete deletion of confidential information.

Prerequisites
=============
| The users who can delete data are users with the role whose menu link, set in :menuselection:`Management Console-->Role-Menu link list`, is :program:`Maintenance + Deletable`.
| In addition, for the menu to be deleted, you must set the deletion permission flag to :program:`Enabled (True)` in :menuselection:`Basic Console-->Menu-Table link list`.
| :menuselection:`Basic Console-->Menu-Table link list` is hidden (treated as discarded data) in the initial state, so you must :program:`restore` it and change it to :program:`Maintainable`.

Overview
========
| Physical deletion of data in Exastro IT Automation means physically deleting data from the database and deleting files.
| Deleted data and files cannot be restored.

.. danger::
   | Physical deletion carries the risk that data cannot be recovered, so it must be considered carefully.
   | Note that deleting data that exists in the system in its initial state may cause the system to stop operating normally.

Details
=======

Restoring and Configuring the Menu "Basic Console: Menu-Table link list"
-------------------------------------------------------------------------------

| To physically delete data of a menu, you must be able to use the menu :menuselection:`Basic Console-->Menu-Table link list`.
| In the initial state, the menu :menuselection:`Basic Console-->Menu-Table link list` is not displayed, and the information of the target menu cannot be deleted.
| To make the menu :menuselection:`Basic Console-->Menu-Table link list` available, you must change its state using the following procedure.
| If it is already restored and its link is already in the :program:`Maintainable` state, no configuration is required.

#. | Restoring the menu :menuselection:`Menu-Table link list`

   | Restore the menu :menuselection:`Menu-Table link list` using the following procedure.
   |
   | In the filter, narrow down by Discard: Discarded only, and Menu: :program:`Basic Console:Menu-Table link list`.
   | Select the displayed record, and then perform :guilabel:`Edit` ⇒ :guilabel:`Restore` ⇒ :guilabel:`Confirm Edit` ⇒ :guilabel:`Apply Edit`.

   .. figure:: /images/ja/manuals/it-automation/physical_deletion/filter_menu_table.png
      :alt: Restoring the menu "Basic Console: Menu-Table link list"
      :width: 600px
      :align: left
      :class: with-border-thin

#. | Setting the link of the menu :menuselection:`Menu-Table link list` to :program:`Maintainable`

   | In the filter, narrow down by :program:`Menu: Basic Console:Menu-Table link list`.
   | Select the displayed record, and then perform :guilabel:`Edit` ⇒ select :program:`Maintainable` for the link ⇒ :guilabel:`Apply Edit`.

   .. figure:: /images/ja/manuals/it-automation/physical_deletion/menu_table_link_update.png
      :alt: Setting the link of the menu "Basic Console: Menu-Table link list" to "Maintainable"
      :width: 600px
      :align: left
      :class: with-border-thin

Configuring the Link of the Target Menu
---------------------------------------

| Next, you must change the role of the menu that contains the information you want to delete.
| If the link is already :program:`Maintenance + Deletable`, no configuration is required.


#. | Setting the link of the target menu to :program:`Maintenance + Deletable`

   | In the filter, narrow down by Menu: the target menu.
   | Select the displayed record, then perform Edit ⇒ select :program:`Maintenance + Deletable` for the link ⇒ Apply Edit.

   .. figure:: /images/ja/manuals/it-automation/physical_deletion/user_menu_update.png
      :alt: Setting the link of the menu "Basic Console: Menu-Table link list" to "Maintainable"
      :width: 600px
      :align: left
      :class: with-border-thin

.. note::
   | For some menus, you can set :program:`Maintenance + Deletable` for the link, but there are menus that cannot be deleted and menus that make the system stop working if deleted.
   | For menus whose deletion is not recommended, check the following.

Menus Whose Deletion Is Not Recommended
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.. list-table:: Menus Whose Deletion Is Not Recommended
   :widths: 10 20 15
   :header-rows: 1
   :align: left
   :class: filter-table

   * - | UUID
     - | Menu
     - | Notes
   * - | 110103
     - | Event:Event Flow
     - | Cannot be deleted
   * - | 110104
     - | Event:Event History
     - | Cannot be deleted
   * - | 110104-001
     - | Event:Event History
     - | Cannot be deleted
   * - | 20208
     - | Ansible-Legacy:Execution
     - | Cannot be deleted
   * - | 20208-001
     - | Ansible-Legacy:Execution
     - | Cannot be deleted
   * - | 20209
     - | Ansible-Legacy:Check operation status
     - | Cannot be deleted
   * - | 20310
     - | Ansible-Pioneer:Execution
     - | Cannot be deleted
   * - | 20310-001
     - | Ansible-Pioneer:Execution
     - | Cannot be deleted
   * - | 20311
     - | Ansible-Pioneer:Check operation status
     - | Cannot be deleted
   * - | 20410
     - | Ansible-LegacyRole:Execution
     - | Cannot be deleted
   * - | 20410-001
     - | Ansible-LegacyRole:Execution
     - | Cannot be deleted
   * - | 20411
     - | Ansible-LegacyRole:Check operation status
     - | Cannot be deleted
   * - | 30101
     - | Conductor:Conductor Interface Information
     - | Deleting all records causes errors in Conductor class edit/execute
   * - | 30104
     - | Conductor:Conductor class edit/execute
     - | Cannot be deleted
   * - | 30106
     - | Conductor:Conductor confirmation
     - | Cannot be deleted
   * - | 50101
     - | Parameter sheet create:Parameter sheet definition and creation
     - | Cannot be deleted
   * - | 50501
     - | Parameter Collection:Parameter Collection
     - | Cannot be deleted
   * - | 60101
     - | Export/Import:Menu Export
     - | Cannot be deleted
   * - | 60102
     - | Export/Import:Menu Import
     - | Cannot be deleted
   * - | 60104
     - | Export/Import:Bulk Excel Export
     - | Cannot be deleted
   * - | 60105
     - | Export/Import:Bulk Excel Import
     - | Cannot be deleted
   * - | 80113
     - | Terraform-Cloud/EP:Execution
     - | Cannot be deleted
   * - | 80115
     - | Terraform-Cloud/EP:Check operation status
     - | Cannot be deleted
   * - | 90108
     - | Terraform-CLI:Execution
     - | Cannot be deleted
   * - | 90110
     - | Terraform-CLI:Check operation status
     - | Cannot be deleted
   * - | [ID assigned by the system]
     - | [Custom menu group]
     - | Cannot be deleted

Enabling the Deletion Permission Flag of the Target Menu
--------------------------------------------------------

| Next, you must enable the deletion permission flag of the menu that contains the information you want to delete.
| The deletion permission flag is enabled from the menu :menuselection:`Basic Console-->Menu-Table link list`.
| If the deletion permission flag is already enabled, no configuration is required.

#. | Enabling the deletion permission flag of the target menu

   | In the filter, narrow down by Menu: the target menu.
   | Select the displayed record, then perform Edit ⇒ select :program:`True` for the deletion permission flag ⇒ Apply Edit.

   .. figure:: /images/ja/manuals/it-automation/physical_deletion/menu_table_link_list_update.png
      :alt: Enabling the deletion permission flag of the target menu
      :width: 600px
      :align: left
      :class: with-border-thin

Deleting Information
--------------------

| With the settings described above, you can delete the target information.
| To delete the information, select the target menu, and from the list shown by the filter or by default, select the information to be deleted and delete it.
| If the :guilabel:`Delete` button is not displayed, check the settings again.

Selecting the Target Information
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| To narrow down information in the target menu, use the filter. (Some menus do not have a filter.)
| Select the displayed record and click the :guilabel:`Delete` button to display the deletion target confirmation.

.. figure:: /images/ja/manuals/it-automation/physical_deletion/delete_target_select.png
   :alt: Selecting the target information
   :width: 600px
   :align: left
   :class: with-border-thin


Confirming the Deletion Target
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| The selected information to be deleted is displayed.
| If there is no problem with the target, click the :guilabel:`Delete` button.
| After you click it, a deletion execution confirmation is displayed.
| In the deletion execution confirmation, enter :kbd:`delete` to delete the selected information.

.. figure:: /images/ja/manuals/it-automation/physical_deletion/delete_target_confirm.png
   :alt: Confirming the deletion target
   :width: 600px
   :align: left
   :class: with-border-thin

.. figure:: /images/ja/manuals/it-automation/physical_deletion/delete_execute_confirm.png
   :alt: Deletion execution confirmation
   :width: 600px
   :align: left
   :class: with-border-thin

.. note::
   | If files are stored in cloud storage, deletion may take time.
   | Even if an error occurs due to a timeout, the actual deletion process may still be continuing, so refresh the screen using the filter and wait until the target disappears.

.. danger::
   | Physically deleted data and files cannot be recovered.
   | In addition, if there is history, all content including the history is deleted.



