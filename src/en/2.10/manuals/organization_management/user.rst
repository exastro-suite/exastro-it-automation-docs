=====
Users
=====

Introduction
============

| This document explains users in the Exastro system.


Registering Users
=================
| You can register the users who use the Exastro system.
| Users are distinguished by their role according to the roles granted to them.
| For details on the roles that can be assigned to users, see :doc:`../organization_management/role`.

Creating a User
---------------

| Create a user by following the procedure below.

#. | Log in to the Exastro system as an organization administrator.

#. | Click :menuselection:`User list` in the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | The :menuselection:`User list` screen is displayed. Click :guilabel:`Create`.

   .. figure:: /images/ja/manuals/platform/user/ユーザー一覧画面.png
      :width: 600px
      :align: left

   .. note:: | When you are logged in as a user who is not linked to a role with user management permissions, :menuselection:`User management` is not displayed in the menu.
      | The following three roles have user management permissions.
      | _orgnization-manager, _orgnization-user-manager, _orgnization-user-role-manager

#. | The :menuselection:`New user` screen is displayed. Enter the user information and click :guilabel:`Register`.

   .. figure:: /images/ja/manuals/platform/user/新規ユーザー作成画面.png
      :width: 600px
      :align: left

   .. list-table:: New user registration
      :widths: 40 200
      :header-rows: 1
      :align: left

      * - Item name
        - Description
      * - User ID
        - | A unique ID to assign to the user is assigned automatically.
      * - User name
        - | Enter the user name used for logging in.
      * - Password
        - | Set the password used to log in to the account.
          | When set to ON, the password change screen is displayed at the next login.
          | Normally, leave this set to ON.
      * - email
        - | Enter the email address of the user to add.
      * - First name
        - | Enter the first name of the user to add.
      * - Last name
        - | Enter the last name of the user to add.
      * - Enabled
        - | Select whether the user to add is enabled or disabled.
      * - Affiliation
        - | Enter the affiliation of the user to add.
      * - Description
        - | Enter a description of the user.

Editing a User
--------------

| Edit a user by following the procedure below.

#. | Log in to the Exastro system as an organization administrator.

#. | Click :menuselection:`User list` in the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | The :menuselection:`User list` screen is displayed. Click :guilabel:`Edit`.

   .. figure:: /images/ja/manuals/platform/user/ユーザー一覧画面_edit.png
      :width: 600px
      :align: left

#. | The :menuselection:`Edit user` screen is displayed. Edit the user information and click :guilabel:`Register`.

   .. figure:: /images/ja/manuals/platform/user/ユーザー編集画面.png
      :width: 600px
      :align: left

   .. list-table:: Edit user
      :widths: 40 200
      :header-rows: 1
      :align: left

      * - Item name
        - Description
      * - User ID
        - | The user ID cannot be changed.
      * - User name
        - | The user name cannot be changed.
      * - Password
        - | Set the password used to log in to the account.
          | When set to ON, the password change screen is displayed at the next login.
          | Normally, leave this set to ON.
      * - email
        - | Enter the email address of the user to add.
      * - First name
        - | Enter the first name of the user to add.
      * - Last name
        - | Enter the last name of the user to add.
      * - Enabled
        - | Select whether the user to add is enabled or disabled.
      * - Affiliation
        - | Enter the affiliation of the user to add.
      * - Description
        - | Enter a description of the user.

Deleting a User
---------------

| Delete a user by following the procedure below.

#. | Log in to the Exastro system as an organization administrator.

#. | Click :menuselection:`User list` in the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | The :menuselection:`User list` screen is displayed. Click :guilabel:`Delete`.

   .. figure:: /images/ja/manuals/platform/user/ユーザー一覧画面_delete.png
      :width: 600px
      :align: left

#. | A confirmation message is displayed. Enter :kbd:`Organization ID/User name` and click :guilabel:`Yes, delete`.

   .. figure:: /images/ja/manuals/platform/user/ユーザー削除実行確認画面.png
      :width: 600px
      :align: left

   .. tip::
      | A deleted user cannot be restored.
      | The organization administrator cannot be deleted.

Bulk Registration and Deletion of Users
---------------------------------------

| You can download users in bulk in Excel format.
| You can also register and delete users in bulk using a file in the same format.

#. | Log in to the Exastro system as an organization administrator.

#. | Click :menuselection:`Bulk user registration/deletion` in the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | The :menuselection:`Bulk user registration/deletion` screen is displayed. Download the file that suits your purpose.

   - | To update or delete registered information, click :guilabel:`Download all` and download the file.
   - | To register new users, click :guilabel:`Download for new registration` and download the file.

   .. figure:: /images/ja/manuals/platform/user/ユーザー一括登録・削除画面.png
      :width: 600px
      :align: left

#. | Edit the downloaded file and save it.

   - | For what to edit, refer to the notes at the top of the downloaded file.

   .. warning::
      | When registering or updating, if the file contains a user whose "Execution process type" is set to "Delete", the registration/update is not executed.
      | When deleting, if the file contains a user whose "Execution process type" is set to "Register/Update", the deletion is not executed.

#. | Click :guilabel:`Bulk register from file` or :guilabel:`Bulk delete from file`, select the target file, and click :guilabel:`OK` in the confirmation message that appears.

   .. figure:: /images/ja/manuals/platform/user/ユーザー一括登録・削除画面_confirm.png
      :width: 600px
      :align: left

#. | The :menuselection:`Bulk processing results` screen is displayed, where you can view the results of the bulk registration/deletion.

   - | You can refresh the display with the :guilabel:`Refresh` button, and check information about errors in bulk registration/deletion with the :guilabel:`Download` button.

   .. figure:: /images/ja/manuals/platform/user/ユーザー一括登録・削除画面_results.png
      :width: 600px
      :align: left

   | The items on the bulk processing results screen are as follows.

   .. list-table::
      :widths: 50 100
      :header-rows: 1
      :align: left

      * - Item name
        - Description
      * - Error processing result
        - | When processing results in an error, you can download the processing result file.
          | The processing result file contains information about the items that caused errors.
      * - Execution date/time
        - The date and time the bulk registration/deletion was performed
      * - Execution type
        - | Bulk register from file / Bulk delete from file
      * - Status
        - | The following statuses exist.
          | - NotExecuted
          | - Executing
          | - Completion
          | - Failed
      * - Target count
        - The number of users targeted by the bulk registration/deletion
      * - Success count
        - The number of users for which the bulk registration/deletion succeeded
      * - Error count
        - The number of users for which the bulk registration/deletion resulted in an error
      * - Processing result message
        - When processing results in an error, an error message is displayed.
      * - User
        - The user who performed the processing
