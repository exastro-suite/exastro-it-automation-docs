===============
Password Policy
===============

Introduction
============

| This document describes the password policy feature in the Exastro system.

Purpose
=======

| The Organization administrator configures this to raise password strength to a certain level and reduce the risk of unauthorized access.


Configuring the password policy
===============================

Password policy items
---------------------

| The following items can be set in the password policy.

.. list-table:: Password policy items
    :widths: 20, 40
    :header-rows: 1
    :align: left

    * - Password policy item
      - Description
    * - Expire Password
      - Specify the number of days after which a password change is forced periodically.
    * - Not Recently Used
      - Specify the number of recent passwords that cannot be reused, to prevent continuing to use the same password.
    * - Minimum Length
      - Specify the minimum number of characters in a password, to prevent passwords that are too short.
    * - Not Username
      - Prohibit passwords that are the same as the user name.
    * - Not Email
      - Prohibit passwords that are the same as the e-mail address.
    * - Special Characters
      - Specify the minimum number of symbols a password must contain, to make passwords more complex.
    * - Uppercase Characters
      - Specify the minimum number of uppercase letters a password must contain, to make passwords more complex.
    * - Lowercase Characters
      - Specify the minimum number of lowercase letters a password must contain, to make passwords more complex.
    * - Digits
      - Specify the minimum number of digits a password must contain, to make passwords more complex.
    * - Maximum Authentication Age
      - Specify the number of seconds during which re-authentication is not required when changing a password.
    * - Maximum Length
      - Specify the maximum number of characters in a password.


Registering the password policy
-------------------------------

| Register the password policy with the following procedure.

#. | Log in to the Exastro system as an Organization administrator.

#. | Click :menuselection:`Password Policy` from the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | The :menuselection:`Password Policy` screen is displayed.

   .. figure:: /images/ja/manuals/platform/password_policy/パスワードポリシー設定.png
      :width: 600px
      :align: left

#. | Select the password policy item to add from the :guilabel:`Add Policy` drop-down list.
   | Depending on the password policy item, enter values such as the number of characters or days.

   .. figure:: /images/ja/manuals/platform/password_policy/パスワードポリシー設定_設定済み.png
      :width: 600px
      :align: left

#. | After entering the password policy, click :guilabel:`Save`.


Removing the password policy
----------------------------

| Remove the password policy with the following procedure.

#. | Log in to the Exastro system as an Organization administrator.

#. | Click :menuselection:`Password Policy` from the menu.

   .. image:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | Click :guilabel:`-` to the right of the password policy you want to remove.

   .. figure:: /images/ja/manuals/platform/password_policy/パスワードポリシー設定_設定済み.png
      :width: 600px
      :align: left

#. | After specifying the password policy to remove, click :guilabel:`Save`.
