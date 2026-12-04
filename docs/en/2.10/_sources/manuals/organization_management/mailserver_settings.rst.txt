============================
Mail Sending Server Settings
============================


Introduction
============

| This document describes the mail sending server settings in the Exastro Suite.

.. _email_sending_server_settings:

Configuring the mail sending server
===================================

| To receive notifications for each event used in IT Automation and OASE by e-mail, you must configure an outgoing mail server.

Registering the mail sending server
-----------------------------------

| Register the mail sending server with the following procedure.

#. | Log in to the Exastro system as an Organization administrator.

#. | Click :menuselection:`Mail Server Settings` from the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | The :menuselection:`Mail Server Settings` screen is displayed. Enter the mail sending server information and click :guilabel:`Register`.
   | As a result, a :guilabel:`Forgot password?` button is displayed on the login screen.

   .. figure:: /images/ja/manuals/platform/mailserver_settings/メール送信サーバ設定.png
      :width: 600px
      :align: left

   .. list-table:: Mail sending server settings registration
      :widths: 40 200
      :header-rows: 1
      :align: left

      * - Item name
        - Description
      * - SMTP server host
        - | Specify the host of the SMTP server.
      * - Encryption method
        - | Specify the encryption method.
      * - SMTP server port
        - | Specify the port used for SMTP.
      * - Authentication
        - | Select this when performing user authentication against the SMTP server.
      * - Authentication user
        - | Enter the authentication user ID of the SMTP server.
      * - Authentication password
        - | Enter the authentication password of the SMTP server.
      * - Sender e-mail address (From)
        - | Enter the sender e-mail address.
      * - Sender display name
        - | Enter the name displayed as the sender.
      * - Reply-to e-mail address (Reply-to)
        - | Enter the reply-to e-mail address.
      * - Reply-to display name
        - | Enter the name displayed as the reply-to.
      * - Envelope sender e-mail address (Envelope-From)
        - | Enter the envelope sender e-mail address.

Deleting the mail sending server
--------------------------------

| Delete the mail sending server settings with the following procedure.

#. | Log in to the Exastro system as an Organization administrator.

#. | Click :menuselection:`Mail Server Settings` from the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | The :menuselection:`Mail Server Settings` screen is displayed. Click :guilabel:`Delete settings`.

   .. figure:: /images/ja/manuals/platform/mailserver_settings/メール送信サーバ設定_delete.png
      :width: 600px
      :align: left

#. | A confirmation message is displayed. Enter :kbd:`delete` and click :guilabel:`Yes, delete`.
   | As a result, the :guilabel:`Forgot password?` button that was on the login screen is no longer displayed.

   .. figure:: /images/ja/manuals/platform/mailserver_settings/メール送信サーバ設定削除実行確認画面.png
      :width: 600px
      :align: left

   .. tip::
      | Mail sending server settings that have been deleted cannot be restored.
