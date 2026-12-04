=====================
Parameter Collection
=====================

| In this scenario, you will learn the Parameter Collection function using user management settings as the subject.

User Management
===============

Parameter Design
----------------

| Design the format of the system configuration information.

| You do not need to manage all the information in the system as parameters. Add or review them as appropriate when the need for management arises.

.. _quickstart_server_information_parmeter_parameter:

Creating a Data Sheet
---------------------

| First, create choices for the "desired state of groups and users": present (the state in which new groups and users are created) and absent (the state in which new groups and users are deleted).
| Specifically, create a data sheet and enter the parameters to be displayed as choices into it.
| If you have already created the data sheet in the :doc:`Ansible-Legacy <../ansible_legacy/Legacy_scenario2>` and :doc:`Ansible-LegacyRole <../ansible_legacy_role/scenario2>` scenarios, you do not need to create it again.

| From :menuselection:`Parameter sheet create --> Parameter sheet definition and creation`, register the data sheet.

.. figure:: /images/learn/quickstart/parameter/データシート作成.png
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

.. figure:: /images/learn/quickstart/parameter/データシート入力.png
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
     - Create
   * - :kbd:`absent`
     - Delete

Creating the Parameter Sheets
-----------------------------

| In :menuselection:`Parameter sheet create`, you manage the parameter sheets for registering the setting values (parameters) used during the work.

| Create parameter sheets for creating groups and users.
| The Ansible Playbooks to be used are the following Playbooks. Let's create parameter sheets so that the parameters below can be managed.
| The following System_group_add.yml and System_user_add.yml are registered by default in the Playbook files.

.. code-block:: bash
   :caption: System_group_add.yml

   - name: Add group
     group:
       name: "{{ item }}"
       state: present
     with_items:
       - "{{ ITA_DFLT_Groups }}"

.. code-block:: bash
   :caption: System_user_add.yml

   - name: Add user
     user:
       name: "{{ item.0 }}"
       group: "{{ item.1 }}"
       state: present
     with_together:
       - "{{ ITA_DFLT_User_Names }}"
       - "{{ ITA_DFLT_User_Group_Names }}"

| From :menuselection:`Parameter sheet create --> Parameter sheet definition and creation`, create parameter sheets to manage "Group creation information" and "User creation information" in order to create groups and users.

.. tip::
   | By checking "Use" for :menuselection:`Use bundle` in the parameter sheet creation information, you can set multiple parameters for a single setting item.

Creating the Group Parameter Sheet
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. figure:: /images/learn/quickstart/parameter/新規グループパラメータシート作成.png
   :width: 1200px
   :alt: Parameter sheet creation

.. list-table:: Setting values for the items of the parameter sheet creation (group creation information)
   :widths: 10 10 10
   :header-rows: 1

   * - Setting item
     - Item 1 setting value
     - Item 2 setting value
   * - Item name
     - :kbd:`Group name`
     - :kbd:`State`
   * - Item name (for REST API)
     - :kbd:`ITA_DFLT_Groups`
     - :kbd:`state`
   * - Input method
     - :kbd:`String (single line)`
     - :kbd:`Pulldown selection`
   * - Selection item
     - :kbd:`32`
     - :kbd:`Input:State:Parameter/present-absent`
   * - Regular expression
     -
     -
   * - Default value
     -
     -
   * - Required
     - ✓
     - ✓
   * - Uniqued
     - ✓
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
     - (Auto-filled)
   * - Parameter sheet name
     - :kbd:`New Groups`
   * - Parameter sheet name (REST)
     - :kbd:`New_groups`
   * - Creation target
     - :kbd:`Parameter Sheet(Host/Operation)`
   * - Display order
     - :kbd:`1`
   * - Use bundle
     - Check "Use" (enabled)
   * - Last update date/time
     - (Auto-filled)
   * - Last updated by
     - (Auto-filled)

Creating the User Parameter Sheet
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. figure:: /images/learn/quickstart/parameter/新規ユーザーパラメータシート作成.png
   :width: 1200px
   :alt: Parameter sheet creation

.. list-table:: Setting values for the items of the parameter sheet creation (user creation information)
   :widths: 10 10 10 10
   :header-rows: 1

   * - Setting item
     - Item 1 setting value
     - Item 2 setting value
     - Item 3 setting value
   * - Item name
     - :kbd:`User name`
     - :kbd:`Group`
     - :kbd:`State`
   * - Item name (for REST API)
     - :kbd:`ITA_DFLT_User_Names`
     - :kbd:`ITA_DFLT_User_Group_Names`
     - :kbd:`state`
   * - Input method
     - :kbd:`String (single line)`
     - :kbd:`Pulldown selection`
     - :kbd:`Pulldown selection`
   * - Selection item
     - :kbd:`32`
     - :kbd:`Input:New Groups:Parameter/Group name`
     - :kbd:`Input:State:Parameter/present-absent`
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
     - ✓
     - ✓
   * - Uniqued
     -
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

.. list-table:: Setting values for the parameter sheet creation information
   :widths: 5 10
   :header-rows: 1
   :class: filter-table

   * - Item name
     - Setting value
   * - Item No.
     - (Auto-filled)
   * - Parameter sheet name
     - :kbd:`New Users`
   * - Parameter sheet name (REST)
     - :kbd:`New_users`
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


Registering the Work Procedure
------------------------------

| To register the work procedure, define a Movement (job), which is the unit of work handled by Exastro IT Automation.
| Associate an Ansible Playbook with the defined Movement, and further associate the variables in the Ansible Playbook with the items of the parameter sheets registered in :ref:`quickstart_server_information_parmeter_parameter`.


Setting Work Items
------------------

| In Exastro IT Automation, work is managed in units called Movements. A Movement corresponds to a work item in a work procedure document.
| A Movement is used to associate IaC (Infrastructure as Code) such as an Ansible Playbook, and to associate the variables in the IaC with the setting values of parameter sheets.

| From :menuselection:`Ansible-Legacy --> Movement List`, register a Movement for user registration.

.. figure:: /images/learn/quickstart/parameter/Movement登録設定.png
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
   * - :kbd:`New user registration`
     - :kbd:`IP`
     - :kbd:`* See Header section`

.. code-block:: bash
   :caption: Header section

   - hosts: all
     remote_user: "{{ __loginuser__ }}"
     gather_facts: no
     become: yes

Registering the Ansible Playbook
--------------------------------

| Register the Ansible Playbook. An Ansible Playbook corresponds to the commands written in an operation procedure document.
| In Ansible-Legacy mode, you are expected to use Playbooks that you create yourself.
| An advantage of using Ansible-Legacy mode is that you can create procedures freely by creating Playbooks suited to your own purposes.
| From ver2.4.0, Playbooks are registered by default, so try using a Playbook that suits your purpose.

| In this scenario, System_group_add.yml and System_user_add.yml are used.
| These are already registered, so you do not need to register them anew.

.. code-block:: bash
   :caption: System_group_add.yml

   - name: Add group
     group:
       name: "{{ item }}"
       state: present
     with_items:
       - "{{ ITA_DFLT_Groups }}"

.. code-block:: bash
   :caption: System_user_add.yml

   - name: Add user
     user:
       name: "{{ item.0 }}"
       group: "{{ item.1 }}"
       state: present
     with_together:
       - "{{ ITA_DFLT_User_Names }}"
       - "{{ ITA_DFLT_User_Group_Names }}"


Associating the Movement with the Ansible Playbook
--------------------------------------------------

| From :menuselection:`Ansible-Legacy --> Movement playbook link`, associate the Movement with the Ansible Playbooks.
| In this scenario, System_group_add.yml and System_user_add.yml are used.

.. figure:: /images/learn/quickstart/parameter/Movement-Playbook紐付.png
   :width: 1200px
   :alt: Movement-Playbook association

.. list-table:: Registering Movement-Playbook association information
  :widths: 10 10 10
  :header-rows: 1

  * - Movement name
    - Playbook material
    - Include order
  * - :kbd:`New user registration`
    - :kbd:`~[Exastro standard] Add group`
    - :kbd:`1`
  * - :kbd:`New user registration`
    - :kbd:`~[Exastro standard] Add user`
    - :kbd:`2`


Associating Parameter Sheet Items with Ansible Playbook Variables
-----------------------------------------------------------------

| In System_group_add.yml, enter the group names you want to create in :kbd:`ITA_DFLT_Groups`.
| In System_user_add.yml, enter the user names you want to create in :kbd:`ITA_DFLT_User_Names`, and the group names created by the group creation in :kbd:`ITA_DFLT_User_Group_Names`.

| From :menuselection:`Ansible-Legacy --> Substitution value auto-registration setting`, associate the items of the parameter sheets with the variables of the Ansible Playbooks.

.. figure:: /images/learn/quickstart/parameter/グループ代入値自動登録.png
   :width: 1200px
   :alt: Auto-assignment registration settings for groups

.. list-table:: Setting values for the auto-assignment registration settings for groups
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
  * - :kbd:`Substitution value:New Groups:Parameter/Group name`
    - :kbd:`1`
    - :kbd:`Value type`
    - :kbd:`New user registration`
    - :kbd:`New user registration:ITA_DFLT_Groups`
    - :kbd:`1`
  * - :kbd:`Substitution value:New Groups:Parameter/Group name`
    - :kbd:`2`
    - :kbd:`Value type`
    - :kbd:`New user registration`
    - :kbd:`New user registration:ITA_DFLT_Groups`
    - :kbd:`2`
  * - :kbd:`Substitution value:New Groups:Parameter/Group name`
    - :kbd:`3`
    - :kbd:`Value type`
    - :kbd:`New user registration`
    - :kbd:`New user registration:ITA_DFLT_Groups`
    - :kbd:`3`
  * - :kbd:`Substitution value:New Groups:Parameter/Group name`
    - :kbd:`4`
    - :kbd:`Value type`
    - :kbd:`New user registration`
    - :kbd:`New user registration:ITA_DFLT_Groups`
    - :kbd:`4`
  * - :kbd:`Substitution value:New Groups:Parameter/Group name`
    - :kbd:`5`
    - :kbd:`Value type`
    - :kbd:`New user registration`
    - :kbd:`New user registration:ITA_DFLT_Groups`
    - :kbd:`5`

.. figure:: /images/learn/quickstart/parameter/ユーザー代入値自動登録.png
   :width: 1200px
   :alt: Auto-assignment registration settings for users

.. list-table:: Setting values for the auto-assignment registration settings for users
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
  * - :kbd:`Substitution value:New Users:Parameter/User name`
    - :kbd:`1`
    - :kbd:`Value type`
    - :kbd:`New user registration`
    - :kbd:`New user registration:ITA_DFLT_User_Names`
    - :kbd:`1`
  * - :kbd:`Substitution value:New Users:Parameter/Group`
    - :kbd:`1`
    - :kbd:`Value type`
    - :kbd:`New user registration`
    - :kbd:`New user registration:ITA_DFLT_User_Group_Names`
    - :kbd:`1`
  * - :kbd:`Substitution value:New Users:Parameter/User name`
    - :kbd:`2`
    - :kbd:`Value type`
    - :kbd:`New user registration`
    - :kbd:`New user registration:ITA_DFLT_User_Names`
    - :kbd:`2`
  * - :kbd:`Substitution value:New Users:Parameter/Group`
    - :kbd:`2`
    - :kbd:`Value type`
    - :kbd:`New user registration`
    - :kbd:`New user registration:ITA_DFLT_User_Group_Names`
    - :kbd:`2`
  * - :kbd:`Substitution value:New Users:Parameter/User name`
    - :kbd:`3`
    - :kbd:`Value type`
    - :kbd:`New user registration`
    - :kbd:`New user registration:ITA_DFLT_User_Names`
    - :kbd:`3`
  * - :kbd:`Substitution value:New Users:Parameter/Group`
    - :kbd:`3`
    - :kbd:`Value type`
    - :kbd:`New user registration`
    - :kbd:`New user registration:ITA_DFLT_User_Group_Names`
    - :kbd:`3`
  * - :kbd:`Substitution value:New Users:Parameter/User name`
    - :kbd:`4`
    - :kbd:`Value type`
    - :kbd:`New user registration`
    - :kbd:`New user registration:ITA_DFLT_User_Names`
    - :kbd:`4`
  * - :kbd:`Substitution value:New Users:Parameter/Group`
    - :kbd:`4`
    - :kbd:`Value type`
    - :kbd:`New user registration`
    - :kbd:`New user registration:ITA_DFLT_User_Group_Names`
    - :kbd:`4`
  * - :kbd:`Substitution value:New Users:Parameter/User name`
    - :kbd:`5`
    - :kbd:`Value type`
    - :kbd:`New user registration`
    - :kbd:`New user registration:ITA_DFLT_User_Names`
    - :kbd:`5`
  * - :kbd:`Substitution value:New Users:Parameter/Group`
    - :kbd:`5`
    - :kbd:`Value type`
    - :kbd:`New user registration`
    - :kbd:`New user registration:ITA_DFLT_User_Group_Names`
    - :kbd:`5`


Registering the Work Target
---------------------------

| Register the target devices on which the work is performed.

Registering Devices
-------------------

| Register server01, the server that is the work target, in the device list.

| From :menuselection:`Ansible Common --> Device List`, register the connection information of server01, the work target.

.. figure:: /images/learn/quickstart/parameter/機器一覧登録設定.gif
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


Performing User Management Work
-------------------------------

| First, briefly organize information such as when, on which device, what, and how you will do it.

.. list-table:: Work policy
   :widths: 15 10
   :header-rows: 0

   * - Work execution date and time
     - 2024/04/01 12:00:00
   * - Work target
     - server01(RHEL8)
   * - Work content
     - New user registration


Registering the Work Overview
-----------------------------

| In operation registration, you define the work overview used when performing the work.
| Fill in the operation information based on the work policy decided earlier.

| From :menuselection:`Basic Console --> Operation List`, register the work execution date and time and the work name.

.. figure:: /images/learn/quickstart/parameter/オペレーション登録.png
   :width: 1200px
   :alt: Operation registration

.. list-table:: Operation registration content
   :widths: 15 10
   :header-rows: 1

   * - Operation name
     - Scheduled date for execution
   * - :kbd:`New user registration`
     - :kbd:`2024/04/01 12:00:00`

.. tip::
   | In this scenario, any date and time is fine for the work execution date and time, but if the work date is fixed, we recommend setting the exact scheduled date and time of the work.
   | For work that is performed repeatedly, such as periodic work, where the work date is not fixed, there is no problem registering the current date and time.


Setting Parameters
------------------

| From :menuselection:`Input --> New Groups`, register the parameters for the groups.

.. figure:: /images/learn/quickstart/parameter/グループパラメータ入力.png
   :width: 1200px
   :alt: Registering group parameters

.. list-table:: Setting values for the group parameters
  :widths: 5 15 5 5 5
  :header-rows: 2

  * - Hostname
    - Operation
    - Substitution order
    - Parameter
    -
  * -
    - Operation name
    -
    - Group name
    - State
  * - :kbd:`server01`
    - :kbd:`2024/04/01 12:00:00_New user registration`
    - :kbd:`1`
    - :kbd:`test01`
    - :kbd:`present`
  * - :kbd:`server01`
    - :kbd:`2024/04/01 12:00:00_New user registration`
    - :kbd:`2`
    - :kbd:`test02`
    - :kbd:`present`

| From :menuselection:`Input --> New Users`, register the parameters for the users.

.. figure:: /images/learn/quickstart/parameter/ユーザーパラメータ入力.png
   :width: 1200px
   :alt: Registering user parameters

.. list-table:: Setting values for the user parameters
  :widths: 5 20 5 5 5 5
  :header-rows: 2

  * - Hostname
    - Operation
    - Substitution order
    - Parameter
    -
    -
  * -
    - Operation name
    -
    - User name
    - Group
    - State
  * - :kbd:`server01`
    - :kbd:`2024/04/01 12:00:00_New user registration`
    - :kbd:`1`
    - :kbd:`testuser01`
    - :kbd:`test01`
    - :kbd:`present`
  * - :kbd:`server01`
    - :kbd:`2024/04/01 12:00:00_New user registration`
    - :kbd:`2`
    - :kbd:`testuser02`
    - :kbd:`test01`
    - :kbd:`present`
  * - :kbd:`server01`
    - :kbd:`2024/04/01 12:00:00_New user registration`
    - :kbd:`3`
    - :kbd:`testuser03`
    - :kbd:`test02`
    - :kbd:`present`
  * - :kbd:`server01`
    - :kbd:`2024/04/01 12:00:00_New user registration`
    - :kbd:`4`
    - :kbd:`testuser04`
    - :kbd:`test02`
    - :kbd:`present`

Executing the Work
------------------

1. Pre-check

   | Let's check the current state of the server.

   | Check the list of groups.

   .. code-block:: bash
      :caption: Command

      # Get the list of groups
      cat /etc/group|grep -E "test01|test02"

   .. code-block:: bash
      :caption: Execution result

      # Nothing is displayed

   | Check the list of users.

   .. code-block:: bash
      :caption: Command

      # Get the list of users
      cat /etc/passwd|grep -E "test"

   .. code-block:: bash
      :caption: Execution result

      # Nothing is displayed

2. Execute the work

   | From :menuselection:`Ansible-Legacy --> Task Execution`, select the :kbd:`New user registration` Movement and click :guilabel:` Task Execution`.
   | Next, in :menuselection:`Task Execution Settings`, select :kbd:`New user registration` for the operation and click :guilabel:`Task Execution`.

   | The :menuselection:`Check operation status` screen opens. After execution is completed, confirm that the status is "Completed".

.. figure:: /images/learn/quickstart/parameter/作業実行.gif
   :width: 1200px
   :alt: Task execution

1. Post-check

   | Check again that the following groups and users have been set on the server.

   | Check the list of groups.

   .. code-block:: bash
      :caption: Command

      # Get the list of groups
      cat /etc/group|grep -E "test01|test02"

   .. code-block:: bash
      :caption: Execution result

      test01
      test02

   | Check the list of users.

   .. code-block:: bash
      :caption: Command

      # Get the list of users
      cat /etc/passwd|grep -E "test"

   .. code-block:: bash
      :caption: Execution result

      testuser01
      testuser02
      testuser03
      testuser04


Updating Users
==============

| Next, to update the user names of the users created earlier, let's enter an operation for the update and parameters.
| First, briefly organize information such as when, on which device, what, and how you will do it.

.. list-table:: Work policy
   :widths: 15 10
   :header-rows: 0

   * - Work execution date and time
     - 2024/05/01 12:00:00
   * - Work target
     - server01(RHEL8)
   * - Work content
     - User update


Registering the Work Overview (User Update)
-------------------------------------------

| In operation registration, you define the work overview used when performing the work.
| Fill in the operation information based on the work policy decided earlier.
| Create a new operation in order to perform the user update work.

| From :menuselection:`Basic Console --> Operation List`, register the work execution date and time and the work name.

.. figure:: /images/learn/quickstart/parameter/更新用オペレーション登録.png
   :width: 1200px
   :alt: Operation registration

.. list-table:: Operation registration content
   :widths: 15 10
   :header-rows: 1

   * - Operation name
     - Scheduled date for execution
   * - :kbd:`User setting change`
     - :kbd:`2024/05/01 12:00:00`

.. tip::
   | In this scenario, any date and time is fine for the work execution date and time, but if the work date is fixed, we recommend setting the exact scheduled date and time of the work.
   | For work that is performed repeatedly, such as periodic work, where the work date is not fixed, there is no problem registering the current date and time.


Updating Parameters
-------------------

| Next, let's update the parameters in order to update (change) the group names.

| First, let's create new groups.
| From :menuselection:`Input --> New Groups`, register the parameters for the groups.

.. figure:: /images/learn/quickstart/parameter/更新用グループパラメータ入力.png
   :width: 1200px
   :alt: Registering group parameters

.. list-table:: Setting values for the group parameters
  :widths: 5 15 5 5 5
  :header-rows: 2

  * - Hostname
    - Operation
    - Substitution order
    - Parameter
    -
  * -
    - Operation name
    -
    - Group name
    - State
  * - :kbd:`server01`
    - :kbd:`2024/05/01 12:00:00_User setting change`
    - :kbd:`1`
    - :kbd:`update_test01`
    - :kbd:`present`
  * - :kbd:`server01`
    - :kbd:`2024/05/01 12:00:00_User setting change`
    - :kbd:`2`
    - :kbd:`update_test02`
    - :kbd:`present`

| Next, let's change and update the groups the users belong to.
| From :menuselection:`Input --> New Users`, register the parameters for the users.

.. figure:: /images/learn/quickstart/parameter/更新用ユーザーパラメータ入力.png
   :width: 1200px
   :alt: Updating user parameters

.. list-table:: Setting values for the user parameters
  :widths: 5 20 5 5 5 5
  :header-rows: 2

  * - Hostname
    - Operation
    - Substitution order
    - Parameter
    -
    -
  * -
    - Operation name
    -
    - User name
    - Group
    - State
  * - :kbd:`server01`
    - :kbd:`2024/05/01 12:00:00_User setting change`
    - :kbd:`1`
    - :kbd:`testuser01`
    - :kbd:`update_test01`
    - :kbd:`present`
  * - :kbd:`server01`
    - :kbd:`2024/05/01 12:00:00_User setting change`
    - :kbd:`2`
    - :kbd:`testuser02`
    - :kbd:`update_test01`
    - :kbd:`present`
  * - :kbd:`server01`
    - :kbd:`2024/05/01 12:00:00_User setting change`
    - :kbd:`3`
    - :kbd:`testuser03`
    - :kbd:`update_test02`
    - :kbd:`present`
  * - :kbd:`server01`
    - :kbd:`2024/05/01 12:00:00_User setting change`
    - :kbd:`4`
    - :kbd:`testuser04`
    - :kbd:`update_test02`
    - :kbd:`present`


Displaying Parameters
=====================

Registering Parameters
----------------------

| Before using the Parameter Collection function, register the host in a parameter sheet.
| If the host is not registered in a parameter sheet, it will not appear in the list when selecting the target host in the Parameter Collection function.

| From :menuselection:`Parameter sheet create --> Parameter sheet definition and creation`, create a parameter sheet named "Host Registration" in order to register the host.

.. figure:: /images/learn/quickstart/parameter/ホストパラメータシート作成.png
   :width: 1200px
   :alt: Parameter sheet creation

.. list-table:: Setting values for the items of the parameter sheet creation (Server Basic Information)
   :widths: 10 10
   :header-rows: 1

   * - Setting item
     - Item 1 setting value
   * - Item name
     - :kbd:`Host`
   * - Item name (for REST API)
     - :kbd:`host`
   * - Input method
     - :kbd:`Pulldown selection`
   * - Selection item
     - :kbd:`Ansible Common:Device List:Hostname`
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

.. list-table:: Setting values for the parameter sheet creation information of the parameter sheet creation (Server Basic Information)
   :widths: 5 10
   :header-rows: 1

   * - Setting item
     - Setting value
   * - Item No.
     - (Auto-filled)
   * - Parameter sheet name
     - :kbd:`Host Registration`
   * - Parameter sheet name (REST)
     - :kbd:`host_register`
   * - Creation target
     - :kbd:`Parameter Sheet(Host/Operation)`
   * - Display order
     - :kbd:`9999`
   * - Use bundle
     - Do not check "Use" (disabled)
   * - Last update date/time
     - (Auto-filled)
   * - Last updated by
     - (Auto-filled)

| From :menuselection:`Input --> Host Registration`, register the target hosts.

.. figure:: /images/learn/quickstart/parameter/ホストパラメータ入力.png
   :width: 1200px
   :alt: Parameter registration

.. list-table:: Setting values for the server basic information parameters
  :widths: 5 20 5
  :header-rows: 2

  * - Hostname
    - Operation
    - Parameter
  * -
    - Operation name
    - Host
  * - :kbd:`server01`
    - :kbd:`2024/04/01 12:00:00_New user registration`
    - :kbd:`server01`
  * - :kbd:`server01`
    - :kbd:`2024/05/01 12:00:00_User setting change`
    - :kbd:`server01`


Displaying Parameter Collection
-------------------------------

| Now, let's display the Parameter Collection based on what we have registered so far.
| Select :menuselection:`Main Menu --> Parameter Collection` and retrieve the information of the parameter sheets.

Selecting the Parameter Mode
----------------------------

| First, select the parameter mode. There are two parameter modes: Host and Operation.
| This time, we want to retrieve data of multiple operations from the parameter sheets, so we select Host.

.. list-table:: Parameter mode selection
  :widths: 30
  :header-rows: 1

  * - :kbd:`Parameter mode`
  * - :kbd:`Host`

Selecting Operations
--------------------

| Select operations from the operation timeline.
| When the parameter mode is Host, select one or more operations.
| This time, we select the two operations created earlier, New user registration and User setting change.

Selecting Target Parameters
---------------------------

| Select the parameters to be searched.
| Press the select button and choose the parameter sheets you want to search from the parameter sheet list.

.. list-table:: Target parameter selection
  :widths: 10 10
  :header-rows: 1

  * - Target parameters
    -
  * - :kbd:`New Groups`
    - :kbd:`New Users`

Selecting Target Hosts
----------------------

| The only hosts that can be selected are those registered in the parameter sheets.
| Press the select button and choose the target hosts from the host list.

.. list-table:: Target host selection
  :widths: 20
  :header-rows: 1

  * - Target hosts
  * - :kbd:`server01`

Executing Parameter Display
---------------------------

| Now, let's actually execute the parameter display.
| When the parameter mode is Host, the value of each item of the parameter sheet is displayed for each operation.
| Once the required items have been entered, the Display Parameters button below the target host selection becomes selectable, so select it.

| When you execute the parameter display, you can check the parameters set for each selected operation in a list, as shown in the image.

.. figure:: /images/learn/quickstart/parameter/パラメータ集表示.gif
   :width: 1200px
   :alt: Parameter registration


Summary
=======

| In this scenario, you learned how to operate Parameter Collection through creating and updating groups and users.
| By using the Parameter Collection function, you can easily check the parameters set for each operation.
| If you would like more detailed information, see :doc:`../../../manuals/index`.
