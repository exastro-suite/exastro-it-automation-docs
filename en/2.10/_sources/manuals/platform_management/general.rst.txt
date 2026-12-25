==============
How to Log In
==============

Introduction
------------

| This document describes how to log in when operating the system management screens.

.. _system_manager_login:

Logging In
----------

#. | Always prepare your user name and password before logging in.

   .. figure:: /images/ja/manuals/platform/login/exastro-login_v2-4.png
      :alt: Login
      :width: 600px
      :align: left
      :class: with-border-thin

   .. list-table:: Item descriptions
      :widths: 40 200
      :header-rows: 1
      :align: left

      * - Item name
        - Description
      * - | Username
        - | The user name of the system administrator specified at installation
          | e.g. admin *
      * - | Password
        - | The password of the system administrator specified at installation
          | e.g. password *

   .. tip::
             |  Use the user name and password of the system administrator specified at installation.
             |  For the user name and password when installed with the Docker version, see :ref:`install_docker_compose`.
             |  For the user name and password when installed with the Helm version, see :ref:`install_helm`.

#. | After logging in, the organization management screen is displayed as shown below.

   .. figure:: /images/ja/manuals/platform/login/login_platform_manager.png
      :alt: Organization management screen (list)
      :width: 600px
      :align: left
      :class: with-border-thin

.. include:: ../it_automation_base/setting_profile_account_management.rst

.. _exastro_refresh_token:

.. include:: ../it_automation_base/setting_profile_refresh_token.rst
