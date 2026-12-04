===================
Package Management
===================

| In this scenario, you will learn more practical techniques for managing and operating parameter sheets through package management, such as installing and uninstalling packages.

.. tip:: Before starting this scenario, we recommend that you complete the :doc:`previous scenario <scenario1>`.


Parameter Design
================

| The parameter sheet used in this scenario has two setting items: "Package name" and "Desired installation state".
| The points to consider here are:

- How to manage the "desired installation state", which is either the "installed" state or the "not installed" state
- How to manage an indefinite number of packages

| Let's look at how to design the parameter sheet with a focus on these two points.

Creating Choices
----------------

| Entering parameters manually when registering them increases the likelihood of work errors caused by typos and the like.
| By creating choices for a parameter, you can prevent such input errors.

| First, create choices for the "desired installation state": :kbd:`present` (installed) and :kbd:`absent` (not installed).
| Specifically, create a data sheet and enter into it the parameters to be displayed as choices.

.. _quickstart_create_datasheet:

Creating a Data Sheet
^^^^^^^^^^^^^^^^^^^^^

| Create a data sheet.

| From :menuselection:`Parameter sheet create --> Parameter sheet definition and creation`, register the data sheet.

.. figure:: ../../../../images/learn/quickstart/scenario2/データシートの作成.gif
   :width: 1200px
   :alt: Creating a data sheet

.. list-table:: Setting values for the data sheet items
   :widths: 10 10
   :header-rows: 1

   * - Setting item
     - Item 1 setting value
   * - Item name
     - :kbd:`present-absent`
   * - Item name (for REST API)
     - :kbd:`present-absent`
   * - Input method
     - :kbd:`String (single line)`
   * - Maximum bytes
     - :kbd:`16`
   * - Regular expression
     -
   * - Default value
     -
   * - Required
     - ✓
   * - Uniqued
     - ✓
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
   * - Menu name
     - :kbd:`State`
   * - Menu name (REST)
     - :kbd:`state`
   * - Target to create
     - :kbd:`Data sheet`
   * - Display order
     - :kbd:`99999`
   * - Last update date/time
     - (Automatically entered)
   * - Last updated by
     - (Automatically entered)

Registering Choices
^^^^^^^^^^^^^^^^^^^

| Set the parameters to be displayed in the parameter list.
| From :menuselection:`Input --> State`, register the desired installation states of packages.

.. figure:: ../../../../images/learn/quickstart/scenario2/選択肢を登録.gif
   :width: 1200px
   :alt: Registering choices

.. list-table:: Setting values for State
   :widths: 10 10
   :header-rows: 2

   * - Parameter
     - Remarks
   * - present-absent
     -
   * - :kbd:`present`
     - Install
   * - :kbd:`absent`
     - Uninstall

Creating a Parameter Sheet
--------------------------

| When managing parameters for servers and network devices, there may be multiple parameters for a single setting item.
| For example, you may need to manage multiple values on a single device, such as IP addresses or users.
| If you manage such parameters in a table format, you need to add items to the table every time the number of IP addresses or users increases, so the format of the parameter sheet must be modified each time, which makes management cumbersome.

| Therefore, this scenario introduces how to manage multiple parameters by using a parameter sheet called a bundle.

| From :menuselection:`Parameter sheet create --> Parameter sheet definition and creation`, register the parameter sheet.
| By setting the :menuselection:`Input method` of item 1 to :kbd:`Pulldown selection`, you can refer to the data sheet registered in :ref:`quickstart_create_datasheet`.

.. figure:: ../../../../images/learn/quickstart/scenario2/パラメータ項目設定.gif
   :width: 1200px
   :alt: Parameter item settings

.. list-table:: Parameter item settings
   :widths: 10 10 10
   :header-rows: 1
   :class: filter-table

   * - Setting item
     - Item 1 setting value
     - Item 2 setting value
   * - Item name
     - :kbd:`Package Name`
     - :kbd:`State`
   * - Item name (for REST API)
     - :kbd:`package_name`
     - :kbd:`state`
   * - Input method
     - :kbd:`String (single line)`
     - :kbd:`Pulldown selection`
   * - Maximum bytes
     - :kbd:`64`
     - (No item)
   * - Regular expression
     -
     - (No item)
   * - Selection item
     - (No item)
     - :kbd:`Input:State:present-absent`
   * - Reference item
     - (No item)
     -

   * - Default value
     -
     -
   * - Required
     - ✓
     - ✓
   * - Uniqued
     -
     -
   * - Description
     -
     -
   * - Remarks
     -
     -

| By checking "Use" for :menuselection:`Use bundle` in the parameter sheet creation information, you can set multiple parameters for a single setting item.

.. figure:: ../../../../images/learn/quickstart/scenario2/パラメータシートの作成情報設定.png
   :width: 1200px
   :alt: Parameter sheet creation information settings

.. list-table:: Setting values for the parameter sheet creation information
   :widths: 5 10
   :header-rows: 1
   :class: filter-table

   * - Item name
     - Setting value
   * - Item No.
     - (Automatically entered)
   * - Menu name
     - :kbd:`Installed Packages`
   * - Menu name (REST)
     - :kbd:`packages`
   * - Target to create
     - :kbd:`Parameter Sheet(Host/Operation)`
   * - Display order
     - :kbd:`2`
   * - Use bundle
     - Check "Use" (enabled)
   * - Last update date/time
     - (Automatically entered)
   * - Last updated by
     - (Automatically entered)


Registering Work Procedures
===========================

| To register work procedures, define a job (Movement), which is the unit of work.
| Link an Ansible Role package to the defined Movement, and then link the variables in the Ansible Role package to the items of the parameter sheet.

Registering a Movement
----------------------

| From :menuselection:`Ansible-LegacyRole --> Movement List`, register a Movement for package management.

.. figure:: ../../../../images/learn/quickstart/scenario2/Movement一覧登録1.png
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
   * - :kbd:`Package Management`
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

| The role package to be used is the `Exastro Playbook Collection <https://github.com/exastro-suite/playbook-collection-docs/blob/master/ansible_role_packages/README.md>`_ registered in the :doc:`previous scenario <scenario1>`, so no work is required.

Linking a Movement and an Ansible Role
--------------------------------------

| From :menuselection:`Ansible-LegacyRole --> Movement role link`, link the Movement and the Ansible Role package.
| In this scenario, the `Ansible Role package for RPM management <https://github.com/exastro-playbook-collection/OS-RHEL8/tree/master/RH_rpm/OS_build>`_ is used.

.. figure:: ../../../../images/learn/quickstart/scenario2/MovementとRole紐づけ.png
   :width: 1200px
   :alt: Linking a Movement and a Role

.. list-table:: Registering Movement-Role link information
  :widths: 10 30 10
  :header-rows: 1

  * - Movement name
    - Role package name:Role name
    - Include order
  * - :kbd:`Package Management`
    - :kbd:`OS-RHEL8:OS-RHEL8/RH_rpm/OS_build`
    - :kbd:`1`

Nested variable list
------------------------

| In the case of a hostname, only one hostname can be assigned to a single server, so VAR_RH_hostname is defined to be handled as a simple variable.

.. code-block:: yaml
   :caption: Variable structure of VAR_RH_hostname

   # Only one value for VAR_RH_hostname
   VAR_RH_hostname: myhostname

| In the case of packages, on the other hand, it is common to manage multiple packages on a single server, so VAR_RH_rpm is defined to be handled as a multi-level variable that manages sets of multiple variables as an array.

.. code-block:: yaml
   :caption: Variable structure of VAR_RH_rpm (= multi-level variable)

   # For VAR_RH_rpm, a set of variables (action and pkg_name) repeats, and the number of sets is indefinite
   VAR_RH_rpm:
   - action: absent
     pkg_name: httpd
   - action: present
     pkg_name: vsftpd
   ...

| For a multi-level variable such as VAR_RH_rpm, the upper limit on the number of repetitions must be decided in advance.
| In this scenario, the number of packages to be managed is set to 10.

| From :menuselection:`Ansible-LegacyRole --> Nested variable list`, set the upper limit on the number of packages to be managed.

.. figure:: ../../../../images/learn/quickstart/scenario2/変数ネスト管理.gif
   :width: 1200px
   :alt: Variable nest management

.. list-table:: Registering variable nest information
   :widths: 10 10 20 10
   :header-rows: 1

   * - Movement name
     - Variable name
     - Member variable name (iteration)
     - Maximum iteration count
   * - Package Management
     - VAR_RH_rpm
     - 0
     - :kbd:`10`

Substitution Value Auto-Registration Settings
---------------------------------------------

| In the OS-RHEL8 Ansible Role package, you can configure the packages on the target server by assigning the package names and states to be managed to the variable :kbd:`VAR_RH_rpm`.

| From :menuselection:`Ansible-LegacyRole --> Substitution Value Auto-Registration Settings`, link the parameters entered in the Package Name and State items of the Installed Packages parameter sheet to the variables within :kbd:`VAR_RH_rpm` of the Ansible Role package.

.. figure:: ../../../../images/learn/quickstart/scenario2/代入値自動登録設定.png
   :width: 1200px
   :alt: Substitution value auto-registration settings

.. list-table:: Setting values for the substitution value auto-registration settings
  :widths: 40 10 10 20 20 30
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
    - Movement Name:Member variable name
  * - :kbd:`For Substitution Value Auto-Registration:Installed Packages:Package Name`
    - :kbd:`1`
    - :kbd:`Value type`
    - :kbd:`Package Management`
    - :kbd:`Package Management:VAR_RH_rpm`
    - :kbd:`Package Management:VAR_RH_rpm:[0].pkg_name`
  * - :kbd:`For Substitution Value Auto-Registration:Installed Packages:State`
    - :kbd:`1`
    - :kbd:`Value type`
    - :kbd:`Package Management`
    - :kbd:`Package Management:VAR_RH_rpm`
    - :kbd:`Package Management:VAR_RH_rpm:[0].action`
  * - :kbd:`For Substitution Value Auto-Registration:Installed Packages:Package Name`
    - :kbd:`2`
    - :kbd:`Value type`
    - :kbd:`Package Management`
    - :kbd:`Package Management:VAR_RH_rpm`
    - :kbd:`Package Management:VAR_RH_rpm:[1].pkg_name`
  * - :kbd:`For Substitution Value Auto-Registration:Installed Packages:State`
    - :kbd:`2`
    - :kbd:`Value type`
    - :kbd:`Package Management`
    - :kbd:`Package Management:VAR_RH_rpm`
    - :kbd:`Package Management:VAR_RH_rpm:[1].action`
  * - :kbd:`For Substitution Value Auto-Registration:Installed Packages:Package Name`
    - :kbd:`3`
    - :kbd:`Value type`
    - :kbd:`Package Management`
    - :kbd:`Package Management:VAR_RH_rpm`
    - :kbd:`Package Management:VAR_RH_rpm:[2].pkg_name`
  * - :kbd:`For Substitution Value Auto-Registration:Installed Packages:State`
    - :kbd:`3`
    - :kbd:`Value type`
    - :kbd:`Package Management`
    - :kbd:`Package Management:VAR_RH_rpm`
    - :kbd:`Package Management:VAR_RH_rpm:[2].action`
  * - :kbd:`For Substitution Value Auto-Registration:Installed Packages:Package Name`
    - :kbd:`4`
    - :kbd:`Value type`
    - :kbd:`Package Management`
    - :kbd:`Package Management:VAR_RH_rpm`
    - :kbd:`Package Management:VAR_RH_rpm:[3].pkg_name`
  * - :kbd:`For Substitution Value Auto-Registration:Installed Packages:State`
    - :kbd:`4`
    - :kbd:`Value type`
    - :kbd:`Package Management`
    - :kbd:`Package Management:VAR_RH_rpm`
    - :kbd:`Package Management:VAR_RH_rpm:[3].action`
  * - :kbd:`For Substitution Value Auto-Registration:Installed Packages:Package Name`
    - :kbd:`5`
    - :kbd:`Value type`
    - :kbd:`Package Management`
    - :kbd:`Package Management:VAR_RH_rpm`
    - :kbd:`Package Management:VAR_RH_rpm:[4].pkg_name`
  * - :kbd:`For Substitution Value Auto-Registration:Installed Packages:State`
    - :kbd:`5`
    - :kbd:`Value type`
    - :kbd:`Package Management`
    - :kbd:`Package Management:VAR_RH_rpm`
    - :kbd:`Package Management:VAR_RH_rpm:[4].action`
  * - :kbd:`For Substitution Value Auto-Registration:Installed Packages:Package Name`
    - :kbd:`6`
    - :kbd:`Value type`
    - :kbd:`Package Management`
    - :kbd:`Package Management:VAR_RH_rpm`
    - :kbd:`Package Management:VAR_RH_rpm:[5].pkg_name`
  * - :kbd:`For Substitution Value Auto-Registration:Installed Packages:State`
    - :kbd:`6`
    - :kbd:`Value type`
    - :kbd:`Package Management`
    - :kbd:`Package Management:VAR_RH_rpm`
    - :kbd:`Package Management:VAR_RH_rpm:[5].action`
  * - :kbd:`For Substitution Value Auto-Registration:Installed Packages:Package Name`
    - :kbd:`7`
    - :kbd:`Value type`
    - :kbd:`Package Management`
    - :kbd:`Package Management:VAR_RH_rpm`
    - :kbd:`Package Management:VAR_RH_rpm:[6].pkg_name`
  * - :kbd:`For Substitution Value Auto-Registration:Installed Packages:State`
    - :kbd:`7`
    - :kbd:`Value type`
    - :kbd:`Package Management`
    - :kbd:`Package Management:VAR_RH_rpm`
    - :kbd:`Package Management:VAR_RH_rpm:[6].action`
  * - :kbd:`For Substitution Value Auto-Registration:Installed Packages:Package Name`
    - :kbd:`8`
    - :kbd:`Value type`
    - :kbd:`Package Management`
    - :kbd:`Package Management:VAR_RH_rpm`
    - :kbd:`Package Management:VAR_RH_rpm:[7].pkg_name`
  * - :kbd:`For Substitution Value Auto-Registration:Installed Packages:State`
    - :kbd:`8`
    - :kbd:`Value type`
    - :kbd:`Package Management`
    - :kbd:`Package Management:VAR_RH_rpm`
    - :kbd:`Package Management:VAR_RH_rpm:[7].action`
  * - :kbd:`For Substitution Value Auto-Registration:Installed Packages:Package Name`
    - :kbd:`9`
    - :kbd:`Value type`
    - :kbd:`Package Management`
    - :kbd:`Package Management:VAR_RH_rpm`
    - :kbd:`Package Management:VAR_RH_rpm:[8].pkg_name`
  * - :kbd:`For Substitution Value Auto-Registration:Installed Packages:State`
    - :kbd:`9`
    - :kbd:`Value type`
    - :kbd:`Package Management`
    - :kbd:`Package Management:VAR_RH_rpm`
    - :kbd:`Package Management:VAR_RH_rpm:[8].action`
  * - :kbd:`For Substitution Value Auto-Registration:Installed Packages:Package Name`
    - :kbd:`10`
    - :kbd:`Value type`
    - :kbd:`Package Management`
    - :kbd:`Package Management:VAR_RH_rpm`
    - :kbd:`Package Management:VAR_RH_rpm:[9].pkg_name`
  * - :kbd:`For Substitution Value Auto-Registration:Installed Packages:State`
    - :kbd:`10`
    - :kbd:`Value type`
    - :kbd:`Package Management`
    - :kbd:`Package Management:VAR_RH_rpm`
    - :kbd:`Package Management:VAR_RH_rpm:[9].action`

| Entering setting values for this many items through the web screen would be quite laborious.
| When registering a large amount of data at once like this, it is appropriate to load the data from a file by using the bulk download and bulk file registration functions.
| From :menuselection:`Ansible-Legacy --> Substitution Value Auto-Registration Settings --> Download All and Bulk File Registration`, download the file for new registration. By editing the downloaded file and registering it with bulk file registration, you can easily configure the substitution value auto-registration settings.

.. figure:: ../../../../images/learn/quickstart/scenario2/代入値自動登録設定_一括登録.gif
   :width: 1200px
   :alt: Substitution value auto-registration settings (bulk registration)

Registering Work Targets
========================

| Register the target devices on which the work is performed.

Registering a Device
--------------------

| The work target server is db01, which was registered in the :doc:`previous scenario <scenario1>`, so no work is required.


Installing a Package (1st Time)
===============================

Creating a Work Overview (1st Time)
-----------------------------------

| As in the :doc:`previous scenario <scenario1>`, start by drawing up a work plan.

.. list-table:: Work policy
   :widths: 15 10
   :header-rows: 0

   * - Work execution date and time
     - 2023/04/02 12:00:00
   * - Work target
     - db01 (RHEL8)
   * - Work content
     - Install and uninstall packages

Registering the Work Overview (1st Time)
----------------------------------------

| From :menuselection:`Basic Console --> Operation List`, register the work execution date and time and the work name.

.. figure:: ../../../../images/learn/quickstart/scenario2/オペレーション登録.png
   :width: 1200px
   :alt: Operation registration

.. list-table:: Operation registration details
   :widths: 15 10
   :header-rows: 1

   * - Operation name
     - Scheduled date for execution
   * - :kbd:`RHEL8 Package Management`
     - :kbd:`2023/04/02 12:00:00`


Setting Parameters (1st Time)
-----------------------------

| In a parameter sheet, you register the values you want to set for each device.
| In this scenario, the package :kbd:`postgresql-server` is installed on the host db01 to build a DB server.

| From :menuselection:`Input --> Installed Packages`, register the parameters for the host.

.. figure:: ../../../../images/learn/quickstart/scenario2/パラメータ設定.gif
   :width: 1200px
   :alt: Parameter settings

.. list-table:: Setting values for the Installed Packages parameters
  :widths: 5 20 5 10 5
  :header-rows: 2

  * - Hostname
    - Operation
    - Substitution order
    - Parameter
    -
  * -
    - Operation name
    -
    - Package name
    - State
  * - db01
    - :kbd:`2023/04/02 12:00:00_RHEL8 Package Management`
    - :kbd:`1`
    - :kbd:`postgresql-server`
    - :kbd:`present`

Executing the Work (1st Time)
-----------------------------

1. Preliminary check

   | First, check the current state of the server.
   | Log in to the server via SSH and check the installation status of postgresql-server.

   .. code-block:: bash
      :caption: Command

      rpm -q postgresql-server

   .. code-block:: bash
      :caption: Execution result

      package postgresql-server is not installed

2. Execute the work

   | From :menuselection:`Ansible-LegacyRole --> Execution`, select the :kbd:`Package Management` Movement and click :guilabel:`Execute`.
   | Next, in :menuselection:`Execution Settings`, select :kbd:`RHEL8 Package Management` for the operation and click :guilabel:`Execute`.

   | The :menuselection:`Check Operation Status` screen opens. After the execution completes, confirm that the status is "Completed".

   .. figure:: ../../../../images/learn/quickstart/scenario2/作業実行.gif
      :width: 1200px
      :alt: Executing the work

3. Post-execution check

   | Log in to the server via SSH again, check the installation status of postgresql-server, and confirm that postgresql-server is installed.

   .. code-block:: bash
      :caption: Command

      rpm -q postgresql-server

   .. code-block:: bash
      :caption: Execution result

      # The version differs depending on the environment
      postgresql-server-10.23-1.module+el8.7.0+17280+3a452e1f.x86_64


Installing a Package (2nd Time)
===============================

Creating a Work Overview (2nd Time)
-----------------------------------

| As in the :doc:`previous scenario <scenario1>`, start by drawing up a work plan.

.. list-table:: Work policy
   :widths: 15 10
   :header-rows: 0

   * - Work execution date and time
     - 2024/05/02 12:00:00
   * - Work target
     - db01 (RHEL8)
   * - Work content
     - Change to a different DB package

Registering the Work Overview (2nd Time)
----------------------------------------

| From :menuselection:`Basic Console --> Operation List`, register the work execution date and time and the work name.

.. figure:: ../../../../images/learn/quickstart/scenario2/変更用オペレーション登録.png
   :width: 1200px
   :alt: Operation registration

.. list-table:: Operation registration details
   :widths: 15 10
   :header-rows: 1

   * - Operation name
     - Scheduled date for execution
   * - :kbd:`Change RHEL8 to a Different DB Package`
     - :kbd:`2024/05/02 12:00:00`


Setting Parameters (2nd Time)
-----------------------------

| In this scenario, the package :kbd:`postgresql-server` was installed on the host db01 to build a DB server.
| However, it later became necessary to change to mariadb-server instead of postgresql-server.

| From :menuselection:`Input --> Installed Packages`, register the new parameters.

.. figure:: ../../../../images/learn/quickstart/scenario2/更新用パラメータ設定.png
   :width: 1200px
   :alt: Parameter settings 2

.. list-table:: Setting values for the Installed Packages parameters
  :widths: 5 20 5 10 5
  :header-rows: 2

  * - Hostname
    - Operation
    - Substitution order
    - Parameter
    -
  * -
    - Operation name
    -
    - Package name
    - State
  * - db01
    - :kbd:`2024/05/02 12:00:00_Change RHEL8 to a Different DB Package`
    - :kbd:`1`
    - :kbd:`postgresql-server`
    - :kbd:`absent`
  * - db01
    - :kbd:`2024/05/02 12:00:00_Change RHEL8 to a Different DB Package`
    - :kbd:`2`
    - :kbd:`mariadb-server`
    - :kbd:`present`

Executing the Work (2nd Time)
-----------------------------

1. Preliminary check

   | Check the current state of the server.
   | Log in to the server via SSH and check the installation status of the packages.

   .. code-block:: bash
      :caption: Command

      rpm -q postgresql-server

   .. code-block:: bash
      :caption: Execution result

      # The version differs depending on the environment
      postgresql-server-10.23-1.module+el8.7.0+17280+3a452e1f.x86_64

   .. code-block:: bash
      :caption: Command

      rpm -q mariadb-server

   .. code-block:: bash
      :caption: Execution result

      package mariadb-server is not installed

2. Execute the work

   | From :menuselection:`Ansible-LegacyRole --> Execution`, select the :kbd:`Package Management` Movement and click :guilabel:`Execute`.
   | Next, in :menuselection:`Execution Settings`, select :kbd:`Change RHEL8 to a Different DB Package` for the operation and click :guilabel:`Execute`.

   | The :menuselection:`Check Operation Status` screen opens. After the execution completes, confirm that the status is "Completed".

   .. figure:: ../../../../images/learn/quickstart/scenario2/作業実行2.gif
      :width: 1200px
      :alt: Executing the work 2

3. Post-execution check

   | Log in to the server via SSH again and confirm that postgresql-server has been uninstalled and mariadb-server has been installed.

   .. code-block:: bash
      :caption: Command

      rpm -q postgresql-server

   .. code-block:: bash
      :caption: Execution result

      package postgresql-server is not installed

   .. code-block:: bash
      :caption: Command

      rpm -q mariadb-server

   .. code-block:: bash
      :caption: Execution result

      mariadb-server-10.3.35-1.module+el8.6.0+15949+4ba4ec26.x86_64


Summary
=======

| In this scenario, we introduced how to operate Exastro IT Automation parameter sheets through a scenario of managing packages on an RHEL8 server.

- When the input values are fixed, you can use a data sheet to prevent input errors.
- When managing multiple parameters whose number is indefinite, you can use a "bundle" to manage parameters flexibly.
- When setting a large number of parameters, you can register data from a file by using "Download All and Bulk File Registration".

| The :doc:`next scenario <scenario3>` introduces how to execute a series of tasks.
