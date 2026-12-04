=====================
Organization Settings
=====================

.. This is a comment11.

Introduction
============

| This document describes the system settings that an Organization administrator can customize.
| Note: Executing the APIs described here requires Organization administrator privileges.


Prerequisites
=============

| The following command is required for this work, so install it in advance.

- Applications required on the working client

  - :kbd:`curl`

Categories of setting items
===========================

| The settings are described by category. For details, see the section for the relevant category.


.. list-table:: Categories of setting items
    :widths: 20, 40
    :header-rows: 1
    :align: left

    * - Category
      - Settings
    * - Token
      - Setting of the validity period of tokens used by the API


Token settings
==============

| You can configure the validity period of the refresh_token and access_token used by the API.
|
| Note: If you shorten the number of valid days, the expiration of tokens already issued to all users is also shortened.
| 　 However, if you extend the number of valid days, the expiration of tokens already issued to all users is not extended.

- Checking the settings

  - Command

    .. code-block:: bash

       BASEURL="https://severname"
       ORGANIZATION_ID="Organization ID"
       USERNAME="User name"
       PASSWORD="Password"

       curl -u "${USERNAME}:${PASSWORD}" \
       "${BASEURL}/api/${ORGANIZATION_ID}/platform/setting" \
       | jq ".data.token"


  - Execution result

    .. code-block:: bash

       {
        "access_token_lifespan_minutes": 2880,
        "refresh_token_max_lifespan_days": 365,
        "refresh_token_max_lifespan_enabled": true
       }

- Changing the settings

  - Command

    .. code-block:: bash

       BASEURL="https://severname"
       ORGANIZATION_ID="Organization ID"
       USERNAME="User name"
       PASSWORD="Password"

       cat <<EOS | curl -u "${USERNAME}:${PASSWORD}" -H "Content-type: application/json" \
       -X PATCH -d @- "${BASEURL}/api/${ORGANIZATION_ID}/platform/setting"
       {
           "token": {
             "refresh_token_max_lifespan_enabled": true,
             "refresh_token_max_lifespan_days": 365,
             "access_token_lifespan_minutes": 2880
           }
       }
       EOS

  - Execution result (on success)

    .. code-block:: bash

        {
        "data": null,
        "message": "SUCCESS",
        "result": "000-00000",
        "ts": "2023-01-24T05:12:16.382Z"
        }


- About the items

  .. list-table:: Token item description
      :widths: 20, 40
      :header-rows: 1
      :align: left

      * - Item
        - Description
      * - refresh_token_max_lifespan_enabled
        -  | Whether the refresh_token expires (required)
           | true: Has an expiration
           | false: No expiration
           | Default: true
      * - refresh_token_max_lifespan_days
        -  | Number of valid days of the refresh_token
           | Note: Required only when refresh_token_max_lifespan_enabled=true
           | Default: 365 (1 year)
           | Minimum: 1
           | Maximum: 1,095 (3 years)
      * - access_token_lifespan_minutes
        -  | Number of valid minutes of the access_token (required)
           | Default: 1,440 (1 day)
           | Minimum: 1
           | Maximum: 10,080 (7 days)
