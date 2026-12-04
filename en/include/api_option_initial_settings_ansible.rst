
.. list-table:: Parameters for Ansible Automation Controller registration
   :widths: 15 20 15
   :header-rows: 1
   :align: left
   :class: filter-table

   * - Parameter
     - Description
     - Value
   * - input_limit_setting
     - | Specifies whether :menuselection:`Ansible Common --> Interface Information` (partially \*) and :menuselection:`Ansible Automation Controller Host List` can be edited on the Exastro IT Automation screen.
       | ▼ Items of :menuselection:`Ansible Common --> Interface Information` subject to input restriction:
       | - :menuselection:`Execution Engine`
       | - :menuselection:`Ansible Automation Controller Interface`
       | - :menuselection:`Proxy`
     - | :program:`true`: Cannot be edited on the Exastro IT Automation screen
       | :program:`false`: Can be edited on the Exastro IT Automation screen
   * - execution_engine_list
     - | Specifies the items to include in the choices of :menuselection:`Ansible Common --> Interface Information --> Execution Engine`.
     - | :kbd:`Ansible-Core`: Community edition of Ansible
       | :kbd:`Ansible Automation Controller`: Red Hat Ansible Automation Controller
       | :kbd:`Ansible Execution Agent`: Ansible Execution Agent
       | Specify any one or all of the above.
   * - initial_data.ansible_automation_controller_host_list[*].file.ssh_private_key_file
     - Base64-encoded value of the private key file registered for connecting to Ansible Automation Controller.
     - Base64-encoded string of the private key file
   * - initial_data.ansible_automation_controller_host_list[*].parameter.host
     - Specifies the host name of the control node of Ansible Automation Controller.
     - Host name of the control node of Ansible Automation Controller
   * - initial_data.ansible_automation_controller_host_list[*].parameter.authentication_method
     - | Selection of the authentication method
       | Selects the authentication method used when Ansible Core or Ansible Automation Controller connects to the target device.
     - | :kbd:`Password authentication` : Selecting ● in the login password management and entering the login password are required.
       | :kbd:`Key authentication (without passphrase)` : Uploading the SSH private key file (id_rsa) is required.
       | :kbd:`Key authentication (with passphrase)` : Uploading the SSH private key file (id_rsa) and entering the passphrase are required.
   * - initial_data.ansible_automation_controller_host_list[*].parameter.user
     - | Specifies the user name for SSH connection to Ansible Automation Controller.
       | Write access to the project path (/var/lib/awx/projects) is required
     - | awx
   * - initial_data.ansible_automation_controller_host_list[*].parameter.password
     - | Specifies the password for password authentication.
       | * Maximum length of 128 bytes
     - Any string
   * - initial_data.ansible_automation_controller_host_list[*].parameter.ssh_private_key_file
     - File name of the private key file registered for connecting to Ansible Automation Controller.
     - File name of the private key file
   * - initial_data.ansible_automation_controller_host_list[*].parameter.passphrase
     - | If a passphrase is set for the SSH private key file, specifies that passphrase.
       | * Maximum length of 256 bytes
     - Passphrase
   * - initial_data.ansible_automation_controller_host_list[*].parameter.ansible_automation_controller_port
     - Specifies the port number for connecting to Ansible Automation Controller via ssh. 22 if not set.
     - Port number
   * - initial_data.ansible_automation_controller_host_list[*].parameter.execution_node
     - Specifies whether this node is an Execution node of Ansible Automation Controller.
     - | :kbd:`True` : If it is an Execution node.
       | :kbd:`False` : If it is not an Execution node.
       | The key name may be isolated_tower instead of execution_node.
   * - initial_data.ansible_automation_controller_host_list[*].parameter.remarks
     - Remarks
     - Any string
   * - initial_data.parameter.execution_engine
     - | Specification of the execution engine
     - | :kbd:`Ansible-Core`: Community edition of Ansible
       | :kbd:`Ansible Automation Controller`: Red Hat Ansible Automation Controller
       | :kbd:`Ansible Execution Agent`: Ansible Execution Agent
       | Specify any one of the above.
   * - initial_data.parameter.representative_server
     - | Representative host
       | Select the Ansible Automation Controller host that communicates with Exastro IT Automation from the list of hosts registered in :menuselection:`Ansible Automation Controller Host List`.
       | * Required when the execution engine is Ansible Automation Controller
     - Ansible Automation Controller host
   * - initial_data.parameter.ansible_automation_controller_protocol
     - | Enter either :kbd:`http` or :kbd:`https` as the communication protocol with the Ansible Automation Controller server.
       | Normally https.
       | * Required when the execution engine is Ansible Automation Controller
     - | :kbd:`http`
       | :kbd:`https`
       | Either of the above.
   * - initial_data.parameter.ansible_automation_controller_port
     - | Enter the connection port (80/443) of the Ansible Automation Controller server. Normally HTTPS (443).
       | * Required when the execution engine is Ansible Automation Controller
     - Port number
   * - initial_data.parameter.organization_name
     - | Select the organization name registered in the Ansible Automation Controller server
       | * Required when the execution engine is other than Ansible Core
     - Organization name string
   * - initial_data.parameter.authentication_token
     - | Enter the authentication token of the user who connects from Exastro IT Automation to the Ansible Automation Controller server.
       | * Required when the execution engine is Ansible Automation Controller
     - Authentication token string
   * - initial_data.parameter.delete_runtime_data
     - | Select whether to delete the data resources temporarily generated in Exastro IT Automation and Ansible Automation Controller during job execution after the job ends.
       | * Required when the execution engine is Ansible Automation Controller
     - | :kbd:`True` : Delete the resources when the job ends
       | :kbd:`False` : Do not delete the resources when the job ends
   * - initial_data.parameter.proxy_address
     - | If Exastro IT Automation is in a proxy environment, this setting may be required for connectivity to the Ansible/Ansible Automation Controller server.
       | If the URL of the proxy server is http://proxy.example.com:8080, enter :kbd:`http://proxy.example.com`.
       | * Maximum of 128 bytes
     - URL of the proxy server
   * - initial_data.parameter.proxy_port
     - | If Exastro IT Automation is in a proxy environment, this setting may be required for connectivity to the Ansible/Ansible Automation Controller server.
       | If the URL of the proxy server is http://proxy.example.com:8080, enter :kbd:`8080`.
     - Port number of the proxy server
