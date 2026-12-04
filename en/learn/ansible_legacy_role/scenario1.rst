===================
Hostname Management
===================

| In this scenario, you will learn the basic operations of Exastro IT Automation using a simple example: configuring a hostname.


Parameter Design
================

| Design the format of the system configuration information.

| You do not need to manage all the information in the system as parameters. Add or review items as appropriate when the need to manage them arises.

.. _quickstart_server_information_parmeter_ansible_legacy_role:

Creating a Parameter Sheet
--------------------------

| In :menuselection:`Parameter sheet create`, you manage the parameter sheets used to register the setting values (parameters) used during work.

| Create a parameter sheet for managing hostnames.
| From :menuselection:`Parameter sheet create --> Parameter sheet definition and creation`, create a parameter sheet named "Server Basic Information" to manage hostnames.

.. figure:: ../../../../images/learn/quickstart/scenario1/パラメータシート作成.png
   :width: 1200px
   :alt: Creating a parameter sheet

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
     - (Automatically entered)
   * - Menu name
     - :kbd:`Server Basic Information`
   * - Menu name (REST)
     - :kbd:`server_information`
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


Registering Work Procedures
===========================

| To register work procedures, define a Movement (job), which is the unit of work handled by Exastro IT Automation.
| Link an Ansible Role package to the defined Movement, and then link the variables in the Ansible Role package to the items of the parameter sheet registered in :ref:`quickstart_server_information_parmeter_ansible_legacy_role`.


Configuring Work Items
----------------------

| In Exastro IT Automation, work is managed in units called Movements, which correspond to work items in a work procedure document.
| A Movement is used to link IaC (Infrastructure as Code) such as an Ansible Playbook, and to link variables in the IaC to the setting values of parameter sheets.

| From :menuselection:`Ansible-LegacyRole --> Movement List`, register a Movement for configuring the hostname.

.. figure:: ../../../../images/learn/quickstart/scenario1/Movement登録設定.png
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
   * - :kbd:`Hostname Settings`
     - :kbd:`IP`
     - :kbd:`* See the header section`

.. code-block:: bash
   :caption: Header section

   - hosts: all
     remote_user: "{{ __loginuser__ }}"
     gather_facts: no
     become: yes

Registering an Ansible Role
---------------------------

| Register an Ansible Role. An Ansible Role corresponds to the commands described in an operations procedure document.
| You can create an Ansible Role manually, but Ansible-LegacyRole mode assumes that you use an Ansible Role that has already been created.
| In this scenario, the `Exastro Playbook Collection <https://github.com/exastro-suite/playbook-collection-docs/blob/master/ansible_role_packages/README.md>`_ is used.

| `Click here to download the OS-RHEL8 Ansible Role package. <https://github.com/exastro-playbook-collection/OS-RHEL8/releases/download/v23.03/OS-RHEL8.zip>`_

| From :menuselection:`Ansible-LegacyRole --> Role package list`, register the downloaded `OS-RHEL8.zip <https://github.com/exastro-playbook-collection/OS-RHEL8/releases/download/v23.03/OS-RHEL8.zip>`_.

.. figure:: ../../../../images/learn/quickstart/scenario1/ロールパッケージ管理.gif
   :width: 1200px
   :alt: Role package management

.. list-table:: Registering Ansible Role package information
  :widths: 10 20
  :header-rows: 1

  * - Role package name
    - Role package file (ZIP format)
  * - :kbd:`OS-RHEL8`
    - :file:`OS-RHEL8.zip`

Linking a Movement and an Ansible Role
--------------------------------------

| From :menuselection:`Ansible-LegacyRole --> Movement role link`, link the Movement and the Ansible Role package.
| In this scenario, the `Ansible Role package for hostname management <https://github.com/exastro-playbook-collection/OS-RHEL8/tree/master/RH_hostname/OS_build>`_ is used.

.. figure:: ../../../../images/learn/quickstart/scenario1/Movement-ロール紐付け.png
   :width: 1200px
   :alt: Movement-Role link

.. list-table:: Registering Movement-Role link information
  :widths: 10 30 10
  :header-rows: 1

  * - Movement name
    - Role package name:Role name
    - Include order
  * - :kbd:`Hostname Settings`
    - :kbd:`OS-RHEL8:OS-RHEL8/RH_hostname/OS_build`
    - :kbd:`1`

Linking Parameter Sheet Items and Ansible Role Variables
--------------------------------------------------------

| In the OS-RHEL8 Ansible Role package, you can set the hostname of the target server by assigning the hostname to the variable :kbd:`VAR_RH_hostname`.

| From :menuselection:`Ansible-LegacyRole --> Substitution Value Auto-Registration Settings`, configure the setting that assigns the parameter entered in the hostname item of the Server Basic Information parameter sheet to :kbd:`VAR_RH_hostname` of the Ansible Role package.

.. figure:: ../../../../images/learn/quickstart/scenario1/代入値自動登録設定.gif
   :width: 1200px
   :alt: Substitution value auto-registration settings

.. list-table:: Setting values for the substitution value auto-registration settings
  :widths: 40 10 20 20 30
  :header-rows: 2

  * - Parameter sheet(From)
    - Registration method
    - Movement name
    - IaC variable(To)
    -
  * - Menu group:Menu:Item
    -
    -
    - Movement name:Variable name
    - Movement Name:Member variable name
  * - :kbd:`For Substitution Value Auto-Registration:Server Basic Information:Hostname`
    - :kbd:`Value type`
    - :kbd:`Hostname Settings`
    - :kbd:`Hostname Settings:VAR_RH_hostname`
    -

Registering Work Targets
========================

| Register the target devices on which the work is performed.

Registering a Device
--------------------

| Register the server that is the work target in the device list.

| From :menuselection:`Ansible Common --> Device List`, register the connection information of the server that is the work target.

.. figure:: ../../../../images/learn/quickstart/scenario1/機器一覧登録設定.gif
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


Performing the Hostname Change Work (1st Time)
==============================================

Creating a Work Overview (1st Time)
-----------------------------------

| Before thinking about specific parameter settings or work procedures, start by drawing up a work plan.
| First, briefly organize information such as when, on which device, what, and how.

.. list-table:: Work policy
   :widths: 15 10
   :header-rows: 0

   * - Work execution date and time
     - 2023/04/01 12:00:00
   * - Work target
     - server01 (RHEL8)
   * - Work content
     - Change the hostname

Registering the Work Overview (1st Time)
----------------------------------------

| In operation registration, you define the overview of the work to be performed. Create one operation for each piece of work. Do not reuse operations.
| Fill in the operation information based on the work policy decided earlier.

| From :menuselection:`Basic Console --> Operation List`, register the work execution date and time and the work name.

.. figure:: ../../../../images/learn/quickstart/scenario1/オペレーション登録.gif
   :width: 1200px
   :alt: Operation registration

.. list-table:: Operation registration details
   :widths: 15 10
   :header-rows: 1

   * - Operation name
     - Scheduled date for execution
   * - :kbd:`RHEL8 Hostname Change Work`
     - :kbd:`2023/04/01 12:00:00`

Setting Parameters (1st Time)
-----------------------------

| In a parameter sheet, you register the values you want to set for each device.
| In this scenario, the hostname :kbd:`server01` is set on the RHEL8 server.

| From :menuselection:`Input --> Server Basic Information`, register the parameters for the host.

.. figure:: ../../../../images/learn/quickstart/scenario1/パラメータ登録.gif
   :width: 1200px
   :alt: Parameter registration

.. list-table:: Setting values for the Server Basic Information parameter
  :widths: 5 20 5
  :header-rows: 2

  * - Hostname
    - Operation
    - Parameter
  * -
    - Operation name
    - Hostname
  * - server01
    - :kbd:`2023/04/01 12:00:00_RHEL8 Hostname Change Work`
    - :kbd:`server01`

Executing the Work (1st Time)
-----------------------------

#. Preliminary check

   | First, check the current state of the server.
   | Log in to the server via SSH and check the current hostname.

   .. code-block:: bash
      :caption: Command

      # Get the hostname
      hostnamectl status --static

   .. code-block:: bash
      :caption: Execution result

      # The result differs depending on the environment
      localhost

#. Execute the work

   | From :menuselection:`Ansible-LegacyRole --> Execution`, select the :kbd:`Hostname Settings` Movement and click :guilabel:`Execute`.
   | Next, in :menuselection:`Execution Settings`, select :kbd:`RHEL8 Hostname Change Work` for the operation and click :guilabel:`Confirm Selection`.
   | Finally, check the execution details and click :guilabel:`Execute`.

   | The :menuselection:`Check Operation Status` screen opens. After the execution completes, confirm that the status is "Completed".

.. figure:: ../../../../images/learn/quickstart/scenario1/作業実行.gif
   :width: 1200px
   :alt: Executing the work

#. Post-execution check

   | Log in to the server via SSH again and confirm that the hostname has been changed.

   .. code-block:: bash
      :caption: Command

      # Get the hostname
      hostnamectl status --static

   .. code-block:: bash
      :caption: Execution result

      server01


Performing the Hostname Change Work (2nd Time)
===============================================

Creating a Work Overview (2nd Time)
-----------------------------------

| Before thinking about specific parameter settings or work procedures, start by drawing up a work plan.
| First, briefly organize information such as when, on which device, what, and how.

.. list-table:: Work policy
   :widths: 15 10
   :header-rows: 0

   * - Work execution date and time
     - 2024/05/01 12:00:00
   * - Work target
     - server01 (RHEL8)
   * - Work content
     - Update the hostname

Registering the Work Overview (2nd Time)
----------------------------------------

| In operation registration, you define the overview of the work to be performed. Create one operation for each piece of work. Do not reuse operations.
| Fill in the operation information based on the work policy decided earlier.

| From :menuselection:`Basic Console --> Operation List`, register the work execution date and time and the work name.

.. figure:: /images/learn/quickstart/scenario1/更新用オペレーション登録.png
   :width: 1200px
   :alt: Operation registration

.. list-table:: Operation registration details
   :widths: 15 10
   :header-rows: 1

   * - Operation name
     - Scheduled date for execution
   * - :kbd:`RHEL8 Hostname Update Work`
     - :kbd:`2024/05/01 12:00:00`

.. tip::
   | In this scenario, any date and time is fine for the work execution date and time. However, if the work date has been decided, we recommend that you set the exact scheduled date and time of the work.
   | For work that is repeated, such as periodic work, where the work date is not fixed, you can register the current date and time.


Setting Parameters (2nd Time)
-----------------------------

| In this scenario, the hostname :kbd:`server01` was set as a parameter value.
| However, the hostname is also managed in the :menuselection:`Device List`, so the hostname is managed in two places.

| In Exastro IT Automation, device information can be obtained with :ref:`ansible_common_ita_original_variable`, and the hostname of the login destination can be obtained by using the variable :kbd:`__inventory_hostname__`, which makes it possible to manage parameters centrally.

| From :menuselection:`Input --> Server Basic Information`, let's register the hostname registered in the device list by using an ITA original variable.

.. figure:: ../../../../images/learn/quickstart/scenario1/更新用パラメータ設定.png
   :width: 1200px
   :alt: Parameter settings

.. list-table:: Setting values for the Server Basic Information parameter
  :widths: 5 10 5
  :header-rows: 2

  * - Hostname
    - Operation
    - Parameter
  * -
    - Operation name
    - Hostname
  * - :kbd:`server01`
    - :kbd:`2024/05/01 12:00:00_RHEL8 Hostname Update Work`
    - :kbd:`"{{ __inventory_hostname__ }}"`


Updating Device Information
---------------------------

| Change the hostname of the work target server server01 to db01.

| From :menuselection:`Ansible Common --> Device List`, update the hostname of the work target server01 to db01.

.. figure:: ../../../../images/learn/quickstart/scenario1/機器一覧変更.png
   :width: 1200px
   :alt: Parameter registration

.. list-table:: Setting values for the device list
   :widths: 10 10 20 10 10 20
   :header-rows: 3

   * - HW device type
     - Hostname
     - IP address
     - Login password
     -
     - Ansible Dedicated information
   * -
     -
     -
     - User
     - Password
     - Legacy/Role Dedicated information
   * -
     -
     -
     -
     -
     - Authentication method
   * - :kbd:`SV`
     - :kbd:`db01`
     - :kbd:`192.168.0.1` * Set an appropriate IP address
     - :kbd:`root`
     - (Password)
     - :kbd:`Password authentication`


Executing the Work (2nd Time)
-----------------------------

#. Execute the work

   | From :menuselection:`Ansible-LegacyRole --> Execution`, select the :kbd:`Hostname Settings` Movement and click :guilabel:`Execute`.
   | Next, in :menuselection:`Execution Settings`, select :kbd:`RHEL8 Hostname Update Work` for the operation and click :guilabel:`Confirm Selection`.
   | Finally, check the execution details and click :guilabel:`Execute`.

   | The :menuselection:`Check Operation Status` screen opens. After the execution completes, confirm that the status is "Completed".

.. figure:: ../../../../images/learn/quickstart/scenario1/作業実行.gif
   :width: 1200px
   :alt: Executing the work

#. Post-execution check

   | Log in to the server via SSH again and confirm that the hostname has been changed.

   .. code-block:: bash
      :caption: Command

      # Get the hostname
      hostnamectl status --static

   .. code-block:: bash
      :caption: Execution result

      db01

| From now on, you can update the hostname simply by changing the hostname in :menuselection:`Ansible Common --> Device List` and executing the work.


Summary
=======

| In this scenario, we introduced the basic operations and concepts of Exastro IT Automation through a scenario of configuring a hostname on an RHEL8 server.
| The :doc:`next scenario <scenario2>` introduces a more practical way to manage parameter sheets.
