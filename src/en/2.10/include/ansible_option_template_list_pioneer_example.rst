
.. note:: | **Example of using template embedded variables in Ansible-Pioneer**

   | When describing the template material registered in :menuselection:`Ansible Common --> Template Management` in a dialog file, write the template embedded variable name.

   | * If a file name contains spaces or the like and is not properly enclosed in quotation marks, an error may occur during job execution.

   | e.g.) When placing the hosts file registered in :menuselection:`Ansible Common --> Template Management` under /etc/ on the target server by using a template embedded variable

   #. | Register the hosts file from :menuselection:`Ansible Common --> Template Management`.

      .. list-table:: Registered content in Template Management
         :widths: 30 40
         :header-rows: 1
         :align: left

         * - Template embedded variable name
           - Template material
         * - TPF_hosts
           - hosts


   #. | Write the dialog file as shown below.
      | * Also specify the file name for the transfer destination. If no file name is specified, the file is processed with a name in which the ITA management number is prefixed to the file name of the registered template material.
      |   For example, if /etc/. is specified, the file name becomes /etc/<36-character string>_hosts.

      | **Dialog file description**

      .. code-block:: yaml

          conf:
            # Adjust the timer value according to the file size
            timeout: 60
          exec_list:
            # Login password authentication to the target device
            - expect: 'password:'
              exec: '{{ __loginpassword__ }}'
            # Transfer the file placed on the AAC side to the target by using the scp command from the target side
            - expect: '{{ __loginuser__ }}@{{ __dnshostname__ }}'
              exec: 'scp -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null {{ VAR_scp_user }}@{{ VAR_aac_host }}:{{ TPF_hosts }} /etc/hosts'
            # Password login authentication for the scp command (AAC side)
            - expect: 'password:'
              exec: '{{ VAR_scp_user_password }}'
            # End of dialog file
            - expect: '{{ __loginuser__ }}@{{ __dnshostname__ }}'
              exec: exit

      .. list-table:: Specific values of variables
           :widths: 30 40
           :header-rows: 1
           :align: left

           * - Variable
             - Specific value
           * - VAR_scp_user
             - awx
           * - VAR_scp_user_password
             - awx user password
           * - VAR_aac_host
             - Ansible Automation Controller
