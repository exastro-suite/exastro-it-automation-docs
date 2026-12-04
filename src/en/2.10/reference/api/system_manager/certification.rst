==============
Authentication
==============

API Access (Authentication)
===========================

Introduction
------------

| This document describes the procedures for system administrators to use the APIs of Exastro Suite (IT Automation 2.0 series).
| There are two ways to call the APIs of Exastro Suite (IT Automation 2.0 series).

- API calling methods

  - :kbd:`Basic authentication`

  - :kbd:`Bearer authentication`

| \* All APIs of Exastro Platform and Exastro IT Automation can be used with either method. (Except for the token issuing API.)

Basic authentication
--------------------

| This is a simple authentication method that calls the API by specifying a user name and password.
| This method cannot be used if the user has set up two-factor authentication.

Execution procedure (sample, Basic authentication)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| The following sample calls the Organization list retrieval API using Basic authentication.

.. code-block:: bash

    BASEURL="https://severname"
    USERNAME="User name"
    PASSWORD="Password"

    # Call the Organization list retrieval API
    curl -u "${USERNAME}:${PASSWORD}" "${BASEURL}/api/platform/organizations"


Bearer authentication
---------------------

| This is an authentication method that calls the API by specifying an access token.
| This procedure involves two tokens. Their roles and characteristics are as follows.

.. list-table:: Token types
    :widths: 20, 40
    :header-rows: 1
    :align: left

    * - Token
      - Role and characteristics
    * - refresh_token
      - | A token prepared in advance, required to issue an access_token.
        | The token has a long validity period (default: 1 year).
    * -  access_token
      - | The token specified when calling the API.
        | The token has a short validity period (default: 1 day).

Preparation procedure (sample) - Issuing a refresh_token
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| The following sample issues a refresh_token.
| \* The parameters differ depending on whether two-factor authentication is set up.

- | For users who have not set up two-factor authentication

.. code-block:: bash

    BASEURL="https://severname"
    USERNAME="User name"
    PASSWORD="Password"

    # Issue refresh_token
    curl -X POST \
    -d "client_id=_platform-api" \
    -d "grant_type=password" \
    -d "scope=openid+offline_access" \
    -d "username=${USERNAME}" \
    -d "password=${PASSWORD}" \
    "${BASEURL}/auth/realms/master/protocol/openid-connect/token"

- | For users who have set up two-factor authentication

.. code-block:: bash

  BASEURL="https://severname"
  USERNAME="User name"
  PASSWORD="Password"
  ONETIME_PASSWORD="One-time password"　# One-time password obtained with Google Authenticator, etc.

  # Issue refresh_token
  curl -X POST \
  -d "client_id=_platform-api" \
  -d "grant_type=password" \
  -d "scope=openid+offline_access" \
  -d "username=${USERNAME}" \
  -d "password=${PASSWORD}" \
  -d "totp=${ONETIME_PASSWORD}" \
  "${BASEURL}/auth/realms/master/protocol/openid-connect/token"

- | Execution result

| Save the refresh_token in the following response (it is used when calling the API).
| \* The refresh_token cannot be displayed again later other than in this execution result, so keep the issued refresh_token in a safe place.

.. code-block:: bash

  {
    "access_token": "eyJhbGci...",
    "expires_in": 172800,
    "refresh_expires_in": 31536000,
    "refresh_token": "eyJhbGci...",
    "token_type": "Bearer",
    "id_token": "eyJhbGci...",
    "not-before-policy": 0,
    "session_state": "XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX",
    "scope": "openid email profile offline_access"
  }

Execution procedure (sample, Bearer authentication)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| The following sample calls the Organization list retrieval API using Bearer authentication.

.. code-block:: bash

  BASEURL="https://severname"
  REFRESH_TOKEN="eyJhbGci..." # refresh_token issued in the preparation procedure

  # Issue access_token
  ACCESS_TOKEN=$(\
      curl -X POST \
      -d "client_id=_platform-api" \
      -d "grant_type=refresh_token" \
      -d "refresh_token=${REFRESH_TOKEN}" \
      "${BASEURL}/auth/realms/master/protocol/openid-connect/token" \
      | jq -r ".access_token" \
  )

  # Call the Organization list retrieval API
  curl -H "Authorization: Bearer ${ACCESS_TOKEN}" "${BASEURL}/api/platform/organizations"

Appendix
--------

Checking the expiration date of issued refresh_tokens
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- | Basic authentication

.. code-block:: bash

  BASEURL="https://severname"
  USERNAME="User name"
  PASSWORD="Password"

  curl -u "${USERNAME}:${PASSWORD}" \
  "${BASEURL}/api/platform/users/_current/refresh_tokens"

- | Bearer authentication

.. code-block:: bash

  BASEURL="https://severname"
  ACCESS_TOKEN="eyJhbGci..." # access_token issued in the procedure above

  curl -H "Authorization: Bearer ${ACCESS_TOKEN}" \
  "${BASEURL}/api/platform/users/_current/refresh_tokens"

- | Execution result

.. code-block:: json

  {
    "data": [
      {
        "expire_timestamp": "2024-01-24T03:57:09.000Z",
        "id": "XXXXXXXX-XXXX-XXXXXXXXXXXXXXXXXXXXXX",
        "lastaccess_timestamp": "2023-01-24T03:57:09.000Z",
        "start_timestamp": "2023-01-24T03:57:09.000Z"
      },
      {
        "expire_timestamp": "2024-01-24T02:38:21.000Z",
        "id": "XXXXXXXX-XXXX-XXXXXXXXXXXXXXXXXXXXXX",
        "lastaccess_timestamp": "2023-01-24T02:38:21.000Z",
        "start_timestamp": "2023-01-24T02:38:21.000Z"
      }
    ],
    "message": "SUCCESS",
    "result": "000-00000",
    "ts": "2023-01-24T03:57:25.377Z"
  }


.. list-table:: Checking the expiration date of issued refresh_tokens
    :widths: 20, 40
    :header-rows: 1
    :align: left

    * - Item
      - Description
    * - .data[*].expire_timestamp
      - Expiration date (UTC)
    * - .date[*].lastaccess_timestamp
      - Last access date and time (UTC)
    * - .data[*].start_timestamp
      - Issue date and time (UTC)
    * - .data[*].id
      - Session ID

Revoking issued refresh_tokens
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| To revoke all refresh_tokens of the issuer so that they can no longer be used, execute the following API.

.. danger::
  | There is no way to revoke only one specific refresh_token.


- | Basic authentication

.. code-block:: bash

  BASEURL="https://severname"
  USERNAME="User name"
  PASSWORD="Password"

  curl -X DELETE -u "${USERNAME}:${PASSWORD}" \
  "${BASEURL}/api/platform/users/_current/refresh_tokens"

- | Bearer authentication

.. code-block:: bash

  BASEURL="https://severname"
  ACCESS_TOKEN="eyJhbGci..." # access_token issued in the procedure above

  curl -X DELETE -H "Authorization: Bearer ${ACCESS_TOKEN}" \
  "${BASEURL}/api/platform/users/_current/refresh_tokens"

- | Execution result (on success)

.. code-block:: bash

  {
    "data": null,
    "message": "SUCCESS",
    "result": "000-00000",
    "ts": "2023-01-24T08:47:27.318Z"
  }

Changing the token expiration settings
--------------------------------------

| The number of days until token expiration can be set as follows.
| \* The settings apply only to the system administrator's token.

1. | Access Keycloak from the following URL.

.. code-block:: bash

  {System administrator site address}/auth/admin/master/console/#/realms/master

2. | If you are not logged in, the login screen is displayed. Log in.

.. figure:: /images/ja/manuals/platform/login/exastro-login.png
   :width: 400px
   :alt: Login screen


- | Setting the refresh token expiration

  1. | Select "Tokens" under "Realm Settings".

  .. figure:: /images/ja/manuals/platform/keycloak/keycloak_tokens.png
     :width: 500px
     :alt: Tokens

  2. | Set "Offline Session Max Limited" to ON, and enter the desired refresh token expiration values in "Offline Session Idle" and "Offline Session Max".
     | For details on each item, see the Keycloak documentation <https://www.keycloak.org/docs/latest/server_admin/index.html>.

     | Example: To set the refresh token expiration to 365 days

     - | Offline Session Idle: 365 Days
     - | Offline Session Max: 365 Days

  .. figure:: /images/ja/manuals/platform/keycloak/keycloak_offline_session_max_limited.png
     :width: 500px
     :alt: Offline Session Max Limited

- | Setting the access token expiration

  1. | Select "Clients".

  .. figure:: /images/ja/manuals/platform/keycloak/keycloak_clients.png
     :width: 500px
     :alt: Clients

  2. | Select "_platform-api".

  .. figure:: /images/ja/manuals/platform/keycloak/keycloak_platform-api.png
     :width: 500px
     :alt: platform-api

  3. | Under "Advanced Settings", enter the desired access token expiration values in "Access Token Lifespan", "Client Session Idle", and "Client Session Max".
     | For details on each item, see the Keycloak documentation <https://www.keycloak.org/docs/latest/server_admin/index.html>.

     | Example: To set the access token expiration to 1 day

     - | Access Token Lifespan: 1 Days
     - | Client Session Idle: 1 Days
     - | Client Session Max: 1 Days

  .. figure:: /images/ja/manuals/platform/keycloak/keycloak_advanced_settings.png
     :width: 500px
     :alt: Advanced Settings
