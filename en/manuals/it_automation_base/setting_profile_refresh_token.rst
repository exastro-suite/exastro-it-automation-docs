Issuing Tokens
--------------

This system uses access tokens when calling APIs. Issuing an access token requires the refresh token described here.

.. tip::
   | For API authentication, see :doc:`../../reference/index` - :doc:`../../reference/api/index` - :doc:`../../reference/api/operator/index` - :doc:`../../reference/api/operator/certification`, and :doc:`../../reference/api/system_manager/index` - :doc:`../../reference/api/system_manager/certification`.

#. | By selecting :menuselection:`Issue Token` from the menu displayed when you select the logged-in user's icon, you can issue tokens required for API execution and view a list of issued tokens.

   .. figure:: /images/ja/manuals/platform/login/setting_profile_token_v2-4.png
      :alt: Issue Token
      :width: 600px
      :align: left
      :class: with-border-thin

#. | When issuing a token for the first time, click the :guilabel:`Issue` button, enter the required information, and issue the token.

   | If you use two-factor authentication, you must enter the one-time password from the application you use for two-factor authentication.

   .. figure:: /images/ja/manuals/platform/login/setting_profile_token_create_v2-4.png
      :alt: Token list
      :width: 600px
      :align: left
      :class: with-border-thin

   .. figure:: /images/ja/manuals/platform/login/setting_profile_token_issue.png
      :alt: Issue Token
      :width: 600px
      :align: left

#. | An issued token cannot be displayed again, so be sure to save the token shown on the issue result screen.

   .. figure:: /images/ja/manuals/platform/login/setting_profile_token_issue_ok.png
      :alt: Token issued successfully
      :width: 600px
      :align: left

#. | You can check the expiration date of an issued token in the token list.

   .. figure:: /images/ja/manuals/platform/login/setting_profile_token_list_v2-4.png
      :alt: Token list expiration date
      :width: 600px
      :align: left
      :class: with-border-thin

#. | When an issued token is no longer needed, click the :guilabel:`Delete` button to delete the token.

   .. figure:: /images/ja/manuals/platform/login/setting_profile_token_list_delete_v2-4.png
      :alt: Token list (delete)
      :width: 600px
      :align: left
      :class: with-border-thin

   | At the deletion confirmation, if you really want to delete, enter :kbd:`yes` and click the :guilabel:`Yes, delete` button.

   .. figure:: /images/ja/manuals/platform/login/setting_profile_token_delete.png
      :alt: Delete token
      :width: 600px
      :align: left

   .. warning::

      |  When you delete a token, all tokens become invalid.
