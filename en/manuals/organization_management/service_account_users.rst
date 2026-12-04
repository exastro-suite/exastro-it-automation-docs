=====================================
Service Account User Management
=====================================

Introduction
============

| This document explains the service account user management function in the Exastro system.

Purpose
=======

| Creates the users that the OASE Agent and Ansible Execution Agent use to access the Exastro system.
| This function also issues the refresh token, which is an installation parameter of the OASE Agent and Ansible Execution Agent.

.. _service_account_settings:

Configuring Service Account Users
=================================

| Service account users belong to a workspace and can be added, updated, and deleted by the workspace administrator.
| A service account user has a refresh token, and uses this refresh token to access the Exastro system.

.. tip::
   | A refresh token has an expiration date. (With the default settings, it expires one year after the refresh token is issued.)
   | Before it expires, reissue the refresh token with this function and then reconfigure the OASE Agent and Ansible Execution Agent.

.. warning::
   | The following service account is used when executing work with "Ansible Automation Platform (Cloud)" configured as the Ansible execution engine.

   - aap_service_account_user_<organization_id>_<workspace_id>

   | When work is executed, the system checks for this service account and creates it if it does not exist.
   | Deleting the service account or its refresh token affects work in progress, so be very careful when deleting them.

Registering a Service Account User
----------------------------------

| Register a service account user by following the procedure below.

#. | Log in to the Exastro system as a workspace administrator.

#. | Click :menuselection:`Service account management` in the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | The :menuselection:`Select workspace` screen is displayed. Select the workspace in which you want to register the service account user, or click :guilabel:`Service account user settings`.

   .. image:: /images/ja/manuals/platform/service_account_users/ワークスペース選択.png
      :width: 600px
      :align: left

   .. note:: | Only workspaces for which you have workspace administrator permissions are displayed.

#. | The :menuselection:`Service account user list` screen is displayed. Click :guilabel:`Create`.

   .. image:: /images/ja/manuals/platform/service_account_users/サービスアカウント一覧.png
      :width: 600px
      :align: left

#. | The :menuselection:`New service account user` screen is displayed. Enter the service account user information and click :guilabel:`Register`.

   .. figure:: /images/ja/manuals/platform/service_account_users/新規サービスアカウントユーザー.png
      :width: 600px
      :align: left

   .. list-table:: New service account user items
      :widths: 150 400
      :header-rows: 1
      :align: left

      * - Item name
        - Description
      * - Service account user name
        - | Specify the name of the service account user.
      * - Service account user type
        - | Select the type (purpose) of the service account user.
          | The roles required for the service account user are assigned according to the type selected here.
      * - Description
        - | Specify a description of the service account user.

#. | When the service account user is registered successfully, the refresh token is displayed.
   | This value is used as an installation parameter for the OASE Agent and Ansible Execution Agent, so store it separately.

   .. figure:: /images/ja/manuals/platform/service_account_users/トークン発行後モーダル.png
      :width: 600px
      :align: left


Reissuing the Refresh Token of a Service Account User
-----------------------------------------------------

| Reissue the refresh token of a service account user by following the procedure below.

#. | Log in to the Exastro system as a workspace administrator.

#. | Click :menuselection:`Service account management` in the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | The :menuselection:`Service account user list` screen is displayed. Click :guilabel:`Issue token` on the row of the service account user whose token you want to reissue.

   .. image:: /images/ja/manuals/platform/service_account_users/サービスアカウント一覧.png
      :width: 600px
      :align: left

#. | The :menuselection:`Issue service account token` screen is displayed. Click :guilabel:`Issue`.

   .. image:: /images/ja/manuals/platform/service_account_users/サービスアカウントユーザートークン発行.png
      :width: 600px
      :align: left

#. | When the refresh token is issued successfully, the refresh token is displayed.
   | This value is used as an installation parameter for the OASE Agent and Ansible Execution Agent, so store it separately.

   .. figure:: /images/ja/manuals/platform/service_account_users/トークン発行後モーダル.png
      :width: 600px
      :align: left


Deleting a Service Account User
-------------------------------

| If you want to delete a service account user that was in use, for example because the OASE Agent or Ansible Execution Agent has been retired, follow the procedure below.

#. | Log in to the Exastro system as a workspace administrator.

#. | Click :menuselection:`Service account management` in the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | The :menuselection:`Service account user list` screen is displayed. Click :guilabel:`Delete` on the row of the service account user you want to delete.

   .. image:: /images/ja/manuals/platform/service_account_users/サービスアカウント一覧.png
      :width: 600px
      :align: left

#. | A confirmation message is displayed. Enter the required input as instructed on the screen and click :guilabel:`Yes, delete`.

   .. image:: /images/ja/manuals/platform/service_account_users/サービスアカウント削除確認ダイアログ.png
      :width: 600px
      :align: left

   .. tip::
      | A deleted service account user cannot be restored.


Deleting the Refresh Token of a Service Account User
----------------------------------------------------

| If you want to make an issued refresh token unusable for any reason, delete the refresh token by following the procedure below.

.. tip::
   | Deleting a refresh token makes all refresh tokens already issued for that service account user unusable.

#. | Log in to the Exastro system as a workspace administrator.

#. | Click :menuselection:`Service account management` in the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | The :menuselection:`Service account user list` screen is displayed. Click :guilabel:`Issue token` on the row of the target service account user.

   .. image:: /images/ja/manuals/platform/service_account_users/サービスアカウント一覧.png
      :width: 600px
      :align: left

#. | The :menuselection:`Issue service account token` screen is displayed. Click :guilabel:`Delete`.

   .. image:: /images/ja/manuals/platform/service_account_users/サービスアカウントユーザートークン発行.png
      :width: 600px
      :align: left

#. | A confirmation message is displayed. Enter the required input as instructed on the screen and click :guilabel:`Yes, delete`.

   .. image:: /images/ja/manuals/platform/service_account_users/トークン削除確認ダイアログ.png
      :width: 600px
      :align: left

   .. tip::
      | A deleted refresh token cannot be restored.
