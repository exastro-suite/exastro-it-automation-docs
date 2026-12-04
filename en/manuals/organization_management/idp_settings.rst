============
IdP Settings
============


Introduction
============

| This document describes the procedure for using an identity provider (hereinafter, IdP) in the Exastro Suite.
| To use an IdP, the Organization administrator must configure each authentication service to be used.
| This description uses Microsoft EntraID as an example.

Requirements
============

System requirements
^^^^^^^^^^^^^^^^^^^

| The application versions of the Exastro system are as follows.


.. list-table::
   :widths: 20 15
   :header-rows: 1
   :align: left

   * - | Application
     - | Version
   * - | Exastro IT Automation
     - | 2.4.0 or later
   * - | Exastro Platform
     - | 1.8.1 or later

| When installing with Helm, Helm charts version 1.4.4 or later is required.

Authentication service information
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Obtain the information of the authentication service to be used in advance.
| Example) For Microsoft EntraID, the settings can be configured with the following information.

- | Metadata of the remote IdP discovery descriptor
- | Client ID
- | Client secret

How to configure the IdP
========================

Registering an identity provider setting
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. | Log in to the Exastro system as an Organization administrator.

#. | Click :menuselection:`Identity Providers` from the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

   .. note:: | If this feature is not available, :menuselection:`Identity Providers` is not displayed in the menu.

#. | Click :menuselection:`OpenID Connect v1.0` in the panel.

   .. figure:: /images/ja/manuals/platform/idp_settings/idp_settings_select_provider_v2-9.png
      :width: 600px
      :align: left

   .. note:: | This description covers the settings when using OpenID Connect v1.0.
      | The panel to select differs depending on the type you register and the settings.

#. | Enter the information you prepared in advance, enter or select the alias, display name, and client authentication, and click the :guilabel:`Add` button.

   .. figure:: /images/ja/manuals/platform/idp_settings/idp_settings_regist_provider_v2-9.png
      :width: 600px
      :align: left

#. | The various settings are populated from the metadata, so click the :guilabel:`Save` button.

   .. figure:: /images/ja/manuals/platform/idp_settings/idp_settings_save_provider_v2-9.png
      :width: 600px
      :align: left


Identity provider setting list
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. | Log in to the Exastro system as an Organization administrator.

#. | Click :menuselection:`Identity Providers` from the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | If there are registered settings, they are displayed in a list.

   .. figure:: /images/ja/manuals/platform/idp_settings/idp_settings_providers_list_v2-9.png
      :width: 600px
      :align: left

Adding an identity provider setting
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. | Log in to the Exastro system as an Organization administrator.

#. | Click :menuselection:`Identity Providers` from the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. |  Click :guilabel:`Add provider`, select the relevant service, and add it.

   .. figure:: /images/ja/manuals/platform/idp_settings/idp_settings_add_provider_v2-9.png
      :width: 600px
      :align: left

   .. figure:: /images/ja/manuals/platform/idp_settings/idp_settings_select_add_provider_v2-9.png
      :width: 600px
      :align: left

Editing an identity provider setting
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. | Log in to the Exastro system as an Organization administrator.

#. | Click :menuselection:`Identity Providers` from the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | Select the provider to edit from the list and edit it.

   .. figure:: /images/ja/manuals/platform/idp_settings/idp_settings_select_edit_provider_v2-9.png
      :width: 600px
      :align: left

Deleting an identity provider setting
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. | Log in to the Exastro system as an Organization administrator.

#. | Click :menuselection:`Identity Providers` from the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | In the list, click :guilabel:`...` for the setting to delete, and click the :guilabel:`Delete` button that appears.

   .. figure:: /images/ja/manuals/platform/idp_settings/idp_settings_select_delete_provider_v2-9.png
      :width: 600px
      :align: left

#. | Click the :guilabel:`Delete` button in the confirmation message that appears.

   .. figure:: /images/ja/manuals/platform/idp_settings/idp_settings_delete_provider_v2-9.png
      :width: 600px
      :align: left

Login
=====

#. | After completing the settings above, the display name you set appears on the login screen.

   .. figure:: /images/ja/manuals/platform/idp_settings/idp_settings_login.png
      :width: 600px
      :align: left

#. | Click the display name you set and log in.

   .. note:: | The first time you log in, you must enter your profile information.
      | Any information missing from the linked source must be entered at that time.
