| The data resources that are deleted when "true" is selected for :menuselection:`Delete Runtime Data` in :menuselection:`Ansible Common --> Interface Information` are as follows.

When :menuselection:`Execution Engine` of :menuselection:`Ansible Common --> Interface Information` is "Ansible Automation Controller"
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. table:: List of data resources deleted by Delete Runtime Data (Ansible Automation Controller side)
   :align: Left

   +--------------------------------------------------------------------------------------+-----------------------+-------------------------------------------------+
   | Data resource                                                                        | Resource type         | Remarks                                         |
   +======================================================================================+=======================+=================================================+
   | ITA working directory                                                                | Directory             |                                                 |
   |                                                                                      |                       |                                                 |
   | /var/lib/exastro/ita_<category>_executions_<job number>                              |                       |                                                 |
   +--------------------------------------------------------------------------------------+-----------------------+-------------------------------------------------+
   | SCM management directory                                                             | Directory             | * Deleted when the project resource is deleted  |
   |                                                                                      |                       |                                                 |
   | /var/lib/awx/projects/ita_<category>_executions_<job number>                         |                       |                                                 |
   +--------------------------------------------------------------------------------------+-----------------------+-------------------------------------------------+
   | Inventory                                                                            | Resource              |                                                 |
   |                                                                                      |                       |                                                 |
   | Resource name: ita_<category>_executions_inventory_<job number>_<serial number>      |                       |                                                 |
   +--------------------------------------------------------------------------------------+-----------------------+-------------------------------------------------+
   | Credentials                                                                          | Resource              |                                                 |
   |                                                                                      |                       |                                                 |
   | Resource name: ita_<category>_executions_credential_<job number>_<serial number>     |                       |                                                 |
   |                                                                                      |                       |                                                 |
   |               ita_<category>_executions_vault_credential_<job number>                |                       |                                                 |
   |                                                                                      |                       |                                                 |
   |               ita_<category>_executions_git_credential_<job number>                  |                       |                                                 |
   +--------------------------------------------------------------------------------------+-----------------------+-------------------------------------------------+
   | Project                                                                              | Resource              |                                                 |
   |                                                                                      |                       |                                                 |
   | Resource name: ita_<category>_executions_project_<job number>                        |                       |                                                 |
   +--------------------------------------------------------------------------------------+-----------------------+-------------------------------------------------+
   | Job template                                                                         | Resource              |                                                 |
   |                                                                                      |                       |                                                 |
   | Resource name: ita_<category>_executions_jobtpl_<job number>_<serial number>         |                       |                                                 |
   +--------------------------------------------------------------------------------------+-----------------------+-------------------------------------------------+
   | Workflow job template                                                                | Resource              |                                                 |
   |                                                                                      |                       |                                                 |
   | Resource name: ita_<category>_executions_workflowtpl_<job number>                    |                       |                                                 |
   +--------------------------------------------------------------------------------------+-----------------------+-------------------------------------------------+
   | Job                                                                                  | Resource              |                                                 |
   |                                                                                      |                       |                                                 |
   | Resource name: <Job number>-ita_<category>_executions_workflowtpl_<job number>       |                       |                                                 |
   |                                                                                      |                       |                                                 |
   |               <Job number>-ita_<category>_executions_jobtpl_<job number>             |                       |                                                 |
   +--------------------------------------------------------------------------------------+-----------------------+-------------------------------------------------+
.. note::
   | <category>: The mode in which the job was executed
   |           legacy: legacy
   |           legacy role: legacy_role
   |           pioneer: pioneer


.. table:: List of data resources deleted by Delete Runtime Data (ITA side)
   :align: Left

   +--------------------------------------------------------------------------------------+-----------------------+-------------------------------------------------+
   | Data resource                                                                        | Resource type         | Remarks                                         |
   +======================================================================================+=======================+=================================================+
   | Git repository                                                                       | Git repository        | Deleted along with the directory                |
   |                                                                                      |                       | * Deleted regardless of the setting             |
   | /tmp/git_repositories/<category>_<job number>                                        |                       | value of :menuselection:`Delete Runtime Data`.  |
   +--------------------------------------------------------------------------------------+-----------------------+-------------------------------------------------+


When :menuselection:`Execution Engine` of :menuselection:`Ansible Common --> Interface Information` is "Ansible Execution Agent"
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. table:: List of data resources deleted by Delete Runtime Data (Ansible Execution Agent side)
   :align: Left

   +--------------------------------------------------------------------------------------+-----------------------+-------------------------------------------------+
   | Data resource                                                                        | Resource type         | Remarks                                         |
   +======================================================================================+=======================+=================================================+
   | ITA working directory                                                                | Directory             |                                                 |
   |                                                                                      |                       |                                                 |
   | <storage>/<org>/<ws>/driver/ag_ansible_execution/<category>/<job number>             |                       |                                                 |
   |                                                                                      |                       |                                                 |
   | <storage>/<org>/<ws>/ag_ansible_execution/status                                     |                       |                                                 |
   +--------------------------------------------------------------------------------------+-----------------------+-------------------------------------------------+

.. note::
   | <storage>: The path set for "Specify full path for the data storage location" when Ansible Execution Agent was installed
   | <org>: The ORGANIZATION ID set for "Input ORGANIZATION_ID." when Ansible Execution Agent was installed
   | <ws>: The WORKSPACE ID set for "Input WORKSPACE_ID." when Ansible Execution Agent was installed
