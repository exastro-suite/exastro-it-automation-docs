=================
Keycloak Console
=================

Introduction
============

| This document explains the Keycloak console for system management in Exastro Suite.

Keycloak Console Details
========================

| The system administrator uses this console to add new system administrators, change user passwords for each organization, change password policies and login methods, and so on.
| You can also check the audit logs recorded when users are changed or roles are added.

#. | Select the Keycloak console

   | Select :menuselection:`Keycloak console` from the menu to display the Keycloak console screen.

   .. figure:: /images/ja/manuals/platform/keycloak_console/keycloak_console_menu_v2-4.png
      :width: 200px
      :align: left
      :class: with-border-thin

#. |  Select a realm (organization)

   | Select the realm (organization) you want to configure and proceed with your work.

   .. figure:: /images/ja/manuals/platform/keycloak_console/keycloak_console_realm_list_v2-9.png
      :width: 600px
      :align: left
      :class: with-border-thin

   .. danger::

      | In principle, please do not change the settings.
      | Depending on the changes, the application may stop working properly.

   .. note::

      | For how to check various policies and logs, see the `Keycloak official documentation <https://www.keycloak.org/documentation.html>`_.

Adding a System Administrator
-----------------------------

#. | Add a system administrator

   | To add a system administrator, select `master` as the realm described above, select :menuselection:`Users` from the menu, and then click the :guilabel:`Add user` button to add a user (enter the information).


   .. figure:: /images/ja/manuals/platform/keycloak_console/keycloak_console_user_list_v2-9.png
      :width: 600px
      :align: left
      :class: with-border-thin

#. | Enter the system administrator's user information

   | Enter the new user's information in the user information form.

   .. figure:: /images/ja/manuals/platform/keycloak_console/keycloak_console_user_add_v2-9.png
      :width: 600px
      :align: left
      :class: with-border-thin

   .. list-table:: Item descriptions
      :widths: 40 200
      :header-rows: 1
      :align: left

      * - Item name
        - Description
      * - | Required user actions
        - | You can set what information is required at the next login.
          | For details on the available values, see the `Keycloak official documentation <https://www.keycloak.org/documentation.html>`_.
      * - | Email verified
        - | Select OFF.
          | \*Even if you select ON, it does not work unless the mail server settings are configured.
      * - | Select locale
        - | Select the language.
      * - | Username
        - | Enter the user name used for logging in.
      * - | Email
        - | Enter the email address of the user to add.
      * - | First name
        - | Enter the first name of the user to add.
      * - | Last name
        - | Enter the last name of the user to add.
      * - | Groups
        - | Not supported in the Exastro system, so do not specify it.


#. | Register the system administrator

   | After entering the required information, click the :guilabel:`Create` button to register the user.

   .. figure:: /images/ja/manuals/platform/keycloak_console/keycloak_console_user_add_ok_v2-9.png
      :width: 600px
      :align: left
      :class: with-border-thin

#. | Set the password of the added user

   | The password cannot be set when registering the user, so you must set it from the next screen after registration.
   | Select :menuselection:`Credentials` in the user details and set the password.
   | Enter the password from the :menuselection:`Set password` button, and then click the :guilabel:`Save` button to set the password.

   .. figure:: /images/ja/manuals/platform/keycloak_console/keycloak_console_user_add_password_v2-9.png
      :width: 600px
      :align: left
      :class: with-border-thin

   .. figure:: /images/ja/manuals/platform/keycloak_console/keycloak_console_user_add_password_set_v2-9.png
      :width: 400px
      :align: left
      :class: with-border-thin

   .. list-table:: Item descriptions
      :widths: 40 200
      :header-rows: 1
      :align: left

      * - Item name
        - Description
      * - | Password
        - | Enter the password used for logging in.
      * - | Password confirmation
        - | Enter the same content as the password you entered.
      * - | Temporary
        - | When set to On, the password change screen is displayed at the next login.
          | Normally, leave this set to On.

#. | Set the role of the added user

   | By assigning the required roles to the added user, the user can perform the same settings as a system administrator.
   | Select :menuselection:`Role mapping` in the user details and set the roles.
   | Select roles from the :menuselection:`Assign role` button, and then click the :guilabel:`Assign` button to assign them.

   .. figure:: /images/ja/manuals/platform/keycloak_console/keycloak_console_user_add_role_v2-9.png
      :width: 600px
      :align: left
      :class: with-border-thin

   .. figure:: /images/ja/manuals/platform/keycloak_console/keycloak_console_user_add_role_set_v2-9.png
      :width: 400px
      :align: left
      :class: with-border-thin


   | The added user can now work as a system administrator.

.. _access_token_lifespan_change:

Changing the Access Token Lifespan
----------------------------------

| If the message "Authentication failed." frequently appears when performing time-consuming operations such as uploading or downloading large files,
| changing the access token lifespan may resolve the issue.

#. | Select the client (the same value as the organization ID)

   | Select the target realm in `Select a realm (organization)` described above, and then select :menuselection:`Clients` from the menu.
   | The :menuselection:`Clients list` screen is displayed. From the Client ID column, select :guilabel:`the client with the same value as the organization ID`.

   .. figure:: /images/ja/manuals/platform/keycloak_console/keycloak_console_client_v2-9.png
      :width: 600px
      :align: left
      :class: with-border-thin

#. | Display the advanced settings (client)

   | The :menuselection:`Client details` screen is displayed. Select :menuselection:`Advanced`,
   | and then, on the right side of the Advanced screen, select Jump to section: Advanced settings.

   .. figure:: /images/ja/manuals/platform/keycloak_console/keycloak_console_client_advanced_v2-9.png
      :width: 600px
      :align: left
      :class: with-border-thin

#. | Change the access token lifespan

   | For the Access Token Lifespan item, change "Inherit from realm settings" to "Expires in" and enter the desired time.
   | Scroll down the screen and click the :guilabel:`Save` button to save the token lifespan change.

   .. figure:: /images/ja/manuals/platform/keycloak_console/keycloak_console_client_advanced_access_token_lifespan_v2-9.png
      :width: 600px
      :align: left
      :class: with-border-thin

   .. figure:: /images/ja/manuals/platform/keycloak_console/keycloak_console_client_advanced_access_token_lifespan_save_v2-9.png
      :width: 600px
      :align: left
      :class: with-border-thin

   .. note::
      | An access token is invalidated once the time specified in SSO Session Idle / SSO Session Max has passed, even if it is still within its lifespan.
      | If the access token lifespan needs to be longer than the default SSO session settings, SSO Session Idle (1 day) / SSO Session Max (1 day),
      | also change the SSO Session Idle / SSO Session Max time.


Changing SSO Session Idle / SSO Session Max
-------------------------------------------

#. | Display the Session Settings screen

   | Select the target realm in `Select a realm (organization)` described above, and then select :menuselection:`Realm settings` from the menu.
   | The :menuselection:`Realm settings` screen is displayed. Select :menuselection:`Sessions` to display the :menuselection:`Session Settings` screen.

   .. figure:: /images/ja/manuals/platform/keycloak_console/keycloak_console_realm_sessions_v2-9.png
      :width: 600px
      :align: left
      :class: with-border-thin

#. | Change the SSO session settings

   | Enter the desired time in the SSO Session Idle / SSO Session Max items.
   | Scroll down the screen and click the :guilabel:`Save` button to save the SSO session change.

   .. figure:: /images/ja/manuals/platform/keycloak_console/keycloak_console_realm_sessions_edit_v2-9.png
      :width: 600px
      :align: left
      :class: with-border-thin

   .. figure:: /images/ja/manuals/platform/keycloak_console/keycloak_console_realm_sessions_save_v2-9.png
      :width: 600px
      :align: left
      :class: with-border-thin
