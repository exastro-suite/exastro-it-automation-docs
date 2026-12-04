==================
Collection Feature
==================

Introduction
============

| This document describes the ITA collection feature and how to operate it.

Collection Feature Overview
===========================

| This chapter describes the collection feature.

About the Collection Feature
----------------------------

| The collection feature automatically registers values in a parameter sheet, based on the results of work executed in ITA (source files output in a prescribed format).
| This feature targets the Ansible driver.
| For details on Ansible, refer to the Ansible product manual.
| For details on the Ansible driver, refer to ":doc:`./index`".
| For details on parameter sheets, refer to ":doc:`../create_param/menu_creation`".

Collection Feature Overview Diagram
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
| The following is an overall diagram showing the process up to executing the collection feature.

.. _overview_all:

.. figure:: /images/ja/ansible_common/collect_flow/overview_all.drawio.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Collection feature overview diagram

   Collection feature overview diagram

Collection Feature Data Registration Process Overview Diagram
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| The following is an overview diagram of the data registration process of the collection feature.
| Data is registered in or updated in the parameter sheet according to the file storage location and the settings in Collected item value list.

.. figure:: /images/ja/ansible_common/collect_flow/overview_process.drawio.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Collection feature data registration process overview diagram

   Collection feature data registration process overview diagram

.. tip:: | For examples of how the collection feature handles data types, refer to ":ref:`about_values_for_collected_files`".

How Data Is Registered in Parameter Sheets
------------------------------------------

| The collection feature registers or updates values from the target file in the parameter sheet, based on the registered settings.

Operating Requirements of the Collection Feature
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| The following settings must be configured in ITA.

- | A Parameter Sheet(Host/Operation) has been created in :menuselection:`Parameter sheet definition and creation`.
- | In :menuselection:`Collected item value list`, the work execution results (source files) have been linked to the parameter sheet items.
- | The target device (host name) to collect from has been registered in the device list.

| After work execution, data is registered in the parameter sheet if the following conditions are met.

- | The work execution completed successfully.
- | As the output of the work execution, directories and files are placed in the prescribed structure.

.. note:: | Each user must prepare the IaC (Playbook, Role) that generates the source files used for registration in the parameter sheet.
          | Reference: Ansible Playbook Collection (OS setting collection)
          | https://github.com/exastro-suite/playbook-collection-docs/blob/master/README.ja.md

Directory and File Structure and Variable Handling in the Collection Feature
=============================================================================

| This chapter describes the directories, file structure, and variables handled by the collection feature.

.. _target_directory_file_structure:

Collection Target Directory and File Structure
----------------------------------------------

1.  File format of the collection target

    .. code-block:: bash
       :caption: File output in YAML format

       ■File name: RH_snmp.yml
       ■File content:
       VAR_RH_sshd_config:
         - key: PermitRootLogin
           value: yes
         - key: PasswordAuthentication
           value: no


2.  Collection target directory structure

| For the collection target directory, the path of the collection target directory (as the output destination of source files) can be used in the IaC (Playbook, Role) as the following variables.

.. _table_ita_original_variable:
.. list-table:: ITA-specific variables for the collection target directory of the collection feature
   :widths: 10 15 3
   :header-rows: 1
   :align: left

   * - ITA-specific variable
     - Description
     - Remarks
   * - __parameter_dir__
     -  Converted to the path of "_parameters" under the work result directory.
     -
   * - __parameters_file_dir__
     -  Converted to the path of "_parameters_file" under the work result directory.
     -
   * -  __parameters_dir_for_epc__
     -  Converted to the path of "_parameters" under the work directory.
     -
   * - __parameters_file_dir_for_epc__
     -  Converted to the path of "_parameters_file" under the work directory.
     -

| The path of the parent directory of the collection target directory (_parameters) depends on the execution mode of the Ansible driver and the work number that was executed.

.. code-block:: text
   :caption: Collection target directory path

   |-  _parameters           *1
   |   |-  localhost         *2
   |       |-  SAMPLE.yml    *3
   |-  _parameters_file      *4
   |   |-  localhost         *2
           |-  test.txt      *5

| * Hierarchical structure after the path of the parent directory

- | Remarks
  | \*1 Collection target directory (fixed name)
  | \*2 Host name (hosts registered in the device list are collection targets)
  | \*3 Collection target file
  | \*4 Collection target directory for file upload (fixed name)
  | \*5 File to be uploaded


.. note:: | When writing a Playbook that generates source files, if you do not use ":ref:`table_ita_original_variable`" for the output destination, you must write the Playbook with the following structure in mind.


.. list-table:: Parent directory path by Ansible driver mode
   :widths: 5 5 15 3
   :header-rows: 1
   :align: left

   * - Mode
     - Mode identifier
     - Hierarchical structure
     - Remarks
   * - Ansible-Legacy
     - legacy
     - /<parent directory (Ansible)>/legacy/
     -
   * - Ansible-Pioneer
     - pioneer
     - /<parent directory (Ansible)>/pioneer/
     -
   * - Ansible-LegacyRole
     - legacy_role
     - /<parent directory (Ansible)>/legacy_role/
     -

.. note:: | * The parent directory (Ansible) is :file:`/storage/<Organization>/<Workspace>/driver/ansible/`.


| ■ e.g.) File path and directory structure of collection target files

.. code-block:: bash
   :caption: File path and directory structure of collection target files

   Execution mode: Ansible-Legacy
   Work No.: 00000000-0000-0000-0000-000000000001
   Target host: localhost
   Work execution directory       : /storage/Organization/Workspace/driver/ansible/legacy/00000000-0000-0000-0000-000000000001/in/
   Work execution result directory: /storage/Organization/Workspace/driver/ansible/legacy/00000000-0000-0000-0000-000000000001/out/
   Collection target file paths and directory structure:
     - /storage/Organization/Workspace/driver/ansible/legacy/00000000-0000-0000-0000-000000000001/in/_parameters/localhost/SAMPLE.yml
     - /storage/Organization/Workspace/driver/ansible/legacy/00000000-0000-0000-0000-000000000001/in/_parameters/localhost/OS/RH_snmpd.yml
     - /storage/Organization/Workspace/driver/ansible/legacy/00000000-0000-0000-0000-000000000001/in/_parameters_file/localhost/TEST.txt
     - /storage/Organization/Workspace/driver/ansible/legacy/00000000-0000-0000-0000-000000000001/out/_parameters/localhost/SAMPLE.yml
     - /storage/Organization/Workspace/driver/ansible/legacy/00000000-0000-0000-0000-000000000001/out/_parameters/localhost/OS/RH_snmpd.yml
     - /storage/Organization/Workspace/driver/ansible/legacy/00000000-0000-0000-0000-000000000001/out/_parameters_file/localhost/TEST.txt


| When a parameter sheet with file upload items is a collection target, the value of the variable in the source file (file name/file path) and the corresponding file must be placed under _parameters_file.
| For the Collected item value list settings, refer to "Collected item value list".
| For the maximum file size for file upload, refer to ":doc:`../create_param/menu_creation`".
| The upload target file placed under \_parameters_file can be specified in the following ways.


.. list-table:: How to specify the upload target file
   :widths: 5 15 3
   :header-rows: 1
   :align: left

   * - Specification method
     - How to write it in the YAML file
     - Remarks
   * - File name specification
     - VAR_FILE_NAME : <'file name> '
     - Specify the file name including the extension.
   * - File path specification (suffix match)
     - VAR_FILE_NAME : '/<level X>/<file name>'
     - Same as above

..   * - File path specification (exact match)
     - VAR_FILE_NAME : ‘/<parent directory>/_parameters_file/localhost/<level X>/<file name>’
     -

.. tip:: | When specifying a file name, if multiple matching files exist, the target file is chosen at random.
         | When specifying a file path (suffix match), if multiple matching files exist, the target file is chosen at random.

..       | When specifying a file path (exact match), the target is the file at the corresponding path.

| ■ e.g.) Directory structure and source file content for a variable with a normal variable structure

.. code-block:: text
   :caption: Directory structure and source file content for a variable with a normal variable structure

    ■ Structure
    [Parent directory]
       |-  _parameters
       |   |-  localhost
       |       |-  SAMPLE.yml             * Source file
       |-  _parameters_file
       |   |-  localhost
       |      |-  test.txt                * Upload target file
       |      |-  APP001
                 |-  config               * Upload target file
    ■ Collection target file name: SAMPLE.yml
    ■ File content
    VAR_upload_file: test.txt
    VAR_upload_fileX: config
    VAR_upload_fileZ: '/APP001/config'

..    VAR_upload_fileY: '/<parent directory>/_parameters_file/localhost/APP001/config'

Variables Handled and Their Types
---------------------------------

| The source files handled by the collection feature can contain the following three types of variables.

- | Normal variable
  |  A variable for which one concrete value can be defined for a variable name.

.. code-block:: yaml
   :caption: For a normal variable

   VAR_users: root

- | Multiple-value variable
  |  A variable for which multiple concrete values can be defined for a variable name.

.. code-block:: yaml
   :caption: For a variable with a multiple-value structure

    VAR_users:
      - root
      - mysql

- | Nested variable
  |  A hierarchical variable.

.. code-block:: yaml
   :caption: For a variable with a nested structure

    VAR_users:
       - user-name: alice      # Member variable
         authorized: password

.. tip::
         | For variable names, ASCII characters (0x20 to 0x7e) can be used, except for the following 7 characters.
         |  " . [ ] ' \\ :
         | Note that some characters cannot be used at the beginning of a variable name unless it is enclosed in quotation marks.
         | For details, refer to the Ansible documentation `YAML Syntax <https://docs.ansible.com/ansible/latest/reference_appendices/YAMLSyntax.html#gotchas>`__\ .


Collection Feature Menu Structure
=================================

| This chapter describes the menu structure of the collection feature.

Menu/Screen List
----------------

#. | :menuselection:`Ansible Common` menu
   | The list of menus in :menuselection:`Ansible Common` is described below.

.. list-table:: Ansible Common menu/screen list
   :header-rows: 1
   :align: left

   * - No
     - Menu group
     - Menu/Screen
     - Description
   * - 1
     - Ansible Common
     - Collected item value list
     - | Links the output results of work execution (source files) to the parameter sheet items,
       | and manages the target parameters registered by the collection feature.

.. figure:: /images/ja/ansible_common/collect_flow/collected_item_value_list.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Collected item value list screen

   Collected item value list screen


#. | Ansible driver menus
   | The list of menus corresponding to each menu group of the Ansible driver is described below.

.. list-table:: Ansible driver menu/screen list
   :header-rows: 1
   :align: left

   * - No
     - Menu group
     - Menu/Screen
     - Description
   * - 1
     - Ansible-Legacy
     - Execution list
     - Manages the work execution history. You can view the parameter sheet registration status by the collection feature and the execution log.
   * - 2
     - Ansible-LegacyRole
     - Execution list
     - Manages the work execution history. You can view the parameter sheet registration status by the collection feature and the execution log.
   * - 3
     - Ansible-Pioneer
     - Execution list
     - Manages the work execution history. You can view the parameter sheet registration status by the collection feature and the execution log.

.. figure:: /images/ja/ansible_common/collect_flow/execution_list_legacy.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Execution list screen

   Execution list screen


How to Use the Collection Feature
=================================

| This section describes how to use the collection feature.

Work Flow
---------

| The standard flow for using the collection feature is as follows.
| For how to use the ITA Ansible driver, refer to ":doc:`./index`".
| For how to use the ITA base console, refer to ":doc:`../it_automation_base/basic_console`".



Collection Feature Work Flow
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| The following is the flow from executing work with Ansible to collecting the results into a parameter sheet.

-  Work flow details and references

   #. | Create a Parameter Sheet(Host/Operation)
      | Create the parameter sheet from the :menuselection:`Parameter sheet definition and creation` screen under :menuselection:`Parameter sheet create`.
      | For details, refer to ":doc:`../create_param/menu_creation`".

   #. | Register in :menuselection:`Collected item value list`
      | From the :menuselection:`Collected item value list` screen under :menuselection:`Ansible Common`, register the link information between the source file and the parameter sheet items.
      | For details, refer to ":ref:`about_collected_item_value_list`".

   #. | Work preparation
      | Make preparations for work execution.
      | For details, refer to ":doc:`./index`" and ":doc:`../it_automation_base/conductor`".

   #. | Work execution
      | Select the execution date and time, the input operation, the Movement, and the workflow, and instruct the process to run.
      | For execution, refer to ":doc:`./index`" and ":doc:`../it_automation_base/conductor`".

   #. | Collection feature execution
      | The registration process to the parameter sheet is performed using the work number of the completed work execution as the collection target.
      | For details, refer to ":ref:`about_backyard`".

   #. | Check the collection status
      | On the :menuselection:`Execution list` screen of ":menuselection:`Ansible-Legacy`" / ":menuselection:`Ansible-Pioneer`" / ":menuselection:`Ansible-LegacyRole`", you can check the collection status of completed work and download log files.
      | For details, refer to ":ref:`about_collect_status`".


Collection Feature: Operation Description
=========================================

| This chapter describes the functions of the menus used by the collection feature.
| For details on how to register, refer to ":doc:`../it_automation_base/basic_console`" in the related manuals.

Ansible Common
--------------

| This section describes operations in :menuselection:`Ansible Common`.


.. _about_collected_item_value_list:

Collected item value list
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#. | In :menuselection:`Collected item value list`, you configure the links between collected items and parameter sheet items.

   .. figure:: /images/ja/ansible_common/collect_flow/submenu_collected_item_value_list.png
      :width: 6.67391in
      :height: 3.20028in
      :align: left
      :alt: Submenu screen (Collected item value list)

      Submenu screen (Collected item value list)

#. | Register collected items from :menuselection:`List --> Register or Edit`.

   .. figure:: /images/ja/ansible_common/collect_flow/edit_collected_item_value_list.png
      :width: 6.67391in
      :height: 3.20028in
      :align: left
      :alt: Register/Edit screen (Collected item value list)

      Register/Edit screen (Collected item value list)


#. | The items on the :menuselection:`Collected item value list` screen are as follows.

.. list-table:: Registration screen item list (Collected item value list): Collected items(FROM)
   :header-rows: 1
   :align: left

   * - Item: Collected items(FROM)
     - Description
     - Required
     - Constraints
   * - Parse format
     - YAML: Parses a YAML-format file and generates parameters.
     - Yes
     - \*1
   * - PREFIX (file name)
     - Enter the file name without the extension.
     - Yes
     - \*1
   * - Variable name
     - | Enter the name of the variable to collect.
       | For array and hash structures, entering the member variable is required.
     - Yes
     - \*1
   * - Member variable
     - Enter this when the variable is a multiple-value variable or a nested variable.
     -
     - \*1


.. list-table:: Registration screen item list (Collected item value list): Parameter sheet(TO)
   :header-rows: 1
   :align: left

   * - Item: Parameter sheet(TO)
     - Description
     - Required
     - Constraints
   * - Menu group:Menu:Item
     - | Select an item.
       | It is displayed as the menu group name, menu name, and item name joined with ":".
     -
     - \*2

.. note:: | \*1 Examples of input values for file name, variable, and member variable
          | \*2 If multiple ":menuselection:`PREFIX (file name)` - :menuselection:`Variable name`" entries are set for the same ":menuselection:`Parameter sheet(TO)` - :menuselection:`Menu group: Menu: Item`", they are processed in file order. For details, refer to ":ref:`about_execute_example`".


| ■ e.g.) For a variable with a normal variable structure

.. code-block:: text
   :caption: For a variable with a normal variable structure

   ■ File name: SAMPLE.yml
   ■ File content

   VAR_sample_config_1: yes
   VAR_sample_config_2: test_parameter

   ■ Values that can be entered for Collected items(FROM) in Collected item value list

   PREFIX (file name): SAMPLE
   Variable name: VAR_sample_config_1
                  VAR_sample_config_2


| ■ e.g.) For a variable with a multiple-value structure 1


.. code-block:: text
   :caption: For a variable with a multiple-value structure 1

   ■ File name: SAMPLE_2.yml
   ■ File content

   VAR_sample2_conf:
     - SAMPLE1
     - SAMPLE2
     - SAMPLE3

   ■ Values that can be entered for Collected items(FROM) in Collected item value list
   PREFIX (file name): SAMPLE_2
   Variable name: VAR_sample2_conf
   Member variable:  [0]
                     [1]
                     [2]


| ■ e.g.) For a variable with a multiple-value structure 2

.. code-block:: text
   :caption: For a variable with a multiple-value structure 2

   ■ File name: RH_sshd.yml
   ■ File content

   VAR_RH_sshd_config:
     - key: PermitRootLogin
       value: yes
     - key: PasswordAuthentication
       value: no

    ■ Values that can be entered for Collected items(FROM) in Collected item value list
    PREFIX (file name): RH_sshd
    Variable name: VAR_RH_sshd_config:
    Member variable:  [0].key
                      [0].value
                      [1].key
                      [1].value


| ■ e.g.) For a variable with a multiple-value structure 3

.. code-block:: text
   :caption: For a variable with a multiple-value structure 3

   ■ File name: RH_snmp.yml
   ■ File content

   VAR_RH_snmpd_info:
     com2sec:
       - sec_name: "testsec"
         source: "192.168.1.0/24"
         community: "public"
       - sec_name: "local"
         source: "localhost"
         community: "private"

   ■ Values that can be entered for Collected items(FROM) in Collected item value list
   PREFIX (file name): RH_snmp
   Variable name: VAR_RH_snmp_config:
   Member variable:  com2sec[0].sec_name
                     com2sec[0].source
                     com2sec[0].community
                     com2sec[1].sec_name
                     com2sec[1].source
                     com2sec[1].community


Ansible-Legacy, Ansible-Pioneer, Ansible-LegacyRole
---------------------------------------------------

.. _about_collect_status:

Checking the Collection Status
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| On the :menuselection:`Execution list` screen of each menu group (:menuselection:`Ansible-Legacy` / :menuselection:`Ansible-Pioneer` / :menuselection:`Ansible-LegacyRole`), you can check the collection status of completed work and download log files.

.. figure:: /images/ja/ansible_common/collect_flow/submenu_execution_list_legacy.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Execution list screen

   Execution list screen


.. list-table:: Execution list screen collection status details
   :header-rows: 1
   :align: left

   * - Item
     - Description
     - Remarks
   * - Status
     - | Displays the execution status of the collection feature
       | Not applicable: Not a target of the collection feature (no target file)
       | Collected: The collection feature has been executed
       | Collected (with notification): A problem occurred during registration/update
       | Collection error: There is a problem with the Movement's operation or host
     - \*
   * - Collection log
     - Download the log of the collection feature execution
     -

.. note:: | If the upload target file specified in the source file does not exist under \_parameters_file, the corresponding file upload item is registered as empty.
          | When updating an already registered record, it is also overwritten with an empty value.

.. list-table:: Collection status details
   :header-rows: 1
   :align: left

   * - | Work status
       | Status
     - Collection feature target
     - Target file
     - | Collection status
       | Status
     - Collection log
     - Remarks
   * - Other than completed
     - No
     - Not applicable
     - Empty
     - Empty
     -
   * - Other than completed
     - Yes
     - Not applicable
     - Empty
     - Empty
     -
   * - Completed
     - No
     - Target
     - Not applicable
     - Log file available
     -
   * - Completed
     - Yes
     - Target
     - Collected
     - Log file available
     -
   * - Completed
     - Yes
     - Target
     - Collected (with notification)
     - Log file available
     -
   * - Completed
     - Yes
     - Target
     - Collection error
     - Log file available
     -


.. note:: | * About the status notation
          | If the work status is not Completed, the work is not a target of the collection feature, so :menuselection:`Collection status` is not updated and remains empty.
          | If the work status is Completed and no collection target file exists, the status is Collected and the collection log is empty.
          | Even if the registration process fails because of a problem in :menuselection:`Collected item value list`, the status is Collected (with notification). For details, refer to the log file output examples below.

| **Log file output examples**


| ■ e.g.) Log file output examples

.. code-block:: text
   :caption: Log file output example - Collected

    Collect START (host name: exastro-test-1 file name: ['Ansible_conf'])
    REST DATA (host name: exastro-test-1 menu ID: collect_001 operation NO: 4001e182-51d2-4918-96e0-5981c4dc6d5f)
    Collect END (host name: exastro-test-1 file name: ['Ansible_conf'])
    Collect START (host name: exastro-test-2 file name: ['Ansible_conf'])
    REST DATA (host name: exastro-test-2 menu ID: collect_001 operation NO: 4001e182-51d2-4918-96e0-5981c4dc6d5f)
    Collect END (host name: exastro-test-2 file name: ['Ansible_conf'])
    Collect START (host name: exastro-test-3 file name: ['Ansible_conf'])
    REST DATA (host name: exastro-test-3 menu ID: collect_001 operation NO: 4001e182-51d2-4918-96e0-5981c4dc6d5f)
    Collect END (host name: exastro-test-3 file name: ['Ansible_conf'])


.. code-block:: text
   :caption: Log file output example - Collected (with notification)

   Collect START (host name: exastro-test-1 file name: ['Ansible_conf'])
   {'item_1': [{'status_code': '', 'msg_args': '', 'msg': 'Regular expression error (1,Value:sample_value)'}]}
   [Process] Failed to register or update data in CMDB. (1/1)
   Collect END (host name: exastro-test-1 file name: ['Ansible_conf'])
   Collect START (host name: exastro-test-2 file name: ['Ansible_conf'])
   {'item_1': [{'status_code': '', 'msg_args': '', 'msg': 'Regular expression error (1,Value:sample_value)'}]}
   [Process] Failed to register or update data in CMDB. (1/1)
   Collect END (host name: exastro-test-2 file name: ['Ansible_conf'])
   Collect START (host name: exastro-test-3 file name: ['Ansible_conf'])
   {'item_1': [{'status_code': '', 'msg_args': '', 'msg': 'Regular expression error (1,Value:sample_value)'}]}
   [Process] Failed to register or update data in CMDB. (1/1)
   Collect END (host name: exastro-test-3 file name: ['Ansible_conf'])


.. code-block:: text
   :caption: Log file output example - Collected (with notification) [no upload target file]

   Collect START (host name: exastro-test-1 file name: ['Ansible_conf'])
   [Process] The specified file was not found in the collected files. The item is registered as empty. (File name: os_info Host name: exastro-test-1 Variable name: VAR_COLLECT Member variable: [0].file)
   REST DATA (host name: exastro-test-1 menu ID: collect_001 operation NO: 4001e182-51d2-4918-96e0-5981c4dc6d5f)
   Collect END (host name: exastro-test-1 file name: ['Ansible_conf'])

.. code-block:: text
   :caption: Log file output example - Collection error [Operation]

   [Process] Operation is abolished, so registration and update processing is skipped (Operation No: 4001e182-51d2-4918-96e0-5981c4dc6d5f)


.. code-block:: text
   :caption: Log file output example - Collection error [host]

   [Process] The registration / update process is skipped because the target device has not been registered or has been abolished (host name: exastro-test-1).
   [Process] The registration / update process is skipped because the target device has not been registered or has been abolished (host name: exastro-test-2).
   [Process] The registration / update process is skipped because the target device has not been registered or has been abolished (host name: exastro-test-3).


.. code-block:: text
   :caption: Log file output example - Not applicable

   [Process] There is no file in the collection target directory.


.. _about_backyard:

BackYard Content
----------------

#.  Overview of the registration process to the parameter sheet

    #. | Obtain the list of work that completed successfully.
       | Collection target status: Completed

    #. | From the collection target work number, obtain the following information.
       | - Operation information
       | - Target host
       | - Target source files

    #. | Check whether the target host is registered in the device list.

       | Registered: Collection target
       | Not registered: Not applicable

    #. | Obtain the menu ID of the target parameter sheet from the target source files and Collected item value list
       | * If there are multiple target source files, they are processed in ascending order of file name.

    #. | Generate the parameters for registration/update from the information in steps 1 to 4.
       | Check the data in the target menu and determine whether to register or update.
       | Register: No unique data is registered for the combination of operation and host
       | Update: Unique data is already registered for the combination of operation and host

    #. | Register/update the data in the parameter sheet.

    #. | Update the collection status of the work number.



| Note that the timing of data registration to the parameter sheet depends on the execution cycle of the Backyard process.
| For the target work results, refer to ":doc:`./index`".


Appendix
========

Reference Materials
-------------------

| The following are reference examples of IaC (Playbook, Role).

#. | Exastro Playbook Collection
   | https://github.com/exastro-suite/playbook-collection-docs/blob/master/README.ja.md

#. | Playbook for retrieving the Ansible config and generating parameters

   .. code-block:: bash
      :name: makeYml_Ansible.yml
      :caption: makeYml_Ansible.yml

       - name: make yaml file
         blockinfile:
           create: yes
           mode: 0644
           insertbefore: EOF
           marker: ""
           dest: "{{ __parameter_dir__  }}/{{ inventory_hostname }}/Ansible_conf.yml"
           content: |
             ansible_architecture: {{ ansible_architecture }}
             ansible_bios_version: {{ ansible_bios_version }}
             ansible_default_ipv4__address: {{ ansible_default_ipv4.address }}
             ansible_default_ipv4__interface: {{ ansible_default_ipv4.interface }}
             ansible_default_ipv4__network: {{ ansible_default_ipv4.network }}
             ansible_distribution: {{ ansible_distribution }}
             ansible_distribution_file_path: {{ ansible_distribution_file_path }}
             ansible_distribution_file_variety: {{ ansible_distribution_file_variety }}
             ansible_distribution_major_version: {{ ansible_distribution_major_version }}
             ansible_distribution_release: {{ ansible_distribution_release }}
             ansible_distribution_version: {{ ansible_distribution_version }}
             ansible_machine: {{ ansible_machine }}
             ansible_memtotal_mb: {{ ansible_memtotal_mb }}
             ansible_nodename: {{ ansible_nodename }}
             ansible_os_family: {{ ansible_os_family }}
             ansible_pkg_mgr: {{ ansible_pkg_mgr }}
             ansible_processor_cores: {{ ansible_processor_cores }}
             ansible_processor_count: {{ ansible_processor_count }}
             ansible_processor_threads_per_core: {{ ansible_processor_threads_per_core }}
             ansible_processor_vcpus: {{ ansible_processor_vcpus }}
             ansible_product_name: {{ ansible_product_name }}
             ansible_product_serial: {{ ansible_product_serial }}
             ansible_product_uuid: {{ ansible_product_uuid }}
             ansible_product_version: {{ ansible_product_version }}
             ansible_python__executable: {{ ansible_python.executable }}
             ansible_python_version: {{ ansible_python_version }}
             ansible_service_mgr: {{ ansible_service_mgr }}
             vconsole_config: vconsole.conf
             yum_config: yum.conf

      - name: get vconsole config
        fetch:
          src: /etc/vconsole.conf
          dest: "{{ __parameters_file_dir__ }}/{{ inventory_hostname }}/"
          flat: yes

      - name: get yum config
        fetch:
          src: /etc/yum.conf
          dest: "{{ __parameters_file_dir__ }}/{{ inventory_hostname }}/"
          flat: yes

.. note::
         | * To generate the collection target source file (yaml) by running makeYml_Ansible.yml, gather_facts must be enabled.
         | When editing "Ansible-Legacy" - "Movement List", write the following in the "Header section".
         | For how to change the settings, refer to ":doc:`./index`".


.. code-block:: yaml
   :caption: Example of enabling gather_facts

   - hosts: all
     remote_user: "{{ __loginuser__ }}"
     gather_facts: yes
     become: yes

.. _about_execute_example:

Collection Execution Examples
-----------------------------

When Multiple Files Target the Same Menu
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| This describes an example of the collection process when, in Collected item value list, multiple "PREFIX (file name) - variable name" entries are set for a single "menu - item", and the collection target directory of the target host contains the corresponding multiple source files.


.. code-block:: text
   :name: Collection target files
   :caption: Collection target files

   [Parent directory]
      |-  _parameters
          |-  ita-sample01
              |-  SAMPLE_01.yml
              |-  SAMPLE_02.yml


| **■ Collected item value list settings**

| ■ File names: SAMPLE_01.yml, SAMPLE_02.yml

.. list-table:: File content
   :widths: 10 10
   :header-rows: 1
   :align: left

   * - SAMPLE_01.yml
     - SAMPLE_02.yml
   * - | VAR_sample_config_1: 1
       | VAR_sample_config_2: 2
       | VAR_sample_config_3: 3
     - | VAR_sample_config_1: “A”
       | VAR_sample_config_B: “B”
       | VAR_sample_config_X: “X”


| **■ Collected item value list settings and collection example for the target menu items**

1. Collected item value list settings and target menu - items

.. figure:: /images/ja/ansible_common/collect_flow/link_parameter_collected_item_value_list.drawio.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Collected item value list settings and parameter sheet

   Collected item value list settings and parameter sheet

| **■ The collection process is executed per file, according to the target files and the Collected item value list settings**

1. Registration process of SAMPLE_01.yml (register)

.. figure:: /images/ja/ansible_common/collect_flow/var_sample_01_register.png
   :alt: Registration process of SAMPLE_01.yml (register)
   :width: 6.00785in
   :height: 0.51786in

2. Registration process of SAMPLE_02.yml (update)

.. figure:: /images/ja/ansible_common/collect_flow/var_sample_02_update.png
   :alt: Registration process of SAMPLE_02.yml (update)
   :width: 6.06086in
   :height: 0.52304in

3. Record state after the collection feature completes

.. figure:: /images/ja/ansible_common/collect_flow/var_sample_03_end.png
   :alt: Record state after the collection feature completes
   :width: 6.06086in
   :height: 0.52834in


.. _about_values_for_collected_files:

Handling of Values in Collection Target Files
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| For collection target files output in YAML format, values are handled as follows when registering them in the parameter sheet.

.. code-block:: yaml
   :name: Collection target file example
   :caption: Sample.yml

   VAR_TEST: TEST
   VAR_STR_TEST1: 'TEST1'
   VAR_STR_TEST2: "TEST2"
   VAR_null: null
   VAR_NULL: NULL
   VAR_STR_null: "null"
   VAR_STR_NULL: "NULL"
   VAR_true: true
   VAR_false: false
   VAR_STR_true: "true"
   VAR_STR_false: "false"
   VAR_YES: YES
   VAR_NO: NO
   VAR_STR_YES: "YES"
   VAR_STR_NO: "NO"
   VAR_NON:
   VAR_Quotation: ''
   VAR_WQuotation: ""
   VAR_INT: 100


| ■ Keys and values of the collection target YAML (sample.yml)

.. list-table:: Keys and values of the collection target YAML (sample.yml)
   :widths: 3 10 10 5
   :header-rows: 1
   :align: left

   * - No
     - Key
     - Value
     - Remarks
   * - 1
     - VAR_TEST
     - TEST
     -
   * - 2
     - VAR_STR_TEST1
     - 'TEST1'
     -
   * - 3
     - VAR_STR_TEST2
     - "TEST2"
     -
   * - 4
     - VAR_null
     - null
     -
   * - 5
     - VAR_NULL
     - NULL
     -
   * - 6
     - VAR_STR_null
     - "null"
     -
   * - 7
     - VAR_STR_NULL
     - "NULL"
     -
   * - 8
     - VAR_true
     - true
     -
   * - 9
     - VAR_false
     - false
     -
   * - 10
     - VAR_STR_true
     - "true"
     -
   * - 11
     - VAR_STR_false
     - "false"
     -
   * - 12
     - VAR_YES
     - YES
     -
   * - 13
     - VAR_NO
     - NO
     -
   * - 14
     - VAR_STR_YES
     - "YES"
     -
   * - 15
     - VAR_STR_NO
     - "NO"
     -
   * - 16
     - VAR_NON
     -
     -
   * - 17
     - VAR_Quotation
     - ``''``
     -
   * - 18
     - VAR_WQuotation
     - ``""``
     -
   * - 19
     - VAR_INT
     - 100
     -


| ■ Collection of the collection target YAML (sample.yml)

.. list-table:: Collection of the collection target YAML (sample.yml)
   :header-rows: 1
   :align: left

   * - No
     - Collection target (key: value)
     - | Parameter sheet
       | item name
     - | REST API response
       | value
     - | REST API response
       | data type
     - Web screen display
   * - 1
     - VAR_TEST: TEST
     - Parameter/VAR_TEST
     - "TEST"
     - string
     - TEST
   * - 2
     - VAR_STR_TEST1: 'TEST1'
     - Parameter/VAR_STR_TEST1
     - "TEST1"
     - string
     - TEST1
   * - 3
     - VAR_STR_TEST2: "TEST2"
     - Parameter/VAR_STR_TEST2
     - "TEST2"
     - string
     - TEST2
   * - 4
     - VAR_null: null
     - Parameter/VAR_null
     - null
     - null
     -
   * - 5
     - VAR_NULL: NULL
     - Parameter/VAR_NULL
     - null
     - null
     -
   * - 6
     - VAR_STR_null: "null"
     - Parameter/VAR_STR_null
     - "null"
     - string
     - null
   * - 7
     - VAR_STR_NULL: "NULL"
     - Parameter/VAR_STR_NULL
     - "NULL"
     - string
     - NULL
   * - 8
     - VAR_true: true
     - Parameter/VAR_true
     - "true"
     - string
     - true
   * - 9
     - VAR_false: false
     - Parameter/VAR_false
     - "false"
     - string
     - false
   * - 10
     - VAR_STR_true: "true"
     - Parameter/VAR_STR_true
     - "true"
     - string
     - true
   * - 11
     - VAR_STR_false: "false"
     - Parameter/VAR_STR_false
     - "false"
     - string
     - false
   * - 12
     - VAR_YES: YES
     - Parameter/VAR_YES
     - "true"
     - string
     - true
   * - 13
     - VAR_NO: NO
     - Parameter/VAR_NO
     - "false"
     - string
     - false
   * - 14
     - VAR_STR_YES: "YES"
     - Parameter/VAR_STR_YES
     - "YES"
     - string
     - YES
   * - 15
     - VAR_STR_NO: "NO"
     - Parameter/VAR_STR_NO
     - "NO"
     - string
     - NO
   * - 16
     - VAR_NON:
     - Parameter/VAR_NON
     - null
     - null
     -
   * - 17
     - VAR_Quotation: ''
     - Parameter/VAR_Quotation
     - ``""``
     - string
     -
   * - 18
     - VAR_WQuotation: ""
     - Parameter/VAR_WQuotation
     - ``""``
     - string
     -
   * - 19
     - VAR_INT: 100
     - Parameter/VAR_INT
     - "100"
     - string
     - 100


| * The REST API response value, data type, and web screen display are described.
| * The parameter sheet items are single-line strings.

-  Display result on the screen of the target parameter sheet

.. figure:: /images/ja/ansible_common/collect_flow/val_test_filter_item1_9.png
   :alt: Display result on the screen of the target parameter sheet 1
   :width: 6.96252in
   :height: 1.98221in

   Display result on the screen of the target parameter sheet 1

.. figure:: /images/ja/ansible_common/collect_flow/val_test_filter_item10_19.png
   :alt: Display result on the screen of the target parameter sheet 2
   :width: 6.96252in
   :height: 1.98221in

   Display result on the screen of the target parameter sheet 2

-  Result retrieved from the target parameter sheet via the REST API (filter)

.. code-block:: json
   :caption: REST API (filter) response

   {
       "data": [
           {
               "file": {},
               "parameter": {
                   "base_datetime": "2023/05/17 13:58:47",
                   "discard": "0",
                   "host_name": "exastro-test-1",
                   "item_1": "TEST",
                   "item_10": "true",
                   "item_11": "false",
                   "item_12": "true",
                   "item_13": "false",
                   "item_14": "YES",
                   "item_15": "NO",
                   "item_16": null,
                   "item_17": "",
                   "item_18": "",
                   "item_19": "100",
                   "item_2": "TEST1",
                   "item_3": "TEST2",
                   "item_4": null,
                   "item_5": null,
                   "item_6": "null",
                   "item_7": "NULL",
                   "item_8": "true",
                   "item_9": "false",
                   "last_execute_timestamp": "2023/05/17 13:58:47",
                   "last_update_date_time": "2023/05/17 14:00:07.944031",
                   "last_updated_user": "Collection work function",
                   "operation_date": "2023/01/01 00:00:00",
                   "operation_name_disp": "OP1",
                   "operation_name_select": "2023/01/01 00:00_OP1",
                   "remarks": null,
                   "uuid": "ede113f8-14b1-48bf-8b3f-409f68b107ae"
               }
           }
       ],
       "message": "SUCCESS",
       "result": "000-00000",
       "ts": "2023-05-17T05:54:03.937Z"
   }


Example of Specifying Upload Target Files When Multiple Files Have the Same Name
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| For collection target files output in YAML format, this describes an example of specifying upload target files when files with the same name at different levels must be handled on the same host.

.. code-block:: text
   :caption: File path and directory structure of collection target files (multiple files with the same name)

   [Parent directory]
      |-  _parameters
      |   |-  localhost
      |       |-  SAMPLE.yml
      |-  _parameters_file
      |   |-  localhost
                |-  APP001
                    |-  config                   #1
                |-  APP002
                    |-  config                   #2
                |-  APP003
                    |-  config                   #3
                |-  APP002
                    |-  config                   #4

     ■ Collection target file name: SAMPLE.yml
     ■ File content
     VAR_upload_file_1: config
     VAR_upload_file_2: '/APP002/config'
     VAR_upload_file_3: '/APP001/config'
     VAR_upload_file_4: '/APP003/APP002/config'

..     VAR_upload_file_2: ‘/<parent directory>/_parameters_file/localhost/APP002/config’

| * For the parent directory, refer to ":ref:`target_directory_file_structure`".
| The actual files targeted when collecting the content of the collection target file are as follows.

.. list-table:: Collection target file and actual file
   :widths: 10 10 5
   :header-rows: 1
   :align: left

   * - Collected items(FROM)/Variable name
     - Target file
     - Remarks
   * - VAR_upload_file_1
     - Chosen at random from files #1, #2, #3, and #4
     -
   * - VAR_upload_file_2
     - Chosen at random from files #2 and #4
     -
   * - VAR_upload_file_3
     - File #1 is the target
     -
   * - VAR_upload_file_4
     - File #4 is the target
     -

..   * - VAR_upload_file_2
     - File #2 is the target

Example of Writing in the Collection Target File When Deleting a File
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| This describes an example of specifying the collection target file when deleting a file in a file upload item.
| A file can be deleted by setting the value of the target variable name to an empty string.

.. code-block:: text
   :caption: File path and directory structure of the collection target file for deleting a file upload item

   [Parent directory]
      |-  _parameters
      |   |-  localhost
      |       |-  SAMPLE.yml   * Source file
      |-  _parameters_file
      |   |-  localhost

    ■ Collection target file name: SAMPLE.yml
    ■ File content
    VAR_upload_file: ""         * Upload target file
