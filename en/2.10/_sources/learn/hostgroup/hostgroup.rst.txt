========================
Host Group
========================

| In this scenario, you will learn the basic operations of Exastro IT Automation using OS configuration as a simple example.
| For details, see :doc:`../../../manuals/host_group/host_group`.

Parameter Design
================

| The parameter sheets used in this scenario have three setting items: "Time zone settings", "Server parameters", and "Hostname settings".
| The point to consider here is:

- How to set "UTC" and "JST" corresponding to the time zone names created for the time zone settings.

.. _hostgroup_create_datasheet:

Creating a Data Sheet
---------------------

| Entering parameters manually when registering them increases the likelihood of work errors caused by typos and the like.
| By creating choices for a parameter, you can prevent such input errors.

| First, create a data sheet of :kbd:`Timezone` (time zone name) and the :kbd:`UTC` and :kbd:`JST` values to be set for the time zone, which are required for configuring the time zone.
| Specifically, create a data sheet and enter into it the parameters to be registered as time zones.

| Create the data sheet.

| From :menuselection:`Parameter sheet create --> Parameter sheet definition and creation`, register the data sheet.

.. figure:: /images/learn/quickstart/hostgroup/データシート作成.png
   :width: 1200px
   :alt: Creating a data sheet

.. list-table:: Setting values for the data sheet items
   :widths: 10 10 10 10
   :header-rows: 1

   * - Setting item
     - Item 1 setting value
     - Item 2 setting value
     - Item 3 setting value
   * - Item name
     - :kbd:`Time Zone`
     - :kbd:`UTC`
     - :kbd:`JST`
   * - Item name (for REST API)
     - :kbd:`Timezone`
     - :kbd:`UTC`
     - :kbd:`JST`
   * - Input method
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
   * - Maximum bytes
     - :kbd:`64`
     - :kbd:`32`
     - :kbd:`32`
   * - Regular expression
     -
     -
     -
   * - Default value
     -
     -
     -
   * - Required
     - ✓
     -
     -
   * - Uniqued
     - ✓
     -
     -
   * - Description
     -
     -
     -
   * - Remarks
     -
     -
     -

.. list-table:: Setting values for the data sheet creation information
   :widths: 5 10
   :header-rows: 1

   * - Item name
     - Setting value
   * - Item No.
     - (Automatically entered)
   * - Parameter sheet name
     - :kbd:`Time Zone List`
   * - Parameter sheet name (REST)
     - :kbd:`Timezone_list`
   * - Target to create
     - :kbd:`Data sheet`
   * - Display order
     - :kbd:`99999`
   * - Last update date/time
     - (Automatically entered)
   * - Last updated by
     - (Automatically entered)

Registering Data Sheet Data
---------------------------

| Set the parameters to be displayed in the parameter list.
| From :menuselection:`Input --> Time Zone List`, register the time zone names and UTC and JST values.

.. figure:: /images/learn/quickstart/hostgroup/データシート入力.png
   :width: 1200px
   :alt: Entering the data sheet setting values

.. list-table:: Setting values for the time zone list
   :widths: 10 5 5 5
   :header-rows: 2

   * - Parameter
     -
     -
     - Remarks
   * - Time zone
     - UTC
     - JST
     -
   * - :kbd:`Asia/Tokyo`
     - :kbd:`+9`
     - :kbd:`0`
     -
   * - :kbd:`America/New_York`
     - :kbd:`-4`
     - :kbd:`-13`
     -

Creating a Parameter Sheet
--------------------------

| When configuring the OS of servers, you may want to apply a single task to multiple hosts.
| This scenario introduces how to run a task on multiple hosts at once by using a function called host groups.

| From :menuselection:`Parameter sheet create --> Parameter sheet definition and creation`, register the parameter sheets "Server Parameters" and "For Hostname Change".
| First, create the parameter sheet "Server Parameters". By setting the :menuselection:`Input method` of item 1 to :kbd:`Pull-down selection`, you can refer to the data sheet registered in :ref:`hostgroup_create_datasheet`.

.. figure:: /images/learn/quickstart/hostgroup/サーバ用パラメータパラメータシート項目設定.png
   :width: 1200px
   :alt: Server Parameters parameter sheet creation information settings

.. list-table:: Parameter item settings
   :widths: 5 10 5
   :header-rows: 1

   * - Setting item
     - Item 1 setting value
     - Item 2 setting value
   * - Item name
     - :kbd:`Time Zone`
     - :kbd:`Nameserver_ip`
   * - Item name (for REST API)
     - :kbd:`Timezone`
     - :kbd:`VAR_nameserver_ip`
   * - Input method
     - :kbd:`Pull-down selection`
     - :kbd:`String (single line)`
   * - Maximum bytes
     - (No item)
     - :kbd:`64`
   * - Regular expression
     - (No item)
     -
   * - Selection item
     - :kbd:`Input:Time Zone List:Parameter/Time Zone`
     - (No item)
   * - Reference item
     - :kbd:`UTC, JST`
     - (No item)
   * - Default value
     -
     -
   * - Required
     -
     -
   * - Uniqued
     -
     -
   * - Description
     -
     -
   * - Remarks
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
     - :kbd:`Server Parameters`
   * - Parameter sheet name (REST)
     - :kbd:`server_parameter`
   * - Target to create
     - :kbd:`Parameter Sheet(Host/Operation)`
   * - Display order
     - :kbd:`1`
   * - Use host group
     - Check "Use" (enabled)
   * - Last update date/time
     - (Automatically entered)
   * - Last updated by
     - (Automatically entered)

| Next, create the parameter sheet "For Hostname Change".

.. figure:: /images/learn/quickstart/hostgroup/ホスト名変更用パラメータシート項目設定.png
   :width: 1200px
   :alt: For Hostname Change parameter sheet creation information settings

.. list-table:: Parameter item settings
   :widths: 10 10
   :header-rows: 1

   * - Setting item
     - Item 1 setting value
   * - Item name
     - :kbd:`Hostname`
   * - Item name (for REST API)
     - :kbd:`VAR_hostname`
   * - Input method
     - :kbd:`String (single line)`
   * - Maximum bytes
     - :kbd:`64`
   * - Regular expression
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

.. list-table:: Setting values for the parameter sheet creation information
   :widths: 5 10
   :header-rows: 1

   * - Item name
     - Setting value
   * - Item No.
     - (Automatically entered)
   * - Parameter sheet name
     - :kbd:`For Hostname Change`
   * - Parameter sheet name (REST)
     - :kbd:`Hostname_change`
   * - Target to create
     - :kbd:`Parameter Sheet(Host/Operation)`
   * - Display order
     - :kbd:`2`
   * - Use host group
     - Do not check "Use" (disabled)
   * - Last update date/time
     - (Automatically entered)
   * - Last updated by
     - (Automatically entered)

Registering Work Procedures
===========================

| To register work procedures, define a job (Movement), which is the unit of work.
| Link an Ansible Playbook to the defined Movement, and then link the variables in the Ansible Playbook to the items of the parameter sheet.

Registering a Movement
----------------------

| From :menuselection:`Ansible-Legacy --> Movement List`, register Movements for the basic settings.

.. figure:: /images/learn/quickstart/hostgroup/Movement登録設定.png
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
   * - :kbd:`set_timezone`
     - :kbd:`IP`
     - :kbd:`* See the header section`
   * - :kbd:`add_nameserver`
     - :kbd:`IP`
     - :kbd:`* See the header section`
   * - :kbd:`set_hostname`
     - :kbd:`IP`
     - :kbd:`* See the header section`

.. code-block:: bash
   :caption: Header section

   - hosts: all
     remote_user: "{{ __loginuser__ }}"
     gather_facts: no
     become: yes

Registering an Ansible Playbook
-------------------------------

| This scenario uses three Playbooks: "set_timezone.yml", "add_nameserver.yml", and "set_hostname.yml".
| Copy the following and create each Playbook in yml format.

.. code-block:: bash
  :caption: set_timezone.yml

  - name: Set Timezone
    timezone:
      name: "{{ VAR_locale_timezone }}"

.. code-block:: bash
  :caption: add_nameserver.yml

  - name: Add Nameserver
    lineinfile:
      dest: /etc/resolv.conf
      line: nameserver {{ VAR_nameserver_ip }}

.. code-block:: bash
  :caption: set_hostname.yml

  - name: Set a hostname
    ansible.builtin.hostname:
      name: "{{ VAR_hostname }}"

| From :menuselection:`Ansible-Legacy --> Playbook files`, register the above Playbooks.

.. figure:: /images/learn/quickstart/hostgroup/Ansible-Playbook登録設定.png
   :width: 1200px
   :alt: Ansible Playbook registration

.. list-table:: Registering Ansible Playbook information
  :widths: 10 10
  :header-rows: 1

  * - Playbook material name
    - Playbook material
  * - :kbd:`set_timezone`
    - :file:`set_timezone.yml`
  * - :kbd:`add_nameserver`
    - :file:`add_nameserver.yml`
  * - :kbd:`set_hostname`
    - :file:`set_hostname.yml`

Linking Movements and Ansible Playbooks
---------------------------------------

| From :menuselection:`Ansible-Legacy --> Movement playbook link`, link the Movements and the Ansible Playbooks.

.. figure:: /images/learn/quickstart/hostgroup/MovementとPlaybook紐付け設定.png
   :width: 1200px
   :alt: Linking Movements and Playbooks

.. list-table:: Registering Movement-Playbook link information
  :widths: 10 10 10
  :header-rows: 1

  * - Movement name
    - Playbook material
    - Include order
  * - :kbd:`set_timezone`
    - :kbd:`set_timezone`
    - :kbd:`1`
  * - :kbd:`add_nameserver`
    - :kbd:`add_nameserver`
    - :kbd:`1`
  * - :kbd:`set_hostname`
    - :kbd:`set_hostname`
    - :kbd:`1`

Substitution Value Auto-Registration Settings
---------------------------------------------

| From :menuselection:`Ansible-Legacy --> Substitution Value Auto-Registration Settings`, link the created parameter sheets and the variables in the Ansible Playbooks.

.. figure:: /images/learn/quickstart/hostgroup/代入値自動登録.png
  :width: 1200px
  :alt: Substitution value auto-registration settings

.. list-table:: Setting values for the substitution value auto-registration settings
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
  * - :kbd:`For Substitution Value Auto-Registration:Server Parameters:Parameter/Time Zone`
    -
    - :kbd:`Value type`
    - :kbd:`set_timezone`
    - :kbd:`set_timezone:VAR_locale_timezone`
    -
  * - :kbd:`For Substitution Value Auto-Registration:Server Parameters:Parameter/Nameserver_ip`
    -
    - :kbd:`Value type`
    - :kbd:`add_nameserver`
    - :kbd:`add_nameserver:VAR_nameserver_ip`
    -
  * - :kbd:`For Substitution Value Auto-Registration:For Hostname Change:Parameter/Hostname`
    -
    - :kbd:`Value type`
    - :kbd:`set_hostname`
    - :kbd:`set_hostname:VAR_hostname`
    -

Creating a Job Flow
===================

| Conductor is a mechanism for executing multiple Movements as a single series of work.
| By using Conductor, you can not only execute multiple Movements together, but also incorporate complex logic, such as branching subsequent processing depending on the execution result of a Movement or pausing for user confirmation.
| From :menuselection:`Conductor --> Conductor class edit/execute`, define a job flow named "Server Basic Settings".

.. figure:: /images/learn/quickstart/hostgroup/ジョブフローの作成登録.gif
   :width: 1200px
   :alt: Creating a job flow

| 1. In the upper right pane, under :menuselection:`Conductor information --> Name`, enter :kbd:`Server Basic Settings`.
| 2. In the lower right pane, there are the three Movements you created: :kbd:`set_timezone`, :kbd:`add_nameserver`, and :kbd:`set_hostname`. Drag and drop them to the center of the screen.
| 3. Connect the nodes as follows.

.. list-table:: Connections between nodes
   :widths: 10 10
   :header-rows: 1

   * - OUT
     - IN
   * - :kbd:`Start`
     - :kbd:`set_timezone`
   * - :kbd:`set_timezone`
     - :kbd:`add_nameserver`
   * - :kbd:`add_nameserver`
     - :kbd:`set_hostname`
   * - :kbd:`set_hostname`
     - :kbd:`End`

| 4. Click :guilabel:`Register` at the top of the screen.

.. _hostgroup_create_Equipment_list:

Registering Work Targets
========================

| Register the target devices on which the work is performed.

Registering Devices
-------------------

| In this scenario, a total of four servers are registered. Perform the following registration for all four servers.

| From :menuselection:`Ansible Common --> Device List`, register the connection information of the servers that are the work targets.

.. figure:: /images/learn/quickstart/hostgroup/機器一覧登録設定.gif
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
     - :kbd:`dbA`
     - :kbd:`192.168.0.1 * Set an appropriate IP address`
     - :kbd:`Connection user name`
     - :kbd:`(Private key file)`
     - :kbd:`Key authentication (no passphrase)`
   * - :kbd:`SV`
     - :kbd:`dbB`
     - :kbd:`192.168.0.1 * Set an appropriate IP address`
     - :kbd:`Connection user name`
     - :kbd:`(Private key file)`
     - :kbd:`Key authentication (no passphrase)`
   * - :kbd:`SV`
     - :kbd:`webA`
     - :kbd:`192.168.0.1 * Set an appropriate IP address`
     - :kbd:`Connection user name`
     - :kbd:`(Private key file)`
     - :kbd:`Key authentication (no passphrase)`
   * - :kbd:`SV`
     - :kbd:`webB`
     - :kbd:`192.168.0.1 * Set an appropriate IP address`
     - :kbd:`Connection user name`
     - :kbd:`(Private key file)`
     - :kbd:`Key authentication (no passphrase)`

.. tip::
   | This scenario runs with key authentication, but you can also run it with password authentication.
   | Change the authentication method as appropriate according to how you log in to the target server.

Registering an Operation
========================

Creating a Work Overview
------------------------

| Before thinking about specific parameter settings or work procedures, start by drawing up a work plan.
| First, briefly organize information such as when, on which device, what, and how.

.. list-table:: Work policy
   :widths: 10 10
   :header-rows: 0

   * - Work execution date and time
     - 2024/04/01 12:00:00
   * - Work target
     - Work target servers (RHEL8)
   * - Work content
     - Basic settings for all servers

Registering the Work Overview
-----------------------------

| In operation registration, you define the overview of the work to be performed. Create one operation for each piece of work. Do not reuse operations.
| Fill in the operation information based on the work policy decided earlier.


| From :menuselection:`Basic Console --> Operation List`, register the work execution date and time and the work name.

.. figure:: /images/learn/quickstart/hostgroup/オペレーション登録.png
   :width: 1200px
   :alt: Operation registration

.. list-table:: Operation registration details
   :widths: 10 10
   :header-rows: 1

   * - Operation name
     - Scheduled date for execution
   * - :kbd:`Basic Settings for All Servers`
     - :kbd:`2024/04/01 12:00:00`

.. tip::
   | In this scenario, any date and time is fine for the work execution date and time. However, if the work date has been decided, we recommend that you set the exact scheduled date and time of the work.
   | For work that is repeated, such as periodic work, where the work date is not fixed, you can register the current date and time.

.. _hostgroup_create_hostgroup:

Host Group Settings
===================

Defining Host Groups
--------------------

| First, define host groups in order to register the hosts registered in :ref:`hostgroup_create_Equipment_list`.
| From :menuselection:`HostGroup management --> HostGroup management`, create the host groups to which the hosts belong.

.. figure:: /images/learn/quickstart/hostgroup/ホストグループ登録.png
   :width: 1200px
   :alt: Host group registration

.. list-table:: Host group registration details
   :widths: 10 10
   :header-rows: 1

   * - Hostgroup name
     - Priority
   * - :kbd:`All_SV`
     - :kbd:`1`
   * - :kbd:`db_SV`
     - :kbd:`2`
   * - :kbd:`web_SV`
     - :kbd:`3`

Defining Host Group Parent-Child Relationships
----------------------------------------------

| Next, define the parent-child relationships between the host groups you just created.
| From :menuselection:`HostGroup management --> HostGroup parent_child link list`, link the parent-child relationships between the host groups.

.. figure:: /images/learn/quickstart/hostgroup/ホストグループ親子関係.png
   :width: 1200px
   :alt: Host group parent-child relationships

.. list-table:: Host group parent-child relationship links
   :widths: 10 10
   :header-rows: 1

   * - HostGroup Parent
     - HostGroup Child
   * - :kbd:`All_SV`
     - :kbd:`db_SV`
   * - :kbd:`All_SV`
     - :kbd:`web_SV`

Registering Hosts to Host Groups
--------------------------------

| Next, link the work target hosts to the host groups you created.
| From :menuselection:`HostGroup management --> Host link list`, link the work target hosts to the host groups you created.

.. figure:: /images/learn/quickstart/hostgroup/ホストグループ作業対象ホスト登録.png
   :width: 1200px
   :alt: Work target host registration

.. list-table:: Work target host registration
   :widths: 10 10 10
   :header-rows: 1

   * - Hostgroup name
     - Operation
     - Hostname
   * - :kbd:`db_SV`
     - :kbd:`Basic Settings for All Servers`
     - :kbd:`dbA`
   * - :kbd:`db_SV`
     - :kbd:`Basic Settings for All Servers`
     - :kbd:`dbB`
   * - :kbd:`web_SV`
     - :kbd:`Basic Settings for All Servers`
     - :kbd:`webA`

Executing the Work (1st Time)
=============================

Setting Parameters
------------------

| Register parameters in the parameter sheets you created in order to execute the work.
| From :menuselection:`Input --> Server Parameters`, register the parameters.

.. figure:: /images/learn/quickstart/hostgroup/サーバ用パラメータパラメータ入力.png
   :width: 1200px
   :alt: Entering Server Parameters

.. list-table:: Setting values for the Server Parameters
  :widths: 5 15 10 10
  :header-rows: 2

  * - Hostname
    - Operation
    - Parameter
    -
  * -
    - Operation name
    - Time Zone
    - Nameserver_ip
  * - :kbd:`[HG]All_SV`
    - :kbd:`2024/04/01 12:00:00_Basic Settings for All Servers`
    - :kbd:`Asia/Tokyo`
    - :kbd:`192.168.0.1`
  * - :kbd:`[HG]db_SV`
    - :kbd:`2024/04/01 12:00:00_Basic Settings for All Servers`
    - :kbd:`Asia/Tokyo`
    - :kbd:`192.168.0.1`
  * - :kbd:`[HG]web_SV`
    - :kbd:`2024/04/01 12:00:00_Basic Settings for All Servers`
    - :kbd:`Asia/Tokyo`
    - :kbd:`192.168.0.2`

| Next, from :menuselection:`Input --> For Hostname Change`, register the parameters.

.. figure:: /images/learn/quickstart/hostgroup/ホスト名変更用パラメータ入力.png
   :width: 1200px
   :alt: Entering For Hostname Change parameters

.. list-table:: Setting values for the For Hostname Change parameters
  :widths: 5 20 10
  :header-rows: 2

  * - Hostname
    - Operation
    - Parameter
  * -
    - Operation name
    - Hostname
  * - :kbd:`dbA`
    - :kbd:`2024/04/01 12:00:00_Basic Settings for All Servers`
    - :kbd:`dbA`
  * - :kbd:`dbB`
    - :kbd:`2024/04/01 12:00:00_Basic Settings for All Servers`
    - :kbd:`dbB`
  * - :kbd:`webA`
    - :kbd:`2024/04/01 12:00:00_Basic Settings for All Servers`
    - :kbd:`webA`

Executing the Work
------------------

#. Checking the substitution value auto-registration data

   | From :menuselection:`For Substitution Value Auto-Registration --> Server Parameters`, confirm that the registered values have been correctly specified by the "host group decomposition function".

.. figure:: /images/learn/quickstart/hostgroup/作業実行1回目事前確認_サーバ用パラメータ.gif
   :width: 1200px
   :alt: Pre-execution check for the 1st execution

.. list-table:: Checking Server Parameters in the substitution value auto-registration data
  :widths: 5 15 10 10 10
  :header-rows: 2

  * - Hostname
    - Operation
    - Parameter
    -
    - Last updated by
  * -
    - Operation name
    - Time Zone
    - Nameserver_ip
    -
  * - :kbd:`dbA`
    - :kbd:`2024/04/01 12:00:00_Basic Settings for All Servers`
    - :kbd:`Asia/Tokyo`
    - :kbd:`192.168.0.1`
    - :kbd:`Host group decomposition function`
  * - :kbd:`dbB`
    - :kbd:`2024/04/01 12:00:00_Basic Settings for All Servers`
    - :kbd:`Asia/Tokyo`
    - :kbd:`192.168.0.1`
    - :kbd:`Host group decomposition function`
  * - :kbd:`webA`
    - :kbd:`2024/04/01 12:00:00_Basic Settings for All Servers`
    - :kbd:`Asia/Tokyo`
    - :kbd:`192.168.0.2`
    - :kbd:`Host group decomposition function`

#. Preliminary check

   | Check the current state of each server.
   | Log in to the work target server via SSH and check the current hostname.

   .. code-block:: bash
      :caption: Command

      # Get the hostname
      hostnamectl status --static

   .. code-block:: bash
      :caption: Execution result

      # The result differs depending on the environment
      localhost

   | Check the resolv.conf file.

   .. code-block:: bash
      :caption: Command

      # Check the resolv.conf file
      cat /etc/resolv.conf

   .. code-block:: bash
      :caption: Execution result

      # Confirm that there is no information to be registered

#. Execute the work

   | From :menuselection:`Conductor --> Conductor class edit/execute`, click :guilabel:`Select`.
   | Select the :kbd:`Server Basic Settings` Conductor and click :guilabel:`Confirm Selection`.
   | Next, in :guilabel:`Execute` at the top of the screen, select :kbd:`Basic Settings for All Servers` for the operation and click :guilabel:`Execute`.

   | The :menuselection:`Conductor confirmation` screen opens. After the execution completes, confirm that the status of all Movements is "Done".

.. figure:: /images/learn/quickstart/hostgroup/作業実行1回目操作.gif
  :width: 1200px
  :alt: Conductor execution (1st time)

#. Post-execution check

   | Log in to the server via SSH again and check the following.

   | Check the hostname.

   .. code-block:: bash
      :caption: Command

      # Get the hostname
      hostnamectl status --static

   .. code-block:: bash
      :caption: Execution result

      # Differs depending on the work target server.
      dbA
      dbB
      webA

   | Check the resolv.conf file. Confirm that the data entered in the parameters has been registered.

   .. code-block:: bash
      :caption: Command

      # Check the resolv.conf file
      cat /etc/resolv.conf

   .. code-block:: bash
      :caption: Execution result

      # Differs depending on the work target server.
      nameserver 192.168.0.1
      nameserver 192.168.0.1
      nameserver 192.168.0.2

Registering an Additional Operation
===================================

Creating a Work Overview (Additional Operation)
-----------------------------------------------

| Before thinking about specific parameter settings or work procedures, start by drawing up a work plan.
| First, briefly organize information such as when, on which device, what, and how.

.. list-table:: Work policy
   :widths: 10 10
   :header-rows: 0

   * - Work execution date and time
     - 2024/04/02 12:00:00
   * - Work target
     - Work target servers (RHEL8)
   * - Work content
     - Basic settings for additional servers

Registering the Work Overview (Additional Operation)
----------------------------------------------------

| In operation registration, you define the overview of the work to be performed. Create one operation for each piece of work. Do not reuse operations.
| Fill in the operation information based on the work policy decided earlier.

| From :menuselection:`Basic Console --> Operation List`, register the work execution date and time and the work name.

.. figure:: /images/learn/quickstart/hostgroup/追加オペレーション登録.png
   :width: 1200px
   :alt: Additional operation registration

.. list-table:: Additional operation registration details
   :widths: 10 10
   :header-rows: 1

   * - Operation name
     - Scheduled date for execution
   * - :kbd:`Basic Settings for Additional Servers`
     - :kbd:`2024/04/02 12:00:00`

.. tip::
   | In this scenario, any date and time is fine for the work execution date and time. However, if the work date has been decided, we recommend that you set the exact scheduled date and time of the work.
   | For work that is repeated, such as periodic work, where the work date is not fixed, you can register the current date and time.

Additional Host Group Settings
==============================

Defining Additional Host Groups
-------------------------------

| This time, the data registered in :ref:`hostgroup_create_hostgroup` is used, so no definition is required.

Defining Parent-Child Relationships for Additional Host Groups
--------------------------------------------------------------

| This time, the data registered in :ref:`hostgroup_create_hostgroup` is used, so no definition is required.

Registering Hosts to Additional Host Groups
-------------------------------------------

| Next, link the work target host to the host group created in :ref:`hostgroup_create_hostgroup`.
| From :menuselection:`HostGroup management --> Host link list`, additionally link the work target host to the existing host group.
| When you link a work target host to a host group, select the operation you created additionally. Then, when you execute the work by selecting that operation, the work is executed only on the hosts linked to that operation, even within the same host group.

.. figure:: /images/learn/quickstart/hostgroup/ホストグループ作業対象ホスト追加登録.png
   :width: 1200px
   :alt: Additional work target host registration

.. list-table:: Additional work target host registration
   :widths: 10 10 10
   :header-rows: 1

   * - Hostgroup name
     - Operation
     - Hostname
   * - :kbd:`web_SV`
     - :kbd:`Basic Settings for Additional Servers`
     - :kbd:`webB`

Executing the Work (2nd Time)
=============================

Setting Parameters (2nd Time)
-----------------------------

| Register parameters in the parameter sheets you created in order to execute the work on the added host.
| From :menuselection:`Input --> Server Parameters`, register the parameters.

.. figure:: /images/learn/quickstart/hostgroup/追加用サーバ用パラメータパラメータ入力.png
   :width: 1200px
   :alt: Entering Server Parameters for the additional servers

.. list-table:: Setting values for the Server Parameters for the additional servers
  :widths: 5 15 10 10
  :header-rows: 2

  * - Hostname
    - Operation
    - Parameter
    -
  * -
    - Operation name
    - Timezone
    - Nameserver_ip
  * - :kbd:`[HG]web_SV`
    - :kbd:`2024/04/02 12:00:00_Basic Settings for Additional Servers`
    - :kbd:`Asia/Tokyo`
    - :kbd:`192.168.0.2`

| Next, from :menuselection:`Input --> For Hostname Change`, register the parameters.

.. figure:: /images/learn/quickstart/hostgroup/追加用ホスト名変更用パラメータ入力.png
   :width: 1200px
   :alt: Entering For Hostname Change parameters

.. list-table:: Setting values for the For Hostname Change parameters
  :widths: 5 20 10
  :header-rows: 2

  * - Hostname
    - Operation
    - Parameter
  * -
    - Operation name
    - Hostname
  * - :kbd:`webB`
    - :kbd:`2024/04/02 12:00:00_Basic Settings for Additional Servers`
    - :kbd:`webB`

Executing the Work (2nd Time)
-----------------------------

#. Checking the substitution value auto-registration data

   | From :menuselection:`For Substitution Value Auto-Registration --> the parameter sheet you created`, confirm that the additionally registered values have been correctly specified by the "host group decomposition function".

.. figure:: /images/learn/quickstart/hostgroup/作業実行2回目事前確認_サーバ用パラメータ.gif
   :width: 1200px
   :alt: Pre-execution check for the 2nd execution

.. list-table:: Checking Server Parameters for the additional servers in the substitution value auto-registration data
  :widths: 5 20 10 10 10
  :header-rows: 2

  * - Hostname
    - Operation
    - Parameter
    -
    - Last updated by
  * -
    - Operation name
    - Time Zone
    - Nameserver_ip
    -
  * - :kbd:`webB`
    - :kbd:`2024/04/02 12:00:00_Basic Settings for Additional Servers`
    - :kbd:`Asia/Tokyo`
    - :kbd:`192.168.0.2`
    - :kbd:`Host group decomposition function`

#. Preliminary check

   | Check the current state of each server.
   | Log in to the work target server via SSH and check the current hostname.

   .. code-block:: bash
      :caption: Command

      # Get the hostname
      hostnamectl status --static

   .. code-block:: bash
      :caption: Execution result

      # The result differs depending on the environment
      localhost

   | Check the resolv.conf file.

   .. code-block:: bash
      :caption: Command

      # Check the resolv.conf file
      cat /etc/resolv.conf

   .. code-block:: bash
      :caption: Execution result

      # Confirm that there is no information to be registered

#. Execute the work

   | From :menuselection:`Conductor --> Conductor class edit/execute`, click :guilabel:`Select`.
   | Select the :kbd:`Server Basic Settings` Conductor and click :guilabel:`Confirm Selection`.
   | Next, in :guilabel:`Execute` at the top of the screen, select :kbd:`Basic Settings for Additional Servers` for the operation and click :guilabel:`Execute`.

   | The :menuselection:`Conductor confirmation` screen opens. After the execution completes, confirm that the status of all Movements is "Done".

   .. figure:: /images/learn/quickstart/hostgroup/作業実行2回目操作.gif
      :width: 1200px
      :alt: Conductor execution (2nd time)

#. Post-execution check

   | Log in to the server via SSH again and check the following.

   | Check the hostname.

   .. code-block:: bash
      :caption: Command

      # Get the hostname
      hostnamectl status --static

   .. code-block:: bash
      :caption: Execution result

      # Differs depending on the work target server.
      webB

   | Check the resolv.conf file. Confirm that the data entered in the parameters has been registered.

   .. code-block:: bash
      :caption: Command

      # Check the resolv.conf file
      cat /etc/resolv.conf

   .. code-block:: bash
      :caption: Execution result

      # Confirm that the data has been registered.
      nameserver 192.168.0.2

Summary
=======

| In this scenario, you used the host group function to execute work on multiple hosts at the same time.
| By using the host group function, you can enter different parameter values for each host group even when executing the work at the same time.
| In this way, even hosts that belong to the same host group can be narrowed down as work targets by changing the linked operation.
| For details, see :doc:`../../../manuals/host_group/host_group`.
