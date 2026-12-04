.. _api_authentication:

About API Access (Authentication)
=================================

| For the API endpoints, parameters, and details you want to use, see ":ref:`api_operator`" and ":ref:`api_system_manager`" for each type of user.
| When executing the API using Bearer authentication, see "About API Access (Authentication) - Bearer Authentication" for each user and change the authentication method.

.. warning::
   | About the language used when executing the API

   - The language information from the last login is referenced.

.. tip::
   | About executing the API with Basic authentication for a newly created user

   - Because the settings after the first login have not been performed, an authentication error occurs.
     See ":ref:`first_login`" and take the necessary action.

   .. code-block:: bash

      {
          "data": null,
          "message": "Authentication failed.",
          "result": "401-00002",
          "ts": "2023-10-13T08:19:22.913Z"
      }


.. _api_execution_example:

Execution Examples of the Registration/Edit APIs and Related APIs
=================================================================

| The following describes execution examples of the registration/edit APIs and related APIs.

-  :ref:`api_execution_example_filter`
-  :ref:`api_execution_example_maintenance`
-  :ref:`parameter_information`

| In the following API execution descriptions, Basic authentication is used as the authentication method.
| To execute the API using Bearer authentication, see ":ref:`operator_certification_bearer`".

.. tip::
   | How to check the menu name used in the API endpoint

   - Check the record of the relevant menu in ":menuselection:`Management Console --> Menu list`" and use the value of ":menuselection:`Menu name rest`".


.. tip:: | Supplementary information on JSON data and FORM data used in parameters
    | About the format and method of specifying parameters
    | Use the appropriate method depending on the content type, the method of specifying parameters, the curl execution environment, and so on.

    - Save the JSON data in a JSON file and specify the JSON file as the parameter
    - If the single quotation mark "'" of the JSON data cannot be used, use double quotation marks " and escape the double quotation marks used inside
    - Change the trailing "\\" and "^" to the ones appropriate for your environment

    | For details on how to specify parameters by content type, see ":ref:`maintenance_parameters_by_content_type`".

    .. code-block:: bash
       :caption: When using JSON data

       curl -X POST \
       "http://servername/api/organization_1/workspaces/workspace_1/ita/menu/playbook_files/maintenance/all/" \
       -H "Authorization: Basic dXNlcl9pZDpwYXNzd29yZA==" \
       -H "Content-Type: application/json" \
       --data-raw [ { \"file\": { \"playbook_file\": \"LSBuYW1lOiBydW4gImVjaG8iCiAgY29tbWFuZDogZWNobyB7eyBWQVJfU1RSXzEgfX0=\" }, \"parameter\": { \"discard\": \"0\", \"item_no\": null, \"playbook_name\": \"echo\", \"playbook_file\": \"echo.yml\", \"remarks\": null, \"last_update_date_time\": null, \"last_updated_user\": null }, \"type\": \"Register\" } ]


    .. code-block:: bash
       :caption: When using a JSON file

       curl -X POST \
       "http://servername/api/organization_1/workspaces/workspace_1/ita/menu/playbook_files/maintenance/all/" \
       -H "Authorization: Basic dXNlcl9pZDpwYXNzd29yZA==" \
       -H "Content-Type: application/json" \
       -d @playbook_files_sample.json


    .. code-block:: json
       :caption: Contents of playbook_files_sample

       [
           {
               "file": {
                   "playbook_file": "LSBuYW1lOiBydW4gImVjaG8iCiAgY29tbWFuZDogZWNobyB7eyBWQVJfU1RSXzEgfX0="
               },
               "parameter": {
                   "discard": "0",
                   "item_no": null,
                   "playbook_name": "echo",
                   "playbook_file": "echo.yml",
                   "remarks": null,
                   "last_update_date_time": null,
                   "last_updated_user": null
               },
               "type": "Register"
           }
       ]

    .. code-block:: bash
       :caption: When not using single quotation marks

       curl -X POST \
       "http://servername/api/organization_1/workspaces/workspace_1/ita/menu/playbook_files/maintenance/all/" \
       -H "Authorization: Basic dXNlcl9pZDpwYXNzd29yZA==" \
       -F "json_parameters=[{\"parameter\":{\"discard\":\"0\",\"item_no\":null,\"playbook_name\":\"echo\",\"playbook_file\":\"echo.yml\",\"remarks\":null,\"last_update_date_time\":null,\"last_updated_user\":null},\"type\":\"Register\"}] " \
       -F "0.playbook_file=@echo.yml"


.. _api_execution_example_filter:

Getting a List (Menu Filter: Getting Records)
---------------------------------------------

| The following sample uses Basic authentication to call the record acquisition API for ":menuselection:`Device List`".

.. code-block:: bash
   :caption: Calling the record acquisition API for the Device List

    BASEURL="https://servername"
    ORGANIZATION_ID="Organization ID"
    WORKSPACE_ID="Workspace ID"
    MENU="device_list"
    USERNAME="User name"
    PASSWORD="Password"
    BASE64_BASIC=$(echo -n "Set the user name:Set the password" | base64)

    # Get all records of the Device List
    curl -X GET -u "${USERNAME}:${PASSWORD}" "${BASEURL}/api/${ORGANIZATION_ID}/workspaces/${WORKSPACE_ID}/ita/menu/${MENU}/filter/"

    # Get all records of the Device List
    curl -X GET \
      "${BASEURL}/api/${ORGANIZATION_ID}/workspaces/${WORKSPACE_ID}/ita/menu/${MENU}/filter/" \
      -H "Authorization: Basic ${BASE64_BASIC}" \

    # Get records of the Device List with a condition (condition: excluding discarded records)
    curl -X POST \
      "${BASEURL}/api/${ORGANIZATION_ID}/workspaces/${WORKSPACE_ID}/ita/menu/${MENU}/filter/" \
      -H "Authorization: Basic ${BASE64_BASIC}" \
      -H "Content-Type: application/json" \
      --data-raw "{\"discard\":{\"LIST\":[\"0\"]}}"

.. tip::
  | About specifying conditions when getting a list
  | The search methods available for specifying conditions are described below.

  .. list-table:: Search options that can be specified when getting a list
     :header-rows: 1
     :align: left

     * - **Option**
       - **Description**
       - **Setting example**
       - **Constraints**
     * - NORMAL
       - | Performs a partial-match search.
         | Searches for records containing the specified word or phrase.
       - {"Target key":{"NORMAL":"Search condition"}}
       -
     * - LIST
       - | Performs an exact-match search.
         | Searches for records that match the specified word or phrase.
       - {"Target key":{"LIST":["Search condition"]}}
       -
     * - RANGE
       - | Performs a search by specifying a range.
         | Searches for records that fall within the specified range.
         | When only START is specified, records greater than or equal to the specified condition are searched.
         | When only END is specified, records less than or equal to the specified condition are searched.
       - {"Target key":{"RANGE":{"START":"Search condition","END":"Search condition"}}}
       -
  .. code-block:: json
     :caption: Parameter structure of conditions when getting a list

      {
          "Target key": {
              "NORMAL": "Specify the search condition"
          },
          "Target key": {
              "LIST": [
                  "Specify the search condition",
                  "Specify the search condition"
              ]
          },
          "Target key": {
              "RANGE": {
                  "START": "Specify the search condition",
                  "END": "Specify the search condition"
              }
          }
      }

  | Parameters for a search of the Device List with specified conditions:

  - Excluding discarded records
  - Host name contains "host"
  - Last updated date/time is between "2023/01/01 00:00:00" and "2023/12/31 00:00:00"

  .. code-block:: json
     :caption: Example of a Device List search with specified conditions

      {
          "host_name": {
              "NORMAL": "host"
          },
          "discard": {
              "LIST": [
                  "0"
              ]
          },
          "last_update_date_time": {
              "RANGE": {
                  "START": "2023/01/01 00:00:00",
                  "END": "2023/12/31 00:00:00"
              }
          }
      }

.. tip::
   | About discarding records (logical deletion)

   - | This refers to records in a logically deleted state.
   - | The discard value of each record indicates the logical deletion state of the record.
     | - "0": Valid record
     | - "1": Discarded record

   - Discarded records are not subject to validation.


.. tip::
   | About file output

   - File data is output as a base64-encoded string. Decode it with base64 as necessary before use.

.. tip::
   | About some encrypted items

   - Some items, such as passwords, are stored in encrypted form.
   - The values output by the list acquisition API are null, and the registered values are not output.

   | ※ For items stored in encrypted form, see the manual of each menu.


.. _api_execution_example_maintenance:

Registration and Editing (Menu MaintenanceAll: Bulk Operation of Records)
-------------------------------------------------------------------------

| The following Content-Types can be selected as the method of specifying parameters for the registration/edit API.

- application/json format

  - Parameters are sent as JSON data.
  - File data is written in the parameters as a base64 string and sent.

- multipart/form-data format

  - Parameters and files are sent as form data.
  - The key of the file form data is the index of the parameter JSON data and the target key joined with ".".


| The following samples use Basic authentication to call the record operation APIs for ":menuselection:`Ansible Common --> Device List`" and ":menuselection:`Ansible-Legacy --> Playbook Files`".

- :ref:`api_execution_example_maintenance_device_list`
- :ref:`api_execution_example_maintenance_playbook_files`

.. tip::
   | About validation during registration and editing

   - The same validation as when registering or editing from the screen is applied to registration and editing through the API.
   - For validation of each item, see the manual of each menu.


.. _maintenance_parameters_by_content_type:

Differences in Parameter Structure by Content-Type
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| The following explains the parameter structure for each Content-Type.
| For how to obtain and check the target keys used in parameters, see ":ref:`parameter_information`".

- Content-Type: application/json

.. code-block:: json
   :caption: Parameter structure (application/json)

    [
        {
            "file": {
                "Target key": "String obtained by base64-encoding the file data"
            },
            "parameter": {
                "Target key": "Value"
            },
            "type":"Register"
        }
    ]

- Content-Type: multipart/form-data

.. code-block:: bash
   :caption: Parameter structure (multipart/form-data)

    json_parameters='
        [
            {
                "parameter": {
                    "Target key": "Value",
                },
                "type":"Register"
            }
        ]'
    X.<Target key>=@echo.yml

    # For X, specify the number corresponding to the index of json_parameters.

| The following describes parameter examples for registration and update.

- Sample registration of ":menuselection:`Ansible-Legacy --> Playbook Files`"

.. code-block:: json
   :caption: Parameters for curl --data-raw when Content-Type is application/json

    [
        {
            "file": {
                "playbook_file": "LSBuYW1lOiBydW4gImVjaG8iCiAgY29tbWFuZDogZWNobyB7eyBWQVJfU1RSXzEgfX0="
            },
            "parameter": {
                "discard": "0",
                "item_no": null,
                "playbook_name": "echo",
                "playbook_file": "echo.yml",
                "remarks": null,
                "last_update_date_time": null,
                "last_updated_user": null
            },
            "type": "Register"
        }
    ]


.. code-block:: bash
   :caption:  Parameters for curl -F when Content-Type is multipart/form-data

   json_parameters='[
       {
           "parameter": {
               "discard": "0",
               "item_no": null,
               "playbook_name": "echo",
               "playbook_file": "echo.yml",
               "remarks": null,
               "last_update_date_time": null,
               "last_updated_user": null
           },
           "type": "Register"
       }
   ]'
   # File data
   0.playbook_file=@echo.yml

    ※ Line breaks and indentation are included for readability.

- Sample update of ":menuselection:`Ansible-Legacy --> Playbook Files`"

.. code-block:: json
    :caption: Parameters for curl --data-raw when Content-Type is application/json

    [
        {
            "file": {
                "playbook_file": "LSBuYW1lOiBydW4gImVjaG8iDQogIGNvbW1hbmQ6IGVjaG8ge3sgVkFSX1NUUl8xIH19DQoNCi0gbmFtZTogcGF1c2UNCiAgcGF1c2U6DQogICAgc2Vjb25kczogMTAw"
            },
            "parameter": {
                "discard": "0",
                "item_no": "00000000-0000-0000-0000-000000000000",
                "playbook_name": "echo_pause100",
                "playbook_file": "echo_pause100.yml",
                "remarks": null,
                "last_update_date_time": "2023/10/11 09:24:09.928044",
                "last_updated_user": "User name"
            },
            "type": "Update"
        }
    ]

.. code-block:: bash
    :caption: Parameters for curl -F when Content-Type is multipart/form-data

    json_parameters='[
        {
            "parameter": {
                "discard": "0",
                "item_no": "00000000-0000-0000-0000-000000000000",
                "playbook_name": "echo_pause100",
                "playbook_file": "echo_pause100.yml",
                "remarks": null,
                "last_update_date_time": "2023/10/11 09:24:09.928044",
                "last_updated_user": "User name"
            },
            "type": "Register"
        }
    ]'
    # File data
    0.playbook_file=@echo_pause100.yml

    ※ Line breaks and indentation are included for readability.


.. tip::
   | About the value of last_update_date_time when updating records

   - For last_update_date_time, use the value of the latest relevant record obtained with FILTER.
   - If it does not match the latest value, the record is not updated.

.. tip::
   | About file operations using application/json

   - | How to register and update files
     | Specify the values to register or update in the specified keys under parameter and file.
     | Specify the file name in the target key under parameter, and specify the base64-encoded string of the file in the target key under file.

   - | How to change a file name
     | To change only the file name, change the value of the target key under parameter, and specify the base64-encoded string of the file in the target key under file.
     | Even if the file data is not changed, specify it in the target key under file.
     | If only the value of the target key under parameter is changed and the target key under file does not exist, the record is excluded from the update.

   - | How to delete a file
     | Specify the target key under parameter as "" or null. If "null" is specified, it is recognized as a file name.

.. tip::
   | About file operations using multipart/form-data

   - | How to register and update files
     | Specify the values to register or update in the specified keys under parameter.
     | Specify the file name in the target key under parameter.
     | For the file data, use the JSON data index and the target key joined with "." as the -F key, and specify the file path.

   - | How to change a file name
     | To change only the file name, change the value of the target key under parameter, and use the JSON data index of json_parameters and the target key joined with "." as the -F key, and specify the file path.
     | Even if the file data is not changed, use the JSON data index and the target key joined with "." as the -F key, and specify the file path.
     | If only the value of the target key under parameter is changed and the file data is not specified, the record is excluded from the update.

   - | How to delete a file
     | Specify the target key under parameter as "" or null. If "null" is specified, it is recognized as a file name.


.. tip::
   | About updating only the values of other items without changing the file data or file name

   - Change only the value of the target item under parameter, and update without specifying the file under file or with -F and without including the key of the target item.

.. tip::
   | About the values of pull-down items

   - For the targets and usable values of pull-down items, see the information obtained with ":ref:`parameter_information_pulldown_info`".

.. _api_execution_example_maintenance_device_list:

Ansible Common - Device List
^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.. code-block:: bash
   :caption: Execution procedure (sample): Device List

   BASEURL="https://servername"
   ORGANIZATION_ID="Organization ID"
   WORKSPACE_ID="Workspace ID"
   MENU="device_list"
   USERNAME="User name"
   PASSWORD="Password"
   BASE64_BASIC=$(echo -n "Set the user name:Set the password" | base64)

   # Content-Type: application/json
   curl -X POST \
     "${BASEURL}/api/${ORGANIZATION_ID}/workspaces/${WORKSPACE_ID}/ita/menu/${MENU}/maintenance/all/" \
     -H "Authorization: Basic ${BASE64_BASIC}" \
     -H "Content-Type: application/json" \
     --data-raw "[{ \"file\": {\"ssh_private_key_file\": \"\", \"server_certificate\": \"\"}, \"parameter\": { \"authentication_method\": \"Password authentication\", \"connection_options\": null, \"connection_type\": \"machine\", \"discard\": \"0\", \"host_dns_name\": null, \"host_name\": \"exastro-test\", \"hw_device_type\": null, \"instance_group_name\": null, \"inventory_file_additional_option\": null, \"ip_address\": \"127.0.0.1\", \"lang\": \"utf-8\", \"login_password\": \"password\", \"login_user\": \"root\", \"os_type\": null, \"passphrase\": null, \"port_no\": null, \"protocol\": \"ssh\", \"remarks\": null, \"server_certificate\": null, \"ssh_private_key_file\": null }} ]"

   ※ For ssh_private_key_file and server_certificate under file, specify the base64-encoded files.

   # Content-Type: Multipart/form-data
   curl -X POST \
     "${BASEURL}/api/${ORGANIZATION_ID}/workspaces/${WORKSPACE_ID}/ita/menu/${MENU}/maintenance/all/" \
     -H "Authorization: Basic ${BASE64_BASIC}" \
     -F 'json_parameters="[ { "parameter": { "discard": "0", "managed_system_item_number": null, "hw_device_type": null, "host_name": "exastro-test", "host_dns_name": null, "ip_address": "127.0.0.1", "login_user": "root", "login_password": "asdfghjkl", "ssh_private_key_file": "ssh_key_file.pem", "authentication_method": "Password authentication","port_no": null, "server_certificate": "certificate_file.crt", "protocol": "ssh", "os_type": null, "lang": "utf-8", "connection_options": null, "inventory_file_additional_option": null, "instance_group_name": null,"connection_type": "machine", "remarks": null,"last_update_date_time": null, "last_updated_user": null}, "type": "Register" }]"' \
     -F '0.ssh_private_key_file=@/ssh_key_file.pem' \
     -F '0.server_certificate=@/certificate_file.crt' \


.. _api_execution_example_maintenance_playbook_files:

Ansible-Legacy - Playbook Files
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: bash
   :caption: Execution procedure (sample): Playbook Files

   BASEURL="https://servername"
   ORGANIZATION_ID="Organization ID"
   WORKSPACE_ID="Workspace ID"
   MENU="playbook_files"
   USERNAME="User name"
   PASSWORD="Password"
   BASE64_BASIC=$(echo -n "Set the user name:Set the password" | base64)

   # Content-Type: application/json
   curl -X POST \
     "${BASEURL}/api/${ORGANIZATION_ID}/workspaces/${WORKSPACE_ID}/ita/menu/${MENU}/maintenance/all/" \
     -H "Authorization: Basic ${BASE64_BASIC}" \
     -H "Content-Type: application/json" \
     --data-raw "[{\"file\":{\"playbook_file\":\"LSBuYW1lOiBydW4gImVjaG8iCiAgY29tbWFuZDogZWNobyB7eyBWQVJfU1RSXzEgfX0=\"},\"parameter\":{\"discard\":\"0\",\"item_no\":null,\"playbook_name\":\"echo\",\"playbook_file\":\"echo.yml\",\"remarks\":null,\"last_update_date_time\":null,\"last_updated_user\":null},\"type\":\"Register\"}]"

   # Content-Type: Multipart/form-data
   curl -X POST
    "${BASEURL}/api/${ORGANIZATION_ID}/workspaces/${WORKSPACE_ID}/ita/menu/${MENU}/maintenance/all/" \
    -H "Authorization: Basic ${BASE64_BASIC}" \
    -F "json_parameters=[{\"parameter\":{\"discard\":\"0\",\"item_no\":null,\"playbook_name\":\"echo\",\"playbook_file\":\"echo.yml\",\"remarks\":null,\"last_update_date_time\":null,\"last_updated_user\":null},\"type\":\"Register\"}] " \
    -F "0.playbook_file=@echo.yml"


.. _parameter_information:

API Parameter-Related Information (Menu Info: Getting Menu Information)
-----------------------------------------------------------------------

| About creating parameters for bulk operation of records
| For the structure of the parameters and items for bulk operation of records, see the following.

-  :ref:`parameter_information_menu_info`
-  :ref:`parameter_information_column_info`
-  :ref:`parameter_information_pulldown_info`

.. _parameter_information_menu_info:

Menu Information
^^^^^^^^^^^^^^^^

| You can obtain the menu configuration information and the setting values for column groups and columns used in :ref:`api_execution_example_maintenance`.


- | /api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/info/

  .. code-block:: bash
     :caption: API for getting menu configuration information

     BASEURL="https://servername"
     ORGANIZATION_ID="Organization ID"
     WORKSPACE_ID="Workspace ID"
     MENU="Target menu"
     USERNAME="User name"
     PASSWORD="Password"
     BASE64_BASIC=$(echo -n "Set the user name:Set the password" | base64)

     curl -X GET \
       "${BASEURL}/api/${ORGANIZATION_ID}/workspaces/${WORKSPACE_ID}/ita/menu/${MENU}/info/" \
       -H "Authorization: Basic ${BASE64_BASIC}" \

  .. code-block:: text
     :caption: About menu configuration information

     {
         "data": {
             "column_group_info": {},
             "column_info": {
                 "cX": {
                     "column_name": "",     # Item name displayed on the screen
                     "column_name_rest": "", # Item name specified in the API parameters
                     "auto_input": "",      # Auto-input flag
                     "input_item": "",      # Input target flag
                     "view_item": "",       # Output target flag
                     "required_item": "",   # Required input flag
                     "unique_item": "",     # Unique constraint flag
                     "...omitted...": ""      #
                 },
             },
             "custom_menu": {
                 "...omitted...": "",
             },
             "menu_info": {
                 "...omitted...": "",
             }
         },
         "message": "SUCCESS",
         "result": "000-00000",
         "ts": "2023-10-11T05:41:27.678Z"
     }

.. tip:: | Menu item information and setting values for the parameters of bulk record operation
    | About the keys and setting values of the item information (column_info) of the menu information acquisition API

    .. list-table:: Keys and setting values of menu item information
       :header-rows: 1
       :align: left

       * - **Key**
         - **Description**
         - **Setting value**
       * - column_name
         - Item name displayed on the screen
         - String
       * - column_name_rest
         - Item name specified in the API parameters
         - String
       * - auto_input
         - | Auto-input flag
           | Items automatically entered by the system
         - | "0": Not a target
           | "1": Target
       * - input_item
         - | Input target flag
           | Input target items when executing the registration/edit API
         - | "0": Not a target
           | "1": Target
           | "2": Hidden
       * - view_item
         - | Output target flag
           | Output target items when executing the filter API
         - | "0": Not a target
           | "1": Target
       * - required_item
         - | Required input flag
           | Required items when executing the registration/edit API
         - | "0": Not a target
           | "1": Target
       * - unique_item
         - | Unique constraint flag
           | Items subject to the unique constraint when executing the registration/edit API
         - | "0": Not a target
           | "1": Target

    | ※ For validation, see the manual of each menu.

.. _parameter_information_column_info:

Parameter Item Information
^^^^^^^^^^^^^^^^^^^^^^^^^^
| You can obtain the parameter information used in :ref:`api_execution_example_maintenance`.
| To check more detailed settings, also see :ref:`parameter_information_menu_info`.

- | /api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/info/column/

  .. code-block:: bash
     :caption: API for getting parameter items

     BASEURL="https://servername"
     ORGANIZATION_ID="Organization ID"
     WORKSPACE_ID="Workspace ID"
     MENU="Target menu"
     USERNAME="User name"
     PASSWORD="Password"
     BASE64_BASIC=$(echo -n "Set the user name:Set the password" | base64)

     curl -X GET \
       "${BASEURL}/api/${ORGANIZATION_ID}/workspaces/${WORKSPACE_ID}/ita/menu/${MENU}/column/" \
       -H "Authorization: Basic ${BASE64_BASIC}" \


  - | Example: Response for ":menuselection:`Playbook Files`"

  .. code-block:: bash
     :caption: About the menu column information: Playbook Files

     {
         "data": {
             "discard": "Discard flag",
             "item_no": "Item No.",
             "last_update_date_time": "Last updated date/time",
             "last_updated_user": "Last updated by",
             "playbook_file": "Playbook file",
             "playbook_name": "Playbook file name",
             "remarks": "Remarks"
         },
         "message": "SUCCESS",
         "result": "000-00000",
         "ts": "2023-10-11T06:48:10.697Z"
     }


.. _parameter_information_pulldown_info:

Lists Usable for Pull-Down Items
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| You can obtain a list of the pull-down items usable in :ref:`api_execution_example_maintenance`.

- | /api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/info/pulldown/

  .. code-block:: bash
     :caption: API for getting pull-down item information

     BASEURL="https://servername"
     ORGANIZATION_ID="Organization ID"
     WORKSPACE_ID="Workspace ID"
     MENU="Target menu"
     USERNAME="User name"
     PASSWORD="Password"
     BASE64_BASIC=$(echo -n "Set the user name:Set the password" | base64)

     curl -X GET \
       "${BASEURL}/api/${ORGANIZATION_ID}/workspaces/${WORKSPACE_ID}/ita/menu/${MENU}/info/pulldown/" \
       -H "Authorization: Basic ${BASE64_BASIC}" \

  - | Example: Response for ":menuselection:`Device List`"

  .. code-block:: json
     :caption: About the list of pull-down items: Device List

     {
         "data": {
             "authentication_method": {
                 "1": "Key authentication (no passphrase)",
                 "2": "Password authentication",
                 "4": "Key authentication (with passphrase)",
                 "5": "Password authentication (winrm)"
             },
             "connection_type": {
                 "1": "machine",
                 "4": "network"
             },
             "hw_device_type": {
                 "1": "SV",
                 "2": "ST",
                 "3": "NW"
             },
             "instance_group_name": {
             },
             "lang": {
                 "1": "utf-8",
                 "2": "shift_jis",
                 "3": "euc"
             },
             "os_type": {
             },
             "protocol": {
                 "1": "telnet",
                 "2": "ssh"
             }
         },
         "message": "SUCCESS",
         "result": "000-00000",
         "ts": "2023-10-13T09:07:04.036Z"
     }

.. _api_apply:

Parameter Application (API)
===========================

| This API performs everything from operation generation to parameter application, and then executes Conductor work.
| Note that it does not check whether the Conductor work execution has completed. To check completion, use :menuselection:`Conductor  -->  Conductor history`.

.. _api_apply_request_format_description:

Request Format
--------------

| This section describes the request format of this API.

.. list-table:: Description of the request format
   :header-rows: 1
   :align: left

   * - Item
     - Description
   * - API category
     - Apply
   * - API name
     - Parameter application
   * - URL
     - /api/{organizaiton_id}/workspaces/{workspace_id}/ita/apply/
   * - method
     - POST
   * - headers
     - | content-type: application/json
       | Authorization: Basic authentication or Bearer authentication
       | To execute the API using Bearer authentication, see ":ref:`operator_certification_bearer`".
   * - Request body
     - | See Request body.

.. _api_apply_request_body_description:

Request body
------------

| This section describes the Request body.

.. table:: Description of the Request body
   :widths: 10 10 20 30 15 15 100
   :align: left

   +----------------------------------------+------------------------+------+------------------+-------------------------------------------------------------------------------------------------------------------------------+
   | Key                                    | Item                   | Req. | Type             | Description                                                                                                                   |
   +========================================+========================+======+==================+===============================================================================================================================+
   | conductor_class_name                   | Conductor name         | ○    | String           | | Specify the name of the Conductor for which work execution is requested.                                                    |
   |                                        |                        |      |                  | | Specify the :menuselection:`Conductor Name` registered in :menuselection:`Conductor --> Conductor class list`.              |
   |                                        |                        |      |                  | | Specifying a Conductor name not registered in :menuselection:`Conductor --> Conductor class list` results in an error.      |
   +----------------------------------------+------------------------+------+------------------+-------------------------------------------------------------------------------------------------------------------------------+
   | operation_name                         | Operation name         |      | String           | | Specify the name of the operation for which work execution is performed.                                                    |
   |                                        |                        |      |                  |                                                                                                                               |
   |                                        |                        |      |                  | + | Existing operation                                                                                                        |
   |                                        |                        |      |                  |   | Specify an :menuselection:`Operation Name` registered in :menuselection:`Basic Console --> Operation List`.               |
   |                                        |                        |      |                  |                                                                                                                               |
   |                                        |                        |      |                  | + | New operation                                                                                                             |
   |                                        |                        |      |                  |   | Specify an :menuselection:`Operation Name` that is not registered in \                                                    |
   |                                        |                        |      |                  |     :menuselection:`Basic Console --> Operation List`.                                                                        |
   |                                        |                        |      |                  |   | The specified operation_name is registered in :menuselection:`Basic Console --> Operation List`.                          |
   |                                        |                        |      |                  |                                                                                                                               |
   |                                        |                        |      |                  | + | Automatic operation numbering                                                                                             |
   |                                        |                        |      |                  |   | If operation_name is not specified or is omitted, an :menuselection:`Operation Name` is numbered with the following rule \|
   |                                        |                        |      |                  |     and registered in :menuselection:`Basic Console --> Operation List`.                                                      |
   |                                        |                        |      |                  |   |  Numbering rule: "yyyymmddhhmissffffffN"                                                                                  |
   |                                        |                        |      |                  |   |  y: year m: month d: day h: hour mi: minute s: second f: microsecond N: sequential number 0-9                             |
   |                                        |                        |      |                  |                                                                                                                               |
   +----------------------------------------+------------------------+------+------------------+-------------------------------------------------------------------------------------------------------------------------------+
   | schedule_date                          | Scheduled date/time    |      | String           | | Specify the scheduled date/time of the Conductor work execution as yyyy/mm/dd hh:mi:ss.                                     |
   |                                        |                        |      |                  | | If not specified or omitted, the Conductor is executed immediately.                                                         |
   +----------------------------------------+------------------------+------+------------------+-------------------------------------------------------------------------------------------------------------------------------+
   | parameter_info                         | Parameter information  |      | Array            | | Specify the parameter information for register/update/discard/restore operations.                                           |
   |                                        |                        |      |                  | | If multiple menus are targeted and the order matters, adjust it by the order of the array.                                  |
   |                                        |                        |      |                  | | Omit this when only executing the Conductor work.                                                                           |
   +----------------+-----------------------+------------------------+------+------------------+-------------------------------------------------------------------------------------------------------------------------------+
   | ※1             | (menu_name_rest)      | Menu name (REST)       |      | Array            | | Specify the :menuselection:`Menu name(rest)` of :menuselection:`Management Console --> Menu list`.                          |
   |                |                       |                        |      |                  | | If multiple records are targeted and the order matters, adjust it by the order of the array.                                |
   |                +--------+--------------+------------------------+------+------------------+-------------------------------------------------------------------------------------------------------------------------------+
   |                |        | type         | Record operation type  |      | String           | | Specify one of the following.                                                                                               |
   |                |        |              |                        |      |                  | | For registration: Register                                                                                                  |
   |                |        |              |                        |      |                  | | For update: Update                                                                                                          |
   |                |        |              |                        |      |                  | | For discard: Discard                                                                                                        |
   |                |        |              |                        |      |                  | | For restore: Restore                                                                                                        |
   |                |        +--------------+------------------------+------+------------------+-------------------------------------------------------------------------------------------------------------------------------+
   |                |        | file         | Upload file            |      | Dictionary       | | If there is a file upload column, specify combinations of column keys and values.                                           |
   |                |        |              |                        |      |                  | | For the value, specify the string obtained by base64-encoding the file data.                                                |
   |                |        +--------------+------------------------+------+------------------+-------------------------------------------------------------------------------------------------------------------------------+
   |                |        | parameter    | Parameter              |      | Dictionary       | | Specify combinations of the column keys and values of the target menu.                                                      |
   |                |        |              |                        |      |                  | | If "new operation" or "automatic operation numbering" is specified in operation_name, the column key and value \            |
   |                |        |              |                        |      |                  |   corresponding to the operation name need not be specified.                                                                  |
   |                |        |              |                        |      |                  | | Also, if conductor_class_name specifies a Conductor containing a Conductor call function (sub-Conductor) and you need \     |
   |                |        |              |                        |      |                  |   to explicitly specify an individual operation of the sub-Conductor, specify the relevant operation name.                    |
   +----------------+--------+--------------+------------------------+------+------------------+-------------------------------------------------------------------------------------------------------------------------------+

.. tip:: | ※1  The Request body from (menu_name_rest) to parameter has the same specification as the following record operation API.
   | - "Menu MaintenanceAll"


.. _api_apply_request_body_example:

Specific Examples of the Request Body
-------------------------------------

| Specific examples of the Request body are described below.

Executing a Conductor Using Registered Parameters with an Existing Operation
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

  .. code-block:: json

     {
       "conductor_class_name"  : "sample_conductor",
       "operation_name"        : "sample_operation"
     }


Scheduled Execution of a Conductor Using Registered Parameters with an Existing Operation
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

  .. code-block:: json

     {
       "conductor_class_name"  : "sample_conductor",
       "operation_name"        : "sample_operation",
       "schedule_date"         : "2024/12/31 23:59"
     }


Executing a Conductor with Parameters Applied to an Existing Operation
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

  .. figure:: /images/ja/api/Apply_API_request_body_exp3.png
     :align: left

  .. code-block:: json

     {
         "conductor_class_name": "sample_conductor",
         "operation_name" : "sample_operation",
         "schedule_date" : "",
         "parameter_info" : [
             {
                 "sample_menu_001" : [
                     {
                         "type" : "Register",
                         "parameter" : {
                             "host_name"             : "sample_host1",
                             "operation_name_select" : "2024/01/01 00:00_sample_operation",
                             "column_1"              : "value",
                             "column_2"              : "value.txt"
                         },
                         "file" : {
                             "column_2"              : "c2FtcGxlIGZpbGU="
                         }
                      }
                  ]
              }
         ]
     }

  .. tip::
      | About specifying the operation "operation_name_select"
      | For an existing operation, specify the value to set in the operation "operation_name_select" as "scheduled execution date" (YYYY/MM/DD hh:mm)_"operation name" of the relevant operation.


Executing a Conductor with Parameters Applied to a New Operation
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

  .. figure:: /images/ja/api/Apply_API_request_body_exp4.png
     :align: left

  .. code-block:: json

     {
         "conductor_class_name": "sample_conductor",
         "operation_name" : "new_operation",
         "schedule_date" : "",
         "parameter_info" : [
             {
                 "sample_menu_001" : [
                     {
                         "type" : "Register",
                         "parameter" : {
                             "host_name"             : "sample_host1",
                             "column_1"              : "value",
                             "column_2"              : "value.txt"
                         },
                         "file" : {
                             "column_2"              : "c2FtcGxlIGZpbGU="
                         }
                     }
                 ]
             }
         ]
     }

  .. tip::
      | About specifying the operation "operation_name_select"
      | For a new operation, specifying the operation "operation_name_select" is not required.


Scheduled Execution of a Conductor with Parameters Applied Using Automatic Operation Numbering
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

  .. figure:: /images/ja/api/Apply_API_request_body_exp5.png
     :align: left

  .. code-block:: json

     {
         "conductor_class_name": "sample_conductor",
         "schedule_date" : "",
         "parameter_info" : [
             {
                 "sample_menu_001" : [
                     {
                         "type" : "Register",
                         "parameter" : {
                             "host_name"             : "sample_host1",
                             "column_1"              : "value",
                             "column_2"              : "value.txt"
                         },
                         "file" : {
                             "column_2"              : "c2FtcGxlIGZpbGU="
                         }
                     }
                 ]
             }
         ]
     }

  .. tip::
      | About specifying the operation "operation_name_select"
      | For automatic operation numbering, specifying the operation "operation_name_select" is not required.


Executing a Conductor with Parameters Applied to Multiple Records of Multiple Menus
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

  .. figure:: /images/ja/api/Apply_API_request_body_exp6.png
     :align: left

  .. code-block:: json

     {
         "conductor_class_name": "sample_conductor",
         "operation_name" : "",
         "schedule_date" : "",
         "parameter_info" : [
             {
                 "sample_menu_001" : [
                     {
                         "type" : "Register",
                         "parameter" : {
                             "host_name"             : "sample_host1",
                             "column_1"              : "value11",
                             "column_2"              : "value.txt"
                         },
                         "file" : {
                             "column_2"              : "c2FtcGxlIGZpbGU="
                         }
                     },{
                         "type" : "Register",
                         "parameter" : {
                             "host_name"             : "sample_host2",
                             "column_1"              : "value11",
                             "column_2"              : "value.txt"
                         },
                         "file" : {
                             "column_2"              : "c2FtcGxlIGZpbGU="
                         }
                     }
                 ]
             },{
                 "sample_menu_002" : [
                     {
                         "type" : "Register",
                         "parameter" : {
                             "host_name"             : "sample_host1",
                             "column_1"              : "value",
                             "column_2"              : "value.txt"
                         },
                         "file" : {
                             "column_2"              : "c2FtcGxlIGZpbGU="
                         }
                     },{
                         "type" : "Register",
                         "parameter" : {
                             "host_name"             : "sample_host2",
                             "column_1"              : "value",
                             "column_2"              : "value.txt"
                         },
                         "file" : {
                             "column_2"              : "c2FtcGxlIGZpbGU="
                         }
                     }
                 ]
             }
         ]
     }

Executing a Conductor with Parameters Applied by Explicitly Specifying Individual Operations of a Sub-Conductor
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

  .. figure:: /images/ja/api/Apply_API_request_body_exp7.png
     :align: left

  .. code-block:: json

     {
         "conductor_class_name": "sample_main_conductor",
         "operation_name" : "",
         "schedule_date" : "",
         "parameter_info" : [
             {
                 "sample_menu_001" : [
                     {
                         "type" : "Register",
                         "parameter" : {
                             "host_name"             : "sample_host1",
                             "column_1"              : "value11",
                             "column_2"              : "value.txt"
                         },
                         "file" : {
                             "column_2"              : "c2FtcGxlIGZpbGU="
                         }
                     },{
                         "type" : "Register",
                         "parameter" : {
                             "host_name"             : "sample_host2",
                             "column_1"              : "value11",
                             "column_2"              : "value.txt"
                         },
                         "file" : {
                             "column_2"              : "c2FtcGxlIGZpbGU="
                         }
                     }
                 ]
             },{
                 "sample_menu_002" : [
                     {
                         "type" : "Register",
                         "parameter" : {
                             "host_name"             : "sample_host1",
                             "operation_name_select" : "2024/01/01 00:00_sample_operation",
                             "column_1"              : "value",
                             "column_2"              : "value.txt"
                         },
                         "file" : {
                             "column_2"              : "c2FtcGxlIGZpbGU="
                         }
                     },{
                         "type" : "Register",
                         "parameter" : {
                             "host_name"             : "sample_host2",
                             "operation_name_select" : "2024/01/01 00:00_sample_operation",
                             "column_1"              : "value",
                             "column_2"              : "value.txt"
                         },
                         "file" : {
                             "column_2"              : "c2FtcGxlIGZpbGU="
                         }
                     }
                 ]
             }
         ]
     }

.. _api_apply_response_format_description:

response body
-----------------------

| This section describes the response body of this API.

  .. code-block:: json
     :caption: On success

     {
         "data" : {
         "conductor_instance_id" : "ID assigned when the Conductor work was executed"
         }	,
         "message" : "SUCCESS",
         "result"  : "000-00000",
         "ts"      : "Processing date/time"
     }

  .. code-block:: json
     :caption: On error

     {
         "message" : "Error message",
         "result"  : "Error code",
         "ts"      : "Processing date/time"
     }

  .. code-block:: none
     :caption: Example of an error message

     Example of an error caused by an invalid number of characters in the value specified for key: column_1 of the 1st record (0-origin) of menu name (REST): sample_menu_001 specified in the Request body
     {
         "message": {
             "1": {                                                                                    The record number of the menu name (REST) is displayed 0-origin.
                "column_1": [ "Character length error (threshold: value<=8byte, value: 30byte), menu : sample_menu_001"]  Key: REST name of the item in error, Value: error content, menu: menu name (REST) in error
                  }
         },
         "result": "499-00201",
         "ts": "Execution date/time"
     }

.. _api_apply_important_notice:

Notes
-----------------------

| This API can apply parameters to menus that can be updated in ITA.
| However, due to the effect of transaction processing, the following notes apply.

Applying Parameters to Host Groups
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
   | If parameters are applied to ":menuselection:`HostGroup management`", Conductor work execution is performed without the analysis of hosts belonging to the specified host group being processed.
   | Register parameters for ":menuselection:`HostGroup management`" in advance with the following record operation APIs.
   |   - "Menu MaintenanceAll"
   |   - "Menu Maintenance"

Applying Parameters to Menus Subject to Variable Extraction
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
   | If parameters are applied to a menu subject to variable extraction, Conductor work execution is performed without the harvesting of variables used in the specified parameters being processed.
   | Register parameters for menus subject to variable extraction in advance with the following record operation APIs.
   |   - "Menu MaintenanceAll"
   |   - "Menu Maintenance"
   | For menus subject to variable extraction, see ":doc:`../terraform_driver/terraform_common` -> :ref:`terraform_common_variable_handling`" \
    ":doc:`../ansible-driver/ansible_common` -> :ref:`ansible_common_var_listup`".

Rollback on Error
^^^^^^^^^^^^^^^^^^^^^^^
   | This API updates the database with transaction processing.
   | If updating the database fails due to an invalid Request body or the like, the information updated within the transaction processing is rolled back.
