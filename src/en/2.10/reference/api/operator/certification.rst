==============
Authentication
==============

.. _operator_certifications:

API Access (Authentication)
===========================

Introduction
------------

| This document describes the procedures for users to use the APIs of Exastro Suite (IT Automation 2.0 series).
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

| The following sample calls the Workspace list retrieval API using Basic authentication.

.. code-block:: bash

    BASEURL="https://severname"
    ORGANIZATION_ID="Organization ID"
    USERNAME="User name"
    PASSWORD="Password"

    # Call the Workspace list retrieval API
    curl -u "${USERNAME}:${PASSWORD}" "${BASEURL}/api/${ORGANIZATION_ID}/platform/workspaces"



.. _operator_certification_bearer:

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


.. _operator_refresh_token:

Preparation procedure (sample) - Issuing a refresh_token
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| The following sample issues a refresh_token.
| \* The parameters differ depending on whether two-factor authentication is set up.

- | For users who have not set up two-factor authentication


.. code-block:: bash

    BASEURL="https://severname"
    ORGANIZATION_ID="Organization ID"
    USERNAME="User name"
    PASSWORD="Password"

    # Issue refresh_token
    curl -X POST \
    -d "client_id=_${ORGANIZATION_ID}-api" \
    -d "grant_type=password" \
    -d "scope=openid+offline_access" \
    -d "username=${USERNAME}" \
    -d "password=${PASSWORD}" \
    "${BASEURL}/auth/realms/${ORGANIZATION_ID}/protocol/openid-connect/token"

- | For users who have set up two-factor authentication

.. code-block:: bash

  BASEURL="https://severname"
  USERNAME="User name"
  PASSWORD="Password"
  ONETIME_PASSWORD="One-time password"　# One-time password obtained with Google Authenticator, etc.

  # Issue refresh_token
  curl -X POST \
  -d "client_id=_${ORGANIZATION_ID}-api" \
  -d "grant_type=password" \
  -d "scope=openid+offline_access" \
  -d "username=${USERNAME}" \
  -d "password=${PASSWORD}" \
  -d "totp=${ONETIME_PASSWORD}" \
  "${BASEURL}/auth/realms/${ORGANIZATION_ID}/protocol/openid-connect/token"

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

| The following sample calls the Operation list retrieval API using Bearer authentication.

.. code-block:: bash

  BASEURL="https://severname"
  REFRESH_TOKEN="eyJhbGci..." # refresh_token issued in the preparation procedure
  ORGANIZATION_ID="Organization ID"
  WORKSPACE_ID="Workspace ID"

  # Issue access_token
  ACCESS_TOKEN=$(\
      curl -X POST \
      -d "client_id=_${ORGANIZATION_ID}-api" \
      -d "grant_type=refresh_token" \
      -d "refresh_token=${REFRESH_TOKEN}" \
      "${BASEURL}/auth/realms/${ORGANIZATION_ID}/protocol/openid-connect/token" \
      | jq -r ".access_token" \
  )

  # Call the Operation list (all records) retrieval API
  curl -X GET \
    "${BASEURL}/api/${ORGANIZATION_ID}/workspaces/${WORKSPACE_ID}/ita/menu/operation_list/filter/" \
    -H "Authorization: Bearer ${ACCESS_TOKEN}" \
