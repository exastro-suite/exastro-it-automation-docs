

.. note:: | **Example of using template embedded variables in Ansible-Legacy and Ansible-LegacyRole**

   | When describing the template material registered in :menuselection:`Ansible Common --> Template Management` in a Playbook, write the template embedded variable name.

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


   #. | Write the Playbook as shown below.
      | * Also specify the file name in dest. If no file name is specified, the file is processed with a name in which the ITA management number is prefixed to the file name of the registered template material.
      |   For example, if dest=/etc/ is specified, the file name becomes /etc/<36-character string>_hosts.

      | **Playbook description**


      .. code-block:: yaml

         - template: src='{{ TPF_hosts }}' dest=/etc/hosts

