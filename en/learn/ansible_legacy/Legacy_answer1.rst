========================
User Management (Answer)
========================


Exercise (Restated)
===================

| Make it possible to manage users like the following with Exastro IT Automation.
| In doing so, it must be possible to perform hostname configuration and package management in addition to user management.

.. list-table:: User information
  :widths: 10 10 10 10
  :header-rows: 1

  * - User name
    - User ID
    - Login password
    - Group name
  * - wwwuser01
    - 10001
    - password01
    - www
  * - wwwuser02
    - 10002
    - password02
    - www
  * - appuser01
    - 20001
    - password01
    - app
  * - appuser02
    - 20002
    - password02
    - app


Parameter Design
================

| This exercise deals with how to manage users, but a user must always belong to some group.
| First, make it possible to manage users on parameter sheets.

.. _groups_legacy_parameter_sheet:

Creating the group parameter sheet
----------------------------------

| Create a parameter sheet for groups.
| The Ansible Playbook used is the Playbook below. Create a parameter sheet so that the following parameters can be managed.

.. code-block:: bash
   :caption: group.yml

   ---
   - name: create/update group
     group:
       name: "{{ item.0 }}"
       gid: "{{ item.1 }}"
     with_together:
       - "{{ group_name }}"
       - "{{ group_id }}"
       - "{{ group_action }}"
     when: item.2 == 'present'

   - name: create/update group
     group:
       name: "{{ item.0 }}"
       gid: "{{ item.1 }}"
     with_together:
       - "{{ group_name }}"
       - "{{ group_id }}"
       - "{{ group_action }}"
     when: item.2 == 'absent'

.. list-table:: Parameters for group settings
   :widths: 10 15
   :header-rows: 1

   * - Item
     - Description
   * - group_name
     - Group name
   * - group_id
     - Group ID
   * - action
     - | Setting at build time
       | present: Create/Update
       | absent: Delete

| From :menuselection:`Parameter sheet create --> Parameter sheet definition and creation`, register the parameter sheet.

.. tip::
   | By checking :kbd:`Required` and :kbd:`Uniqued`, the item can be referenced from other parameter sheets.

.. tip::
   | By checking "Use" for :menuselection:`Use bundle` in the parameter sheet creation information, you can set multiple parameters for a single setting item.

.. figure:: /images/learn/quickstart/Legacy_answer1/グループパラメータシート作成.png
   :width: 1200px
   :alt: Group parameter sheet

.. list-table:: Setting values for the group parameter sheet
   :widths: 10 10 10 10
   :header-rows: 1
   :class: filter-table

   * - Setting item
     - Item 1 setting value
     - Item 2 setting value
     - Item 3 setting value
   * - Item name
     - :kbd:`Group name`
     - :kbd:`Group ID`
     - :kbd:`State`
   * - Item name (for REST API)
     - :kbd:`group_name`
     - :kbd:`group_id`
     - :kbd:`state`
   * - Input method
     - :kbd:`String (single line)`
     - :kbd:`Integer`
     - :kbd:`Pulldown selection`
   * - Minimum value
     - (No item)
     - 1000
     - (No item)
   * - Maximum value
     - (No item)
     -
     - (No item)
   * - Maximum bytes
     - :kbd:`32`
     - (No item)
     - (No item)
   * - Regular expression
     -
     - (No item)
     - (No item)
   * - Selection item
     - (No item)
     - (No item)
     - :kbd:`Input:State:present-absent`
   * - Reference item
     - (No item)
     - (No item)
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
     - ✓
     - ✓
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
     - :kbd:`Group`
   * - Parameter sheet name (REST)
     - :kbd:`groups`
   * - Creation target
     - :kbd:`Parameter Sheet(Host/Operation)`
   * - Display order
     - :kbd:`4`
   * - Use bundle
     - Check "Use" (enabled)
   * - Last update date/time
     - (Auto-filled)
   * - Last updated by
     - (Auto-filled)


Creating the User Parameter Sheet
---------------------------------

| Create a parameter sheet for users.
| The Ansible Playbook used is the Playbook below. Create a parameter sheet so that the following parameters can be managed.

.. code-block:: bash
   :caption: user.yml

   ---
   - name: create user
     user:
       name: "{{ item.0 }}"
       uid: "{{ item.1 }}"
       group: "{{ item.2 }}"
       comment: "{{ item.3 }}"
       home: "{{ item.4 }}"
       shell: "{{ item.5 }}"
       password: "{{ item.6 | password_hash('sha512') }}"
     with_together:
       - "{{ user_name }}"
       - "{{ user_id }}"
       - "{{ group }}"
       - "{{ comment }}"
       - "{{ home_dir }}"
       - "{{ login_shell }}"
       - "{{ password }}"
       - "{{ user_action }}"
       - "{{ password_apply }}"
     when: item.7 == 'present' and password_apply

   - name: create user
     user:
       name: "{{ item.0 }}"
       uid: "{{ item.1 }}"
       group: "{{ item.2 }}"
       comment: "{{ item.3 }}"
       home: "{{ item.4 }}"
       shell: "{{ item.5 }}"
     with_together:
       - "{{ user_name }}"
       - "{{ user_id }}"
       - "{{ group }}"
       - "{{ comment }}"
       - "{{ home_dir }}"
       - "{{ login_shell }}"
       - "{{ user_action }}"
       - "{{ password_apply }}"
     when: item.6 == 'present' and not password_apply

   - name: delete user
     user:
       state: absent
       name: "{{ item.0 }}"
       remove: 'yes'
     with_together:
       - "{{ user_name }}"
       - "{{ user_action }}"
     when: item.1 == 'absent'

.. list-table:: Parameters for user settings
   :widths: 10 15
   :header-rows: 1

   * - Item
     - Description
   * - user_name
     - User name
   * - user_id
     - User ID
   * - group_id
     - Group ID
   * - comment
     - Comment
   * - home_dir
     - Home directory
   * - login_shell
     - Login shell name
   * - password
     - Password
   * - action
     - | Setting at build time
       | present: Create/Update
       | absent: Delete
   * - password_apply
     - | Whether to set a password at build time
       | true: Set a password
       | false: Do not set a password

| From :menuselection:`Parameter sheet create --> Parameter sheet definition and creation`, register the parameter sheet.

.. tip::
   | By setting :menuselection:`Input method` to :kbd:`Pulldown selection`, you can refer to the data sheet registered in :ref:`groups_legacy_parameter_sheet`.

.. figure:: /images/learn/quickstart/Legacy_answer1/ユーザーパラメータシート作成_1.png
   :width: 1200px
   :alt: Creating the user parameter sheet 1

.. list-table:: Setting values for parameter items(1/2)
   :widths: 10 10 10 10 10 10
   :header-rows: 1
   :class: filter-table

   * - Setting item
     - Item 1 setting value
     - Item 2 setting value
     - Item 3 setting value
     - Item 4 setting value
     - Item 5 setting value
   * - Item name
     - :kbd:`User name`
     - :kbd:`User ID`
     - :kbd:`Password`
     - :kbd:`Password setting`
     - :kbd:`Group`
   * - Item name (for REST API)
     - :kbd:`user_name`
     - :kbd:`user_id`
     - :kbd:`password`
     - :kbd:`password_apply`
     - :kbd:`group`
   * - Input method
     - :kbd:`String (single line)`
     - :kbd:`Integer`
     - :kbd:`Password`
     - :kbd:`Pulldown selection`
     - :kbd:`Pulldown selection`
   * - Maximum bytes
     - :kbd:`32`
     - (No item)
     - :kbd:`32`
     - (No item)
     - (No item)
   * - Regular expression
     -
     - (No item)
     - (No item)
     - (No item)
     - (No item)
   * - Minimum value
     - (No item)
     - :kbd:`1000`
     - (No item)
     - (No item)
     - (No item)
   * - Maximum value
     - (No item)
     -
     - (No item)
     - (No item)
     - (No item)
   * - Selection item
     - (No item)
     - (No item)
     - (No item)
     - :kbd:`Parameter sheet create:Selection 2:True-False`
     - :kbd:`Input:Group:Group name`
   * - Reference item
     - (No item)
     - (No item)
     - (No item)
     -
     -
   * - Default value
     -
     -
     - (No item)
     - :kbd:`False`
     -
   * - Required
     - ✓
     - ✓
     - ✓
     - ✓
     - ✓
   * - Uniqued
     - ✓
     - ✓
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

.. figure:: /images/learn/quickstart/Legacy_answer1/ユーザーパラメータシート作成_2.png
   :width: 1200px
   :alt: Creating the user parameter sheet 2

.. list-table:: Setting values for parameter items(2/2)
   :widths: 10 10 10 10 10
   :header-rows: 1
   :class: filter-table

   * - Setting item
     - Item 6 setting value
     - Item 7 setting value
     - Item 8 setting value
     - Item 9 setting value
   * - Item name
     - :kbd:`Home directory`
     - :kbd:`Login shell`
     - :kbd:`Comment`
     - :kbd:`State`
   * - Item name (for REST API)
     - :kbd:`home_dir`
     - :kbd:`login_shell`
     - :kbd:`comment`
     - :kbd:`state`
   * - Input method
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
     - :kbd:`Pulldown selection`
   * - Maximum bytes
     - :kbd:`128`
     - :kbd:`32`
     - :kbd:`128`
     - (No item)
   * - Regular expression
     -
     -
     -
     - (No item)
   * - Minimum value
     - (No item)
     - (No item)
     - (No item)
     - (No item)
   * - Maximum value
     - (No item)
     - (No item)
     - (No item)
     - (No item)
   * - Selection item
     - (No item)
     - (No item)
     - (No item)
     - :kbd:`Input:State:present-absent`
   * - Reference item
     - (No item)
     - (No item)
     - (No item)
     -
   * - Default value
     -
     - :kbd:`/bin/bash`
     -
     -
   * - Required
     - ✓
     - ✓
     - ✓
     - ✓
   * - Uniqued
     -
     -
     -
     -
   * - Description
     -
     -
     -
     -
   * - Remarks
     -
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
     - :kbd:`User`
   * - Parameter sheet name (REST)
     - :kbd:`users`
   * - Creation target
     - :kbd:`Parameter Sheet(Host/Operation)`
   * - Display order
     - :kbd:`3`
   * - Use bundle
     - Check "Use" (enabled)
   * - Last update date/time
     - (Auto-filled)
   * - Last updated by
     - (Auto-filled)


Registering Work Targets
========================

| Register the target devices on which the work is performed.

Registering Work Devices
------------------------

| The server that is the work target is web01, which was registered in the :doc:`previous scenario <Legacy_scenario1>`, so no work is required here.


Registering Work Procedures
===========================

| Configure the Movement so that the Ansible Playbooks are executed in the order of creating/deleting groups and then creating/deleting users.
| In the scenarios so far, one Ansible Playbook was associated with each Movement. This time, configure a single Movement so that it can perform both group management and user management.

.. note::
   | You can achieve the same behavior by creating one Movement each for group management and user management.

Registering a Movement
----------------------

| From :menuselection:`Ansible-Legacy --> Movement List`, register a Movement for user management.

.. figure:: /images/learn/quickstart/Legacy_answer1/ユーザーMovement登録設定.png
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
   * - :kbd:`User Management`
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

| In this scenario, the following Playbooks are used. Copy the content below and create group.yml and user.yml in yml format.

.. code-block:: bash
   :caption: group.yml

   ---
   - name: create/update group
     group:
       name: "{{ item.0 }}"
       gid: "{{ item.1 }}"
     with_together:
       - "{{ group_name }}"
       - "{{ group_id }}"
       - "{{ group_action }}"
     when: item.2 == 'present'

   - name: create/update group
     group:
       name: "{{ item.0 }}"
       gid: "{{ item.1 }}"
     with_together:
       - "{{ group_name }}"
       - "{{ group_id }}"
       - "{{ group_action }}"
     when: item.2 == 'absent'

.. code-block:: bash
   :caption: user.yml

   ---
   - name: create user
     user:
       name: "{{ item.0 }}"
       uid: "{{ item.1 }}"
       group: "{{ item.2 }}"
       comment: "{{ item.3 }}"
       home: "{{ item.4 }}"
       shell: "{{ item.5 }}"
       password: "{{ item.6 | password_hash('sha512') }}"
     with_together:
       - "{{ user_name }}"
       - "{{ user_id }}"
       - "{{ group }}"
       - "{{ comment }}"
       - "{{ home_dir }}"
       - "{{ login_shell }}"
       - "{{ password }}"
       - "{{ user_action }}"
       - "{{ password_apply }}"
     when: item.7 == 'present' and password_apply

   - name: create user
     user:
       name: "{{ item.0 }}"
       uid: "{{ item.1 }}"
       group: "{{ item.2 }}"
       comment: "{{ item.3 }}"
       home: "{{ item.4 }}"
       shell: "{{ item.5 }}"
     with_together:
       - "{{ user_name }}"
       - "{{ user_id }}"
       - "{{ group }}"
       - "{{ comment }}"
       - "{{ home_dir }}"
       - "{{ login_shell }}"
       - "{{ user_action }}"
       - "{{ password_apply }}"
     when: item.6 == 'present' and not password_apply

   - name: delete user
     user:
       state: absent
       name: "{{ item.0 }}"
       remove: 'yes'
     with_together:
       - "{{ user_name }}"
       - "{{ user_action }}"
     when: item.1 == 'absent'


| From :menuselection:`Ansible-Legacy --> Playbook files`, register the above Playbooks.

.. figure:: /images/learn/quickstart/Legacy_answer1/Ansible-Playbook登録.png
   :width: 1200px
   :alt: Ansible Playbook registration

.. list-table:: Registering Ansible Playbook information
  :widths: 10 20
  :header-rows: 1

  * - Playbook material name
    - Playbook material
  * - :kbd:`group`
    - :file:`group.yml`
  * - :kbd:`user`
    - :file:`user.yml`

Associating the Movement with the Ansible Playbooks
---------------------------------------------------

| From :menuselection:`Ansible-Legacy --> Movement playbook link`, associate the Movement with the Ansible Playbooks.
| In this scenario, group.yml and user.yml are used.
| When creating users, a group must be specified first, so they must be included in the following order.

.. figure:: /images/learn/quickstart/Legacy_answer1/MovementとPlaybook紐付け.png
   :width: 1200px
   :alt: Association of the Movement and the Ansible Playbooks

.. list-table:: Registering Movement-Playbook association information
  :widths: 10 10 10
  :header-rows: 1

  * - Movement name
    - Playbook material
    - Include order
  * - :kbd:`User Management`
    - :kbd:`group.yml`
    - :kbd:`1`
  * - :kbd:`User Management`
    - :kbd:`user.yml`
    - :kbd:`2`

Substitution value auto-registration setting
--------------------------------------------

| From :menuselection:`Ansible-Legacy --> Substitution value auto-registration setting`, associate the items of the parameter sheets with the variables of the Ansible Playbooks.
| When registering a large amount of data at once, it is appropriate to load the data from a file using Download All and Bulk Upload from File.
| From :menuselection:`Ansible-Legacy --> Substitution value auto-registration setting --> Download All and Bulk Upload from File`, download the file for new registration. Edit the downloaded file and register it with bulk upload from file to easily configure the auto-assignment registration settings.

.. figure:: /images/learn/quickstart/Legacy_answer1/グループの代入値自動登録設定_一括登録.png
   :width: 1200px
   :alt: Group auto-assignment registration settings

.. list-table:: Setting values for the group auto-assignment registration settings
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
  * - :kbd:`Substitution value:Group:Group name`
    - :kbd:`1`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:group_name`
    - :kbd:`1`
  * - :kbd:`Substitution value:Group:Group ID`
    - :kbd:`1`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:group_id`
    - :kbd:`1`
  * - :kbd:`Substitution value:Group:State`
    - :kbd:`1`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:group_action`
    - :kbd:`1`
  * - :kbd:`Substitution value:Group:Group name`
    - :kbd:`2`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:group_name`
    - :kbd:`2`
  * - :kbd:`Substitution value:Group:Group ID`
    - :kbd:`2`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:group_id`
    - :kbd:`2`
  * - :kbd:`Substitution value:Group:State`
    - :kbd:`2`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:group_action`
    - :kbd:`2`
  * - :kbd:`...`
    - :kbd:`...`
    - :kbd:`...`
    - :kbd:`...`
    - :kbd:`...`
    - :kbd:`...`
  * - :kbd:`Substitution value:Group:Group name`
    - :kbd:`5`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:group_name`
    - :kbd:`5`
  * - :kbd:`Substitution value:Group:Group ID`
    - :kbd:`5`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:group_id`
    - :kbd:`5`
  * - :kbd:`Substitution value:Group:State`
    - :kbd:`5`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:group_action`
    - :kbd:`5`

.. figure:: /images/learn/quickstart/Legacy_answer1/ユーザーの代入値自動登録設定_一括登録1.png
   :width: 1200px
   :alt: User auto-assignment registration settings

.. figure:: /images/learn/quickstart/Legacy_answer1/ユーザーの代入値自動登録設定_一括登録2.png
   :width: 1200px
   :alt: User auto-assignment registration settings

.. figure:: /images/learn/quickstart/Legacy_answer1/ユーザーの代入値自動登録設定_一括登録3.png
   :width: 1200px
   :alt: User auto-assignment registration settings

.. figure:: /images/learn/quickstart/Legacy_answer1/ユーザーの代入値自動登録設定_一括登録4.png
   :width: 1200px
   :alt: User auto-assignment registration settings

.. figure:: /images/learn/quickstart/Legacy_answer1/ユーザーの代入値自動登録設定_一括登録5.png
   :width: 1200px
   :alt: User auto-assignment registration settings

.. list-table:: Setting values for the user auto-assignment registration settings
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
  * - :kbd:`Substitution value:User:User name`
    - :kbd:`1`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:user_name`
    - :kbd:`1`
  * - :kbd:`Substitution value:User:User ID`
    - :kbd:`1`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:user_id`
    - :kbd:`1`
  * - :kbd:`Substitution value:User:Password`
    - :kbd:`1`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:password`
    - :kbd:`1`
  * - :kbd:`Substitution value:User:Password setting`
    - :kbd:`1`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:password_apply`
    - :kbd:`1`
  * - :kbd:`Substitution value:User:Group`
    - :kbd:`1`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:group`
    - :kbd:`1`
  * - :kbd:`Substitution value:User:Home directory`
    - :kbd:`1`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:home_dir`
    - :kbd:`1`
  * - :kbd:`Substitution value:User:Login shell`
    - :kbd:`1`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:login_shell`
    - :kbd:`1`
  * - :kbd:`Substitution value:User:Comment`
    - :kbd:`1`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:comment`
    - :kbd:`1`
  * - :kbd:`Substitution value:User:State`
    - :kbd:`1`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:user_action`
    - :kbd:`1`
  * - :kbd:`Substitution value:User:User name`
    - :kbd:`2`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:user_name`
    - :kbd:`2`
  * - :kbd:`Substitution value:User:User ID`
    - :kbd:`2`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:user_id`
    - :kbd:`2`
  * - :kbd:`Substitution value:User:Password`
    - :kbd:`2`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:password`
    - :kbd:`2`
  * - :kbd:`Substitution value:User:Password setting`
    - :kbd:`2`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:password_apply`
    - :kbd:`2`
  * - :kbd:`Substitution value:User:Group`
    - :kbd:`2`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:group`
    - :kbd:`2`
  * - :kbd:`Substitution value:User:Home directory`
    - :kbd:`2`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:home_dir`
    - :kbd:`2`
  * - :kbd:`Substitution value:User:Login shell`
    - :kbd:`2`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:login_shell`
    - :kbd:`2`
  * - :kbd:`Substitution value:User:Comment`
    - :kbd:`2`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:comment`
    - :kbd:`2`
  * - :kbd:`Substitution value:User:State`
    - :kbd:`2`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:user_action`
    - :kbd:`2`
  * - :kbd:`Substitution value:User:User name`
    - :kbd:`3`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:user_name`
    - :kbd:`3`
  * - :kbd:`Substitution value:User:User ID`
    - :kbd:`3`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:user_id`
    - :kbd:`3`
  * - :kbd:`Substitution value:User:Password`
    - :kbd:`3`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:password`
    - :kbd:`3`
  * - :kbd:`Substitution value:User:Password setting`
    - :kbd:`3`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:password_apply`
    - :kbd:`3`
  * - :kbd:`Substitution value:User:Group`
    - :kbd:`3`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:group`
    - :kbd:`3`
  * - :kbd:`Substitution value:User:Home directory`
    - :kbd:`3`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:home_dir`
    - :kbd:`3`
  * - :kbd:`Substitution value:User:Login shell`
    - :kbd:`3`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:login_shell`
    - :kbd:`3`
  * - :kbd:`Substitution value:User:Comment`
    - :kbd:`3`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:comment`
    - :kbd:`3`
  * - :kbd:`Substitution value:User:State`
    - :kbd:`3`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:user_action`
    - :kbd:`3`
  * - :kbd:`Substitution value:User:User name`
    - :kbd:`4`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:user_name`
    - :kbd:`4`
  * - :kbd:`Substitution value:User:User ID`
    - :kbd:`4`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:user_id`
    - :kbd:`4`
  * - :kbd:`Substitution value:User:Password`
    - :kbd:`4`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:password`
    - :kbd:`4`
  * - :kbd:`Substitution value:User:Password setting`
    - :kbd:`4`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:password_apply`
    - :kbd:`4`
  * - :kbd:`Substitution value:User:Group`
    - :kbd:`4`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:group`
    - :kbd:`4`
  * - :kbd:`Substitution value:User:Home directory`
    - :kbd:`4`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:home_dir`
    - :kbd:`4`
  * - :kbd:`Substitution value:User:Login shell`
    - :kbd:`4`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:login_shell`
    - :kbd:`4`
  * - :kbd:`Substitution value:User:Comment`
    - :kbd:`4`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:comment`
    - :kbd:`4`
  * - :kbd:`Substitution value:User:State`
    - :kbd:`4`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:user_action`
    - :kbd:`4`
  * - :kbd:`...`
    - :kbd:`...`
    - :kbd:`...`
    - :kbd:`...`
    - :kbd:`...`
    - :kbd:`...`
  * - :kbd:`Substitution value:User:User name`
    - :kbd:`10`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:user_name`
    - :kbd:`10`
  * - :kbd:`Substitution value:User:User ID`
    - :kbd:`10`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:user_id`
    - :kbd:`10`
  * - :kbd:`Substitution value:User:Password`
    - :kbd:`10`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:password`
    - :kbd:`10`
  * - :kbd:`Substitution value:User:Password setting`
    - :kbd:`10`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:password_apply`
    - :kbd:`10`
  * - :kbd:`Substitution value:User:Group`
    - :kbd:`10`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:group`
    - :kbd:`10`
  * - :kbd:`Substitution value:User:Home directory`
    - :kbd:`10`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:home_dir`
    - :kbd:`10`
  * - :kbd:`Substitution value:User:Login shell`
    - :kbd:`10`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:login_shell`
    - :kbd:`10`
  * - :kbd:`Substitution value:User:Comment`
    - :kbd:`10`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:comment`
    - :kbd:`10`
  * - :kbd:`Substitution value:User:State`
    - :kbd:`10`
    - :kbd:`Value type`
    - :kbd:`User Management`
    - :kbd:`User Management:user_action`
    - :kbd:`10`

Registering Devices
-------------------

| The server that is the work target is web01, which was registered in the :doc:`previous scenario <Legacy_scenario1>`, so no work is required here.


Adding Users
======================

| Execute the Movement to add users and groups.

Creating the Operation Outline
------------------------------

| First, draw up a work plan.

.. list-table:: Work policy
   :widths: 5 10
   :header-rows: 0

   * - Work date and time
     - 2024/04/04 12:00:00
   * - Work target
     - web01(RHEL8)
   * - Work content
     - Add users to web server

Registering the Operation Outline
---------------------------------

| From :menuselection:`Basic Console --> Operation List`, register the work date and time and the work name.

.. figure:: /images/learn/quickstart/Legacy_answer1/オペレーション登録.png
   :width: 1200px
   :alt: Conductor task execution

.. list-table:: Operation registration content
   :widths: 15 10
   :header-rows: 1

   * - Operation name
     - Scheduled date for execution
   * - :kbd:`Add users to web server`
     - :kbd:`2024/04/04 12:00:00`


Setting Parameters
------------------

| From :menuselection:`Input --> Group`, register the parameters for the groups.

.. figure:: /images/learn/quickstart/Legacy_answer1/グループのパラメータ登録.png
   :width: 1200px
   :alt: Registering group parameters

.. list-table:: Setting values for the group parameters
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
    - Group name
    - Group ID
    - State
  * - web01
    - :kbd:`2023/04/04 12:00:00_Add users to web server`
    - :kbd:`1`
    - :kbd:`www`
    - :kbd:`10001`
    - :kbd:`present`
  * - web01
    - :kbd:`2023/04/04 12:00:00_Add users to web server`
    - :kbd:`2`
    - :kbd:`app`
    - :kbd:`10002`
    - :kbd:`present`

| From :menuselection:`Input --> User`, register the parameters for the users.

.. figure:: /images/learn/quickstart/Legacy_answer1/ユーザーのパラメータ登録_1.png
   :width: 1200px
   :alt: Registering user parameters

.. figure:: /images/learn/quickstart/Legacy_answer1/ユーザーのパラメータ登録_2.png
   :width: 1200px
   :alt: Registering user parameters

.. list-table:: Setting values for the user parameters
  :widths: 5 20 5 5 5 5 5 5 10 5 10 5
  :header-rows: 2

  * - Hostname
    - Operation
    - Substitution order
    - Parameter
    -
    -
    -
    -
    -
    -
    -
    -
  * -
    - Operation name
    -
    - User name
    - User ID
    - Password
    - Password setting
    - Group
    - Home directory
    - Login shell
    - Comment
    - State
  * - web01
    - :kbd:`2024/04/04 12:00:00_Add users to web server`
    - :kbd:`1`
    - :kbd:`wwwuser01`
    - :kbd:`10001`
    - :kbd:`password01`
    - :kbd:`True`
    - :kbd:`www`
    - :kbd:`/home/wwwuser01`
    - :kbd:`/bin/bash`
    - :kbd:`Web server maintainer`
    - :kbd:`present`
  * - web01
    - :kbd:`2024/04/04 12:00:00_Add users to web server`
    - :kbd:`2`
    - :kbd:`wwwuser02`
    - :kbd:`10002`
    - :kbd:`password02`
    - :kbd:`True`
    - :kbd:`www`
    - :kbd:`/home/wwwuser02`
    - :kbd:`/bin/bash`
    - :kbd:`Web server maintainer`
    - :kbd:`present`
  * - web01
    - :kbd:`2024/04/04 12:00:00_Add users to web server`
    - :kbd:`3`
    - :kbd:`appuser01`
    - :kbd:`20001`
    - :kbd:`password01`
    - :kbd:`True`
    - :kbd:`app`
    - :kbd:`/home/appuser01`
    - :kbd:`/bin/bash`
    - :kbd:`Application server maintainer`
    - :kbd:`present`
  * - web01
    - :kbd:`2024/04/04 12:00:00_Add users to web server`
    - :kbd:`4`
    - :kbd:`appuser02`
    - :kbd:`20002`
    - :kbd:`password02`
    - :kbd:`True`
    - :kbd:`app`
    - :kbd:`/home/appuser02`
    - :kbd:`/bin/bash`
    - :kbd:`Application server maintainer`
    - :kbd:`present`

Executing the Operation
-----------------------

1. Pre-check

   | Check the current state of the server.

   | Check the list of groups.

   .. code-block:: bash
      :caption: Command

      # Get the list of groups
      cat /etc/group|grep -E "www|app"

   .. code-block:: bash
      :caption: Execution result

      # Nothing is displayed

   | Check the list of users.

   .. code-block:: bash
      :caption: Command

      # Get the list of users
      cat /etc/passwd|grep -E "www|app"

   .. code-block:: bash
      :caption: Execution result

      # Nothing is displayed

2. Execute the operation

   | From :menuselection:`Ansible-Legacy --> Task Execution`, select the :kbd:`User Management` Movement and click :guilabel:` Task Execution`.
   | Next, in :menuselection:`Task Execution Settings`, select :kbd:`Add users to web server` for the operation and click :guilabel:`Task Execution`.

   | The :menuselection:`Check operation status` screen opens. After execution is completed, confirm that the status is "Completed".

.. figure:: /images/learn/quickstart/Legacy_answer1/作業実行.png
   :width: 1200px
   :alt: Task execution

1. Post-check

   | Log in to the server again and confirm that the following groups and users have been set.

   | Check the list of groups.

   .. code-block:: bash
      :caption: Command

      # Get the list of groups
      cat /etc/group|grep -E "app|www"

   .. code-block:: bash
      :caption: Execution result

      www:x:10001:
      app:x:10002:

   | Check the list of users.

   .. code-block:: bash
      :caption: Command

      # Get the list of users
      cat /etc/passwd|grep -E "app|www"

   .. code-block:: bash
      :caption: Execution result

      wwwuser01:x:10001:10001:Web server mainterner:/home/wwwuser01:/bin/bash
      wwwuser02:x:10002:10001:Web server mainterner:/home/wwwuser02:/bin/bash
      appuser01:x:20001:10002:Application server mainterner:/home/appuser01:/bin/bash
      appuser02:x:20002:10002:Application server mainterner:/home/appuser02:/bin/bash


(Reference) Adding to an Existing Job Flow
==========================================

| In this exercise, the user configuration work was performed directly from the Movement without using a job flow, but of course a job flow can also be used.
| By incorporating the Movement created in this exercise into the series of server building work performed up to the job flow scenario, you can assemble a series of work flows such as hostname registration, package installation, and user registration.
| The flow of work in this case is as follows.

1. Create the job flow
2. Register the operation
3. Register the hostname parameter (no parameter change)
4. Register the package parameters (no parameter change)
5. Register the group parameters
6. Register the user parameters
7. Execute the job flow

| .
| However, in Exastro IT Automation, parameters must be registered for each combination of operation and device. Therefore, as in this case, even though only groups and users are being configured, you must also set other parameters such as the hostname and packages.

| In such cases, by using individual operations, you can set an operation for each Movement.
| However, when individual operations are used, parameters are managed by operations different from the operation at execution time, which may make it harder to get an overview of the parameters in operation.

Editing and Executing the Job Flow (Failure Example)
----------------------------------------------------

| From :menuselection:`Conductor --> Conductor class list`, click :guilabel:`Details` for :kbd:`Server Build` and edit the job flow.

| 1. Click :guilabel:` Edit` at the top of the screen to switch to update mode.
| 2. The :kbd:`User Management` Movement you created is in the lower-right pane. Drag and drop it to the center of the screen.
| 3. Reconnect the Nodes as follows.

.. list-table:: Connections between objects
   :widths: 10 10
   :header-rows: 1

   * - OUT
     - IN
   * - :kbd:`Start`
     - :kbd:`Set hostname`
   * - :kbd:`Set hostname`
     - :kbd:`Package management`
   * - :kbd:`Package management`
     - :kbd:`User Management`
   * - :kbd:`User Management`
     - :kbd:`End`


| 4. Click :guilabel:` Update` at the top of the screen.
| 5. From :menuselection:`Conductor --> Conductor class edit/execute`, click :guilabel:` Select`.
| 6. Select the :kbd:`Server Build` Conductor and click :guilabel:`Confirm Selection`.
| 7. Select :kbd:`Add users to web server` for the operation and click :guilabel:`Task Execution`.

.. figure:: /images/learn/quickstart/Legacy_answer1/コンダクター実行失敗例.gif
   :width: 1200px
   :alt: Execution failure

| The :menuselection:`Conductor confirmation` screen opens, and the Set hostname Movement should result in ERROR, which is an unexpected error.
| This behavior occurs because there is no hostname parameter associated with :kbd:`Add users to web server`.

Editing and Executing the Job Flow (Success Example)
----------------------------------------------------

| From :menuselection:`Conductor --> Conductor class list`, click :guilabel:`Details` for :kbd:`Server Build` and edit the job flow again.

| 1. Click :guilabel:` Edit` at the top of the screen to switch to update mode.
| 2. The :kbd:`User Management` Movement you created is in the lower-right pane. Drag and drop it to the center of the screen.
| 3. Set individual operations for each Node as follows.

.. list-table:: Individual operation settings
   :widths: 10 10
   :header-rows: 1

   * - Movement
     - Operation name
   * - :kbd:`Set hostname`
     - :kbd:`RHEL8 hostname change`
   * - :kbd:`Package management`
     - :kbd:`RHEL8 package management`
   * - :kbd:`User Management`
     - :kbd:`Add users to web server`

| 4. Click :guilabel:` Update` at the top of the screen.
| 5. From :menuselection:`Conductor --> Conductor class edit/execute`, click :guilabel:` Select`.
| 6. Select the :kbd:`Server Build` Conductor and click :guilabel:`Confirm Selection`.
| 7. Select :kbd:`Add users to web server` for the operation and click :guilabel:`Task Execution`.

.. figure:: /images/learn/quickstart/Legacy_answer1/コンダクター実行成功例.gif
   :width: 1200px
   :alt: Execution success

| The :menuselection:`Conductor confirmation` screen opens. After execution is completed, confirm that the status of all Movements is "Done".

Summary
=======

| In this scenario, an exercise was performed to review the scenarios so far.
| We also introduced individual operations as one means of parameter linkage in Conductor.
| For more detailed information, refer to :doc:`../../../manuals/index`.
