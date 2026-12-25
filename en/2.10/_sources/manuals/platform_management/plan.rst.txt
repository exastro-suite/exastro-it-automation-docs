
.. _plan:

==============
Resource Plans
==============

Introduction
============

| This document explains the resource plan settings in Exastro Suite.
| Only the system administrator can configure resource plans (organization users cannot access them).

What is a Resource Plan?
========================

| A resource plan is used to manage the amount of resources available to each organization.
| By setting upper limits for multiple resources in a plan and assigning a plan to each organization, you can limit the resources used.

.. list-table:: Resource plan setting example
    :widths: 20, 20, 20, 20, 20
    :header-rows: 1
    :align: left

    * - Organization
      - Resource plan
      - Number of workspaces
      - Number of users
      - Number of roles
    * - org1
      - Standard plan
      - Limit 20
      - Limit 30
      - Limit 30
    * - org2
      - Premium plan
      - Limit 50
      - Limit 100
      - Limit 100

List of Configurable Resource Plan Items
----------------------------------------

| The items that can be set in a resource plan are as follows.

.. list-table:: List of configurable resource plan items
   :widths: 70 30 30 120
   :header-rows: 1

   * - Item name
     - Default value
     - Maximum value
     - Description
   * - | platform.roles
     - | 1000
     - | 1000
     - | Maximum number of roles
       | Set this if you want to adjust the maximum number of roles that can be registered.
   * - | platform.users
     - | 10000
     - | 10000
     - | Maximum number of users
       | Set this if you want to adjust the maximum number of users that can be registered.
   * - | platform.workspaces
     - | 100
     - | 1000
     - | Maximum number of workspaces
       | Set this if you want to adjust the maximum number of workspaces that can be registered.
   * - | ita.organization.ansible.execution_limit
     - | 25
     - | 1000
     - | Upper limit of the number of concurrent Movement executions of the Ansible driver
       | Increasing the maximum can improve performance, but it increases the resources used, so set a value appropriate for your resources.
   * - | ita.organization.common.maintenance_records_limit
     - | 10000
     - | 100000
     - | Maximum number of records processed in a bulk record update in ITA
       | API `/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/maintenance/all/`
       | Adjust the value according to performance during bulk record updates (for example, response errors).
   * - | ita.organization.common.upload_file_size_limit
     - | 104857600
     - | 107374182400
     - | Maximum file size (bytes) for file uploads in ITA and for Ansible processing
       | Adjust the maximum upload file size to suit your environment.
   * - | ita.organization.menu_export_import.buffer_size
     - | 1000
     - | 10000
     - | Upper limit of the amount of data retrieved at one time from the database during asynchronous processing of bulk menu export/import in ITA
       | Increasing the maximum can improve performance, but it increases the resources used, so set a value appropriate for your resources.

.. note:: About ita.organization.ansible.execution_limit

   | The upper limit of concurrent executions for each organization is the value you set, but because there is a maximum number of concurrent executions for the entire Exastro system, the system-wide setting value becomes the upper limit of concurrent executions.
   | Movement executions exceeding the system-wide maximum number of concurrent executions wait to be executed.

.. note:: About ita.organization.common.maintenance_records_limit

   | In an environment that uses cloud file storage, updates (deletions) involving a large number of records may result in a response error because of how files are handled. In that case, you can avoid the response error by reducing the maximum number of records processed.

.. tip::

   | System-wide setting values can be retrieved and set using the API.
   | For how to retrieve and set them, see :ref:`systemcommonsetting`.

Procedure for Configuring Resource Plans
----------------------------------------

| To apply a resource plan to an organization, you must register the resource plan in advance.
| For how to apply a registered resource plan, see :ref:`organization_creation`.

Operation and System Behavior
-----------------------------

| Example: Until January, the resource plan has "maximum number of workspaces = 5"; from February, it is changed to a resource plan with "maximum number of workspaces = 3"

.. figure:: /images/ja/diagram/operation_and_system_movement_num.png
    :alt: Operation and system behavior

1. | If a user applies to change the resource plan to "maximum number of workspaces = 3", the registered data is "number of workspaces = 4", so the system administrator warns that the limit will be exceeded from February.

2. | Because the registered data is "number of workspaces = 4", the user can add a workspace without exceeding the limit of the resource plan, "maximum number of workspaces = 5".

3. | Because the registered data is "number of workspaces = 5", a workspace cannot be added beyond the limit of the resource plan, "maximum number of workspaces = 5" (an error occurs).

4. | The number exceeds "maximum number of workspaces = 3", but there is no system restriction such as suspension of use.

5. | Because the registered data is "number of workspaces = 5", a workspace cannot be added beyond the limit of the resource plan, "maximum number of workspaces = 3" (an error occurs).

6. | The registered data can be reduced by deletion from "number of workspaces = 5" to "number of workspaces = 2".

7. | Because the registered data is "number of workspaces = 2", the user can add a workspace without exceeding the limit of the resource plan, "maximum number of workspaces = 3".

Configuring Resource Plans
==========================

Prerequisites
-------------

| The following commands are required for this work, so install them in advance.

- Applications required on the work client

  - :kbd:`curl`
  - :kbd:`git`
  - :kbd:`jq`

.. note::

   The prerequisites are not required when creating a resource plan from the screen.

Preparation
-----------

| Create an organization.
| For details on organizations, see :doc:`../../../manuals/platform_management/organization`.

.. note::

   The preparation is not required when creating a resource plan from the screen.

Resource Plan Configuration Flow
--------------------------------

| The flow for registering a resource plan is as follows.

#. | :ref:`plan_list`
#. | :ref:`plan_create`
#. | :ref:`plan_check`

* For applying a resource plan, see :ref:`creating or changing an organization<organization_creation>`.


.. _plan_list:

Checking the Current Resource Plan Items
----------------------------------------

| There are the following three ways to check the resource plan items.

.. tabs::

   .. group-tab:: Using the screen

      | There is no screen operation for checking resource plan items.
      | The items that need to be set are displayed when you create a resource plan.


   .. group-tab:: Using configuration files and scripts

      Perform the following steps.

      - | Checking the resource plan setting items

        | Check the types (IDs) of resources that can be specified when creating a new resource plan.
        | The displayed content differs depending on the version.

        - | Command

          .. code-block:: bash

             ./get-plan-item-list.sh


        - | Input after running the command (example)

          .. code-block:: bash

             your username : Enter your own system administrator user name
             your password : Enter your own system administrator password

        - | Result display on success

          | `"result": "000-00000"` indicates success.

          .. code-block:: bash

            < HTTP/1.1 200 OK
            < Date: Fri, 09 Dec 2022 06:58:26 GMT
            < Server: Apache/2.4.37 (Red Hat Enterprise Linux) mod_wsgi/4.7.1 Python/3.9
            < Content-Length: 451
            < Content-Type: application/json
            <
            { [451 bytes data]
            * Connection #0 to host platform-auth left intact
            {
              "data": [
                {
                  "id": "ita.organization.ansible.execution_limit",
                  "informations": {
                    "default": 25,
                    "description": "Maximum number of movement executions for organization default",
                    "max": 1000
                  }
                },
                {
                  "id": "ita.organization.common.upload_file_size_limit",
                  "informations": {
                    "default": 104857600,
                    "description": "Maximum byte size of upload file for organization default",
                    "max": 107374182400
                  }
                },
                {
                  "id": "platform.roles",
                  "informations": {
                    "default": 1000,
                    "description": "Maximum number of roles for organization default",
                    "max": 1000
                  }
                },
                {
                  "id": "platform.users",
                  "informations": {
                    "default": 10000,
                    "description": "Maximum number of users for organization default",
                    "max": 10000
                  }
                },
                {
                  "id": "platform.workspaces",
                  "informations": {
                    "default": 100,
                    "description": "Maximum number of workspaces for organization default",
                    "max": 1000
                  }
                }
              ],
              "message": "SUCCESS",
              "result": "000-00000",
              "ts": "2022-12-09T06:58:26.764Z"
            }

   .. group-tab:: Using the REST API

      Perform the following steps.

      - | To call the REST API directly, you can call it as follows.

        .. code-block:: bash

           BASE64_BASIC=$(echo -n "Set the system administrator user name:Set the system administrator password" | base64)
           BASE_URL=Set the system administrator site address

           curl -k -X GET \
               -H "Content-Type: application/json" \
               -H "Authorization: basic ${BASE64_BASIC}" \
               -d  @- \
               "${BASE_URL}/api/platform/plan_items"

.. _plan_create:

Registering a Resource Plan
---------------------------

| There are the following three ways to register a resource plan.

.. tabs::

   .. group-tab:: Using the screen

      | Select :menuselection:`Resource plan management` from the menu.

      .. figure:: /images/ja/manuals/platform/plan/plan_menu.png
         :width: 200px
         :align: left
         :class: with-border-thin

      | The resource plan list is displayed. Click the :guilabel:`Create` button to register a new resource plan.

      .. figure:: /images/ja/manuals/platform/plan/plan_list_0_v1_9.png
         :width: 600px
         :align: left
         :class: with-border-thin

      - | Registering a resource plan

        - | Set the JSON file of the resource plan to register

          | Copy and use `add-plan.sample.json` in the tools folder you obtained.

        .. figure:: /images/ja/manuals/platform/plan/plan_create_v1_9.png
           :width: 600px
           :align: left
           :class: with-border-thin

        .. list-table:: Item descriptions
           :widths: 40 200
           :header-rows: 1
           :align: left

           * - Item name
             - Description
           * - Resource plan ID
             - | Specify a unique ID to assign to the resource plan.
               | Using the ID specified here, you can link the resource plan to an organization.
           * - Resource plan name
             - | Specify the name to assign to the resource plan.
           * - Description
             - | Enter a description of the resource plan.
           * - Resource plan limit settings
             - | Specify the resource limits for the organization.
               | The maximum and default values of each item are as follows.
               | ita.organization.ansible.execution_limit:[Max: 1000] [Default: 25】
               | ita.organization.common.upload_file_size_limit:[Max: 107374182400] [Default: 104857600】
               | platform.roles:[Max: 1000] [Default: 1000】
               | platform.users:[Max: 10000] [Default: 10000】
               | platform.workspaces:[Max: 1000] [Default: 100】

   .. group-tab:: Using configuration files and scripts

      Perform the following steps.

      - | Registering a resource plan

        - | Set the JSON file of the resource plan to register

          | Copy and use `add-plan.sample.json` in the tools folder you obtained.


      - | Configuring the resource plan to register

        | Example copied to add-plan.json

        .. code-block:: bash

            vi add-plan.json


        .. code-block:: bash

            {
                "id": "plan-standard",
                "name": "Standard plan",
                "informations": {
                    "description": ""
                },
                "limits": {
                    "ita.organization.ansible.execution_limit": 25,
                    "ita.organization.common.upload_file_size_limit": 104857600,
                    "platform.workspaces": 500,
                    "platform.users": 1000,
                    "platform.roles": 500
                }
            }

        .. tip::

           | * limits is created based on the content obtained in Checking the resource plan setting items

      - | Item descriptions

        .. list-table:: Resource plan setting items
           :widths: 20, 20, 40
           :header-rows: 1
           :align: left

           * - Item
             - Content of the item
             - Format
           * - id
             - Resource plan ID
             - | Lowercase letters, digits, hyphens, and underscores (maximum 36 characters)
               | * The first character must be a lowercase letter
               | * Must not match a reserved word (described later)
           * - name
             - Resource plan name
             - Maximum 255 characters
           * - informations.description
             - Description
             - Maximum 255 characters
           * - limits.xxxxxx.xxxxx
             - Set the content of the resource plan items obtained
             - Number

      - | Command

        .. code-block:: bash

            ./add-plan.sh add-plan.json


      - | Input after running the command (example)

        .. code-block:: bash

            your username : Enter your own system administrator user name
            your password : Enter your own system administrator password

      - | Result display on success

        | `"result": "000-00000"` indicates success.

        .. code-block:: bash

            < HTTP/1.1 200 OK
            < Date: Fri, 09 Dec 2022 08:12:35 GMT
            < Server: Apache/2.4.37 (Red Hat Enterprise Linux) mod_wsgi/4.7.1 Python/3.9
            < Content-Length: 104
            < Content-Type: application/json
            <
            { [104 bytes data]
            * Connection #0 to host platform-auth left intact
            {
            "data": null,
            "message": "SUCCESS",
            "result": "000-00000",
            "ts": "2022-12-09T08:12:36.219Z"
            }

      - | Example of the result display on failure

        .. code-block:: bash

            < HTTP/1.1 400 BAD REQUEST
            < Date: Fri, 09 Dec 2022 08:16:09 GMT
            < Server: Apache/2.4.37 (Red Hat Enterprise Linux) mod_wsgi/4.7.1 Python/3.9
            < Content-Length: 265
            < Connection: close
            < Content-Type: application/json
            <
            { [265 bytes data]
            * Closing connection 0
            {
              "data": null,
              "message": "The specified plan already exists and cannot be created.",
              "result": "400-27001",
              "ts": "2022-12-09T08:16:09.830Z"
            }

   .. group-tab:: Using the REST API

      Perform the following steps.

      - | To call the REST API directly, you can call it as follows.

        .. code-block:: bash

          BASE64_BASIC=$(echo -n "Set the system administrator user name:Set the system administrator password" | base64)
          BASE_URL=Set the system administrator site address

          curl -k -X POST \
              -H "Content-Type: application/json" \
              -H "Authorization: basic ${BASE64_BASIC}" \
              -d  @- \
              "${BASE_URL}/api/platform/plans" \
              << EOF
          {
            "id": "plan-standard",
            "name": "Standard plan",
            "informations": {
              "description": ""
            },
            "limits": {
              "ita.organization.ansible.execution_limit": 25,
              "platform.workspaces": 500,
              "platform.users": 1000,
              "platform.roles": 500
            }
          }
          EOF

.. _plan_check:

Checking Resource Plans
-----------------------

| There are the following three ways to check resource plans.

.. tabs::

   .. group-tab:: Using the screen

      | Select :menuselection:`Resource plan management` from the menu.

      .. figure:: /images/ja/manuals/platform/plan/plan_menu.png
         :width: 200px
         :align: left
         :class: with-border-thin

      | The resource plan list is displayed, where you can check the registered resource plans.

      .. figure:: /images/ja/manuals/platform/plan/plan_list_1.png
         :width: 600px
         :align: left
         :class: with-border-thin

   .. group-tab:: Using configuration files and scripts

      Perform the following steps.

      - | Checking the configured resource plans

        - | Command

          .. code-block:: bash

              ./get-plan-list.sh


        - | Input after running the command (example)

          .. code-block:: bash

             your username : Enter your own system administrator user name
             your password : Enter your own system administrator password


        - | Result display on success

          | `"result": "000-00000"` indicates success.

          .. code-block:: bash

              < HTTP/1.1 200 OK
              < Date: Thu, 12 Jan 2023 08:26:42 GMT
              < Server: Apache/2.4.37 (Red Hat Enterprise Linux) mod_wsgi/4.7.1 Python/3.9
              < Content-Length: 4274
              < Content-Type: application/json
              <
              { [4274 bytes data]
              * Connection #0 to host platform-auth left intact
              {
                "data": [
                  {
                    "create_timestamp": "2022-12-07T06:04:31.000Z",
                    "create_user": "system",
                    "id": "_default",
                    "informations": {
                      "description": "default plan"
                    },
                    "last_update_timestamp": "2022-12-07T06:04:31.000Z",
                    "last_update_user": "system",
                    "limits": {
                      "ita.organization.ansible.execution_limit": 25,
                      "platform.workspaces": 100,
                      "platform.roles": 1000,
                      "platform.users": 10000
                    },
                    "name": "_default plan"
                  },
                  {
                    "create_timestamp": "2022-12-09T08:12:36.000Z",
                    "create_user": "bd09d674-298f-4b55-9777-0758bf6f294e",
                    "id": "plan-standard",
                    "informations": {
                      "description": ""
                    },
                    "last_update_timestamp": "2022-12-09T08:12:36.000Z",
                    "last_update_user": "bd09d674-298f-4b55-9777-0758bf6f294e",
                    "limits": {
                      "ita.organization.ansible.execution_limit": 25,
                      "platform.workspaces": 500,
                      "platform.users": 1000,
                      "platform.roles": 500
                    },
                    "name": "Standard plan"
                  }
                ],
                "message": "SUCCESS",
                "result": "000-00000",
                "ts": "2023-01-12T08:26:42.375Z"
              }

   .. group-tab:: Using the REST API

      Perform the following steps.

      - | To call the REST API directly, you can call it as follows.

        .. code-block:: bash

          BASE64_BASIC=$(echo -n "Set the system administrator user name:Set the system administrator password" | base64)
          BASE_URL=Set the system administrator site address

          curl -k -X GET \
              -H "Content-Type: application/json" \
              -H "Authorization: basic ${BASE64_BASIC}" \
              -d  @- \
              "${BASE_URL}/api/platform/plans"

.. tip::

   | Changing and deleting resource plans is currently not supported.

.. note::

   | For applying a created resource plan, see :doc:`creating or changing an organization<./organization>`.


.. _plan_organization_status:

Checking Usage
--------------

| You can check the resource usage (number of workspaces, users, and roles) of each organization.
| There are the following two ways to check resource usage.

.. tip::

   | There is no screen operation for checking usage by organization.
   | Use "Using configuration files and scripts" or "Using the REST API".

.. tabs::

   .. group-tab:: Using configuration files and scripts

      Perform the following steps.

      - | Checking usage by organization

        - | Command

          .. code-block:: bash

            ./get-usage-list.sh

        - | Input after running the command (example)

          .. code-block:: bash

            organization id : Enter the organization id to retrieve (all organizations if omitted)

            your username : Enter your own system administrator user name
            your password : Enter your own system administrator password

        - | Result display on success

          | `"result": "000-00000"` indicates success.

          .. code-block:: bash

            < HTTP/1.1 200 OK
            < Date: Mon, 30 Jan 2023 08:18:57 GMT
            < Server: Apache/2.4.37 (Red Hat Enterprise Linux) mod_wsgi/4.7.1 Python/3.9
            < Content-Length: 432
            < Content-Type: application/json
            <
            { [432 bytes data]
            * Connection #0 to host platform-auth left intact
            {
              "data": [
                {
                  "organization_id": "org1",
                  "usages": [
                    {
                      "current_value": 0,
                      "id": "platform.workspaces"
                    },
                    {
                      "current_value": 1,
                      "id": "platform.users"
                    },
                    {
                      "current_value": 0,
                      "id": "platform.roles"
                    }
                  ]
                }
              ],
              "message": "SUCCESS",
              "result": "000-00000",
              "ts": "2023-01-30T08:18:57.887Z"
            }


   .. group-tab:: Using the REST API

      Perform the following steps.

      - | To call the REST API directly, you can call it as follows.

        .. code-block:: bash

          BASE64_BASIC=$(echo -n "Set the system administrator user name:Set the system administrator password" | base64)
          BASE_URL=Set the system administrator site address
          ORG_ID=Set the organization id to retrieve

          curl -k -X GET \
              -H "Content-Type: application/json" \
              -H "Authorization: basic ${BASE64_BASIC}" \
              "${BASE_URL}/api/platform/usages?organization_id=${ORG_ID}"

        .. note::

           | To retrieve the usage of all organizations, run the command without specifying the "?organization_id=${ORG_ID}" condition.

.. _systemcommonsetting:


Appendix: Configuring System-wide Settings
==========================================


List of Items
-------------

| Among the items that can be set in a resource plan, those that also have a separate system-wide setting are as follows.

.. list-table:: List of system-wide setting items
   :widths: 70 30 30 120
   :header-rows: 1

   * - Item name
     - Default value
     - Maximum value
     - Description
   * - | ita.system.ansible.execution_limit
     - | 25
     - | None
     - | Upper limit of the number of concurrent Movement executions of the Ansible driver
       | Across the whole system, Movements beyond this setting value are not executed concurrently; the excess Movements wait to be executed (they wait with the status remaining "Not executed").
   * - | ita.system.menu_export_import.buffer_size
     - | 10000
     - | None
     - | Upper limit of the amount of data retrieved at one time from the database during asynchronous processing of bulk menu export/import in ITA
       | It is compared with ita.organization.menu_export_import.buffer_size of the resource plan setting items, and the smaller of the two is used.

| The other system-wide settings are as follows.

.. list-table:: List of system-wide setting items (others)
   :widths: 70 30 30 120
   :header-rows: 1

   * - Item name
     - Default value
     - Maximum value
     - Description
   * - | platform.system.audit_log.cleanup_time
     - | 04:00
     - | None
     - | Start time of the audit log cleanup process
   * - | platform.system.audit_log.download_exp_days
     - | 7
     - | None
     - | Expiration period (days) of audit log download files
   * - | platform.system.audit_log.download_file_limit
     - | 100
     - | None
     - | Maximum number of audit log download files
   * - | platform.system.audit_log.retention_days
     - | 365
     - | None
     - | Number of days audit logs are retained
   * - | platform.system.chunk_size
     - | 102400
     - | None
     - | Chunk size for upload / download
   * - | platform.system.notification.webhook_allowed_hosts
     - | -
     - | None
     - | Allowed hosts for notification destinations
       | You can enter multiple host names or IPs for which notification is allowed, separated by commas. If not specified, specify "-".
       | * No setting is required for hosts with a global IP. (They are allowed without any setting.)
   * - | platform.system.user_export_import.cleanup_time
     - | 04:01
     - | None
     - | Start time of the cleanup process for user export/import files
   * - | platform.system.user_export_import.exp_days
     - | 7
     - | None
     - | Expiration period (days) of user export/import files


Checking and Updating Setting Values
------------------------------------

Prerequisites for the Work
^^^^^^^^^^^^^^^^^^^^^^^^^^

| The following commands are required for this work, so install them in advance.

- Applications required on the work client

  - :kbd:`curl`
  - :kbd:`jq`


Settings at Installation
^^^^^^^^^^^^^^^^^^^^^^^^

| These are set by the environment variables specified when installing Exastro (.env for the docker-compose version, :ref:`helm_option_ita-migration` for the Kubernetes version).
| If not defined, the default value is used.

.. list-table:: List of system-wide setting item names
   :widths: 70 30 70 70
   :header-rows: 1

   * - Item name
     - Default value
     - docker-compose version
     - Kubernetes version
   * - | ita.system.ansible.execution_limit
     - | 25
     - | SYSTEM_ANSIBLE_EXECUTION_LIMIT
     - | exastro-it-automation.ita-migration.extraEnv.SYSTEM_ANSIBLE_EXECUTION_LIMIT
   * - | ita.system.menu_export_import.buffer_size
     - | 10000
     - | SYSTEM_MENU_EXPORT_IMPORT_BUFFER_SIZE
     - | exastro-it-automation.ita-migration.extraEnv.SYSTEM_MENU_EXPORT_IMPORT_BUFFER_SIZE

.. note::

   | These are set when ita-migration first runs, so if you need to change a setting value after the first ita-migration run has completed (after it transitions to Exited (0) or Completed), use :ref:`systemcommonsetting_update`.
   | Setting values are not updated even if you update `.env`, run `helm upgrade`, and so on, and run ita-migration again.



Checking Setting Values
^^^^^^^^^^^^^^^^^^^^^^^

| You can check them by running the following command.

.. code-block:: bash

 BASE64_BASIC=$(echo -n "Set the system administrator user name:Set the system administrator password" | base64)
 BASE_URL=Set the system administrator site address

 curl -k -X GET \
     -H "Content-Type: application/json" \
     -H "Authorization: basic ${BASE64_BASIC}" \
     -d  @- \
     "${BASE_URL}/api/platform/settings/common" | jq '.data[]'


| An output example is shown below.
| * In this case, you can confirm that `ita.system.ansible.execution_limit` is 25 and `ita.system.menu_export_import.buffer_size` is 10000.

.. code-block:: json

 {
  "description": "Maximum number of movement executions for whole of IT automation",
  "key": "ita.system.ansible.execution_limit",
  "value": "25"
 },
 {
   "description": "Maximum buffer size of menu Export/import for System default (Used for DB fetch size, file stream read size)",
   "key": "ita.system.menu_export_import.buffer_size",
   "value": "10000"
 }


.. _systemcommonsetting_update:

Updating Setting Values
^^^^^^^^^^^^^^^^^^^^^^^

| You can update them by running the following command.
| * This example changes `ita.system.ansible.execution_limit` to 100. If `SETTING_DESCRIPTION` contains spaces, enclose it in double quotation marks.

.. code-block:: bash

 BASE64_BASIC=$(echo -n "Set the system administrator user name:Set the system administrator password" | base64)
 BASE_URL=Set the system administrator site address
 SETTING_KEY=Set the target setting item name
 SETTING_VALUE=Set the target setting item value
 SETTING_DESCRIPTION="Set a description for the target setting item"

 curl -k -X PUT \
     -H "Content-Type: application/json" \
     -H "Authorization: basic ${BASE64_BASIC}" \
     -d  @- \
     "${BASE_URL}/api/platform/settings/common/${SETTING_KEY}" \
     << EOF
 { "value": "${SETTING_VALUE}", "description": "${SETTING_DESCRIPTION}" }
 EOF


| An output example is shown below.
| * Confirm that `SUCCESS` is returned.

.. code-block:: json

 {"data":null,"message":"SUCCESS","result":"000-00000","ts":"2030-12-31T23:59:59.999Z"}
