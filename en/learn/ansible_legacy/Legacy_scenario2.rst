===================
Package Management
===================

| In this scenario, you will learn more practical techniques for managing and operating parameter sheets through package management, such as installing and uninstalling packages.

.. tip:: Before starting this scenario, it is recommended to complete the :doc:`previous scenario <Legacy_scenario1>`.


Parameter Design
================

| The parameter sheet in this scenario has two setting items: "Package name" and "Desired installation state".
| The points to consider here are:

- How to manage the "desired installation state", which is either "installed" or "not installed"
- How to manage an indefinite number of packages

| These are the two points.
| Let's look at how to design the parameter sheet, focusing on these points.

Creating Choices
----------------

| If parameters are entered manually at registration, mistakes in work are more likely to occur due to typos and the like.
| By creating choices for parameters, such input mistakes can be prevented.

| First, create choices for the "desired installation state": :kbd:`present` (installed) and :kbd:`absent` (not installed).
| Specifically, create a data sheet and enter the parameters to be displayed as choices in it.

.. _quickstart_legacy_create_datasheet:

Creating a Data Sheet
^^^^^^^^^^^^^^^^^^^^^

| Create a data sheet.

| From :menuselection:`Parameter sheet create --> Parameter sheet definition and creation`, register the data sheet.

.. figure:: /images/learn/quickstart/Legacy_scenario2/データシート作成.png
   :width: 1200px
   :alt: Creating a data sheet

.. list-table:: Setting values for the items of the data sheet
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
     - (Auto-filled)
   * - Parameter sheet name
     - :kbd:`State`
   * - Parameter sheet name (REST)
     - :kbd:`state`
   * - Creation target
     - :kbd:`Data sheet`
   * - Display order
     - :kbd:`99999`
   * - Last update date/time
     - (Auto-filled)
   * - Last updated by
     - (Auto-filled)

Registering Choices
^^^^^^^^^^^^^^^^^^^

| Set the parameters to be displayed in the parameter list.
| From :menuselection:`Input --> State`, register the desired installation states of packages.

.. figure:: /images/learn/quickstart/Legacy_scenario2/選択肢を登録.png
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

| When managing parameters of servers or network devices, there may be multiple parameters for a single setting item.
| For example, with IP addresses or users, you may need to manage multiple values on a single device.
| If such parameters are managed in table format, the items in the table must be increased every time an IP address or user is added. This requires modifying the format of the parameter sheet each time, making management complicated.

| Therefore, this scenario introduces a method of managing multiple parameters using a parameter sheet called a bundle.

| From :menuselection:`Parameter sheet create --> Parameter sheet definition and creation`, register the parameter sheet.
| By setting :menuselection:`Input method` of item 1 to :kbd:`Pulldown selection`, you can refer to the data sheet registered in :ref:`quickstart_legacy_create_datasheet`.

| By checking "Use" for :menuselection:`Use bundle` in the parameter sheet creation information, you can set multiple parameters for a single setting item.

.. figure:: /images/learn/quickstart/Legacy_scenario2/パラメータシート項目設定.png
   :width: 1200px
   :alt: Parameter sheet creation information settings

.. list-table:: Parameter item settings
   :widths: 10 10 10
   :header-rows: 1
   :class: filter-table

   * - Setting item
     - Item 1 setting value
     - Item 2 setting value
   * - Item name
     - :kbd:`Package name`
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


.. list-table:: Setting values for the parameter sheet creation information
   :widths: 5 10
   :header-rows: 1
   :class: filter-table

   * - Item name
     - Setting value
   * - Item No.
     - (Auto-filled)
   * - Parameter sheet name
     - :kbd:`Installed Packages`
   * - Parameter sheet name (REST)
     - :kbd:`packages`
   * - Creation target
     - :kbd:`Parameter Sheet(Host/Operation)`
   * - Display order
     - :kbd:`2`
   * - Use bundle
     - Check "Use" (enabled)
   * - Last update date/time
     - (Auto-filled)
   * - Last updated by
     - (Auto-filled)


Registering Work Procedures
===========================

| To register work procedures, define a job (Movement), which is the unit of work.
| Associate an Ansible Playbook with the defined Movement, and then associate the variables in the Ansible Playbook with the items of the parameter sheet.

Registering a Movement
----------------------

| From :menuselection:`Ansible-Legacy --> Movement List`, register a Movement for package management.

.. figure:: /images/learn/quickstart/Legacy_scenario2/Movement登録.png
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
   * - :kbd:`Package management`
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

| In this scenario, the following Playbook is used. Copy the content below and create package.yml in yml format.

.. code-block:: bash
   :caption: package.yml

   ---
   - name: install package
     yum:
       state: installed
       name: "{{ item.0 }}"
     with_together:
       - "{{ pkg_name }}"
       - "{{ action }}"
     when: item.1 == 'present'

   - name: uninstall package
     yum:
       state: removed
       name: "{{ item.0 }}"
     with_together:
       - "{{ pkg_name }}"
       - "{{ action }}"
     when: item.1 == 'absent'

| From :menuselection:`Ansible-Legacy --> Playbook files`, register the above Playbook.

.. figure:: /images/learn/quickstart/Legacy_scenario2/Ansible-Playbook登録.png
   :width: 1200px
   :alt: Ansible Playbook registration

.. list-table:: Registering Ansible Playbook information
  :widths: 10 10
  :header-rows: 1

  * - Playbook material name
    - Playbook material
  * - :kbd:`package`
    - :file:`package.yml`

Associating the Movement with the Ansible Playbook
--------------------------------------------------

| From :menuselection:`Ansible-Legacy --> Movement playbook link`, associate the Movement with the Ansible Playbook.
| In this scenario, package.yml is used.

.. figure:: /images/learn/quickstart/Legacy_scenario2/MovementとPlaybook紐付け.png
   :width: 1200px
   :alt: Association of Movement and Playbook

.. list-table:: Registering Movement-Playbook association information
  :widths: 10 10 10
  :header-rows: 1

  * - Movement name
    - Playbook material
    - Include order
  * - :kbd:`Package management`
    - :kbd:`package.yml`
    - :kbd:`1`

Substitution value auto-registration setting
--------------------------------------------

| In package.yml, you can manage the packages on the target server by assigning the names of the packages to manage to the variable :kbd:`pkg_name` and the states of the packages to the variable :kbd:`action`.

| From :menuselection:`Ansible-Legacy --> Substitution value auto-registration setting`, associate the parameters entered in the package name and state items of the Installed Packages parameter sheet with the variables :kbd:`pkg_name` and :kbd:`action` in the Ansible Playbook.

.. figure:: /images/learn/quickstart/Legacy_scenario2/代入値自動登録設定.png
  :width: 1200px
  :alt: Auto-assignment registration settings

.. list-table:: Setting values for the auto-assignment registration settings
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
  * - :kbd:`Substitution value:Installed Packages:Package name`
    - :kbd:`1`
    - :kbd:`Value type`
    - :kbd:`Package management`
    - :kbd:`Package management:pkg_name`
    - :kbd:`1`
  * - :kbd:`Substitution value:Installed Packages:State`
    - :kbd:`1`
    - :kbd:`Value type`
    - :kbd:`Package management`
    - :kbd:`Package management:action`
    - :kbd:`1`
  * - :kbd:`Substitution value:Installed Packages:Package name`
    - :kbd:`2`
    - :kbd:`Value type`
    - :kbd:`Package management`
    - :kbd:`Package management:pkg_name`
    - :kbd:`2`
  * - :kbd:`Substitution value:Installed Packages:State`
    - :kbd:`2`
    - :kbd:`Value type`
    - :kbd:`Package management`
    - :kbd:`Package management:action`
    - :kbd:`2`
  * - :kbd:`Substitution value:Installed Packages:Package name`
    - :kbd:`3`
    - :kbd:`Value type`
    - :kbd:`Package management`
    - :kbd:`Package management:pkg_name`
    - :kbd:`3`
  * - :kbd:`Substitution value:Installed Packages:State`
    - :kbd:`3`
    - :kbd:`Value type`
    - :kbd:`Package management`
    - :kbd:`Package management:action`
    - :kbd:`3`
  * - :kbd:`Substitution value:Installed Packages:Package name`
    - :kbd:`4`
    - :kbd:`Value type`
    - :kbd:`Package management`
    - :kbd:`Package management:pkg_name`
    - :kbd:`4`
  * - :kbd:`Substitution value:Installed Packages:State`
    - :kbd:`4`
    - :kbd:`Value type`
    - :kbd:`Package management`
    - :kbd:`Package management:action`
    - :kbd:`4`
  * - :kbd:`Substitution value:Installed Packages:Package name`
    - :kbd:`5`
    - :kbd:`Value type`
    - :kbd:`Package management`
    - :kbd:`Package management:pkg_name`
    - :kbd:`5`
  * - :kbd:`Substitution value:Installed Packages:State`
    - :kbd:`5`
    - :kbd:`Value type`
    - :kbd:`Package management`
    - :kbd:`Package management:action`
    - :kbd:`5`
  * - :kbd:`Substitution value:Installed Packages:Package name`
    - :kbd:`6`
    - :kbd:`Value type`
    - :kbd:`Package management`
    - :kbd:`Package management:pkg_name`
    - :kbd:`6`
  * - :kbd:`Substitution value:Installed Packages:State`
    - :kbd:`6`
    - :kbd:`Value type`
    - :kbd:`Package management`
    - :kbd:`Package management:action`
    - :kbd:`6`
  * - :kbd:`Substitution value:Installed Packages:Package name`
    - :kbd:`7`
    - :kbd:`Value type`
    - :kbd:`Package management`
    - :kbd:`Package management:pkg_name`
    - :kbd:`7`
  * - :kbd:`Substitution value:Installed Packages:State`
    - :kbd:`7`
    - :kbd:`Value type`
    - :kbd:`Package management`
    - :kbd:`Package management:action`
    - :kbd:`7`
  * - :kbd:`Substitution value:Installed Packages:Package name`
    - :kbd:`8`
    - :kbd:`Value type`
    - :kbd:`Package management`
    - :kbd:`Package management:pkg_name`
    - :kbd:`8`
  * - :kbd:`Substitution value:Installed Packages:State`
    - :kbd:`8`
    - :kbd:`Value type`
    - :kbd:`Package management`
    - :kbd:`Package management:action`
    - :kbd:`8`
  * - :kbd:`Substitution value:Installed Packages:Package name`
    - :kbd:`9`
    - :kbd:`Value type`
    - :kbd:`Package management`
    - :kbd:`Package management:pkg_name`
    - :kbd:`9`
  * - :kbd:`Substitution value:Installed Packages:State`
    - :kbd:`9`
    - :kbd:`Value type`
    - :kbd:`Package management`
    - :kbd:`Package management:action`
    - :kbd:`9`
  * - :kbd:`Substitution value:Installed Packages:Package name`
    - :kbd:`10`
    - :kbd:`Value type`
    - :kbd:`Package management`
    - :kbd:`Package management:pkg_name`
    - :kbd:`10`
  * - :kbd:`Substitution value:Installed Packages:State`
    - :kbd:`10`
    - :kbd:`Value type`
    - :kbd:`Package management`
    - :kbd:`Package management:action`
    - :kbd:`10`

| Entering the setting values for this many items through the web screen would be quite laborious.
| When registering a large amount of data at once like this, it is appropriate to load the data from a file using Download All and Bulk Upload from File.
| From :menuselection:`Ansible-Legacy --> Substitution value auto-registration setting --> Download All and Bulk Upload from File`, download the file for new registration. Edit the downloaded file and register it with bulk upload from file to easily configure the auto-assignment registration settings.

.. figure:: /images/learn/quickstart/Legacy_scenario2/代入値自動登録設定_一括登録Excel.png
   :width: 1200px
   :alt: Auto-assignment registration settings (bulk registration)


Registering Work Targets
========================

| Register the target devices on which the work is performed.

Registering Devices
-------------------

| The server that is the work target is db01, which was registered in the :doc:`previous scenario <Legacy_scenario1>`, so no work is required here.


Installing a Package (First Time)
=================================

Creating the Operation Outline (First Time)
-------------------------------------------

| As in the :doc:`previous scenario <Legacy_scenario1>`, first draw up a work plan.

.. list-table:: Work policy
   :widths: 5 10
   :header-rows: 0

   * - Work date and time
     - 2024/04/02 12:00:00
   * - Work target
     - db01 (RHEL8)
   * - Work content
     - Install and uninstall packages

Registering the Operation Outline (First Time)
----------------------------------------------

| From :menuselection:`Basic Console --> Operation List`, register the work date and time and the work name.

.. figure:: /images/learn/quickstart/Legacy_scenario2/オペレーション登録.png
   :width: 1200px
   :alt: Operation registration

.. list-table:: Operation registration content
   :widths: 15 10
   :header-rows: 1

   * - Operation name
     - Scheduled date for execution
   * - :kbd:`RHEL8 package management`
     - :kbd:`2024/04/02 12:00:00`

Setting Parameters (First Time)
-------------------------------

| In the parameter sheet, register the values you want to set for each device.
| In this scenario, the package :kbd:`postgresql-server` is installed on the host db01 to build a DB server.

| From :menuselection:`Input --> Installed Packages`, register the parameters for the host.

.. figure:: /images/learn/quickstart/Legacy_scenario2/パラメータ設定.png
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
    - :kbd:`2024/04/02 12:00:00_RHEL8 package management`
    - :kbd:`1`
    - :kbd:`postgresql-server`
    - :kbd:`present`

Executing the Operation (First Time)
------------------------------------

1. Pre-check

   | First, check the current state of the server.
   | Log in to the server via SSH and check the installation status of postgresql-server.

   .. code-block:: bash
      :caption: Command

      rpm -q postgresql-server

   .. code-block:: bash
      :caption: Execution result

      package postgresql-server is not installed

2. Execute the operation

   | From :menuselection:`Ansible-Legacy --> Task Execution`, select the :kbd:`Package management` Movement and click :guilabel:` Task Execution`.
   | Next, in :menuselection:`Task Execution Settings`, select :kbd:`RHEL8 package management` for the operation and click :guilabel:`Task Execution`.

   | The :menuselection:`Check operation status` screen opens. After execution is completed, confirm that the status is "Completed".

   .. figure:: /images/learn/quickstart/Legacy_scenario2/作業実行.png
      :width: 1200px
      :alt: Task execution

3. Post-check

   | Log in to the server via SSH again, check the installation status of postgresql-server, and confirm that postgresql-server is installed.

   .. code-block:: bash
      :caption: Command

      rpm -q postgresql-server

   .. code-block:: bash
      :caption: Execution result

      # The version differs depending on the environment
      postgresql-server-10.23-1.module+el8.7.0+17280+3a452e1f.x86_64


Installing a Package (Second Time)
==================================

Creating the Operation Outline (Second Time)
--------------------------------------------

| As before, first draw up a work plan.

.. list-table:: Work policy
   :widths: 5 10
   :header-rows: 0

   * - Work date and time
     - 2024/05/02 12:00:00
   * - Work target
     - db01 (RHEL8)
   * - Work content
     - Change to a DB package

Registering the Operation Outline (Second Time)
-----------------------------------------------

| From :menuselection:`Basic Console --> Operation List`, register the work date and time and the work name.

.. figure:: /images/learn/quickstart/Legacy_scenario2/変更用オペレーション登録.png
   :width: 1200px
   :alt: Operation registration

.. list-table:: Operation registration content
   :widths: 15 10
   :header-rows: 1

   * - Operation name
     - Scheduled date for execution
   * - :kbd:`Change RHEL8 to DB package`
     - :kbd:`2024/05/02 12:00:00`


Setting Parameters (Second Time)
--------------------------------

| In this scenario, the package :kbd:`postgresql-server` was installed on the host db01 to build a DB server.
| However, it later became necessary to change from postgresql-server to mariadb-server.

| From :menuselection:`Input --> Installed Packages`, register new parameters.

.. figure:: /images/learn/quickstart/Legacy_scenario2/更新用パラメータ設定.png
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
    - :kbd:`2023/05/02 12:00:00_Change RHEL8 to DB package`
    - :kbd:`1`
    - :kbd:`postgresql-server`
    - :kbd:`absent`
  * - db01
    - :kbd:`2023/05/02 12:00:00_Change RHEL8 to DB package`
    - :kbd:`2`
    - :kbd:`mariadb-server`
    - :kbd:`present`

Executing the Operation (Second Time)
-------------------------------------

1. Pre-check

   | Check the current state of the server.
   | Log in to the server via SSH and check the installation state of the packages.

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

2. Execute the operation

   | From :menuselection:`Ansible-Legacy --> Task Execution`, select the :kbd:`Package management` Movement and click :guilabel:` Task Execution`.
   | Next, in :menuselection:`Task Execution Settings`, select :kbd:`Change RHEL8 to DB package` for the operation and click :guilabel:`Task Execution`.

   | The :menuselection:`Check operation status` screen opens. After execution is completed, confirm that the status is "Completed".

   .. figure:: /images/learn/quickstart/Legacy_scenario2/更新作業実行2.png
      :width: 1200px
      :alt: Task execution 2

3. Post-check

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

| In this scenario, through the scenario of managing packages on an RHEL8 server, we introduced how to operate parameter sheets in Exastro IT Automation.

- When input values are fixed, you can use a data sheet to prevent input mistakes.
- When managing multiple parameters whose number is indefinite, you can manage parameters flexibly by using a "bundle".
- When setting a large number of parameters, you can register data from a file by using "Download All and Bulk Upload from File".

| The :doc:`next scenario <Legacy_scenario3>` introduces how to execute a series of tasks.
