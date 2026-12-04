=======================================
Ansible Automation Platform Integration
=======================================

Purpose
=======

| This document introduces how the system administrator controls the use of Ansible Core, Ansible Automation Controller, Ansible Execution Agent, and Ansible Automation Platform (Cloud) for users belonging to an organization.


Registering Ansible Automation Controller
=========================================

| By registering Ansible Automation Controller, you can create a "job template" from a combination of a "project", an "inventory", and "credentials" and run Ansible.
| By combining multiple "job templates" to create a "workflow job template", you can express more diverse work flows.

Prerequisites
-------------

| The following commands are required for this work, so install them in advance.

- Applications required on the work client

  - :kbd:`curl`
  - :kbd:`git`
  - :kbd:`jq`

Registration Method
-------------------

| There are the following two ways to register Ansible Automation Controller in Exastro IT Automation.

.. tabs::

   .. group-tab:: Using configuration files and scripts

      - Features

      | Compared with registration using the REST API, this method does not require advance preparation of the parameter information to use, so it is suited to user operation.

      - Registration method

      | Run the shell script included in the materials obtained from the GitHub repository to register Ansible Automation Controller.

      #. Obtain the shell script for registering Ansible Automation Controller from the repository using :kbd:`git clone`.

         .. code-block:: bash
            :caption: Command

            # Obtain the Exastro Platform materials
            git clone https://github.com/exastro-suite/exastro-platform.git

      #. Set the management endpoint URL of the Exastro system in :kbd:`CONF_BASE_URL` of the configuration file.

         .. code-block:: bash
            :caption: Command

            # Register the configuration information for connecting to Exastro Platform
            vi ./exastro-platform/tools/api-auth.conf

         | For example, if you have performed :ref:`service publication settings (Ingress settings) <ingress_setting>`, it looks like the following.

         .. code-block:: diff
            :caption: api-auth.conf

            - CONF_BASE_URL=http://platform-auth:8001
            + CONF_BASE_URL=http://exastro-suite-mng.example.local
              CURL_OPT=-sv

         .. tip::
            | If you use a self-signed certificate, a certificate error occurs.
            | You can avoid the certificate error by changing :kbd:`CURL_OPT=-sv` in the configuration file to :kbd:`CURL_OPT=-svk`, but it is recommended to install a valid certificate issued by a certificate authority.

      #. Configure the Ansible Automation Controller information

         | Create the configuration file based on :file:`./exastro-platform/tools/initial-settings-ansible.sample.json`, as a JSON file that specifies the information of the Ansible Automation Controller to create.

         .. code-block:: bash
            :caption: Command

            cp -pi ./exastro-platform/tools/initial-settings-ansible{.sample,}.json

            vi ./exastro-platform/tools/initial-settings-ansible.json


         .. raw:: html

            <details>
              <summary>initial-settings-ansible.sample.json</summary>

         .. code-block:: json

            {
              "input_limit_setting": true,
              "execution_engine_list": [
                "Ansible Automation Controller", "Ansible Execution Agent"
              ],
              "initial_data": {
                "ansible_automation_controller_host_list": [
                  {
                    "file": {
                      "ssh_private_key_file": "LS0tLS1CRUdJTiBPUEVOU1NIIFBSSVZBVEUgS0VZLS0tLS0KYjNCbGJuTnphQzFyWlhrdGRqRUFBQUFBQkc1dmJtVUFBQUFFYm05dVpRQUFBQUFBQUFBQkFBQUJsd0FBQUFkemMyZ3RjbgpOaEFBQUFBd0VBQVFBQUFZRUF0V0ZvVVA5ZkZSRlhUTTV0U2s4cmU1dTVEVjNqclF3VVd5d2swMkwrZ0tkNElsOFQ4TnBkCk40Z3ZGVkMxM1VueGNxc1pxVWdEWk41NnphSnMrdThQcTBlVjl2R0dkWmZDcU11OHRrbzh5WUw2MGQ2VUVoVXFOVVJkb1UKSEJ3bngzbjZidlNWMVE0em56V0JBNVBqOFl3SENiL0swVGFEMndvMkRkbFhqTXhhTlpXTXlpRFVMbE1pSk02VFdCU0lYMwo2emE5ZnI2cGFmak5Vc0hBTk9YSTdGbUFQcC9Jcy80TmtJVkhZN2M1UkJkUTUvNWgrTCtxRmlVazhKbE9vcFdnMjJOWWlXCkpKUGM0U09iTWxtRUY1OEdMdloxZTlCS0FvaXEvdWIvVmlhZG9hRFlyTzlEM0U3UW1NTldWMjNNMnMyN2tnS0ZKcFJJSUMKbmllZlJyaTdkOVhEYldoclBFY1FlRUMyZnNrRzVyY3Q0RFhrQUtVVCtSTkdwMll6bWZqSHlHNkRPWkJIa1RCNnJ5OVF3SgpRaFpFTjEvM3k2K0Q1V1BpbWlxeVFBNmtXdnZYZUtHWkhzZEhLdG5QaGZra1EyUWlteFgyWFRHaGZwdjRSUkUzZWNGUmxRClQvenRLeWg5enIzWmd4UU1nWHgwdEJ5V2dZSUJwZVZHa1dFTTVkeTNBQUFGa1BlMkRlYjN0ZzNtQUFBQUIzTnphQzF5YzIKRUFBQUdCQUxWaGFGRC9YeFVSVjB6T2JVcFBLM3VidVExZDQ2ME1GRnNzSk5OaS9vQ25lQ0pmRS9EYVhUZUlMeFZRdGQxSgo4WEtyR2FsSUEyVGVlczJpYlBydkQ2dEhsZmJ4aG5XWHdxakx2TFpLUE1tQyt0SGVsQklWS2pWRVhhRkJ3Y0o4ZDUrbTcwCmxkVU9NNTgxZ1FPVDQvR01Cd20veXRFMmc5c0tOZzNaVjR6TVdqV1ZqTW9nMUM1VElpVE9rMWdVaUY5K3Mydlg2K3FXbjQKelZMQndEVGx5T3haZ0Q2ZnlMUCtEWkNGUjJPM09VUVhVT2YrWWZpL3FoWWxKUENaVHFLVm9OdGpXSWxpU1QzT0VqbXpKWgpoQmVmQmk3MmRYdlFTZ0tJcXY3bS8xWW1uYUdnMkt6dlE5eE8wSmpEVmxkdHpOck51NUlDaFNhVVNDQXA0bm4wYTR1M2ZWCncyMW9henhIRUhoQXRuN0pCdWEzTGVBMTVBQ2xFL2tUUnFkbU01bjR4OGh1Z3ptUVI1RXdlcTh2VU1DVUlXUkRkZjk4dXYKZytWajRwb3Fza0FPcEZyNzEzaWhtUjdIUnlyWno0WDVKRU5rSXBzVjlsMHhvWDZiK0VVUk4zbkJVWlVFLzg3U3NvZmM2OQoyWU1VRElGOGRMUWNsb0dDQWFYbFJwRmhET1hjdHdBQUFBTUJBQUVBQUFHQkFMRHVJTzBKL3YwMUdqeXhETWswNjB5N2ZjCnM5TUErb3ZkNmw5QkpEK2RFVUM4c3poZWNuaTFEVlJtQjdoN3dpR2lYcUk3RU9yMGpoQVZmQVBxQ1ZQR3F1L09tVGRyOFUKMSswQ09NWjFLbEREdE5tdVRqQkpkdy9ZN2FDVTNXWlROZm1GeE51QzdKbUsrUWFKWk4yRWZTZVRjWVlNYXViL2JtUWc1RwpXZkhka1kyOW9VVzJ1bU9wOHArRzV4SS9qVHZpQXpHS3dmWG5FaUkxKzc0anQzZndTVzFkUEExKzVFUDRVZmphRUdwUlQzCnpaTlFnTTgrWDdNVWJyRklTdjJzQ0VWSU54cGJDSE9iQkRZcTdodUljeDdKUVEvcW5EMVJGdFhBa3d4M1ZkMFF4elZUTDUKZXF6ci9jc3h6S3l1M08yVE5weWVodE1SWVB6M2dXZ2xieFI1SStObWl1VGlTQWFHa1o2OXJqblY0bVNmL25xUnJwUWRpeAozS1E1bUZldVNUUFdEdXZQNFdWNlJybzBPajRjalZnNTlGNHVWM05xQmpvMFpXYmt1QnhZeDRBK2hsZjcwMmdMLzVMZTBPCllTc1dFS0U5aFhueHZ5b0NBUTBCLy9meDFnaHkxY2xQWi9JR3FpWDYwUEQrY0FmTnFWNmt6aFo5WmZmQmVOZ2x3NThRQUEKQU1FQTBqbVF4VVc2WW9ZRnovUFg5aXgrNEd3VXh4WWFTdlVYRDJHZGt4cGtkYS9EV3lKUlJFd1FjTzhPQTdhWUFhV0hxSwp1T1ZCWVJlY3h0Z01SbzUreUNpZjVoNE9HNzVyVEtSQ0NRLy9Td2hyS25iQjFoOVJ0Q2dWNjlSd0tMSUhxcXo0dGQ0V20wCkw0NmFtditjd0ZrVVdxOFRtdzNkR1NlV3AydURQcjVxSjVGWDlEdmZRWUNKSEVkNThnN2lESXdzMUd3VExKaTJ3L0J1QlEKbzB2MUw4dGo0eG1MTUxpcW1zdDZLRHM3cHBlOGpJYTgycHVTSUJ1ZWJ5Y3pKdXljcmNBQUFBd1FEbU5SV25qcisxWmJSdgpPRjJVT2hGQ2I2UVlpQkFsTzVuWVZQUnQ2amhMWmdvMjlkUVUwUmRnYzNObmtOdzY1ZFpQbnZVMTlaamkzcFBlRnVQczJQCnEyaDg1aFNCK3VRR3JodEovRGM2MU1ZS2k5cjkxQmtvd0ZHSDR3YW9mSUsyYmF1V2VFMGg3UFFmajhrSzZVbndLbnpPSTcKc1o2anJTZStxaHQwMzkxUzhTb2F1bkhnMXNsOTRYS092bG1RQUpQMHNuS2VMcGIyalZIR0ZTR0JRdG1GQUh2aXV6Zm5nUgpGc3hrd2ROSU1ERGxLNmxVMnFhbkppL0NBM0VOQldDLzhBQUFEQkFNbXoyUkVEbllkSjM0N2prWWFDNzNHdGtjWDZDN0NxCjZ6cGRXQkZ6Zjd0NkhJbzJMdUlPenVFa2IxV0VjOFZibTBHbTA1YkZ4YnFEYjF2OWpJRmErTG9qTHVOUmFoSEZHVFRRUDYKTk9DMzA2SDd2TWgwMStNUVJNaERKYW9GRlRRVy9uSVBIQldwcDVJNzFVN0FNa0d6cXJoWVU5dlVNSXBNS2taQUQyYWF3dwpreUp6eFZzTFhUQXhrT3BVU3lWZmJsZVBKZXJpVmIydmVXbm5RUmRnRm02empSeXpSTXlYODFkaldzelNDTVZUeWI2YW9GCjdBYjZPZzlib0lnRmVQU1FBQUFCTnpjR2hwYm5oQU1qWmxNR05pWkRrM05UZGxBUUlEQkFVRwotLS0tLUVORCBPUEVOU1NIIFBSSVZBVEUgS0VZLS0tLS0K"
                    },
                    "parameter": {
                      "host": "aap.example.com",
                      "authentication_method": "Key authentication (no passphrase)",
                      "user": "awx",
                      "password": null,
                      "ssh_private_key_file": "aap_id_rsa",
                      "passphrase": null,
                      "ansible_automation_controller_port": null,
                      "execution_node": "False",
                      "remarks": null
                    }
                  }
                ],
                "interface_info_ansible": {
                  "parameter": {
                    "execution_engine": "Ansible Automation Controller",
                    "representative_server": "aap.example.com",
                    "ansible_automation_controller_protocol": "https",
                    "ansible_automation_controller_port": "443",
                    "organization_name": null,
                    "authentication_token": "LwWw3dwoHGx19ZhP1YQZU0JdZzobFv",
                    "delete_runtime_data": "True",
                    "proxy_address": null,
                    "proxy_port": null
                  }
                }
              }
            }

         .. tip:: | Supplementary information about execution_engine_list
                  | The following four execution engines can be listed in execution_engine_list.
                  | - Ansible Core
                  | - Ansible Automation Controller
                  | - Ansible Execution Agent
                  | - Ansible Automation Platform (Cloud)
                  | The execution engines you list become available.
                  | In the JSON example above, Ansible Automation Controller and Ansible Execution Agent become available.

         .. raw:: html

            </details>

         | For each parameter, see below.

         .. raw:: html

           <details>
             <summary>Parameters for registering Ansible Automation Controller (show/hide)</summary>

         .. include:: ../../include/api_option_initial_settings_ansible.rst

         .. tip::
             | * Distributing the public key file required to set the authentication method to key authentication (key exchange completed)
             | - For Ansible Core
             | An SSH connection is made to the target host from the execution user of the server where ansible is installed (the execution user set in Ansible Common Console => Interface information).
             | Copy the public key file of the execution user to authorized_keys of the login destination user.
             |
             | - For Ansible Automation Controller
             | An SSH connection is made to the target host from the awx user of Ansible Automation Controller.
             | Copy the public key file of the awx user to authorized_keys of the login destination user. Log in to Ansible Automation Controller from a browser and set "/var/lib/awx/.ssh/" in "Settings" -> "Jobs" -> "Paths to expose to isolated jobs".

         .. note::
             | When specifying Ansible Automation Platform (Cloud), the parameters related to the authentication method, user, password, and SSH key are not required.

         .. raw:: html

           </details>


         .. raw:: html

           <details>
             <summary>Configuration example for Ansible Automation Platform (Cloud) (show/hide)</summary>

         | A configuration example for using Ansible Automation Platform (Cloud) is shown below.

         .. code-block:: json

            {
              "input_limit_setting": true,
              "execution_engine_list": [
                "Ansible Automation Platform (Cloud)"
              ],
              "initial_data": {
                "ansible_automation_controller_host_list": [
                  {
                    "parameter": {
                      "host": "platform-gateway.example.com",
                      "authentication_method": null,
                      "user": null,
                      "password": null,
                      "ssh_private_key_file": null,
                      "passphrase": null,
                      "ansible_automation_controller_port": null,
                      "execution_node": "False",
                      "remarks": "Platform Gateway for Ansible Automation Platform (Cloud)"
                    }
                  }
                ],
                "interface_info_ansible": {
                  "parameter": {
                    "execution_engine": "Ansible Automation Platform (Cloud)",
                    "representative_server": "platform-gateway.example.com",
                    "ansible_automation_controller_protocol": "https",
                    "ansible_automation_controller_port": "443",
                    "organization_name": null,
                    "authentication_token": "<your aap token>",
                    "delete_runtime_data": "True",
                    "proxy_address": null,
                    "proxy_port": null
                  }
                }
              }
            }

         .. tip::
             | Features of Ansible Automation Platform (Cloud):
             | - Set authentication_method, user, password, ssh_private_key_file, and passphrase to null
             | - No SSH connection to the ITA work directory is required
             | - Only outbound communication from the Execution Node to the Platform Gateway and the ITA API is allowed

         .. raw:: html

           </details>


      #. Execute creation of Ansible Automation Controller

         .. code-block:: bash
            :caption: Command

            ./exastro-platform/tools/initial-settings-ansible.sh ./exastro-platform/tools/initial-settings-ansible.json

            organization id : INPUT-ORGANIZATION-ID-TO-SET # Organization ID to configure

            your username : INPUT-YOUR-USERNAME # Enter the system administrator user name
            your password : INPUT-USER-PASSWORD # Enter the system administrator password

            Create an organization, are you sure? (Y/other) : Y # Entering Y starts the Ansible Automation Controller registration process


         -  Result display on success

            A result of "000-00000" indicates that Ansible Automation Controller was created successfully.

            .. code-block:: bash
               :caption: Execution result (on success)

               ...
               < HTTP/1.1 200 OK
               < Date: Thu, 18 Aug 2022 01:49:13 GMT
               < Server: Apache/2.4.37 (Red Hat Enterprise Linux) mod_wsgi/4.7.1 Python/3.9
               < Content-Length: 107
               < Content-Type: application/json
               <
               {
                 "data": null,
                 "message": "SUCCESS",
                 "result": "000-00000",
                 "ts": "2022-08-18T01:49:17.251Z"
               }
               * Connection #0 to host platform-auth left intact


         -  Example of the result display on failure

            .. code-block:: bash
               :caption: Execution result (on failure)

               ...
               < HTTP/1.1 400 BAD REQUEST
               < Date: Thu, 18 Aug 2022 05:29:35 GMT
               < Server: Apache/2.4.37 (Red Hat Enterprise Linux) mod_wsgi/4.7.1 Python/3.9
               < Content-Length: 252
               < Connection: close
               < Content-Type: application/json
               <
               { [252 bytes data]
               * Closing connection 0
               {
                 "data": null,
                 "message": "Error message,
                 "result": "Error code",
                 "ts": "2022-08-18T05:29:35.643Z"
               }

   .. group-tab:: Using the REST API

      - Features

      | The REST API is useful when registering Ansible Automation Controller from an external system.

      - Registration method

      1. Encode the SSH key file

         | Because the SSH private key file must be uploaded, encode it in Base64.

         .. code-block::
           :caption: Command

           MY_KEY=`base64 -w 0 my-aac-key.pem`

      2. Command

         | You must set the organization ID in :kbd:`ORG_ID`.
         | To use Basic authentication, you must also set the system administrator's credentials in :kbd:`BASE64_BASIC`.
         | The credentials are those registered in :ref:`the credentials registered at installation <create_system_manager>`.
         | When using cURL, run the command as follows.


         | For each parameter, see below.

         .. raw:: html

            <details>
              <summary>Parameters for registering Ansible Automation Controller</summary>

         .. include:: ../../include/api_option_initial_settings_ansible.rst

         .. raw:: html

            </details>

         .. code-block:: bash
            :caption: Command

            ORG_ID=org001
            BASE64_BASIC=$(echo -n "KEYCLOAK_USER:KEYCLOAK_PASSWORD" | base64)
            BASE_URL=http://exastro-suite-mng.example.local

            curl -X 'POST' \
              "http://${BASE_URL}/api/ita/${ORG_ID}/initial-settings/ansible/" \
              -H 'accept: application/json' \
              -H "Authorization: Basic ${BASE64_BASIC}" \
              -H 'Content-Type: application/json' \
              -d '{
                    "input_limit_setting": true,
                    "execution_engine_list": [
                      "Ansible Automation Controller", "Ansible Execution Agent"
                    ],
                    "initial_data": {
                      "ansible_automation_controller_host_list": [
                        {
                          "file": {
                            "ssh_private_key_file": "LS0tLS1CRUdJTiBPUEVOU1NIIFBSSVZBVEUgS0VZLS0tLS0KYjNCbGJuTnphQzFyWlhrdGRqRUFBQUFBQkc1dmJtVUFBQUFFYm05dVpRQUFBQUFBQUFBQkFBQUJsd0FBQUFkemMyZ3RjbgpOaEFBQUFBd0VBQVFBQUFZRUF0V0ZvVVA5ZkZSRlhUTTV0U2s4cmU1dTVEVjNqclF3VVd5d2swMkwrZ0tkNElsOFQ4TnBkCk40Z3ZGVkMxM1VueGNxc1pxVWdEWk41NnphSnMrdThQcTBlVjl2R0dkWmZDcU11OHRrbzh5WUw2MGQ2VUVoVXFOVVJkb1UKSEJ3bngzbjZidlNWMVE0em56V0JBNVBqOFl3SENiL0swVGFEMndvMkRkbFhqTXhhTlpXTXlpRFVMbE1pSk02VFdCU0lYMwo2emE5ZnI2cGFmak5Vc0hBTk9YSTdGbUFQcC9Jcy80TmtJVkhZN2M1UkJkUTUvNWgrTCtxRmlVazhKbE9vcFdnMjJOWWlXCkpKUGM0U09iTWxtRUY1OEdMdloxZTlCS0FvaXEvdWIvVmlhZG9hRFlyTzlEM0U3UW1NTldWMjNNMnMyN2tnS0ZKcFJJSUMKbmllZlJyaTdkOVhEYldoclBFY1FlRUMyZnNrRzVyY3Q0RFhrQUtVVCtSTkdwMll6bWZqSHlHNkRPWkJIa1RCNnJ5OVF3SgpRaFpFTjEvM3k2K0Q1V1BpbWlxeVFBNmtXdnZYZUtHWkhzZEhLdG5QaGZra1EyUWlteFgyWFRHaGZwdjRSUkUzZWNGUmxRClQvenRLeWg5enIzWmd4UU1nWHgwdEJ5V2dZSUJwZVZHa1dFTTVkeTNBQUFGa1BlMkRlYjN0ZzNtQUFBQUIzTnphQzF5YzIKRUFBQUdCQUxWaGFGRC9YeFVSVjB6T2JVcFBLM3VidVExZDQ2ME1GRnNzSk5OaS9vQ25lQ0pmRS9EYVhUZUlMeFZRdGQxSgo4WEtyR2FsSUEyVGVlczJpYlBydkQ2dEhsZmJ4aG5XWHdxakx2TFpLUE1tQyt0SGVsQklWS2pWRVhhRkJ3Y0o4ZDUrbTcwCmxkVU9NNTgxZ1FPVDQvR01Cd20veXRFMmc5c0tOZzNaVjR6TVdqV1ZqTW9nMUM1VElpVE9rMWdVaUY5K3Mydlg2K3FXbjQKelZMQndEVGx5T3haZ0Q2ZnlMUCtEWkNGUjJPM09VUVhVT2YrWWZpL3FoWWxKUENaVHFLVm9OdGpXSWxpU1QzT0VqbXpKWgpoQmVmQmk3MmRYdlFTZ0tJcXY3bS8xWW1uYUdnMkt6dlE5eE8wSmpEVmxkdHpOck51NUlDaFNhVVNDQXA0bm4wYTR1M2ZWCncyMW9henhIRUhoQXRuN0pCdWEzTGVBMTVBQ2xFL2tUUnFkbU01bjR4OGh1Z3ptUVI1RXdlcTh2VU1DVUlXUkRkZjk4dXYKZytWajRwb3Fza0FPcEZyNzEzaWhtUjdIUnlyWno0WDVKRU5rSXBzVjlsMHhvWDZiK0VVUk4zbkJVWlVFLzg3U3NvZmM2OQoyWU1VRElGOGRMUWNsb0dDQWFYbFJwRmhET1hjdHdBQUFBTUJBQUVBQUFHQkFMRHVJTzBKL3YwMUdqeXhETWswNjB5N2ZjCnM5TUErb3ZkNmw5QkpEK2RFVUM4c3poZWNuaTFEVlJtQjdoN3dpR2lYcUk3RU9yMGpoQVZmQVBxQ1ZQR3F1L09tVGRyOFUKMSswQ09NWjFLbEREdE5tdVRqQkpkdy9ZN2FDVTNXWlROZm1GeE51QzdKbUsrUWFKWk4yRWZTZVRjWVlNYXViL2JtUWc1RwpXZkhka1kyOW9VVzJ1bU9wOHArRzV4SS9qVHZpQXpHS3dmWG5FaUkxKzc0anQzZndTVzFkUEExKzVFUDRVZmphRUdwUlQzCnpaTlFnTTgrWDdNVWJyRklTdjJzQ0VWSU54cGJDSE9iQkRZcTdodUljeDdKUVEvcW5EMVJGdFhBa3d4M1ZkMFF4elZUTDUKZXF6ci9jc3h6S3l1M08yVE5weWVodE1SWVB6M2dXZ2xieFI1SStObWl1VGlTQWFHa1o2OXJqblY0bVNmL25xUnJwUWRpeAozS1E1bUZldVNUUFdEdXZQNFdWNlJybzBPajRjalZnNTlGNHVWM05xQmpvMFpXYmt1QnhZeDRBK2hsZjcwMmdMLzVMZTBPCllTc1dFS0U5aFhueHZ5b0NBUTBCLy9meDFnaHkxY2xQWi9JR3FpWDYwUEQrY0FmTnFWNmt6aFo5WmZmQmVOZ2x3NThRQUEKQU1FQTBqbVF4VVc2WW9ZRnovUFg5aXgrNEd3VXh4WWFTdlVYRDJHZGt4cGtkYS9EV3lKUlJFd1FjTzhPQTdhWUFhV0hxSwp1T1ZCWVJlY3h0Z01SbzUreUNpZjVoNE9HNzVyVEtSQ0NRLy9Td2hyS25iQjFoOVJ0Q2dWNjlSd0tMSUhxcXo0dGQ0V20wCkw0NmFtditjd0ZrVVdxOFRtdzNkR1NlV3AydURQcjVxSjVGWDlEdmZRWUNKSEVkNThnN2lESXdzMUd3VExKaTJ3L0J1QlEKbzB2MUw4dGo0eG1MTUxpcW1zdDZLRHM3cHBlOGpJYTgycHVTSUJ1ZWJ5Y3pKdXljcmNBQUFBd1FEbU5SV25qcisxWmJSdgpPRjJVT2hGQ2I2UVlpQkFsTzVuWVZQUnQ2amhMWmdvMjlkUVUwUmRnYzNObmtOdzY1ZFpQbnZVMTlaamkzcFBlRnVQczJQCnEyaDg1aFNCK3VRR3JodEovRGM2MU1ZS2k5cjkxQmtvd0ZHSDR3YW9mSUsyYmF1V2VFMGg3UFFmajhrSzZVbndLbnpPSTcKc1o2anJTZStxaHQwMzkxUzhTb2F1bkhnMXNsOTRYS092bG1RQUpQMHNuS2VMcGIyalZIR0ZTR0JRdG1GQUh2aXV6Zm5nUgpGc3hrd2ROSU1ERGxLNmxVMnFhbkppL0NBM0VOQldDLzhBQUFEQkFNbXoyUkVEbllkSjM0N2prWWFDNzNHdGtjWDZDN0NxCjZ6cGRXQkZ6Zjd0NkhJbzJMdUlPenVFa2IxV0VjOFZibTBHbTA1YkZ4YnFEYjF2OWpJRmErTG9qTHVOUmFoSEZHVFRRUDYKTk9DMzA2SDd2TWgwMStNUVJNaERKYW9GRlRRVy9uSVBIQldwcDVJNzFVN0FNa0d6cXJoWVU5dlVNSXBNS2taQUQyYWF3dwpreUp6eFZzTFhUQXhrT3BVU3lWZmJsZVBKZXJpVmIydmVXbm5RUmRnRm02empSeXpSTXlYODFkaldzelNDTVZUeWI2YW9GCjdBYjZPZzlib0lnRmVQU1FBQUFCTnpjR2hwYm5oQU1qWmxNR05pWkRrM05UZGxBUUlEQkFVRwotLS0tLUVORCBPUEVOU1NIIFBSSVZBVEUgS0VZLS0tLS0K"
                          },
                          "parameter": {
                            "host": "aap.example.com",
                            "authentication_method": "Key authentication (no passphrase)",
                            "user": "awx",
                            "password": null,
                            "ssh_private_key_file": "aap_id_rsa",
                            "passphrase": null,
                            "ansible_automation_controller_port": null,
                            "execution_node": "False",
                            "remarks": null
                          }
                        }
                      ],
                      "interface_info_ansible": {
                        "parameter": {
                          "execution_engine": "Ansible Automation Controller",
                          "representative_server": "aap.example.com",
                          "ansible_automation_controller_protocol": "https",
                          "ansible_automation_controller_port": "443",
                          "organization_name": null,
                          "authentication_token": "LwWw3dwoHGx19ZhP1YQZU0JdZzobFv",
                          "delete_runtime_data": "True",
                          "proxy_address": null,
                          "proxy_port": null
                        }
                      }
                    }
                  }'

         .. tip:: | Supplementary information about execution_engine_list
                  | The following three execution engines can be listed in execution_engine_list.
                  | - Ansible Core
                  | - Ansible Automation Controller
                  | - Ansible Execution Agent
                  | The execution engines you list become available.
                  | In the command example above, Ansible Automation Controller and Ansible Execution Agent become available.


Checking the Ansible Automation Controller Integration
------------------------------------------------------

#. Check the result of organization creation.

.. tabs::

   .. group-tab:: Using configuration files and scripts

      .. code-block:: bash
         :caption: Command

         ./exastro-platform/tools/get-initial-settings-ansible.sh

         organization id : INPUT-ORGANIZATION-ID-TO-SET # Organization ID to configure

         your username : INPUT-YOUR-USERNAME # Enter the system administrator user name
         your password : INPUT-USER-PASSWORD # Enter the system administrator password

      -  Result display

         A result of "000-00000" indicates that Ansible Automation Controller was created successfully.

         .. code-block:: json
            :caption: Execution result (success example)

            {
              "data": {
                "execution_engine_list": [
                  "Ansible Automation Controller"
                ],
                "initial_data": {
                  "ansible_automation_controller_host_list": [
                    {
                      "file": {
                        "ssh_private_key_file": "LS0tLS1CRUdJTiBPUEVOU1NIIFBSSVZBVEUgS0VZLS0tLS0KYjNCbGJuTnphQzFyWlhrdGRqRUFBQUFBQkc1dmJtVUFBQUFFYm05dVpRQUFBQUFBQUFBQkFBQUJsd0FBQUFkemMyZ3RjbgpOaEFBQUFBd0VBQVFBQUFZRUF0V0ZvVVA5ZkZSRlhUTTV0U2s4cmU1dTVEVjNqclF3VVd5d2swMkwrZ0tkNElsOFQ4TnBkCk40Z3ZGVkMxM1VueGNxc1pxVWdEWk41NnphSnMrdThQcTBlVjl2R0dkWmZDcU11OHRrbzh5WUw2MGQ2VUVoVXFOVVJkb1UKSEJ3bngzbjZidlNWMVE0em56V0JBNVBqOFl3SENiL0swVGFEMndvMkRkbFhqTXhhTlpXTXlpRFVMbE1pSk02VFdCU0lYMwo2emE5ZnI2cGFmak5Vc0hBTk9YSTdGbUFQcC9Jcy80TmtJVkhZN2M1UkJkUTUvNWgrTCtxRmlVazhKbE9vcFdnMjJOWWlXCkpKUGM0U09iTWxtRUY1OEdMdloxZTlCS0FvaXEvdWIvVmlhZG9hRFlyTzlEM0U3UW1NTldWMjNNMnMyN2tnS0ZKcFJJSUMKbmllZlJyaTdkOVhEYldoclBFY1FlRUMyZnNrRzVyY3Q0RFhrQUtVVCtSTkdwMll6bWZqSHlHNkRPWkJIa1RCNnJ5OVF3SgpRaFpFTjEvM3k2K0Q1V1BpbWlxeVFBNmtXdnZYZUtHWkhzZEhLdG5QaGZra1EyUWlteFgyWFRHaGZwdjRSUkUzZWNGUmxRClQvenRLeWg5enIzWmd4UU1nWHgwdEJ5V2dZSUJwZVZHa1dFTTVkeTNBQUFGa1BlMkRlYjN0ZzNtQUFBQUIzTnphQzF5YzIKRUFBQUdCQUxWaGFGRC9YeFVSVjB6T2JVcFBLM3VidVExZDQ2ME1GRnNzSk5OaS9vQ25lQ0pmRS9EYVhUZUlMeFZRdGQxSgo4WEtyR2FsSUEyVGVlczJpYlBydkQ2dEhsZmJ4aG5XWHdxakx2TFpLUE1tQyt0SGVsQklWS2pWRVhhRkJ3Y0o4ZDUrbTcwCmxkVU9NNTgxZ1FPVDQvR01Cd20veXRFMmc5c0tOZzNaVjR6TVdqV1ZqTW9nMUM1VElpVE9rMWdVaUY5K3Mydlg2K3FXbjQKelZMQndEVGx5T3haZ0Q2ZnlMUCtEWkNGUjJPM09VUVhVT2YrWWZpL3FoWWxKUENaVHFLVm9OdGpXSWxpU1QzT0VqbXpKWgpoQmVmQmk3MmRYdlFTZ0tJcXY3bS8xWW1uYUdnMkt6dlE5eE8wSmpEVmxkdHpOck51NUlDaFNhVVNDQXA0bm4wYTR1M2ZWCncyMW9henhIRUhoQXRuN0pCdWEzTGVBMTVBQ2xFL2tUUnFkbU01bjR4OGh1Z3ptUVI1RXdlcTh2VU1DVUlXUkRkZjk4dXYKZytWajRwb3Fza0FPcEZyNzEzaWhtUjdIUnlyWno0WDVKRU5rSXBzVjlsMHhvWDZiK0VVUk4zbkJVWlVFLzg3U3NvZmM2OQoyWU1VRElGOGRMUWNsb0dDQWFYbFJwRmhET1hjdHdBQUFBTUJBQUVBQUFHQkFMRHVJTzBKL3YwMUdqeXhETWswNjB5N2ZjCnM5TUErb3ZkNmw5QkpEK2RFVUM4c3poZWNuaTFEVlJtQjdoN3dpR2lYcUk3RU9yMGpoQVZmQVBxQ1ZQR3F1L09tVGRyOFUKMSswQ09NWjFLbEREdE5tdVRqQkpkdy9ZN2FDVTNXWlROZm1GeE51QzdKbUsrUWFKWk4yRWZTZVRjWVlNYXViL2JtUWc1RwpXZkhka1kyOW9VVzJ1bU9wOHArRzV4SS9qVHZpQXpHS3dmWG5FaUkxKzc0anQzZndTVzFkUEExKzVFUDRVZmphRUdwUlQzCnpaTlFnTTgrWDdNVWJyRklTdjJzQ0VWSU54cGJDSE9iQkRZcTdodUljeDdKUVEvcW5EMVJGdFhBa3d4M1ZkMFF4elZUTDUKZXF6ci9jc3h6S3l1M08yVE5weWVodE1SWVB6M2dXZ2xieFI1SStObWl1VGlTQWFHa1o2OXJqblY0bVNmL25xUnJwUWRpeAozS1E1bUZldVNUUFdEdXZQNFdWNlJybzBPajRjalZnNTlGNHVWM05xQmpvMFpXYmt1QnhZeDRBK2hsZjcwMmdMLzVMZTBPCllTc1dFS0U5aFhueHZ5b0NBUTBCLy9meDFnaHkxY2xQWi9JR3FpWDYwUEQrY0FmTnFWNmt6aFo5WmZmQmVOZ2x3NThRQUEKQU1FQTBqbVF4VVc2WW9ZRnovUFg5aXgrNEd3VXh4WWFTdlVYRDJHZGt4cGtkYS9EV3lKUlJFd1FjTzhPQTdhWUFhV0hxSwp1T1ZCWVJlY3h0Z01SbzUreUNpZjVoNE9HNzVyVEtSQ0NRLy9Td2hyS25iQjFoOVJ0Q2dWNjlSd0tMSUhxcXo0dGQ0V20wCkw0NmFtditjd0ZrVVdxOFRtdzNkR1NlV3AydURQcjVxSjVGWDlEdmZRWUNKSEVkNThnN2lESXdzMUd3VExKaTJ3L0J1QlEKbzB2MUw4dGo0eG1MTUxpcW1zdDZLRHM3cHBlOGpJYTgycHVTSUJ1ZWJ5Y3pKdXljcmNBQUFBd1FEbU5SV25qcisxWmJSdgpPRjJVT2hGQ2I2UVlpQkFsTzVuWVZQUnQ2amhMWmdvMjlkUVUwUmRnYzNObmtOdzY1ZFpQbnZVMTlaamkzcFBlRnVQczJQCnEyaDg1aFNCK3VRR3JodEovRGM2MU1ZS2k5cjkxQmtvd0ZHSDR3YW9mSUsyYmF1V2VFMGg3UFFmajhrSzZVbndLbnpPSTcKc1o2anJTZStxaHQwMzkxUzhTb2F1bkhnMXNsOTRYS092bG1RQUpQMHNuS2VMcGIyalZIR0ZTR0JRdG1GQUh2aXV6Zm5nUgpGc3hrd2ROSU1ERGxLNmxVMnFhbkppL0NBM0VOQldDLzhBQUFEQkFNbXoyUkVEbllkSjM0N2prWWFDNzNHdGtjWDZDN0NxCjZ6cGRXQkZ6Zjd0NkhJbzJMdUlPenVFa2IxV0VjOFZibTBHbTA1YkZ4YnFEYjF2OWpJRmErTG9qTHVOUmFoSEZHVFRRUDYKTk9DMzA2SDd2TWgwMStNUVJNaERKYW9GRlRRVy9uSVBIQldwcDVJNzFVN0FNa0d6cXJoWVU5dlVNSXBNS2taQUQyYWF3dwpreUp6eFZzTFhUQXhrT3BVU3lWZmJsZVBKZXJpVmIydmVXbm5RUmRnRm02empSeXpSTXlYODFkaldzelNDTVZUeWI2YW9GCjdBYjZPZzlib0lnRmVQU1FBQUFCTnpjR2hwYm5oQU1qWmxNR05pWkRrM05UZGxBUUlEQkFVRwotLS0tLUVORCBPUEVOU1NIIFBSSVZBVEUgS0VZLS0tLS0K"
                      },
                      "parameter": {
                        "authentication_method": "Key authentication (no passphrase)",
                        "host": "aap.example.com",
                        "ansible_automation_controller_port": null,
                        "execution_node": "False",
                        "passphrase": null,
                        "password": null,
                        "remarks": null,
                        "ssh_private_key_file": "aap_id_rsa",
                        "user": "awx"
                      }
                    }
                  ],
                  "interface_info_ansible": {
                    "parameter": {
                      "ansible_automation_controller_port": "443",
                      "ansible_automation_controller_protocol": "https",
                      "authentication_token": "LwWw3dwoHGx19ZhP1YQZU0JdZzobFv",
                      "delete_runtime_data": "True",
                      "execution_engine": "Ansible Automation Controller",
                      "organization_name": null,
                      "proxy_address": null,
                      "proxy_port": null,
                      "representative_server": "aap.example.com"
                    }
                  }
                },
                "input_limit_setting": true
              },
              "message": "SUCCESS",
              "result": "000-00000",
              "ts": "2023-02-03T14:47:10.185Z"
            }


      -  Example of the result display on failure

         .. code-block:: bash
            :caption: Execution result (failure example)

            ...
            < HTTP/1.1 400 BAD REQUEST
            < Date: Thu, 18 Aug 2022 05:29:35 GMT
            < Server: Apache/2.4.37 (Red Hat Enterprise Linux) mod_wsgi/4.7.1 Python/3.9
            < Content-Length: 252
            < Connection: close
            < Content-Type: application/json
            <
            { [252 bytes data]
            * Closing connection 0
            {
              "data": null,
              "message": "Error message,
              "result": "Error code",
              "ts": "2022-08-18T05:29:35.643Z"
            }

   .. group-tab:: Using the REST API

      .. code-block:: bash
         :caption: Command

         curl -X 'GET' \
           'http://exastro-suite-mng.example.local/api/ita/org001/initial-settings/ansible/' \
            -H 'accept: application/json'

      -  Result display

         A result of "000-00000" indicates that Ansible Automation Controller was created successfully.

         .. code-block:: json
            :caption: Execution result (success example)

            {
              "data": {
                "execution_engine_list": [
                  "Ansible Automation Controller"
                ],
                "initial_data": {
                  "ansible_automation_controller_host_list": [
                    {
                      "file": {
                        "ssh_private_key_file": "LS0tLS1CRUdJTiBPUEVOU1NIIFBSSVZBVEUgS0VZLS0tLS0KYjNCbGJuTnphQzFyWlhrdGRqRUFBQUFBQkc1dmJtVUFBQUFFYm05dVpRQUFBQUFBQUFBQkFBQUJsd0FBQUFkemMyZ3RjbgpOaEFBQUFBd0VBQVFBQUFZRUF0V0ZvVVA5ZkZSRlhUTTV0U2s4cmU1dTVEVjNqclF3VVd5d2swMkwrZ0tkNElsOFQ4TnBkCk40Z3ZGVkMxM1VueGNxc1pxVWdEWk41NnphSnMrdThQcTBlVjl2R0dkWmZDcU11OHRrbzh5WUw2MGQ2VUVoVXFOVVJkb1UKSEJ3bngzbjZidlNWMVE0em56V0JBNVBqOFl3SENiL0swVGFEMndvMkRkbFhqTXhhTlpXTXlpRFVMbE1pSk02VFdCU0lYMwo2emE5ZnI2cGFmak5Vc0hBTk9YSTdGbUFQcC9Jcy80TmtJVkhZN2M1UkJkUTUvNWgrTCtxRmlVazhKbE9vcFdnMjJOWWlXCkpKUGM0U09iTWxtRUY1OEdMdloxZTlCS0FvaXEvdWIvVmlhZG9hRFlyTzlEM0U3UW1NTldWMjNNMnMyN2tnS0ZKcFJJSUMKbmllZlJyaTdkOVhEYldoclBFY1FlRUMyZnNrRzVyY3Q0RFhrQUtVVCtSTkdwMll6bWZqSHlHNkRPWkJIa1RCNnJ5OVF3SgpRaFpFTjEvM3k2K0Q1V1BpbWlxeVFBNmtXdnZYZUtHWkhzZEhLdG5QaGZra1EyUWlteFgyWFRHaGZwdjRSUkUzZWNGUmxRClQvenRLeWg5enIzWmd4UU1nWHgwdEJ5V2dZSUJwZVZHa1dFTTVkeTNBQUFGa1BlMkRlYjN0ZzNtQUFBQUIzTnphQzF5YzIKRUFBQUdCQUxWaGFGRC9YeFVSVjB6T2JVcFBLM3VidVExZDQ2ME1GRnNzSk5OaS9vQ25lQ0pmRS9EYVhUZUlMeFZRdGQxSgo4WEtyR2FsSUEyVGVlczJpYlBydkQ2dEhsZmJ4aG5XWHdxakx2TFpLUE1tQyt0SGVsQklWS2pWRVhhRkJ3Y0o4ZDUrbTcwCmxkVU9NNTgxZ1FPVDQvR01Cd20veXRFMmc5c0tOZzNaVjR6TVdqV1ZqTW9nMUM1VElpVE9rMWdVaUY5K3Mydlg2K3FXbjQKelZMQndEVGx5T3haZ0Q2ZnlMUCtEWkNGUjJPM09VUVhVT2YrWWZpL3FoWWxKUENaVHFLVm9OdGpXSWxpU1QzT0VqbXpKWgpoQmVmQmk3MmRYdlFTZ0tJcXY3bS8xWW1uYUdnMkt6dlE5eE8wSmpEVmxkdHpOck51NUlDaFNhVVNDQXA0bm4wYTR1M2ZWCncyMW9henhIRUhoQXRuN0pCdWEzTGVBMTVBQ2xFL2tUUnFkbU01bjR4OGh1Z3ptUVI1RXdlcTh2VU1DVUlXUkRkZjk4dXYKZytWajRwb3Fza0FPcEZyNzEzaWhtUjdIUnlyWno0WDVKRU5rSXBzVjlsMHhvWDZiK0VVUk4zbkJVWlVFLzg3U3NvZmM2OQoyWU1VRElGOGRMUWNsb0dDQWFYbFJwRmhET1hjdHdBQUFBTUJBQUVBQUFHQkFMRHVJTzBKL3YwMUdqeXhETWswNjB5N2ZjCnM5TUErb3ZkNmw5QkpEK2RFVUM4c3poZWNuaTFEVlJtQjdoN3dpR2lYcUk3RU9yMGpoQVZmQVBxQ1ZQR3F1L09tVGRyOFUKMSswQ09NWjFLbEREdE5tdVRqQkpkdy9ZN2FDVTNXWlROZm1GeE51QzdKbUsrUWFKWk4yRWZTZVRjWVlNYXViL2JtUWc1RwpXZkhka1kyOW9VVzJ1bU9wOHArRzV4SS9qVHZpQXpHS3dmWG5FaUkxKzc0anQzZndTVzFkUEExKzVFUDRVZmphRUdwUlQzCnpaTlFnTTgrWDdNVWJyRklTdjJzQ0VWSU54cGJDSE9iQkRZcTdodUljeDdKUVEvcW5EMVJGdFhBa3d4M1ZkMFF4elZUTDUKZXF6ci9jc3h6S3l1M08yVE5weWVodE1SWVB6M2dXZ2xieFI1SStObWl1VGlTQWFHa1o2OXJqblY0bVNmL25xUnJwUWRpeAozS1E1bUZldVNUUFdEdXZQNFdWNlJybzBPajRjalZnNTlGNHVWM05xQmpvMFpXYmt1QnhZeDRBK2hsZjcwMmdMLzVMZTBPCllTc1dFS0U5aFhueHZ5b0NBUTBCLy9meDFnaHkxY2xQWi9JR3FpWDYwUEQrY0FmTnFWNmt6aFo5WmZmQmVOZ2x3NThRQUEKQU1FQTBqbVF4VVc2WW9ZRnovUFg5aXgrNEd3VXh4WWFTdlVYRDJHZGt4cGtkYS9EV3lKUlJFd1FjTzhPQTdhWUFhV0hxSwp1T1ZCWVJlY3h0Z01SbzUreUNpZjVoNE9HNzVyVEtSQ0NRLy9Td2hyS25iQjFoOVJ0Q2dWNjlSd0tMSUhxcXo0dGQ0V20wCkw0NmFtditjd0ZrVVdxOFRtdzNkR1NlV3AydURQcjVxSjVGWDlEdmZRWUNKSEVkNThnN2lESXdzMUd3VExKaTJ3L0J1QlEKbzB2MUw4dGo0eG1MTUxpcW1zdDZLRHM3cHBlOGpJYTgycHVTSUJ1ZWJ5Y3pKdXljcmNBQUFBd1FEbU5SV25qcisxWmJSdgpPRjJVT2hGQ2I2UVlpQkFsTzVuWVZQUnQ2amhMWmdvMjlkUVUwUmRnYzNObmtOdzY1ZFpQbnZVMTlaamkzcFBlRnVQczJQCnEyaDg1aFNCK3VRR3JodEovRGM2MU1ZS2k5cjkxQmtvd0ZHSDR3YW9mSUsyYmF1V2VFMGg3UFFmajhrSzZVbndLbnpPSTcKc1o2anJTZStxaHQwMzkxUzhTb2F1bkhnMXNsOTRYS092bG1RQUpQMHNuS2VMcGIyalZIR0ZTR0JRdG1GQUh2aXV6Zm5nUgpGc3hrd2ROSU1ERGxLNmxVMnFhbkppL0NBM0VOQldDLzhBQUFEQkFNbXoyUkVEbllkSjM0N2prWWFDNzNHdGtjWDZDN0NxCjZ6cGRXQkZ6Zjd0NkhJbzJMdUlPenVFa2IxV0VjOFZibTBHbTA1YkZ4YnFEYjF2OWpJRmErTG9qTHVOUmFoSEZHVFRRUDYKTk9DMzA2SDd2TWgwMStNUVJNaERKYW9GRlRRVy9uSVBIQldwcDVJNzFVN0FNa0d6cXJoWVU5dlVNSXBNS2taQUQyYWF3dwpreUp6eFZzTFhUQXhrT3BVU3lWZmJsZVBKZXJpVmIydmVXbm5RUmRnRm02empSeXpSTXlYODFkaldzelNDTVZUeWI2YW9GCjdBYjZPZzlib0lnRmVQU1FBQUFCTnpjR2hwYm5oQU1qWmxNR05pWkRrM05UZGxBUUlEQkFVRwotLS0tLUVORCBPUEVOU1NIIFBSSVZBVEUgS0VZLS0tLS0K"
                      },
                      "parameter": {
                        "authentication_method": "Key authentication (no passphrase)",
                        "host": "aap.example.com",
                        "ansible_automation_controller_port": null,
                        "execution_node": "False",
                        "passphrase": null,
                        "password": null,
                        "remarks": null,
                        "ssh_private_key_file": "aap_id_rsa",
                        "user": "awx"
                      }
                    }
                  ],
                  "interface_info_ansible": {
                    "parameter": {
                      "ansible_automation_controller_port": "443",
                      "ansible_automation_controller_protocol": "https",
                      "authentication_token": "LwWw3dwoHGx19ZhP1YQZU0JdZzobFv",
                      "delete_runtime_data": "True",
                      "execution_engine": "Ansible Automation Controller",
                      "organization_name": null,
                      "proxy_address": null,
                      "proxy_port": null,
                      "representative_server": "aap.example.com"
                    }
                  }
                },
                "input_limit_setting": true
              },
              "message": "SUCCESS",
              "result": "000-00000",
              "ts": "2023-02-03T14:47:10.185Z"
            }


      -  Example of the result display on failure

         .. code-block:: bash
            :caption: Execution result (failure example)

            ...
            < HTTP/1.1 400 BAD REQUEST
            < Date: Thu, 18 Aug 2022 05:29:35 GMT
            < Server: Apache/2.4.37 (Red Hat Enterprise Linux) mod_wsgi/4.7.1 Python/3.9
            < Content-Length: 252
            < Connection: close
            < Content-Type: application/json
            <
            { [252 bytes data]
            * Closing connection 0
            {
              "data": null,
              "message": "Error message,
              "result": "Error code",
              "ts": "2022-08-18T05:29:35.643Z"
            }


Other Restrictions and Notes
----------------------------

Re-running Ansible Automation Controller Registration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| To re-run Ansible Automation Controller registration, edit the configuration file and then run the script again.

.. code-block:: bash
   :caption: Command

   vi ./exastro-platform/tools/initial-settings-ansible.json

.. code-block:: bash
   :caption: Command

   ./exastro-platform/tools/initial-settings-ansible.sh ./exastro-platform/tools/initial-settings-ansible.json

