=============================
Operation Deletion Management
=============================

Introduction
============

| This document describes Operation Deletion Management in ITA.

Overview of the Operation Deletion Feature
==========================================

| This feature configures deletion of data linked to the scheduled execution date of operations registered in :menuselection:`Basic Console --> Operation List`, based on the specified "Days until logical deletion" and "Days until physical deletion".
| When "Days until logical deletion" has passed, the data is discarded. When "Days until physical deletion" has passed, the data is deleted from the database, and the files linked to that data are also deleted.
| Operation deletion is executed once a day at 00:02.

Operation Deletion Menu and Screen Layout
=========================================

| This chapter describes the menu and screen layout of Operation Deletion Management.

Menu/Screen List
----------------

#. | The :menuselection:`Operation Deletion` menu
   | The menu list for :menuselection:`Operation Deletion` is described below.

.. list-table:: Operation Deletion Management Menu/Screen List
   :header-rows: 1
   :align: left

   * - No
     - Menu group
     - Menu/Screen
     - Description
   * - 1
     - Management Console
     - Operation delete list
     - | You can maintain (view/register/update/discard) the information used to delete data of operations whose retention period has expired.


.. figure:: /images/ja/operation_autoclean/operation_autoclean_list_filter.png
   :width: 5.22863in
   :height: 0.99251in
   :alt: Operation deletion screen

   Operation deletion screen

.. list-table:: Initial Setting Values
   :header-rows: 1
   :align: left

   * - Item No.
     - Days until logical deletion
     - Days until physical deletion
     - Menu group:Menu name
     - Data storage path
   * - 1
     - 3600
     - 7200
     - Ansible-Legacy:Target Host
     -
   * - 2
     - 3600
     - 7200
     - Ansible-Legacy:Substitution value list
     -
   * - 3
     - 3600
     - 7200
     - Ansible-Legacy:Execution list
     - /driver/ansible/legacy
   * - 4
     - 3600
     - 7200
     - Ansible-Pioneer:Target Host
     -
   * - 5
     - 3600
     - 7200
     - Ansible-Pioneer:Substitution value list
     -
   * - 6
     - 3600
     - 7200
     - Ansible-Pioneer:Execution list
     - /driver/ansible/pioneer
   * - 7
     - 3600
     - 7200
     - Ansible-LegacyRole:Target Host
     -
   * - 8
     - 3600
     - 7200
     - Ansible-LegacyRole:Substitution value list
     -
   * - 9
     - 3600
     - 7200
     - Ansible-LegacyRole:Execution list
     - /driver/ansible/legacy_role
   * - 10
     - 3600
     - 7200
     - Conductor:Conductor Instance List
     - /driver/conductor
   * - 11
     - 3600
     - 7200
     - Conductor:Conductor Node Instance List
     -
   * - 12
     - 3600
     - 7200
     - Terraform-Cloud/EP:Execution list
     - /driver/terraform_cloud_ep/execute

   * - 13
     - 3600
     - 7200
     - Terraform-Cloud/EP:Substitution value list
     -
   * - 14
     - 3600
     - 7200
     - Terraform-CLI:Execution list
     - /driver/terraform_cli/execute
   * - 15
     - 3600
     - 7200
     - Terraform-CLI:Substitution value list
     -
   * - 16
     - 3610
     - 7210
     - Basic Console:Operation List
     -
   * - 17
     - 3600
     - 7200
     - Rule:Evaluation Results
     -


.. figure:: /images/ja/operation_autoclean/operation_autoclean_list_edit.png
   :width: 5.22863in
   :height: 0.99251in
   :alt: Operation deletion edit screen

   Operation deletion edit screen


.. list-table:: Registration Screen Items
   :widths: 10 50 10 10 30
   :header-rows: 1
   :align: left

   * - Item
     - Description
     - Required
     - Input format
     - Constraints
   * - Days until logical deletion
     - Based on the machine date and time, if the scheduled execution date of an operation has exceeded the specified number of days, logical deletion (discard) is performed.
     - ○
     - Manual input
     - Numeric values only
   * - Days until physical deletion
     - Based on the machine date and time, if the scheduled execution date of an operation has exceeded the specified number of days, (1) the target records, including history, are physically deleted from the database, and (2) the files linked to the target records in the data storage path are deleted.
     - ○
     - Manual input
     - Numeric values only
   * - Menu group: Menu name
     - Menus registered under "Menu group" : "Menu name" in :menuselection:`Management Console --> Menu Management` are reflected.
     - ○
     - List selection
     - Menus that do not have operations can be selected, but they are not deletion targets.
   * - Data storage path
     - | If there are files managed in a data storage path, enter that path.
       | Enter a relative path under /storage/<<organization>>/<<workspace>>/.
       | exp)
       | Ansible Legacy
       | /driver/ansible/legacy
       | Ansible pioneer
       | /driver/ansible/pioneer
       |
       | The actual deletion target is /storage/<<organization>>/<<workspace>>/<<data storage path>>/<<unique item (ID, No, etc.)>>.
     -
     - Manual input
     -
   * - Notes
     - Free-form field. Can also be filled in when discarding or restoring a record.
     -
     - Manual input
     -
