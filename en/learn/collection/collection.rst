=============================
Collect and Compare Function
=============================

| In this scenario, you will learn the basic operations of Exastro IT Automation using system information collection and comparison as a simple example.


Collecting System Information Before the Work
=============================================

Creating a Parameter Sheet
--------------------------

| First, let's collect the current system information by using the collect function.
| The collect function registers and updates the values of the target file in a parameter sheet, based on the registered settings.

| The Ansible Playbook used this time is shown below. Create a parameter sheet so that the following parameters can be managed.

.. code-block:: bash
   :caption: system_collection.yml

   - name: set variable
     set_fact:
       test: "{{ VAR_hostname }}"

   - name: make yaml file
     blockinfile:
       create: yes
       mode: 644
       insertbefore: EOF
       marker: ""
       dest: "/tmp/system.yml"
       content: |
         ansible_architecture              : {{ ansible_architecture }}
         ansible_bios_version              : {{ ansible_bios_version }}
         ansible_default_ipv4__address     : {{ ansible_default_ipv4.address }}
         ansible_default_ipv4__interface   : {{ ansible_default_ipv4.interface }}
         ansible_default_ipv4__network     : {{ ansible_default_ipv4.network }}
         ansible_distribution              : {{ ansible_distribution }}
         ansible_distribution_file_path    : {{ ansible_distribution_file_path }}
         ansible_distribution_file_variety : {{ ansible_distribution_file_variety }}
         ansible_distribution_major_version: {{ ansible_distribution_major_version }}
         ansible_distribution_release      : {{ ansible_distribution_release }}
         ansible_distribution_version      : {{ ansible_distribution_version }}
         ansible_machine                   : {{ ansible_machine }}
         ansible_memtotal_mb               : {{ ansible_memtotal_mb }}
         ansible_nodename                  : {{ ansible_nodename }}
         ansible_os_family                 : {{ ansible_os_family }}
         ansible_pkg_mgr                   : {{ ansible_pkg_mgr }}
         ansible_processor_cores           : {{ ansible_processor_cores }}

   - name: Copy the make yaml file to local
     fetch:
       src: "/tmp/system.yml"
       dest: "{{ __parameter_dir__ }}/{{ inventory_hostname }}/"
       flat: yes


| From :menuselection:`Parameter sheet create --> Parameter sheet definition and creation`, create a parameter sheet named "System Information" to collect the system information.

.. figure:: /images/learn/quickstart/collection/パラメータシート作成1.gif
   :width: 1200px
   :alt: Creating a parameter sheet

.. list-table:: Setting values for the parameter sheet creation items 1
   :widths: 10 10 10 10 10 10 10
   :header-rows: 1

   * - Setting item
     - Item 1 setting value
     - Item 2 setting value
     - Item 3 setting value
     - Item 4 setting value
     - Item 5 setting value
     - Item 6 setting value
   * - Group
     -
     -
     - :kbd:`ansible_default_ipv4`
     - :kbd:`ansible_default_ipv4`
     - :kbd:`ansible_default_ipv4`
     -
   * - Item name
     - :kbd:`ansible_architecture`
     - :kbd:`ansible_bios_version`
     - :kbd:`address`
     - :kbd:`interface`
     - :kbd:`network`
     - :kbd:`ansible_distribution`
   * - Item name (for REST API)
     - :kbd:`ansible_architecture`
     - :kbd:`ansible_bios_version`
     - :kbd:`address`
     - :kbd:`interface`
     - :kbd:`network`
     - :kbd:`ansible_distribution`
   * - Input method
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
   * - Selection item
     - :kbd:`64`
     - :kbd:`64`
     - :kbd:`64`
     - :kbd:`64`
     - :kbd:`64`
     - :kbd:`64`
   * - Regular expression
     -
     -
     -
     -
     -
     -
   * - Default value
     -
     -
     -
     -
     -
     -
   * - Required
     -
     -
     -
     -
     -
     -
   * - Uniqued
     -
     -
     -
     -
     -
     -
   * - Description
     -
     -
     -
     -
     -
     -
   * - Remarks
     -
     -
     -
     -
     -
     -

.. figure:: /images/learn/quickstart/collection/パラメータシート作成2.gif
   :width: 1200px
   :alt: Creating a parameter sheet

.. list-table:: Setting values for the parameter sheet creation items 2
   :widths: 10 10 10 10 10 10 10
   :header-rows: 1

   * - Setting item
     - Item 7 setting value
     - Item 8 setting value
     - Item 9 setting value
     - Item 10 setting value
     - Item 11 setting value
     - Item 12 setting value
   * - Group
     -
     -
     -
     -
     -
     -
   * - Item name
     - :kbd:`ansible_distribution_file_path`
     - :kbd:`ansible_distribution_file_variety`
     - :kbd:`ansible_distribution_major_version`
     - :kbd:`ansible_distribution_release`
     - :kbd:`ansible_distribution_version`
     - :kbd:`ansible_machine`
   * - Item name (for REST API)
     - :kbd:`ansible_distribution_file_path`
     - :kbd:`ansible_distribution_file_variety`
     - :kbd:`ansible_distribution_major_version`
     - :kbd:`ansible_distribution_release`
     - :kbd:`ansible_distribution_version`
     - :kbd:`ansible_machine`
   * - Input method
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
   * - Selection item
     - :kbd:`64`
     - :kbd:`64`
     - :kbd:`64`
     - :kbd:`64`
     - :kbd:`64`
     - :kbd:`64`
   * - Regular expression
     -
     -
     -
     -
     -
     -
   * - Default value
     -
     -
     -
     -
     -
     -
   * - Required
     -
     -
     -
     -
     -
     -
   * - Uniqued
     -
     -
     -
     -
     -
     -
   * - Description
     -
     -
     -
     -
     -
     -
   * - Remarks
     -
     -
     -
     -
     -
     -

.. figure:: /images/learn/quickstart/collection/パラメータシート作成3.gif
   :width: 1200px
   :alt: Creating a parameter sheet

.. list-table:: Setting values for the parameter sheet creation items 3
   :widths: 10 10 10 10 10 10
   :header-rows: 1

   * - Setting item
     - Item 13 setting value
     - Item 14 setting value
     - Item 15 setting value
     - Item 16 setting value
     - Item 17 setting value
   * - Group
     -
     -
     -
     -
     -
   * - Item name
     - :kbd:`ansible_memtotal_mb`
     - :kbd:`ansible_nodename`
     - :kbd:`ansible_os_family`
     - :kbd:`ansible_pkg_mgr`
     - :kbd:`ansible_processor_cores`
   * - Item name (for REST API)
     - :kbd:`ansible_memtotal_mb`
     - :kbd:`ansible_nodename`
     - :kbd:`ansible_os_family`
     - :kbd:`ansible_pkg_mgr`
     - :kbd:`ansible_processor_cores`
   * - Input method
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
   * - Selection item
     - :kbd:`64`
     - :kbd:`64`
     - :kbd:`64`
     - :kbd:`64`
     - :kbd:`64`
   * - Regular expression
     -
     -
     -
     -
     -
   * - Default value
     -
     -
     -
     -
     -
   * - Required
     -
     -
     -
     -
     -
   * - Uniqued
     -
     -
     -
     -
     -
   * - Description
     -
     -
     -
     -
     -
   * - Remarks
     -
     -
     -
     -
     -

.. list-table:: Setting values for the parameter sheet creation information
   :widths: 5 10
   :header-rows: 1

   * - Item name
     - Setting value
   * - Item No.
     - (Automatically entered)
   * - Parameter sheet name
     - :kbd:`System Information`
   * - Parameter sheet name (REST)
     - :kbd:`system_information`
   * - Target to create
     - :kbd:`Parameter Sheet(Host/Operation)`
   * - Display order
     - :kbd:`1`
   * - Use bundle
     - Do not check "Use" (disabled)
   * - Last update date/time
     - (Automatically entered)
   * - Last updated by
     - (Automatically entered)

| Next, from :menuselection:`Parameter sheet create --> Parameter sheet definition and creation`, create a parameter sheet named "For Hostname Association", which is required to run Ansible.

.. figure:: /images/learn/quickstart/collection/パラメータシート作成.png
   :width: 1200px
   :alt: Creating a parameter sheet

.. list-table:: Setting values for the items of the parameter sheet creation (For Hostname Association)
   :widths: 10 10
   :header-rows: 1

   * - Setting item
     - Item 1 setting value
   * - Item name
     - :kbd:`hostname`
   * - Item name (for REST API)
     - :kbd:`hostname`
   * - Input method
     - :kbd:`Pulldown selection`
   * - Selection item
     - :kbd:`Ansible item:Device List:Hostname`
   * - Reference item
     -
   * - Default value
     -
   * - Required
     -
   * - Uniqued
     -
   * - Description
     -
   * - Remarks
     -

.. list-table:: Setting values for the parameter sheet creation information of the parameter sheet creation (For Hostname Association)
   :widths: 5 10
   :header-rows: 1

   * - Setting item
     - Setting value
   * - Item No.
     - (Automatically entered)
   * - Parameter sheet name
     - :kbd:`For Hostname Association`
   * - Parameter sheet name (REST)
     - :kbd:`host_association`
   * - Target to create
     - :kbd:`Parameter Sheet(Host/Operation)`
   * - Display order
     - :kbd:`2`
   * - Use bundle
     - Do not check "Use" (disabled)
   * - Last update date/time
     - (Automatically entered)
   * - Last updated by
     - (Automatically entered)

Registering Work Procedures
---------------------------

| To register work procedures, define a Movement (job), which is the unit of work handled by Exastro IT Automation.
| Link an Ansible Playbook to the defined Movement.

| From :menuselection:`Ansible-Legacy --> Movement List`, register a Movement for collecting system information.

.. figure:: /images/learn/quickstart/collection/Movement登録.png
   :width: 1200px
   :alt: Movement registration

.. list-table:: Setting values for Movement information
   :widths: 10 10 10
   :header-rows: 2

   * - Movement name
     - Ansible Dedicated information
     -
   * -
     - Host specific format
     - Header section
   * - :kbd:`Collect System Information`
     - :kbd:`IP`
     - :kbd:`* See the header section`

.. code-block:: bash
   :caption: Header section

   - hosts: all
     remote_user: "{{ __loginuser__ }}"
     gather_facts: yes
     become: yes

Registering an Ansible Playbook
-------------------------------

| Register an Ansible Playbook. An Ansible Playbook corresponds to the commands described in an operations procedure document.
| This scenario uses system_collection.yml.

.. code-block:: bash
   :caption: system_collection.yml

   - name: set variable
     set_fact:
       test: "{{ VAR_hostname }}"

   - name: make yaml file
     blockinfile:
       create: yes
       mode: 644
       insertbefore: EOF
       marker: ""
       dest: "/tmp/system.yml"
       content: |
         ansible_architecture              : {{ ansible_architecture }}
         ansible_bios_version              : {{ ansible_bios_version }}
         ansible_default_ipv4__address     : {{ ansible_default_ipv4.address }}
         ansible_default_ipv4__interface   : {{ ansible_default_ipv4.interface }}
         ansible_default_ipv4__network     : {{ ansible_default_ipv4.network }}
         ansible_distribution              : {{ ansible_distribution }}
         ansible_distribution_file_path    : {{ ansible_distribution_file_path }}
         ansible_distribution_file_variety : {{ ansible_distribution_file_variety }}
         ansible_distribution_major_version: {{ ansible_distribution_major_version }}
         ansible_distribution_release      : {{ ansible_distribution_release }}
         ansible_distribution_version      : {{ ansible_distribution_version }}
         ansible_machine                   : {{ ansible_machine }}
         ansible_memtotal_mb               : {{ ansible_memtotal_mb }}
         ansible_nodename                  : {{ ansible_nodename }}
         ansible_os_family                 : {{ ansible_os_family }}
         ansible_pkg_mgr                   : {{ ansible_pkg_mgr }}
         ansible_processor_cores           : {{ ansible_processor_cores }}

   - name: Copy the make yaml file to local
     fetch:
       src: "/tmp/system.yml"
       dest: "{{ __parameter_dir__ }}/{{ inventory_hostname }}/"
       flat: yes


| From :menuselection:`Ansible-Legacy --> Playbook files`, register the above Playbook.

.. figure:: /images/learn/quickstart/collection/Playbook素材集.png
   :width: 1200px
   :alt: Playbook registration

.. list-table:: Registering Ansible Playbook information
  :widths: 10 15
  :header-rows: 1

  * - Playbook material name
    - Playbook material
  * - :kbd:`system_collection`
    - :file:`system_collection.yml`

Linking a Movement and an Ansible Playbook
------------------------------------------

| From :menuselection:`Ansible-Legacy --> Movement playbook link`, link the Movement and the Ansible Playbook.
| This scenario uses system_collection.yml.

.. figure:: /images/learn/quickstart/collection/Movement-Playbook紐付.png
   :width: 1200px
   :alt: Movement-Playbook link

.. list-table:: Registering Movement-Playbook link information
  :widths: 10 10 10
  :header-rows: 1

  * - Movement name
    - Playbook material
    - Include order
  * - :kbd:`Collect System Information`
    - :kbd:`system_collection`
    - :kbd:`1`

Linking Parameter Sheet Items and Ansible Playbook Variables
------------------------------------------------------------

| In system_collection.yml, put the work target host whose system information you want to collect into :kbd:`VAR_hostname`.

| From :menuselection:`Ansible-Legacy --> Substitution Value Auto-Registration Settings`, link the parameter sheet items and the Ansible Playbook variables.

.. figure:: /images/learn/quickstart/collection/代入値自動登録設定.png
   :width: 1200px
   :alt: Substitution value auto-registration settings

.. list-table:: Setting values for the group substitution value auto-registration settings
  :widths: 40 10 10 20 20 10
  :header-rows: 2

  * - Parameter sheet(From)
    -
    - Registration method
    - Movement name
    - IaC variable(To)
    -
  * - Menu group:Menu:Item
    - Substitution order
    -
    -
    - Movement name:Variable name
    - Substitution order
  * - :kbd:`For Substitution Value Auto-Registration:For Host Association:Parameter/hostname`
    - :kbd:`No input`
    - :kbd:`Value type`
    - :kbd:`Collect System Information`
    - :kbd:`Collect System Information:VAR_hostname`
    - :kbd:`No input`

Collected item value list
-------------------------

| The collect function does not work unless the work execution result (source file) is linked to the parameter sheet items in Collected item value list.

| From :menuselection:`Ansible Common --> Collected item value list`, register the link information between the source file and the parameter sheet items.

.. figure:: /images/learn/quickstart/collection/収集項目値管理.gif
   :width: 1200px
   :alt: Collection item value management

.. list-table:: Setting values for the collection item value management
  :widths: 10 10 10 20
  :header-rows: 2

  * - Collected items(FROM)
    -
    -
    - Parameter sheet(TO)
  * - Parse format
    - PREFIX (file name)
    - Variable name
    - Menu group:Item
  * - :kbd:`YAML`
    - :kbd:`system`
    - :kbd:`ansible_architecture`
    - :kbd:`Input:System Information:Parameter/ansible_architecture`
  * - :kbd:`YAML`
    - :kbd:`system`
    - :kbd:`ansible_bios_version`
    - :kbd:`Input:System Information:Parameter/ansible_bios_version`
  * - :kbd:`YAML`
    - :kbd:`system`
    - :kbd:`ansible_default_ipv4__address`
    - :kbd:`Input:System Information:Parameter/ansible_default_ipv4/address`
  * - :kbd:`YAML`
    - :kbd:`system`
    - :kbd:`ansible_default_ipv4__interface`
    - :kbd:`Input:System Information:Parameter/ansible_default_ipv4/interface`
  * - :kbd:`YAML`
    - :kbd:`system`
    - :kbd:`ansible_default_ipv4__network`
    - :kbd:`Input:System Information:Parameter/ansible_default_ipv4/network`
  * - :kbd:`YAML`
    - :kbd:`system`
    - :kbd:`ansible_distribution`
    - :kbd:`Input:System Information:Parameter/ansible_distribution`
  * - :kbd:`YAML`
    - :kbd:`system`
    - :kbd:`ansible_distribution_file_path`
    - :kbd:`Input:System Information:Parameter/ansible_distribution_file_path`
  * - :kbd:`YAML`
    - :kbd:`system`
    - :kbd:`ansible_distribution_file_variety`
    - :kbd:`Input:System Information:Parameter/ansible_distribution_file_variety`
  * - :kbd:`YAML`
    - :kbd:`system`
    - :kbd:`ansible_distribution_major_version`
    - :kbd:`Input:System Information:Parameter/ansible_distribution_major_version`
  * - :kbd:`YAML`
    - :kbd:`system`
    - :kbd:`ansible_distribution_release`
    - :kbd:`Input:System Information:Parameter/ansible_distribution_release`
  * - :kbd:`YAML`
    - :kbd:`system`
    - :kbd:`ansible_distribution_version`
    - :kbd:`Input:System Information:Parameter/ansible_distribution_version`
  * - :kbd:`YAML`
    - :kbd:`system`
    - :kbd:`ansible_machine`
    - :kbd:`Input:System Information:Parameter/ansible_machine`
  * - :kbd:`YAML`
    - :kbd:`system`
    - :kbd:`ansible_memtotal_mb`
    - :kbd:`Input:System Information:Parameter/ansible_memtotal_mb`
  * - :kbd:`YAML`
    - :kbd:`system`
    - :kbd:`ansible_nodename`
    - :kbd:`Input:System Information:Parameter/ansible_nodename`
  * - :kbd:`YAML`
    - :kbd:`system`
    - :kbd:`ansible_os_family`
    - :kbd:`Input:System Information:Parameter/ansible_os_family`
  * - :kbd:`YAML`
    - :kbd:`system`
    - :kbd:`ansible_pkg_mgr`
    - :kbd:`Input:System Information:Parameter/ansible_pkg_mgr`
  * - :kbd:`YAML`
    - :kbd:`system`
    - :kbd:`ansible_processor_cores`
    - :kbd:`Input:System Information:Parameter/ansible_processor_cores`

| Because there are many entries to register, we recommend registering them with bulk file registration (Excel).

Registering Work Targets
------------------------

| Register the target devices on which the work is performed.

Registering a Device
--------------------

| Register the server that is the work target in the device list.

| From :menuselection:`Ansible Common --> Device List`, register the connection information of the server that is the work target.

.. figure:: /images/learn/quickstart/collection/機器一覧登録設定.gif
   :width: 1200px
   :alt: Device list registration

.. list-table:: Setting values for the device list
   :widths: 10 10 15 10 10 10
   :header-rows: 3

   * - HW device type
     - Hostname
     - IP address
     - Login password
     - ssh key credentials
     - Ansible Dedicated information
   * -
     -
     -
     - User
     - SSH private key file
     - Legacy/Role Dedicated information
   * -
     -
     -
     -
     -
     - Authentication method
   * - :kbd:`SV`
     - :kbd:`server01`
     - :kbd:`192.168.0.1 * Set an appropriate IP address`
     - :kbd:`Connection user name`
     - :kbd:`(Private key file)`
     - :kbd:`Key authentication (no passphrase)`

.. tip::
   | This scenario runs with key authentication, but you can also run it with password authentication.
   | Change the authentication method as appropriate according to how you log in to the target server.

Performing the System Information Collection Work
-------------------------------------------------

| First, briefly organize information such as when, on which device, what, and how.

.. list-table:: Work policy
   :widths: 10 10
   :header-rows: 0

   * - Work execution date and time
     - 2024/04/01 12:00:00
   * - Work target
     - server01 (RHEL8)
   * - Work content
     - Collect data before the work


Registering the Work Overview
-----------------------------

| In operation registration, you define the overview of the work to be performed.
| Fill in the operation information based on the work policy decided earlier.

| From :menuselection:`Basic Console --> Operation List`, register the work execution date and time and the work name.

.. figure:: /images/learn/quickstart/collection/作業前オペレーション登録.png
   :width: 1200px
   :alt: Operation registration

.. list-table:: Operation registration details
   :widths: 10 10
   :header-rows: 1

   * - Operation name
     - Scheduled date for execution
   * - :kbd:`Pre-work Data Collection`
     - :kbd:`2024/04/01 12:00:00`

.. tip::
   | In this scenario, any date and time is fine for the work execution date and time. However, if the work date has been decided, we recommend that you set the exact scheduled date and time of the work.
   | For work that is repeated, such as periodic work, where the work date is not fixed, you can register the current date and time.

Setting Parameters
------------------

| Register the work target host and the operation in the parameter sheet you created.

| From :menuselection:`Input --> For Hostname Association`, register the work target host, the operation, and the parameter.

.. figure:: /images/learn/quickstart/collection/作業前パラメータ入力.png
   :width: 1200px
   :alt: Registering parameters before the work

.. list-table:: Setting values for the system information before the work
  :widths: 5 15 5
  :header-rows: 2

  * - Hostname
    - Operation
    - Parameter
  * -
    - Operation name
    - hostname
  * - :kbd:`server01`
    - :kbd:`2024/04/01 12:00:00_Pre-work Data Collection`
    - :kbd:`server01`

Executing the Work
------------------

1. Execute the work

   | From :menuselection:`Ansible-Legacy --> Execution`, select the :kbd:`Collect System Information` Movement and click :guilabel:`Execute`.
   | Next, in :menuselection:`Execution Settings`, select :kbd:`Pre-work Data Collection` for the operation and click :guilabel:`Execute`.

   | The :menuselection:`Check Operation Status` screen opens. After the execution completes, confirm that the status is "Completed".

.. figure:: /images/learn/quickstart/collection/変更前収集作業実行.png
   :width: 1200px
   :alt: Executing the work

2. Post-execution check

   | From :menuselection:`Input --> System Information`, check the entered parameter information.
   | Check that the System Information parameters created in the parameter sheet definition/creation have been entered without any problems.
   | You will need to enter the execution date and time in the comparison work later, so check the execution date in :menuselection:`Basic Console --> Operation List`.

Changing the Hostname
=====================

| Next, let's change part of the system information that was just collected.
| This time, let's make a simple change to the hostname (ansible_nodename). For how to change the hostname, refer to the :doc:`Quick Start <../quickstart/index>` and change it to any hostname. In this scenario, the system hostname is changed to admin_user, and the subsequent work is carried out with it.

Collecting System Information After the Work
============================================

| Now let's collect the system information after the hostname change (after the work).
| Because the hostname differs from before the work, create a new operation and create parameters linked to the new operation.

Registering the Work Overview (Practice)
----------------------------------------

| From :menuselection:`Basic Console --> Operation List`, register the work execution date and time and the work name.

.. figure:: /images/learn/quickstart/collection/作業後オペレーション登録.png
   :width: 1200px
   :alt: Operation registration

.. list-table:: Operation registration details
   :widths: 15 10
   :header-rows: 1

   * - Operation name
     - Scheduled date for execution
   * - :kbd:`Post-work Data Collection`
     - :kbd:`2024/05/01 12:00:00`

Setting Parameters (Practice)
-----------------------------

| From :menuselection:`Input --> For Hostname Association`, register the work target host, the operation, and the parameter.

.. figure:: /images/learn/quickstart/collection/作業後パラメータ入力.png
   :width: 1200px
   :alt: Registering parameters after the work

.. list-table:: Setting values for the system information after the work
  :widths: 5 15 5
  :header-rows: 2

  * - Hostname
    - Operation
    - Parameter
  * -
    - Operation name
    - hostname
  * - :kbd:`admin_user`
    - :kbd:`2024/05/01 12:00:00_Post-work Data Collection`
    - :kbd:`admin_user`

Executing the Work (Practice)
-----------------------------

1. Execute the work

   | From :menuselection:`Ansible-Legacy --> Execution`, select the :kbd:`Collect System Information` Movement and click :guilabel:`Execute`.
   | Next, in :menuselection:`Execution Settings`, select :kbd:`Post-work Data Collection` for the operation and click :guilabel:`Execute`.

   | The :menuselection:`Check Operation Status` screen opens. After the execution completes, confirm that the status is "Completed".

.. figure:: /images/learn/quickstart/collection/変更後収集作業実行.png
   :width: 1200px
   :alt: Executing the work

2. Post-execution check

   | From :menuselection:`Input --> System Information`, check the entered parameter information.
   | Check that the System Information parameters created in the parameter sheet definition/creation have been entered without any problems.
   | If the system information was collected successfully, two sets of parameters, before and after the hostname change, have been entered.
   | You will need to enter the execution date and time in the comparison work later, so check the execution date in :menuselection:`Basic Console --> Operation List`.

Comparing System Information
============================

| Next, let's use the compare function to compare the data collected before and after the hostname change and see what differences appear in the results.

Compare list
------------

| To compare parameters, first configure the comparison settings.
| From :menuselection:`Compare --> Compare list`, select the parameters to be compared.

.. figure:: /images/learn/quickstart/collection/比較設定.png
   :width: 1200px
   :alt: Comparison settings

.. list-table:: Compare list
  :widths: 5 10 10 5 5
  :header-rows: 1

  * - Comparison name
    - Target parameter sheet 1
    - Target parameter sheet 2
    - Detailed settings flag
    - Remarks
  * - :kbd:`System Information Differences`
    - :kbd:`System Information`
    - :kbd:`System Information`
    - :kbd:`False`
    -

| Setting the detailed settings flag makes it possible to configure the detailed comparison settings.
| If you want to check only specific parameters, set the detailed settings flag to True so that only those parameters are compared.

Running the Comparison
----------------------

| Now let's run the compare function.
| From :menuselection:`Compare --> Compare execute`, select the parameters to be compared.

   | From :menuselection:`Compare execute --> Select Comparison Settings`, select the :kbd:`System Information Differences` comparison settings, and then select :guilabel:`Target Host` to choose the target host.
   | Next, enter or select the execution date and time of each parameter sheet to be compared. For the execution date and time, check the Last run date in :menuselection:`Input --> System Information`.
   | Finally, click :menuselection:`Compare execute`.

   | The comparison result is then displayed on the right side of the screen. Check the hostname (ansible_nodename) field that you changed earlier. You should be able to see the difference between the parameters collected before the change and those collected after the change.

.. figure:: /images/learn/quickstart/collection/比較実行.png
   :width: 1200px
   :alt: Comparison settings 1

.. figure:: /images/learn/quickstart/collection/比較実行2.png
   :width: 1200px
   :alt: Comparison settings 2

.. list-table:: Running the comparison
  :widths: 10 10 10 10
  :header-rows: 1

  * - Select comparison settings
    - Select host
    - Reference date/time 1
    - Reference date/time 2
  * - :kbd:`System Information Differences`
    - :kbd:`admin_user`
    - :kbd:`* Example: 2024/08/23 15:24:09`
    - :kbd:`* Example: 2024/08/23 15:31:39`

.. tip::
   | Enter the actual last updated date and time as the reference date and time.

Summary
=======

| In this scenario, you learned the collect and compare functions through a scenario of collecting data before and after changing system information and comparing the collected data.
| By using the collect function, you can collect the system information of the target server, and by using the compare function, you can compare the setting values of the items created in a parameter sheet.
| By using the compare function effectively, you can easily manage the setting values of parameter sheet items.
| For more detailed information, see :doc:`../../../manuals/index`.
