===================================
Organization
===================================

Introduction
============

| This document explains organizations in the Exastro system.


What is an Organization?
========================

| An organization is the unit of tenant in the multi-tenant function introduced in Exastro IT Automation 2.0. It is a unit that logically divides organizational space, and is a completely private space in which data is never shared, even within the same Exastro system.
| To start using each application of the Exastro system, you must create an organization.


.. figure:: /images/ja/diagram/overview_of_the_organization.png
    :alt: Organization overview diagram

How to Create an Organization
==============================

| This section explains how to create an organization.

Purpose
-------

| Creating an organization creates the organization administrator account and makes it possible to access the endpoint URL of each organization.
| In addition, the following processing is executed inside the system.

- Processing flow

  #. The realm data for the organization and the administrator user are registered in Keycloak.
  #. Data for the organization is registered in a relational database such as MariaDB or MySQL.
  #. A directory for the organization is created in the persistent volume of Exastro IT Automation.
  #. A user for the organization is registered in GitLab.

Prerequisites
-------------

| The following commands are required for this work, so install them in advance.

- Prerequisites

  - Installation is complete and you can log in to the Keycloak management console
  - You have the following information required for system management

    - The URL of the management console
    - The user ID of the system administrator
    - The password of the system administrator

  - The required applications are installed on the work client

    - :kbd:`curl`
    - :kbd:`git`
    - :kbd:`jq`

.. _organization_creation:

Creating an Organization
------------------------

| There are the following two ways to create an organization.

.. tabs::

   .. group-tab:: Using the screen

      - Features

      | You can create an organization from the screen.

      - How to create

      #. Select :menuselection:`Organization management` from the menu.

         .. figure:: /images/ja/manuals/platform/organization/org_management.png
            :width: 200px
            :align: left
            :class: with-border-thin

      #. The organization list is displayed. Click the :guilabel:`Create` button to create a new organization.

         .. figure:: /images/ja/manuals/platform/organization/オーガナイゼーション一覧_作成.png
            :width: 600px
            :align: left
            :class: with-border-thin

      #. Enter the information of the new organization and click the :guilabel:`Register` button.

         .. figure:: /images/ja/manuals/platform/organization/オーガナイゼーション作成_登録.png
            :width: 600px
            :align: left
            :class: with-border-thin

         .. table:: Organization creation input items
            :widths: 2 1 2 5
            :align: left

            +----------------------------------+------------------------+------------------------+-------------------------------------------------------------------------------------------------+
            | Input area                       | Item name                                       | Description                                                                                     |
            +==================================+========================+========================+=================================================================================================+
            | Organization basic               | Organization ID                                 | Specify a unique ID to assign to the organization.                                              |
            | information settings             |                                                 |                                                                                                 |
            |                                  |                                                 | The ID specified here is used for integration between systems.                                  |
            |                                  +------------------------+------------------------+-------------------------------------------------------------------------------------------------+
            |                                  | Organization name                               | Specify the name to assign to the organization.                                                 |
            |                                  |                                                 |                                                                                                 |
            |                                  +------------------------+------------------------+-------------------------------------------------------------------------------------------------+
            |                                  | Resource plan                                   | Specify the resource plan to link to the organization.                                          |
            |                                  |                                                 |                                                                                                 |
            |                                  |                                                 | If omitted, the default resource plan is specified.                                             |
            |                                  |                                                 |                                                                                                 |
            |                                  |                                                 | For resource plans, see :doc:`./plan`.                                                          |
            +----------------------------------+------------------------+------------------------+-------------------------------------------------------------------------------------------------+
            | Organization administrator       | User name                                       | Specify the user name of the organization administrator.                                        |
            | settings                         |                                                 |                                                                                                 |
            |                                  +------------------------+------------------------+-------------------------------------------------------------------------------------------------+
            |                                  | Password                                        | Specify the initial password of the organization administrator.                                 |
            |                                  |                                                 |                                                                                                 |
            |                                  +------------------------+------------------------+-------------------------------------------------------------------------------------------------+
            |                                  | email                                           | Specify the email address of the organization administrator.                                    |
            |                                  |                                                 |                                                                                                 |
            |                                  +------------------------+------------------------+-------------------------------------------------------------------------------------------------+
            |                                  | First name                                      | Specify the first name of the organization administrator.                                       |
            |                                  |                                                 |                                                                                                 |
            |                                  +------------------------+------------------------+-------------------------------------------------------------------------------------------------+
            |                                  | Last name                                       | Specify the last name of the organization administrator.                                        |
            |                                  |                                                 |                                                                                                 |
            |                                  +------------------------+------------------------+-------------------------------------------------------------------------------------------------+
            |                                  | Enabled                                         | Specify whether the organization is enabled or disabled.                                        |
            |                                  |                                                 |                                                                                                 |
            |                                  |                                                 | Normally, enable it when creating.                                                              |
            +----------------------------------+------------------------+------------------------+-------------------------------------------------------------------------------------------------+
            | Exastro IT Automation            | Drivers to install                              | Specify the drivers to install.                                                                 |
            | option settings                  |                                                 |                                                                                                 |
            |                                  +------------------------+------------------------+-------------------------------------------------------------------------------------------------+
            |                                  |                        | CI/CD for IaC          | For details on the driver, see the relevant documentation.                                      |
            |                                  |                        |                        |                                                                                                 |
            |                                  |                        |                        | :doc:`../cicd_for_iac/index`                                                                    |
            |                                  |                        +------------------------+-------------------------------------------------------------------------------------------------+
            |                                  |                        | Exastro AI Assistant   | For details on the driver, see the relevant documentation.                                      |
            |                                  |                        |                        |                                                                                                 |
            |                                  |                        |                        | :doc:`../ai_assistant/index`                                                                    |
            |                                  |                        +------------------------+-------------------------------------------------------------------------------------------------+
            |                                  |                        | Exastro OASE           | MongoDB is required to install Exastro OASE. You must enter                                     |
            |                                  |                        |                        | the settings for connecting to MongoDB.                                                         |
            |                                  |                        |                        |                                                                                                 |
            |                                  |                        |                        | - Document Store: "mongodb" is entered as a fixed value.                                        |
            |                                  |                        |                        |                                                                                                 |
            |                                  |                        |                        | - Automatic provisioning: Check this to use the MongoDB set                                     |
            |                                  |                        |                        |   during installation. To not use it, uncheck this and enter                                    |
            |                                  |                        |                        |   a Python connection string.                                                                   |
            |                                  |                        |                        |                                                                                                 |
            |                                  |                        |                        | - Python connection string: Enter the Python connection                                         |
            |                                  |                        |                        |   string of the MongoDB to use. Enter this if the MongoDB                                       |
            |                                  |                        |                        |   account does not have the root role or equivalent permissions.                                |
            |                                  |                        |                        |                                                                                                 |
            |                                  |                        |                        | Example: mongodb://username:password@hostname:27017/                                            |
            |                                  |                        |                        |                                                                                                 |
            |                                  |                        |                        | For details on the driver, see the relevant documentation.                                      |
            |                                  |                        |                        |                                                                                                 |
            |                                  |                        |                        | :doc:`../oase/index`                                                                            |
            |                                  |                        +------------------------+-------------------------------------------------------------------------------------------------+
            |                                  |                        | Terraform CLI driver   | For details on the driver, see the relevant documentation.                                      |
            |                                  |                        |                        |                                                                                                 |
            |                                  |                        |                        | :doc:`../terraform_driver/terraform_cli`                                                        |
            |                                  |                        +------------------------+-------------------------------------------------------------------------------------------------+
            |                                  |                        | Terraform Cloud/EP     | For details on the driver, see the relevant documentation.                                      |
            |                                  |                        | driver                 |                                                                                                 |
            |                                  |                        |                        | :doc:`../terraform_driver/terraform_cloud_ep`                                                   |
            +----------------------------------+------------------------+------------------------+-------------------------------------------------------------------------------------------------+

   .. group-tab:: Using the REST API

      - Features

      | To create an organization from an external system, use the REST API.

      - How to create

      #. Execute organization creation

         | Create an organization using the REST API.
         | The available parameters are as follows.
         | For details, see :doc:`../../reference/api/system_manager/platform-api`.

         .. list-table:: Organization creation parameters
            :widths: 25 30 20 35
            :header-rows: 1
            :align: left

            * - Item
              - Description
              - Changeable
              - Default value / selectable values
            * - organization id
              - | Specify the organization ID.
                | Lowercase letters, digits, hyphens, and underscores can be used.
                | Maximum 36 characters.
                | * The first character must be a lowercase letter.
                | * It must not match a reserved word (described later).
              - Yes
              - :kbd:`org001`
            * - organization name
              - | Specify the organization name.
                | Maximum 255 characters
              - Yes
              - :kbd:`org001-name`
            * - organization manager's username
              - Specify the user name (the ID used to log in) of the organization administrator.
              - Yes
              - :kbd:`admin`
            * - organization manager's email
              - Specify the email address of the organization administrator.
              - Yes
              - :kbd:`admin@example.com`
            * - organization manager's firstName
              - Specify the first name of the organization administrator.
              - Yes
              - :kbd:`admin`
            * - organization manager's lastName
              - Specify the last name of the organization administrator.
              - Yes
              - :kbd:`admin`
            * - organization manager's initial password
              - Specify the initial password of the organization administrator.
              - Yes
              - :kbd:`password`
            * - options.sslRequired
              - Specify whether SSL connection is used.
              - Yes
              - | :program:`external` (default): As long as the address is restricted to a private IP address, users can communicate with Keycloak without SSL.
                | :program:`none`: No SSL configuration.
                | :program:`all`: Require SSL for all IP addresses. (Cannot be selected because the internal API uses HTTP access.)
            * - optionsIta.drivers
              - | For each target driver, specify true to install it or false to not install it.
                | MongoDB is required to install Exastro OASE. If there is no MongoDB (the environment variable "MONGO_HOST" is empty), it cannot be enabled.
              - Yes
              - | Specify true/false for the following keys corresponding to each driver to set whether it is installed when a workspace is created. Optional.
                | :program:`ci_cd`: CI/CD for IaC
                | :program:`ai_assistant`: Exastro AI Assistant
                | :program:`oase`: Exastro OASE
                | :program:`terraform_cloud_ep`: Terraform Cloud/EP driver
                | :program:`terraform_cli`: Terraform CLI driver
                | Example: :program:`"optionsIta": {"drivers": {"ci_cd": true, "ai_assistant": true, "oase": true, "terraform_cli": false, "terraform_cloud_ep": true}}`
            * - optionsIta.services.document_store.name
              - | A parameter required when Exastro OASE is enabled in optionsIta.drivers.
                | The value is fixed to "mongodb".
              - No
              - :kbd:`mongodb`
            * - optionsIta.services.document_store.owner
              - | A parameter required when Exastro OASE is enabled in optionsIta.drivers.
                | Set true to use the MongoDB set during installation. Set false to specify the MongoDB to use; in that case, optionsIta.services.document_store.connection_string must be entered.
              - Yes
              - :kbd:`true or false`
            * - optionsIta.services.document_store.connection_string
              - | A parameter required when Exastro OASE is enabled in optionsIta.drivers.
                | Enter the Python connection string of the MongoDB to use.
              - Yes
              - | Example: mongodb://username:password@hostname:27017/

      | To use the REST API with cURL, run a command like the following.
      | The credentials used for BASIC authentication are :kbd:`KEYCLOAK_USER` and :kbd:`KEYCLOAK_PASSWORD`, which were registered in :ref:`create_system_manager`.

      .. warning::
         | To perform BASIC authentication, you must set the credentials of the Exastro Platform administrator in :kbd:`BASE64_BASIC`.

      | You must also set the management URL of Exastro Platform in :kbd:`BASE_URL`.
      | For example, if you have performed :ref:`service publication settings (Ingress settings) <ingress_setting>`, it looks like the following.

      .. code-block:: bash

        BASE64_BASIC=$(echo -n "KEYCLOAK_USER:KEYCLOAK_PASSWORD" | base64)
        BASE_URL=http://exastro-suite-mng.example.local

        curl -X 'POST' \
          "${BASE_URL}/api/platform/organizations" \
          -H 'accept: application/json' \
          -H "Authorization: Basic ${BASE64_BASIC}" \
          -H 'Content-Type: application/json' \
          -d '{
          "id": "org001",
          "name": "org001-name",
          "organization_managers": [
            {
              "username": "admin",
              "email": "admin@example.com",
              "firstName": "admin",
              "lastName": "admin",
              "credentials": [
                {
                  "type": "password",
                  "value": "password",
                  "temporary": true
                }
              ],
              "requiredActions": [
                "UPDATE_PROFILE"
              ],
              "enabled": true
            }
          ],
          "plan": {},
          "options": {},
          "optionsIta": {
            "drivers": {
              "terraform_cloud_ep": true,
              "terraform_cli": true,
              "ci_cd": true,
              "oase": true,
              "ai_assistant": true
            },
            "services": {
              "document_store": {
                "name": "mongodb",
                "owner": false,
                "connection_string": "mongodb://username:password@hostname:27017/"
              }
            }
          }
        }'



Organization List
-----------------

| There are the following two ways to check the organization list.

.. tabs::

   .. group-tab:: Using the screen

      Perform the following steps.

      #. Select :menuselection:`Organization management` from the menu.

         .. figure:: /images/ja/manuals/platform/organization/org_management.png
            :width: 200px
            :align: left
            :class: with-border-thin

      #. | The organization list is displayed, where you can check the organizations that have been created.

         .. figure:: /images/ja/manuals/platform/organization/オーガナイゼーション一覧_選択.png
            :width: 600px
            :align: left
            :class: with-border-thin

      #. | Click any organization to display the organization details, where you can check detailed information about the organization.

         .. figure:: /images/ja/manuals/platform/organization/オーガナイゼーション詳細_v2-9.png
            :width: 600px
            :align: left
            :class: with-border-thin

   .. group-tab:: Using the REST API

     | To use the REST API with cURL, run a command like the following.

     .. code-block:: bash

      BASE64_BASIC=$(echo -n "Set the system administrator user name:Set the system administrator password" | base64)
      BASE_URL=Set the system administrator site address

      curl -k -X GET \
        -H "Content-Type: application/json" \
        -H "Authorization: basic ${BASE64_BASIC}" \
        -d  @- \
        "${BASE_URL}/api/platform/organizations"

     | The returned items are described below.

     .. list-table:: Returned item descriptions
        :widths: 40, 200
        :header-rows: 1
        :align: left

        * - Item
          - Content of the item
        * - data.id
          - Organization ID
        * - data.name
          - Organization name
        * - data.optionsIta.drivers
          - | Whether each driver is enabled or disabled
            | true: enabled, false: disabled
        * - data.organization_managers
          - Organization administrator information
        * - data.active_plan.id
          - The applicable plan ID at the time the information was retrieved
        * - data.plans
          - Plan information configured for the organization
        * - data.enabled
          - | Whether the organization is enabled or disabled
            | true: enabled, false: disabled
        * - data.status
          - | Organization creation status
            | The statuses are described later.

     | When an organization is created, the status changes in the following order.

     .. list-table:: Organization creation statuses
        :widths: 40, 200
        :header-rows: 1
        :align: left

        * - status value
          - Description
        * - Organization Create Start
          - Organization registration started (status information registration complete)
        * - Realm Create Complete
          - Platform organization realm registration complete
        * - Client Create Complete
          - Platform application initial setup complete
        * - Client Role Setting Complete
          - Platform application role initial setup complete
        * - Service Account Setting Complete
          - Platform service account setup complete
        * - Organization User Create Complete
          - Platform organization user registration complete
        * - Organization User Role Setting Complete
          - Platform organization user role setup complete
        * - Organization DB Create Complete
          - Platform organization DB creation complete
        * - Organization DB Update Complete
          - DB update using the Platform organization information complete
        * - IT Automation Organization Create Complete
          - IT Automation organization creation and initialization complete
        * - Organization Plan Create Complete
          - Platform organization plan setup complete
        * - Realm Enabled Complete
          - Platform organization activation complete
        * - Organization Create Complete
          - Organization creation completed successfully


.. _organization_edit:

Editing an Organization
-----------------------

| There are the following two ways to edit an organization.

.. tabs::

   .. group-tab:: Using the screen

      | You can change the organization name and set the resource plan to link to the organization.

      #. Select :menuselection:`Organization management` from the menu.

         .. figure:: /images/ja/manuals/platform/organization/org_management.png
            :width: 200px
            :align: left
            :class: with-border-thin

      #. | The organization list is displayed. Click the :guilabel:`Edit` button in the row of the organization you want to edit.

         .. figure:: /images/ja/manuals/platform/organization/オーガナイゼーション編集.png
            :width: 600px
            :align: left
            :class: with-border-thin

      #. | You can change the organization name.

         .. figure:: /images/ja/manuals/platform/organization/orgname_edit_v2-9.png
            :width: 600px
            :align: left
            :class: with-border-thin

         .. tip::
            | The organization ID cannot be changed.

      #. | To add a driver to install, turn the driver ON.
         | To uninstall a driver, turn the driver OFF.
         | If the content is correct, click the :guilabel:`Register` button.

         .. figure:: /images/ja/manuals/platform/organization/org_edit_driver_v2-9.png
            :width: 600px
            :align: left
            :class: with-border-thin

      #. | When uninstalling a driver, enter :kbd:`delete` on the deletion confirmation screen and click the :guilabel:`Yes, delete` button.

         .. figure:: /images/ja/manuals/platform/organization/オーガナイゼーション編集_ドライバ削除.png
            :width: 600px
            :align: left
            :class: with-border-thin

         .. warning::
            | All data related to the driver to be uninstalled is deleted. It cannot be restored, so be very careful when deleting.


      #. | Click the :guilabel:`Set resource plan` button to link a resource plan to the organization.
         | Select the resource plan ID to link from the pull-down, specify the start date and time, and click the :guilabel:`Apply` button.

         .. figure:: /images/ja/manuals/platform/organization/オーガナイゼーション編集_リソースプラン設定.png
            :width: 600px
            :align: left
            :class: with-border-thin

      #. | The resource plan to link to the organization is added as a row.
         | If the content is correct, click the :guilabel:`Register` button.

         .. figure:: /images/ja/manuals/platform/organization/オーガナイゼーション編集_登録_v2-9.png
            :width: 600px
            :align: left
            :class: with-border-thin

      #. | When a linked resource plan is no longer needed, click the :guilabel:`Release` button to release the link between the organization and the resource plan.

         .. figure:: /images/ja/manuals/platform/organization/オーガナイゼーション編集_リソースプラン解除_v2-9.png
            :width: 600px
            :align: left
            :class: with-border-thin

      #. | On the release confirmation screen, enter the :kbd:`resource plan ID` to release and click the :guilabel:`Yes, release` button.

         .. figure:: /images/ja/manuals/platform/organization/オーガナイゼーション編集_解除確認.png
            :width: 600px
            :align: left
            :class: with-border-thin

      #. | The row of the resource plan whose link is released is grayed out.
         | If the content is correct, click the :guilabel:`Register` button.

         .. figure:: /images/ja/manuals/platform/organization/オーガナイゼーション編集_リソースプラン解除登録_v2-9.png
            :width: 600px
            :align: left
            :class: with-border-thin

      .. tip::
         | By repeating the steps for setting and releasing resource plans and then clicking the :guilabel:`Register` button,
         | you can link and release multiple resource plans at the same time.

   .. group-tab:: Using the REST API

     | To use the REST API with cURL, run a command like the following.

     - | Editing an organization

     | The available parameters are as follows.
     | For details, see :doc:`../../reference/api/system_manager/platform-api`.

     .. list-table:: Organization parameters
        :widths: 25 30 20 35
        :header-rows: 1
        :align: left

        * - Item
          - Description
          - Changeable
          - Default value / selectable values
        * - organization name
          - | Specify the organization name.
            | Maximum 255 characters
          - Yes
          - :kbd:`org001-name`
        * - enabled
          - | Select whether the organization is enabled or disabled.
          - No
          - :kbd:`true`
        * - optionsIta.drivers
          - | Specify the drivers to install or uninstall. *
          - | Yes
          - :kbd:`true or false`
        * - optionsIta.services.document_store.name
          - | A parameter required when Exastro OASE is enabled in optionsIta.drivers. Not required if Exastro OASE is already enabled.
            | The value is fixed to "mongodb".
          - No
          - :kbd:`mongodb`
        * - optionsIta.services.document_store.owner
          - | A parameter required when Exastro OASE is enabled in optionsIta.drivers. Not required if Exastro OASE is already enabled.
            | Set true to use the MongoDB set during installation. Set false to specify the MongoDB to use; in that case, optionsIta.services.document_store.connection_string must be entered.
          - Yes (No if a value is already set)
          - :kbd:`true or false`
        * - optionsIta.services.document_store.connection_string
          - | A parameter required when Exastro OASE is enabled in optionsIta.drivers. Not required if Exastro OASE is already enabled and the value is unchanged.
            | Enter the Python connection string of the MongoDB to use.
          - Yes
          - | Example: mongodb://username:password@hostname:27017/

     .. warning::
        | All data related to the driver to be uninstalled is deleted. It cannot be restored, so be very careful when deleting.

     .. code-block:: bash

         BASE64_BASIC=$(echo -n "Set the system administrator user name:Set the system administrator password" | base64)
         BASE_URL=Set the system administrator site address
         ORG_ID=Set the organization id to retrieve


         curl -k -X 'PUT' \
           -H "Content-Type: application/json" \
           -H "Authorization: basic ${BASE64_BASIC}" \
           -d  @- \
           "${BASE_URL}/api/platform/organizations/${ORG_ID}" \
           << EOF
         {
           "name": "name of org1",
           "enabled": true,
           "optionsIta": {
             "drivers": {
               "terraform_cloud_ep": true,
               "terraform_cli": true,
               "ci_cd": true,
               "oase": true,
               "ai_assistant": true
             }
           }
         }
         EOF

     - | Checking the resource plans configured for an organization

     .. code-block:: bash

         BASE64_BASIC=$(echo -n "Set the system administrator user name:Set the system administrator password" | base64)
         BASE_URL=Set the system administrator site address
         ORG_ID=Set the organization id to retrieve

         curl -k -X GET \
             -H "Content-Type: application/json" \
             -H "Authorization: basic ${BASE64_BASIC}" \
             -d  @- \
             "${BASE_URL}/api/platform/${ORG_ID}/plans"

     - | Setting a resource plan for an organization

     .. code-block:: bash

         BASE64_BASIC=$(echo -n "Set the system administrator user name:Set the system administrator password" | base64)
         BASE_URL=Set the system administrator site address
         ORG_ID=Set the organization id for which to set the resource plan

         curl -k -X POST \
             -H "Content-Type: application/json" \
             -H "Authorization: basic ${BASE64_BASIC}" \
             -d  @- \
             "${BASE_URL}/api/platform/${ORG_ID}/plans" \
             << EOF
         {
             "id": "plan-standard",
             "start_datetime": "2022-12-01 00:00:00"
         }
         EOF

     - | Releasing a resource plan from an organization

     .. code-block:: bash

         BASE64_BASIC=$(echo -n "Set the system administrator user name:Set the system administrator password" | base64)
         BASE_URL=Set the system administrator site address
         ORG_ID=Set the organization id from which to release the resource plan
         START_DATETIME=Set the start date and time of the resource plan to release (yyyy-mm-dd hh:mm:ss format)

         curl -k -X DELETE \
             -H "Content-Type: application/json" \
             -H "Authorization: basic ${BASE64_BASIC}" \
             "${BASE_URL}/api/platform/${ORG_ID}/plans/`echo ${START_DATETIME} | sed 's/ /%20/g;s/:/%3A/g'`"


Deleting an Organization
------------------------

| There are the following two ways to delete an organization.

.. tabs::

   .. group-tab:: Using the screen

       | Perform the following steps.

       #. Select :menuselection:`Organization management` from the menu.

          .. figure:: /images/ja/manuals/platform/organization/org_management.png
             :width: 200px
             :align: left
             :class: with-border-thin

       #. | The organization list is displayed. Click the :guilabel:`Delete` button in the row of the organization you want to delete.

          .. figure:: /images/ja/manuals/platform/organization/オーガナイゼーション削除_一覧から選択.png
             :width: 600px
             :align: left
             :class: with-border-thin

       #. | To confirm the deletion, enter :kbd:`platform/organization ID to delete` and click the :guilabel:`Yes, delete` button.

          .. figure:: /images/ja/manuals/platform/organization/オーガナイゼーション削除_実行確認.png
             :width: 600px
             :align: left
             :class: with-border-thin

   .. group-tab:: Using the REST API

      | To use the REST API with cURL, run a command like the following.

      .. code-block:: bash

        BASE64_BASIC=$(echo -n "Set the system administrator user name:Set the system administrator password" | base64)
        BASE_URL=Set the system administrator site address
        ORGANIZATION_ID=Set the organization id to delete

        curl -k -X DELETE \
          -H "Authorization: basic ${BASE64_BASIC}" \
          "${BASE_URL}/api/platform/organizations/${ORGANIZATION_ID}"

.. warning::

   | A deleted organization cannot be restored, so be very careful when deleting.

Accessing an Organization
=========================

| Check from a web browser that the organization site can be displayed.
| For the Helm chart version, access EXTERNAL_URL_MNG set in :ref:`service publication settings<service_setting>`.
| For the Docker Compose version, access the Exastro management service URL set in :ref:`preparation<docker_prep>`.

.. code-block::
   :caption: Format

   http[s]://{Exastro Platform management URL}:{Exastro Platform management port}/{Organization ID}/platform/


.. code-block::
   :caption: Examples

   # When using the Helm chart version
   http://exastro-suite-mng.example.local:30081/org001/platform/

   # When using the Docker Compose version (RHEL environment)
   http://exastro-suite-mng.example.local:81/org001/platform/

   # When using the Docker Compose version (non-RHEL environment)
   http://exastro-suite-mng.example.local:30081/org001/platform/


Other Restrictions and Notes
============================

Reserved Words for Organization IDs
-----------------------------------

| Words that match the following patterns cannot be used as an organization ID.

- master
- platform
- account
- account-console
- admin-cli
- broker
- realm-management
- security-admin-console
- \*-workspaces
- system-\*-auth


Re-running Organization Creation
--------------------------------

| If organization creation fails, re-running it may display the error "The specified organization (xxx) has already been created and cannot be created."
| When an organization cannot be created with the ID of a failed organization in this way, you can recreate it by running the command with the :kbd:`--retry` option added to the command parameters.

.. code-block:: bash

   ./exastro-platform/tools/create-organization.sh --retry

.. code-block:: bash

   ./exastro-platform/tools/create-organization.sh ./exastro-platform/tools/create-organization.sample.json
