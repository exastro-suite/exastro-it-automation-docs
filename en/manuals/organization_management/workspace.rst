=========
Workspace
=========

Introduction
============

| This document explains workspaces in the Exastro system.


What is a Workspace?
====================

| A workspace is a work area for centrally managing system configuration information and design information for automation tasks.
| It provides a mechanism for centrally managing the information needed to configure, manage, and maintain a system, such as the past, present, and future settings of a system, configuration files, and the IaC of automation software.

.. figure:: /images/ja/diagram/overview_of_the_workspace.png
    :alt: Workspace overview diagram

Creating a Workspace
====================

| To use the features of Exastro IT Automation, you must create a workspace.
| Workspaces are usually created for each environment of the system to be automated, such as production, staging, and development environments.

Procedure for Creating a Workspace
----------------------------------

| Create a workspace by following the procedure below.

#. | Log in as the organization administrator to the organization created in :doc:`../platform_management/organization`.

#. | Click :menuselection:`Workspace management` in the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | The :menuselection:`Workspace list` screen is displayed. Click :guilabel:`Create`.

   .. figure:: /images/ja/manuals/platform/workspace/ワークスペース一覧.png
      :width: 600px
      :align: left

   .. warning::
      | :guilabel:`Create` is not displayed when you are logged in as anyone other than the organization administrator.

#. | The :menuselection:`New workspace` screen is displayed. Enter the workspace information and click :guilabel:`Register`.

   .. figure:: /images/ja/manuals/platform/workspace/新規ワークスペース作成画面.png
      :width: 600px
      :align: left

   .. list-table:: New workspace registration
      :widths: 40 200
      :header-rows: 1
      :align: left

      * - Item name
        - Description
      * - Workspace ID
        - | Specify a unique ID to assign to the workspace.
          | The ID specified here is used for integration between systems.
      * - Workspace name
        - | Specify the name to assign to the workspace.
      * - Environment list
        - | Enter the list of environments to create, such as production, staging, and development.
          | These environments can be assigned to operations.
      * - Description
        - | Enter a description of the workspace.

   .. note::
      | The creator of the workspace (the organization administrator) can access the workspace automatically, without configuring roles afterward.
      | For how to log in for the first time, see :doc:`../it_automation_base/general`.

Editing a Workspace
-------------------

| Edit a workspace by following the procedure below.

#. | Log in to the Exastro system as an organization administrator.

#. | Click :menuselection:`Workspace management` in the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left


#. | The :menuselection:`Workspace list` screen is displayed. Click :guilabel:`Edit`.

   .. figure:: /images/ja/manuals/platform/workspace/ワークスペース一覧画面_edit.png
      :width: 600px
      :align: left

   .. warning::
      | :guilabel:`Edit` is not displayed when you are logged in as a workspace administrator.

#. | The :menuselection:`Edit workspace` screen is displayed. Edit the workspace information and click :guilabel:`Register`.

   .. figure:: /images/ja/manuals/platform/workspace/ワークスペース編集画面.png
      :width: 600px
      :align: left

   .. list-table:: Edit workspace
      :widths: 40 200
      :header-rows: 1
      :align: left

      * - Item name
        - Description
      * - Workspace ID
        - | The workspace ID cannot be changed.
      * - Workspace name
        - | Specify the name to assign to the workspace.
      * - Environment list
        - | Enter the list of environments to create, such as production, staging, and development.
          | These environments can be assigned to operations.
      * - Description
        - | Enter a description of the workspace.


Deleting a Workspace
--------------------

| Delete a workspace by following the procedure below.

#. | Log in to the Exastro system as an organization administrator.

#. | Click :menuselection:`Workspace management` in the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | The :menuselection:`Workspace list` screen is displayed. Click :guilabel:`Delete`.

   .. figure:: /images/ja/manuals/platform/workspace/ワークスペース一覧画面_delete.png
      :width: 600px
      :align: left

   .. warning::
      | :guilabel:`Edit` is not displayed when you are logged in as a workspace administrator.

#. | A confirmation message is displayed. Enter :kbd:`Organization ID/Workspace ID` and click :guilabel:`Yes, delete`.

   .. figure:: /images/ja/manuals/platform/workspace/ワークスペース削除実行確認画面.png
      :width: 600px
      :align: left

   .. tip::
      | A deleted workspace cannot be restored.

