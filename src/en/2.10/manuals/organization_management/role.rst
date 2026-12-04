=====
Roles
=====

Introduction
============

| This document explains roles in the Exastro system.


What is a Role?
===============

| A role is a set of permissions to operate (create, update, delete) resources in the Exastro system, such as users and data within a workspace.
| The Exastro system has the following types of roles.

- | Organization roles
  | Roles that manage the organization. There are the following three.

.. list-table:: Organization roles
   :widths: 20 30
   :header-rows: 1
   :align: left

   * - **Role**
     - **Description**
   * - | Organization administrator
       | (_organization-manager)
     - Can add workspaces and manage users and roles.
   * - | User/role administrator
       | (_organization-user-role-manager)
     - Can manage users and roles.
   * - | User administrator
       | (_organization-user-manager)
     - Can manage users.


- | Workspace roles

.. list-table:: Workspace roles
   :widths: 20 30
   :header-rows: 1
   :align: left

   * - **Role**
     - **Description**
   * - | Workspace administrator
       | (_{Workspace ID}-admin)
     - Can manage the workspace.
   * - | For Ansible execution agent
       | (_{Workspace ID}-ansible-execution-agent)
     - | Has the permissions required for the Ansible execution agent to operate.
       | Linked to a :doc:`service account user<../../../manuals/organization_management/service_account_users>`.
   * - | For OASE agent
       | (_{Workspace ID}-oase-agent)
     - | Has the permissions required for the OASE agent to operate.
       | Linked to a :doc:`service account user<../../../manuals/organization_management/service_account_users>`.
   * - Custom role
     - | A role created by a user. You can specify the workspaces that can be used and the Exastro IT Automation menus that can be used.
       | (For how to configure the available Exastro IT Automation menus, see :ref:`here<management_console_introduction>`.)


Creating Roles and Linking Them to Users
========================================

| The following sections explain how to create a new role and link it to users.

#. | :ref:`role_workspace`
   | You can maintain workspace access permissions for each role.
#. | :ref:`role_user`
   | By granting each user the roles they are allowed to use, you can control each user's access to workspaces.

.. _role_workspace:

Adding a Role and Linking Workspaces
------------------------------------

#. | Log in to the Exastro system as a user linked to the organization administrator or the _${ws-id}-admin role.


#. | Click :menuselection:`Role management` in the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

   .. note:: | The :menuselection:`Role management` menu is displayed only when you are logged in as an organization administrator (a user with role management and role grant permissions) or a workspace administrator.

#. | The :menuselection:`Role list` screen is displayed. Click the :guilabel:`Create` button.

   .. figure:: /images/ja/manuals/platform/role/platform_role_create.png
      :width: 600px
      :align: left

#. | The :menuselection:`New role` screen is displayed. Enter the role information and click the :guilabel:`Register` button.

   .. figure:: /images/ja/manuals/platform/role/platform_role_register.png
      :width: 600px
      :align: left

   .. list-table:: New role registration
      :widths: 40 200
      :header-rows: 1
      :align: left

      * - Item name
        - Description
      * - Role name
        - | Enter the name to assign to the role.
      * - Role type
        - | Fixed to workspace.
      * - Description
        - | Enter a description of the role.
      * - Workspaces to use
        - | Specify the workspaces to use.

| A list of workspaces is displayed in :menuselection:`Workspaces to use`. Select the workspaces to link to the role.

.. figure:: /images/ja/manuals/platform/role/platform_role_workspace_used.png
   :width: 600px
   :align: left

.. note:: | When logged in as a workspace administrator, you can select only the workspaces for which the logged-in user is a workspace administrator.

.. _role_user:

Linking Users and Roles
-----------------------

#. | Log in to the Exastro system as a user linked to the organization administrator or the _${Workspace ID}-admin role.
#. | Click :menuselection:`Role management` in the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

   .. note:: | The :menuselection:`Role management` menu is displayed only when you are logged in as an organization administrator (a user with role management and role grant permissions) or a workspace administrator.

#. | The :menuselection:`Role list` screen is displayed. Select the role whose user links you want to change and click the :guilabel:`User` button.

   .. figure:: /images/ja/manuals/platform/role/platform_role_list.png
      :width: 600px
      :align: left

#. | The :menuselection:`Grant/revoke role` screen is displayed. Select the users whose link to the role you want to change and click the :guilabel:`Grant` button.

   .. figure:: /images/ja/manuals/platform/role/platform_role_grant.png
      :width: 600px
      :align: left

Editing a Role
--------------

| Edit a role by following the procedure below.

#. | Log in to the system as an organization administrator.
#. | Click :menuselection:`Role management` in the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

   .. note:: | The :menuselection:`Role management` menu is displayed only when you are logged in as an organization administrator (a user with role management and role grant permissions) or a workspace administrator.

#. | The :menuselection:`Role list` screen is displayed. Click the :guilabel:`Edit` button.

   .. figure:: /images/ja/manuals/platform/role/platform_role_list_edit.png
      :width: 600px
      :align: left

#. | The :menuselection:`Edit role` screen is displayed. Edit the role information and click the :guilabel:`Register` button.

   .. figure:: /images/ja/manuals/platform/role/platform_role_edit.png
      :width: 600px
      :align: left

   .. list-table:: Edit role
      :widths: 40 200
      :header-rows: 1
      :align: left

      * - Item name
        - Description
      * - Role name
        - | The role name cannot be changed.
      * - Role type
        - | Fixed to workspace.
      * - Description
        - | Enter a description of the role.
      * - Workspaces to use
        - | Specify the workspaces to use.

Deleting a Role
---------------

| Delete a role by following the procedure below.

#. | Log in to the Exastro system as an organization administrator.

#. | Click :menuselection:`Role management` in the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

   .. note:: | The :menuselection:`Role management` menu is displayed only when you are logged in as an organization administrator (a user with role management and role grant permissions) or a workspace administrator.

#. | The :menuselection:`Role list` screen is displayed. Click the :guilabel:`Delete` button.

   .. figure:: /images/ja/manuals/platform/role/platform_role_list_delete.png
      :width: 600px
      :align: left

#. | A confirmation message is displayed. Enter :kbd:`Organization ID/Role ID` and click :guilabel:`Yes, delete`.

   .. figure:: /images/ja/manuals/platform/role/platform_role_delete.png
      :width: 600px
      :align: left

   .. tip::
      | A deleted role cannot be restored.
