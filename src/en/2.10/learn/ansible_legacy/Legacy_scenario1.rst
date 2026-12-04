===================
Hostname Management
===================

| In this scenario, as a simple example, you will learn the basic operations of Exastro IT Automation using hostname configuration as the subject.


Parameter Design
================

| Design the format of the system configuration information.

| You do not need to manage all information in the system as parameters. Add or review items as appropriate when management becomes necessary.

.. _quickstart_server_information_parmeter_ansible_legacy:

Creating a Parameter Sheet
--------------------------

| In :menuselection:`Parameter sheet create`, you manage the parameter sheets used to register the setting values (parameters) used during work.

| Create a parameter sheet for managing hostnames.
| From :menuselection:`Parameter sheet create --> Parameter sheet definition and creation`, create a parameter sheet named "Server Basic Information" to manage hostnames.

.. figure:: /images/learn/quickstart/Legacy_scenario1/パラメータシート作成定義.png
   :width: 1200px
   :alt: Parameter sheet creation

.. list-table:: Setting values for the items of the parameter sheet creation (Server Basic Information)
   :widths: 10 10
   :header-rows: 1

   * - Setting item
     - Item 1 setting value
   * - Item name
     - :kbd:`Hostname`
   * - Item name (for REST API)
     - :kbd:`hostname`
   * - Input method
     - :kbd:`String (single line)`
   * - Maximum bytes
     - :kbd:`64`
   * - Regular expression
     -
   * - Default value
     -
   * - Required
     - ✓
   * - Uniqued
     -
   * - Description
     -
   * - Remarks
     -

.. list-table:: Setting values for the parameter sheet creation information of the parameter sheet creation (Server Basic Information)
   :widths: 5 10
   :header-rows: 1

   * - Setting item
     - Setting value
   * - Item No.
     - (Auto-filled)
   * - Parameter sheet name
     - :kbd:`Server Basic Information`
   * - Parameter sheet name (REST)
     - :kbd:`server_information`
   * - Creation target
     - :kbd:`Parameter Sheet(Host/Operation)`
   * - Display order
     - :kbd:`1`
   * - Use bundle
     - Do not check "Use" (disabled)
   * - Last update date/time
     - (Auto-filled)
   * - Last updated by
     - (Auto-filled)

Registering Work Procedures
===========================

| To register work procedures, define a Movement (job), which is the unit of work handled by Exastro IT Automation.
| Associate an Ansible Playbook with the defined Movement, and then associate the variables in the Ansible Playbook with the items of the parameter sheet registered in :ref:`quickstart_server_information_parmeter_ansible_legacy`.


Setting Work Items
------------------

| In Exastro IT Automation, work is managed in units called Movements. A Movement corresponds to a work item in a work procedure document.
| Movements are used to associate IaC (Infrastructure as Code) such as Ansible Playbooks, and to associate variables in the IaC with the setting values of parameter sheets.

| From :menuselection:`Ansible-Legacy --> Movement List`, register a Movement for hostname configuration.

.. figure:: /images/learn/quickstart/Legacy_scenario1/Movement登録.png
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
   * - :kbd:`Set hostname`
     - :kbd:`IP`
     - :kbd:`* See Header section`

.. code-block:: bash
   :caption: Header section

   - hosts: all
     remote_user: "{{ __loginuser__ }}"
     gather_facts: no
     become: yes

Registering an Ansible Playbook
-------------------------------

| Register the Ansible Playbook. An Ansible Playbook corresponds to the commands described in an operation procedure document.
| Ansible-Legacy mode assumes that you use Playbooks you have created yourself.
| An advantage of using Ansible-Legacy mode is that you can freely define procedures by creating Playbooks suited to your own purposes.
| However, to use Ansible-Legacy mode you need to create the Playbooks yourself, so knowledge of Playbook creation is required.

| In this scenario, the following Playbook is used. Copy the content below and create hostname.yml in yml format.

.. code-block:: bash
   :caption: hostname.yml

   - name: Set a hostname
     ansible.builtin.hostname:
       name: "{{ hostname }}"

| From :menuselection:`Ansible-Legacy --> Playbook files`, register the above Playbook.

.. figure:: /images/learn/quickstart/Legacy_scenario1/Playbook素材集.png
   :width: 1200px
   :alt: Playbook registration

.. list-table:: Registering Ansible Playbook information
  :widths: 10 10
  :header-rows: 1

  * - Playbook material name
    - Playbook material
  * - :kbd:`hostname`
    - :file:`hostname.yml`

Associating the Movement with the Ansible Playbook
--------------------------------------------------

| From :menuselection:`Ansible-Legacy --> Movement playbook link`, associate the Movement with the Ansible Playbook.
| In this scenario, hostname.yml is used.

.. figure:: /images/learn/quickstart/Legacy_scenario1/Movement-Playbook紐付.png
   :width: 1200px
   :alt: Movement-Playbook association

.. list-table:: Registering Movement-Playbook association information
  :widths: 10 10 10
  :header-rows: 1

  * - Movement name
    - Playbook material
    - Include order
  * - :kbd:`Set hostname`
    - :kbd:`hostname.yml`
    - :kbd:`1`

Associating Parameter Sheet Items with Ansible Playbook Variables
-----------------------------------------------------------------

| In hostname.yml, you can set the hostname of the target server by assigning a hostname to the variable :kbd:`hostname`.

| From :menuselection:`Ansible-Legacy --> Substitution value auto-registration setting`, configure the setting that assigns the parameter entered in the hostname item of the Server Basic Information parameter sheet to :kbd:`hostname` in the Ansible Playbook.

.. figure:: /images/learn/quickstart/Legacy_scenario1/代入値自動登録.png
   :width: 1200px
   :alt: Auto-assignment registration settings

.. list-table:: Setting values for the auto-assignment registration settings
  :widths: 40 10 20 20
  :header-rows: 2

  * - Parameter sheet(From)
    - Registration method
    - Movement name
    - IaC variable(To)
  * - Menu group:Menu:Item
    -
    -
    - Movement name:Variable name
  * - :kbd:`Substitution value:Server Basic Information:Hostname`
    - :kbd:`Value type`
    - :kbd:`Set hostname`
    - :kbd:`Set hostname:hostname`

Registering Work Targets
========================

| Register the target devices on which the work is performed.

Registering Devices
-------------------

| Register the server that is the work target in the device list.

| From :menuselection:`Ansible Common --> Device List`, register the connection information of the server that is the work target.

.. figure:: /images/learn/quickstart/Legacy_scenario1/機器一覧登録設定.gif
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
   | In this scenario, execution uses key authentication, but password authentication can also be used.
   | Change the authentication method as appropriate according to how you log in to the target server.

Changing the Hostname (First Time)
==================================

Creating the Operation Outline (First Time)
-------------------------------------------

| Before thinking about specific parameter settings and work procedures, start by drawing up a work plan.
| First, briefly organize information such as when, on which device, what, and how you will do it.

.. list-table:: Work policy
   :widths: 10 10
   :header-rows: 0

   * - Work date and time
     - 2024/04/01 12:00:00
   * - Work target
     - Target server (RHEL8)
   * - Work content
     - Change the hostname

Registering the Operation Outline (First Time)
----------------------------------------------

| Operation registration defines the outline of the work to be performed. Create one operation for each task. Do not reuse operations.
| Fill in the operation information based on the work policy decided earlier.

| From :menuselection:`Basic Console --> Operation List`, register the work date and time and the work name.

.. figure:: /images/learn/quickstart/Legacy_scenario1/オペレーション登録.png
   :width: 1200px
   :alt: Operation registration

.. list-table:: Operation registration content
   :widths: 15 10
   :header-rows: 1

   * - Operation name
     - Scheduled date for execution
   * - :kbd:`RHEL8 hostname change`
     - :kbd:`2024/04/01 12:00:00`

.. tip::
   | In this scenario, any date and time is fine for the work date and time. However, if the work date is determined, it is recommended to set the exact scheduled date and time of the work.
   | For work that is repeated, such as periodic work, where the work date is not fixed, there is no problem registering the current date and time.

Setting Parameters (First Time)
-------------------------------

| In the parameter sheet, register the parameters you want to set for each device.
| For the operation, select :kbd:`RHEL8 hostname change`, which was created in the operation outline registration. By selecting the operation, the target server and the parameters are associated with the operation.
| In this scenario, the hostname :kbd:`server01` is set on the target server.

| From :menuselection:`Input --> Server Basic Information`, register the parameters for the host.

.. figure:: /images/learn/quickstart/Legacy_scenario1/パラメータ登録.png
   :width: 1200px
   :alt: Parameter registration

.. list-table:: Setting values for the Server Basic Information parameters
  :widths: 5 20 5
  :header-rows: 2

  * - Hostname
    - Operation
    - Parameter
  * -
    - Operation name
    - Hostname
  * - :kbd:`server01`
    - :kbd:`2024/04/01 12:00:00_RHEL8 hostname change`
    - :kbd:`server01`

Executing the Operation (First Time)
------------------------------------

1. Pre-check

   | First, check the current state of the server.
   | Log in to the target server via SSH and check the current hostname.

   .. code-block:: bash
      :caption: Command

      # Get the hostname
      hostnamectl status --static

   .. code-block:: bash
      :caption: Execution result

      # The result differs depending on the environment
      localhost

2. Execute the operation

   | From :menuselection:`Ansible-Legacy --> Task Execution`, select the :kbd:`Set hostname` Movement and click :guilabel:` Task Execution`.
   | Next, in :menuselection:`Task Execution Settings`, select :kbd:`RHEL8 hostname change` for the operation and click :guilabel:`Confirm Selection`.
   | Finally, check the execution details and click :guilabel:`Task Execution`.

   | The :menuselection:`Check operation status` screen opens. After execution is completed, confirm that the status is "Completed".

.. figure:: /images/learn/quickstart/Legacy_scenario1/作業実行.gif
   :width: 1200px
   :alt: Task execution

3. Post-check

   | Log in to the target server via SSH again and confirm that the hostname has been changed.

   .. code-block:: bash
      :caption: Command

      # Get the hostname
      hostnamectl status --static

   .. code-block:: bash
      :caption: Execution result

      server01


Updating the Hostname (Second Time)
===================================

Creating the Operation Outline (Second Time)
--------------------------------------------

| Before thinking about specific parameter settings and work procedures, start by drawing up a work plan.
| First, briefly organize information such as when, on which device, what, and how you will do it.

.. list-table:: Work policy
   :widths: 10 10
   :header-rows: 0

   * - Work date and time
     - 2024/05/01 12:00:00
   * - Work target
     - Target server (RHEL8)
   * - Work content
     - Update the hostname

Registering the Operation Outline (Second Time)
-----------------------------------------------

| Operation registration defines the outline of the work to be performed. Create one operation for each task. Do not reuse operations.
| Fill in the operation information based on the work policy decided earlier.

.. figure:: /images/learn/quickstart/Legacy_scenario1/更新用オペレーション登録.png
   :width: 1200px
   :alt: Operation registration

.. list-table:: Operation registration content
   :widths: 15 10
   :header-rows: 1

   * - Operation name
     - Scheduled date for execution
   * - :kbd:`RHEL8 hostname update`
     - :kbd:`2024/05/01 12:00:00`

.. tip::
   | In this scenario, any date and time is fine for the work date and time. However, if the work date is determined, it is recommended to set the exact scheduled date and time of the work.
   | For work that is repeated, such as periodic work, where the work date is not fixed, there is no problem registering the current date and time.


Setting Parameters (Second Time)
--------------------------------

| In this scenario, the hostname :kbd:`server01` was set as a parameter value.
| However, hostnames are also managed in :menuselection:`Device List`, so hostname management is duplicated.

| In Exastro IT Automation, device information can be obtained with :ref:`ansible_common_ita_original_variable`, and the hostname of the login target can be obtained by using the variable :kbd:`__inventory_hostname__`, which makes centralized management of parameters possible.

| From :menuselection:`Input --> Server Basic Information`, try registering the hostname registered in the device list by using the ITA original variable.

.. figure:: /images/learn/quickstart/Legacy_scenario1/更新用パラメータ設定.png
   :width: 1200px
   :alt: Parameter settings

.. list-table:: Setting values for the Server Basic Information parameters
  :widths: 5 10 5
  :header-rows: 2

  * - Hostname
    - Operation
    - Parameter
  * -
    - Operation name
    - Hostname
  * - :kbd:`server01`
    - :kbd:`2024/05/01 12:00:00_RHEL8 hostname update`
    - :kbd:`"{{ __inventory_hostname__ }}"`


Updating Device Information
---------------------------

| Change the hostname of the target server to db01.

| From :menuselection:`Ansible Common --> Device List`, update the hostname of the target server to db01.

.. figure:: /images/learn/quickstart/Legacy_scenario1/機器一覧ホスト名変更.gif
   :width: 1200px
   :alt: Parameter registration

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
     - :kbd:`db01`
     - :kbd:`192.168.0.1 * Set an appropriate IP address`
     - :kbd:`Connection user name`
     - :kbd:`(Private key file)`
     - :kbd:`Key authentication (no passphrase)`


Executing the Operation (Second Time)
-------------------------------------

1. Execute the operation

   | From :menuselection:`Ansible-Legacy --> Task Execution`, select the :kbd:`Set hostname` Movement and click :guilabel:` Task Execution`.
   | Next, in :menuselection:`Task Execution Settings`, select :kbd:`RHEL8 hostname update` for the operation and click :guilabel:`Confirm Selection`.
   | Finally, check the execution details and click :guilabel:`Task Execution`.

   | The :menuselection:`Check operation status` screen opens. After execution is completed, confirm that the status is "Completed".

.. figure:: /images/learn/quickstart/Legacy_scenario1/更新作業実行.gif
   :width: 1200px
   :alt: Task execution

2. Post-check

   | Log in to the server via SSH again and confirm that the hostname has been changed.

   .. code-block:: bash
      :caption: Command

      # Get the hostname
      hostnamectl status --static

   .. code-block:: bash
      :caption: Execution result

      db01

| From now on, you can update the hostname simply by changing the hostname in :menuselection:`Ansible Common --> Device List` and executing the operation.


Summary
=======

| Through the scenario of setting a hostname on an RHEL8 server, you learned the basic operations of Exastro IT Automation.
| You also learned about improving work efficiency through repeated work, which is the greatest benefit of automation with Exastro IT Automation.
| In the :doc:`next scenario <../ansible_legacy/Legacy_scenario2>`, we introduce a more practical way of managing parameter sheets.
