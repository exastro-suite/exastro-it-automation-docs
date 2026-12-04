.. _ita_maintenance_mode:

================
Maintenance Mode
================

Introduction
============

| This document describes Maintenance Mode in ITA.
| Only the system administrator can configure Maintenance Mode (it cannot be accessed by organization users).

What Is Maintenance Mode
========================

| This feature stops registration and updates to the database as well as backyard processing while data can still be viewed, so that database backups and version upgrades can be performed more safely.
| Maintenance Mode applies to all organizations and workspaces in the system.

.. _ita_maintenance_mode_purpose_of_use:

Uses of Maintenance Mode
------------------------

| Maintenance Mode has two types: "Stop server-side jobs" and "Read-only mode".
| When "Stop server-side jobs" is turned ON, backyard functions that perform work execution and the like no longer start new processing.
| However, processing that is already running at the time "Stop server-side jobs" is turned ON (those with the status "Preparing", "Running", or "Running (Delayed)") continues until its status becomes "Completed", "Completed (Error)", or "Unexpected error".
| When "Read-only mode" is turned ON, all functions that register or update the database become unavailable. (Data can still be viewed from each menu.)
| For details, see ":ref:`ita_maintenance_mode_setting_value`".
|
| In addition, you can use the ":ref:`ita_maintenance_mode_get_backyard_execute_check`" API to retrieve in bulk the backyard processing whose status is "Preparing", "Running", or "Running (Delayed)".
| By using these and following the steps below,

- | Turn ON "Stop server-side jobs".
- | Use "Bulk Retrieval of Backyard Execution Status" to check the processing whose status is "Preparing", "Running", or "Running (Delayed)", and wait until none remains.
- | Turn ON "Read-only mode".

| you can eliminate running backyard processing before performing a database backup or version upgrade.

.. figure:: /images/ja/maintenance_mode/purpose_of_use_v2-4.png
   :width: 600px
   :alt: Uses of Maintenance Mode

   Uses of Maintenance Mode

| When Maintenance Mode is turned ON, a message indicating that maintenance is in progress is displayed at the top of the web screen.

.. figure:: /images/ja/maintenance_mode/mode_message.png
   :width: 600px
   :alt: Web screen during Maintenance Mode

   Web screen during Maintenance Mode

.. _ita_maintenance_mode_setting_value:

Maintenance Mode Types and Setting Values
-----------------------------------------

| The types and setting values of Maintenance Mode are as follows.

.. list-table:: Maintenance Mode Types and Setting Values
    :widths: 2 2 6
    :header-rows: 1
    :align: left

    * - Type
      - Setting value
      - Description
    * - Stop server-side jobs
      - OFF or ON
      - | For the processing performed by the following backyards, when "Stop server-side jobs" is ON, the processing stops with the status "Not executed" and is not performed. (Registering work executions and the like is still possible.)
        | Targets whose status was "Preparing", "Running", or "Running (Delayed)" before "Stop server-side jobs" was turned ON continue to be processed until they become "Completed", "Completed (Error)", or "Unexpected error".
        | - ita-by-ansible-execute(Ansible work execution)
        | - ita-by-terraform-cloud-ep-execute(Terraform Cloud/EP work execution)
        | - ita-by-terraform-cli-execute(Terraform CLI work execution)
        | - ita-by-menu-create(Create parameter sheet)
        | - ita-by-menu-export-import(Menu export/import)
        | - ita-by-excel-export-import(Bulk Excel export/import)
    * - Read-only mode
      - OFF or ON
      - | All functions that register or update data become unavailable, and the processing performed by all backyards is also stopped.
        | **Data can still be viewed from each menu.**
        | The main functions that become unavailable are as follows.
        | - Data registration/update from each menu
        | - Conductor creation and work execution
        | - Work execution of each driver
        | - Parameter sheet definition and creation execution
        | - Menu export/import execution
        | - Bulk Excel export/import execution
        | - Changing the log level
        | - Creating organizations
        | - Creating, updating, and deleting workspaces


Checking and Changing Maintenance Mode Settings
===============================================

| Check and change the Maintenance Mode settings using the following procedure.

..  include:: ../../include/setting_running_state_maintenancemode.rst


.. _ita_maintenance_mode_get_backyard_execute_check:

Bulk Retrieval of Backyard Execution Status
===========================================

| Retrieves the targets whose status is "Preparing", "Running", or "Running (Delayed)" for the processing performed by the following backyards in all organizations and workspaces in the system.

- | ita-by-conductor-synchronize(Conductor work execution)
- | ita-by-ansible-execute(Ansible work execution)
- | ita-by-terraform-cloud-ep-execute(Terraform Cloud/EP work execution)
- | ita-by-terraform-cli-execute(Terraform CLI work execution)
- | ita-by-menu-create(Create parameter sheet)
- | ita-by-menu-export-import(Menu export/import)
- | ita-by-excel-export-import(Bulk Excel export/import)

| You can also retrieve the count of processing whose status is "Preparing", "Running", or "Running (Delayed)" per system, per organization, and per workspace.
| \ **Note: This count does not include items of "ita-by-conductor-synchronize (Conductor work execution)" whose status is "Preparing", "Running", or "Running (Delayed)".**\
| (Processing of each driver executed within a Conductor is counted.)

Prerequisites
-------------

| This work requires the following commands, so install them in advance.

- Applications required on the work client

  - :kbd:`curl`
  - :kbd:`git`
  - :kbd:`jq`

Preparation
-----------

| Run the shell script included in the materials obtained from the GitHub repository to retrieve the backyard execution status in bulk.
| The conf file is used by the settings and retrieval shells.

#. Obtain the shell script for bulk retrieval of backyard execution status from the repository using :kbd:`git clone`.

   .. code-block:: bash

      # Obtain the Exastro Platform materials
      git clone https://github.com/exastro-suite/exastro-platform.git


#. Move to the tools folder of the obtained materials and change the API destination URL in the API configuration file (:file:`api-auth.conf`) to the system administrator site address.

   .. code-block:: bash

      vi api-auth.conf

   | Changes

   - api-auth.conf

     .. code-block:: bash

        CONF_BASE_URL={system administrator site address}
        CURL_OPT=-svk

   .. tip::
       | If a self-signed certificate is used, a certificate error occurs.
       | You can avoid the certificate error by changing :kbd:`CURL_OPT=-sv` in the configuration file to :kbd:`CURL_OPT=-svk`, but it is recommended to install a proper certificate issued by a certification authority.


Executing the Bulk Retrieval of Backyard Execution Status
-----------------------------------------------------------

- Command

  .. code-block:: bash

      ./get-backyard-execute-check.sh


- Input after running the command (input example)

  .. code-block:: bash

      your username : Enter the system administrator's own user name
      your password : Enter the system administrator's own password


- Result display on success

  | `"result": "000-00000"` indicates success.

  .. code-block:: bash

      < HTTP/1.1 200 OK
      < Date: Tue, 10 Oct 2023 07:59:09 GMT
      < Content-Type: application/json
      < Content-Length: 2449
      < Connection: keep-alive
      <
      { [data not shown]
      * Connection #0 to host platform-auth left intact
      {
        "data": {
          "execute_count": 3,  # Count of targets with status "Preparing", "Running", or "Running (Delayed)" in the entire system (excluding ita-by-conductor-synchronize)
          "organizations": [
            {
              "id": "Organization_01",# Organization in the system
              "execute_count": 2,  # Count of targets with status "Preparing", "Running", or "Running (Delayed)" per organization (excluding ita-by-conductor-synchronize)
              "workspaces": [
                {
                  "id": "Workspace_01",  # Workspace in the organization
                  "execute_count": 2,  # Count of targets with status "Preparing", "Running", or "Running (Delayed)" per workspace (excluding ita-by-conductor-synchronize)
                  "backyards": {  # If any target of a backyard function has the status "Preparing", "Running", or "Running (Delayed)", its ID, last update timestamp, status ID, and status name are stored
                    "ita-by-ansible-execute": [
                      {
                        "id": "965dfd15-b741-4dd8-9136-00e505b14c44",
                        "last_update_timestamp": "2023-10-10T16:58:18.748121Z",
                        "status_id": "3",
                        "status_name": "Running"
                      },
                      {
                        "id": "f3d52038-cb76-470f-ab7e-1898df107a87",
                        "last_update_timestamp": "2023-10-10T16:58:39.247824Z",
                        "status_id": "3",
                        "status_name": "Running"
                      }
                    ],
                    "ita-by-conductor-synchronize": [
                      {
                        "id": "6b9743ab-73fd-49e9-b20b-910f00546827",
                        "last_update_timestamp": "2023-10-10T16:55:04.053156Z",
                        "status_id": "3",
                        "status_name": "Running"
                      },
                      {
                        "id": "9b8ab1d7-b2f7-4e78-8529-e79b63ce495b",
                        "last_update_timestamp": "2023-10-10T16:50:02.175727Z",
                        "status_id": "3",
                        "status_name": "Running"
                      }
                    ],
                    "ita-by-excel-export-import": [],
                    "ita-by-menu-create": [],
                    "ita-by-menu-export-import": [],
                    "ita-by-terraform-cli-execute": [],
                    "ita-by-terraform-cloud-ep-execute": []
                  }
                }
              ]
            },
            {
              "id": "Organization_02",  # Organization in the system
              "execute_count": 1,  # Count of targets with status "Preparing", "Running", or "Running (Delayed)" per organization (excluding ita-by-conductor-synchronize)
              "workspaces": [
                {
                  "id": "Workspace_01",  # Workspace in the organization
                  "execute_count": 0,  # Count of targets with status "Preparing", "Running", or "Running (Delayed)" per workspace (excluding ita-by-conductor-synchronize)
                  "backyards": {
                    "ita-by-ansible-execute": [],
                    "ita-by-conductor-synchronize": [],
                    "ita-by-excel-export-import": [],
                    "ita-by-menu-create": [],
                    "ita-by-menu-export-import": [],
                    "ita-by-terraform-cli-execute": [],
                    "ita-by-terraform-cloud-ep-execute": []
                  }
                },
                {
                  "id": "Workspace_02",  # Workspace in the organization
                  "execute_count": 1,  # Count of targets with status "Preparing", "Running", or "Running (Delayed)" per workspace (excluding ita-by-conductor-synchronize)
                  "backyards": {  # If any target of a backyard function has the status "Preparing", "Running", or "Running (Delayed)", its ID, last update timestamp, status ID, and status name are stored
                    "ita-by-ansible-execute": [],
                    "ita-by-conductor-synchronize": [],
                    "ita-by-excel-export-import": [],
                    "ita-by-menu-create": [],
                    "ita-by-menu-export-import": [],
                    "ita-by-terraform-cli-execute": [],
                    "ita-by-terraform-cloud-ep-execute": [
                      {
                        "id": "da1ac029-5e2d-45d7-8516-3c54edbad45d",
                        "last_update_timestamp": "2023-10-10T17:13:58.744328Z",
                        "status_id": "3",
                        "status_name": "Running"
                      }
                    ]
                  }
                }
              ]
            }
          ]
        },
        "message": "SUCCESS",
        "result": "000-00000",
        "ts": "2023-10-10T07:59:05.079Z"
      }

  | As in the following example, it is recommended to set "Read-only mode" to ON after execute_count becomes 0.

  .. code-block:: bash

      < HTTP/1.1 200 OK
      < Date: Tue, 10 Oct 2023 07:59:09 GMT
      < Content-Type: application/json
      < Content-Length: 2449
      < Connection: keep-alive
      <
      { [data not shown]
      * Connection #0 to host platform-auth left intact
      {
        "data": {
          "execute_count": 0,  # Count of targets with status "Preparing", "Running", or "Running (Delayed)" in the entire system (excluding ita-by-conductor-synchronize)
          "organizations": [
            {
              "id": "Organization_01",  # Organization in the system
              "execute_count": 0,  # Count of targets with status "Preparing", "Running", or "Running (Delayed)" per organization (excluding ita-by-conductor-synchronize)
              "workspaces": [
                {
                  "id": "Workspace_01",  # Workspace in the organization
                  "execute_count": 0,  # Count of targets with status "Preparing", "Running", or "Running (Delayed)" per workspace (excluding ita-by-conductor-synchronize)
                  "backyards": {  # If any target of a backyard function has the status "Preparing", "Running", or "Running (Delayed)", its ID, last update timestamp, status ID, and status name are stored
                    "ita-by-ansible-execute": [],
                    "ita-by-conductor-synchronize": [
                      {
                        "id": "6b9743ab-73fd-49e9-b20b-910f00546827",
                        "last_update_timestamp": "2023-10-10T16:55:04.053156Z",
                        "status_id": "3",
                        "status_name": "Running"
                      },
                      {
                        "id": "9b8ab1d7-b2f7-4e78-8529-e79b63ce495b",
                        "last_update_timestamp": "2023-10-10T16:50:02.175727Z",
                        "status_id": "3",
                        "status_name": "Running"
                      }
                    ],
                    "ita-by-excel-export-import": [],
                    "ita-by-menu-create": [],
                    "ita-by-menu-export-import": [],
                    "ita-by-terraform-cli-execute": [],
                    "ita-by-terraform-cloud-ep-execute": []
                  }
                }
              ]
            },
            {
              "id": "Organization_02",  # Organization in the system
              "execute_count": 0,  # Count of targets with status "Preparing", "Running", or "Running (Delayed)" per organization (excluding ita-by-conductor-synchronize)
              "workspaces": [
                {
                  "id": "Workspace_01",  # Workspace in the organization
                  "execute_count": 0,  # Count of targets with status "Preparing", "Running", or "Running (Delayed)" per workspace (excluding ita-by-conductor-synchronize)
                  "backyards": {
                    "ita-by-ansible-execute": [],
                    "ita-by-conductor-synchronize": [],
                    "ita-by-excel-export-import": [],
                    "ita-by-menu-create": [],
                    "ita-by-menu-export-import": [],
                    "ita-by-terraform-cli-execute": [],
                    "ita-by-terraform-cloud-ep-execute": []
                  }
                },
                {
                  "id": "Workspace_02",  # Workspace in the organization
                  "execute_count": 0,  # Count of targets with status "Preparing", "Running", or "Running (Delayed)" per workspace (excluding ita-by-conductor-synchronize)
                  "backyards": {  # If any target of a backyard function has the status "Preparing", "Running", or "Running (Delayed)", its ID, last update timestamp, status ID, and status name are stored
                    "ita-by-ansible-execute": [],
                    "ita-by-conductor-synchronize": [],
                    "ita-by-excel-export-import": [],
                    "ita-by-menu-create": [],
                    "ita-by-menu-export-import": [],
                    "ita-by-terraform-cli-execute": [],
                    "ita-by-terraform-cloud-ep-execute": []
                  }
                }
              ]
            }
          ]
        },
        "message": "SUCCESS",
        "result": "000-00000",
        "ts": "2023-10-10T07:59:05.079Z"
      }


- To call the REST API directly, you can call it as follows.

  .. code-block:: bash

      BASE64_BASIC=$(echo -n "Set the system administrator's user name:Set the system administrator's password" | base64)
      BASE_URL=Set the system administrator site address

      curl -k -X GET \
          -H "Content-Type: application/json" \
          -H "Authorization: basic ${BASE64_BASIC}" \
          "${BASE_URL}/api/ita/backyard-execute-check/"

