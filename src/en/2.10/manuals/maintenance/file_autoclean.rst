=====================
File Deletion Feature
=====================

Introduction
============

| This document describes the File Deletion feature in ITA.

Overview of the File Deletion Feature
=====================================

| This feature checks the last modified date of files in the storage within a workspace, and deletes files and directories whose retention period has passed.
| The File Deletion feature of the service targets the directories of its own workspace.
| File deletion is executed once a day at 00:01.

File delete list Menu and Screen Layout
===============================================

| This chapter describes the menu and screen layout of the File Deletion feature.

Menu/Screen List
----------------

#. | The :menuselection:`File Deletion` menu
   | The menu list for :menuselection:`File Deletion` is described below.

.. list-table:: File delete list Menu/Screen List
   :header-rows: 1
   :align: left

   * - No
     - Menu group
     - Menu/Screen
     - Description
   * - 1
     - Management Console
     - File delete list
     - | Manages information used to delete data whose retention period has expired.


.. figure:: /images/ja/file_autoclean/file_delete_list_filter.png
   :alt: File deletion screen
   :width: 5.22863in
   :height: 0.99251in

   File deletion screen

.. list-table:: Initial Setting Values
   :header-rows: 1
   :align: left

   * - Item No.
     - Days until deletion
     - Target directory
     - Target file
     - Delete subdirectories
     - Notes
   * - 1
     - 1
     - /tmp/
     - \*
     - False
     - Temporary directory for Workspace
   * - 2
     - 1
     - /tmp/driver/ansible/
     - \*
     - True
     - Temporary directory for Ansible
   * - 3
     - 1
     - /driver/ansible/git_repositories/
     - \*
     - True
     - Temporary directory for Ansible(Git)
   * - 4
     - 1
     - /tmp/driver/cicd/
     - \*
     - True
     - Temporary directory for CI/CD for IaC
   * - 5
     - 1
     - /tmp/driver/conductor/
     - \*
     - True
     - Temporary directory for Conductor
   * - 6
     - 1
     - /tmp/driver/terraform_cli/
     - \*
     - True
     - Temporary directory for Terraform-CLI
   * - 7
     - 1
     - /tmp/driver/terraform_cloud_ep/
     - \*
     - True
     - Temporary directory for Terraform-Cloud/EP
   * - 8
     - 1
     - /tmp/bulk_excel/import/import/
     - \*
     - True
     - Temporary directory for Export/Import
   * - 9
     - 1
     - /tmp/bulk_excel/import/upload/
     - \*
     - True
     - Temporary directory for Export/Import


.. figure:: /images/ja/file_autoclean/file_delete_list_edit.png
   :alt: File deletion registration screen
   :width: 5.22863in
   :height: 0.99251in

   File deletion registration screen


.. list-table:: Registration Screen Items
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Required
     - | Input format
     - | Constraints
   * - Days until deletion
     - | If the timestamp of the target file has exceeded the specified number of days, the file is deleted.
       | Only numeric values can be entered.
     - ○
     - Manual input
     -
   * - Target directory
     - | Sets the directory in which the files to be deleted are stored.
       | For paths under :file:`/storage/<<organization>>/<<workspace>>/`,
       | specify the path following :file:`/storage/<<organization>>/<<workspace>>`.
     - ○
     - Manual input
     - Maximum length 1024 bytes
   * - Target file
     - | Specifies the file name of the files to be deleted.
       | Wildcards can be used.
     - ○
     - Manual input
     -
   * - Delete subdirectories
     - | Sets whether to also delete directories directly under the target directory.
       | If "True", the name and last modified date of each directory directly under the target directory are checked, and the directory is deleted if it is a deletion target.
     - ○
     - List selection
     -
