
| This section describes the notes for when a Movement that includes a Playbook that outputs files by using the following ITA proprietary variables is executed on a clustered Ansible Automation Controller.
|
|   Target ITA proprietary variables
|   - __workflowdir_\_
|   - __conductor_workflowdir_\_
|   - __movement_status_filepath_\_
|   - __parameters_dir_for_epc_\_
|   - __parameters_file_dir_for_epc_\_
|   - __parameter_dir_\_
|   - __parameters_file_dir_\_
|

Handling of Files Created by Using ITA Proprietary Variables
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| The output directory path of files created by using ITA proprietary variables is set under "/var/lib/exastro" in the ITA working directory of Ansible Automation Controller. Before the Movement is executed, the result data is transferred to "/var/lib/exastro" under the ITA working directory of Ansible Automation Controller (each execution node). Files created here during Movement execution are transferred from each Ansible Automation Controller (each execution node) to the result data in overwrite mode after the Movement is executed. If files are created with the same file name, the updated files may not be correctly reflected in the result data.

.. figure:: /images/ja/ansible_common/template_management/original_hensu.png
   :width: 7.49606in
   :height: 5.84593in
   :align: center

#. | When the Movement is executed from a conductor, before the Movement is executed, the files under the relevant conductor instance are transferred to the ITA working directory of Ansible Automation Controller (each execution node)
#. | Before the Movement is executed, the files under the relevant Movement are transferred to the ITA working directory of Ansible Automation Controller (each execution node)
#. | When the Movement is executed from a conductor, after the Movement is executed, the files created by the relevant Movement in the ITA working directory of Ansible Automation Controller (each execution node) are transferred to the result data
#. | After the Movement is executed, the files created under the relevant conductor instance in the ITA working directory of Ansible Automation Controller (each execution node) are transferred to the result data


Notes
^^^^^

#. | Devise file names, for example by including the Ansible "inventory_hostname", so that output is not written to the same file name for each target host linked to the Movement.
#. | When executing from a conductor, devise file names so that multiple Movements do not output to the same file name.

