===============
Ansible Common
===============

Introduction
============
| This document describes the common functions and operating procedures of the Ansible driver.

Ansible driver overview
=======================

| This chapter describes Ansible Core, Ansible Automation Controller, Ansible Automation Platform (Cloud), Ansible Execution Agent, and the Ansible driver.

About Ansible Core
------------------

| Ansible Core is an automation tool for building platforms (PF) that makes it easy to deploy applications and systems to a large number of build targets.
| In Ansible Core, you describe routine processing as tasks in a YAML-format text file called a Playbook, and have Ansible Core execute it to achieve a variety of processing.
| Tasks are linked to processing programs called modules, which allow you to control a variety of devices.
| For details about Ansible Core, refer to the official Ansible documentation.

About Ansible Automation Controller
-----------------------------------

| Ansible Automation Controller is a management platform that extends Ansible, the PF build automation tool, with functions such as access control, job scheduling, and task visualization.
| You can run Ansible by creating a "job template" from a combination of a "project", an "inventory", and a "credential".
| By combining multiple "job templates" to create a "workflow job template", you can express more diverse work flows.
| For details about Ansible Automation Controller, refer to the official Ansible Automation Controller documentation.
| For the versions of Ansible Automation Controller supported by ITA, refer to :doc:`../../configuration/ansible/ansible_automation_platform`.
| Note that syntax supporting the latest versions may not be usable.

About Ansible Automation Platform (Cloud)
-----------------------------------------

| This is the same as Ansible Automation Controller above, but it supports the Red Hat Ansible Automation Platform (Managed Service) edition.
| SSH is not required for ITA-specific asset linkage.
| For the configuration and linkage of ITA-specific assets, refer to ":ref:`ansible_overview_aap_cloud`".
| For details about Ansible Automation Platform, refer to the latest manuals of the service provider (Red Hat or each cloud vendor).
| For the versions of Ansible Automation Platform supported by ITA, refer to :doc:`../../configuration/ansible/ansible_automation_platform`.


About Ansible Execution Agent
-----------------------------
| Ansible Execution Agent is a server dedicated to running Ansible, independent of ITA.
| It builds the execution environment (container) required to run Playbooks in cooperation with ITA using Ansible-builder, and runs Playbooks through the execution environment (container) using Ansible-runner.
| An Ansible Execution Agent is prepared for each workspace.
| A redundant configuration can be built by preparing multiple Ansible Execution Agents in the same workspace.

.. image:: /images/ja/diagram/ansible_agent_overview.png
   :width: 6.68819in
   :height: 3.35972in
   :alt: Configuration diagram of Ansible Execution Agent

About Ansible driver
--------------------

| The Ansible driver is an ITA function that, for each server, storage, and network device registered in ITA as a work target, lets you select whether to go through Ansible Core, Ansible Automation Controller, or Ansible Execution Agent, and automatically performs Playbook processing.

.. image:: /images/ja/diagram/ansible_overview.png
   :width: 6.68819in
   :height: 3.35972in
   :alt: Exastro overview

| The Ansible driver provides the following three modes according to the purpose.

#. | **Legacy mode**
   | Applies settings to various hosts using standard Ansible functions.
   | Build code is registered as individual YAML files, and work patterns are composed of combinations of them.
   | It is intended for tasks such as environment configuration of servers, storage, and network devices.

#. | **Legacy Role mode**
   | As with Legacy mode, applies settings to various hosts using standard Ansible functions.
   | Build code is registered as a package, and work patterns are composed of combinations of Roles.
   | It is intended for installing products and building environments using Role packages provided by product divisions and others.

#. | **Pioneer mode**
   | Adds an original module to Ansible and enables applying settings through interactive dialogs.
   | It supports servers, storage, and network devices that can be logged in to via Telnet or SSH. Because direct interaction with the work target is required, appropriate IT skills are needed.


.. _ansible_common_variable_handling:

Variable handling in the Ansible driver
=======================================

| In the Ansible driver, you can set the specific values of variables in a Playbook from ITA.

Types of variables
------------------

| There are the following seven types of variables in a Playbook that can be handled as ITA variables.


Normal variable
^^^^^^^^^^^^^^^

| A variable for which one specific value can be defined for a variable name.
|
| e.g.) Description example in a Playbook

.. code-block:: yaml

   # Variable definition example in Ansible-LegacyRole
   user: user1

   # Description example in a Playbook
   - name: Create user
     user:
       name: "{{ user }}"

|

Multiple-value variable
^^^^^^^^^^^^^^^^^^^^^^^

| A variable for which multiple specific values can be defined for a variable name.
|
| e.g.) Description example in a Playbook

.. code-block:: yaml

   # Variable definition example in Ansible-LegacyRole
   users:
     - user1
     - user2

   # Description example in a Playbook
   - name: Create user
     user:
       name: "{{ item }}"
     with_items: "{{ users }}"

|

Nested variable
^^^^^^^^^^^^^^^

| A hierarchical variable.
| Nested variables can be handled only in Ansible-LegacyRole.
|
| e.g.) Description example in a Playbook

.. code-block:: yaml

   # Variable definition example in Ansible-LegacyRole
   users:
     - name: user3
       groups: root
     - name: user4
       groups: root

   # Description example in a Playbook
   - name: Create user
     user:
       name: "{{ item.name }}"
     with_items: "{{ users }}"

|

Global variable
^^^^^^^^^^^^^^^

| A variable registered from :menuselection:`Ansible Common --> Global variable list`.

| Defining a variable as a global variable prevents duplicated settings and makes management easier when changes are needed.

| This is useful for centrally managing information that is used in common by multiple Playbooks and tasks.

| Global variables can be used in the IaC and templates registered in the following.

* :menuselection:`Ansible Common --> Template management`
* :menuselection:`Ansible-Legacy --> Playbook files`
* :menuselection:`Ansible-Pioneer --> Dialog file collection`
* :menuselection:`Ansible-LegacyRole --> Role package list`

| e.g.) Description example in a Playbook

.. code-block:: yaml

   - command: echo {{ GBL_user }}

|

.. tip::
    | Examples of using global variables are given below.

    * Configuration information: Configuration information common to the entire environment, etc.

Global variable (sensitive)
^^^^^^^^^^^^^^^^^^^^^^^^^^^

| A variable registered from :menuselection:`Ansible Common --> Global variable list (sensitiv)`.
| It is used in the same way as :menuselection:`Global variable list`, but it is stored encrypted.
| When used in an Ansible run, it is used through ansible-vault.


| e.g.) Description example in a Playbook

.. code-block:: yaml

   - name: Get access token
     uri:
       url: "http://platform-auth:8000/auth/realms/{{ ITA_DFLT_Organization_ID }}/protocol/openid-connect/token"
       method: POST
       body_format: form-urlencoded
       body:
         client_id: "_{{ ITA_DFLT_Organization_ID }}-api"
         grant_type: "refresh_token"
         refresh_token: "{{ GBL_Refresh_Token }}"
     register: ITA_DFLT_Response


.. tip::
    Examples of using global variables (sensitive) are given below.

    * Credentials: User names, passwords, etc. used in common by multiple servers.
    * API keys: Sensitive information for which security and management are important, such as API keys required for linking with external services.



Template embedded variable
^^^^^^^^^^^^^^^^^^^^^^^^^^

| A variable registered from :menuselection:`Ansible Common --> Template management`.

| e.g.) Description example in a Playbook

.. code-block:: yaml

   - template: src={{ TPF_SAMPLE }} dest=/tmp/SAMPLE.txt

|

File embedded variable
^^^^^^^^^^^^^^^^^^^^^^

| A variable registered from :menuselection:`Ansible Common --> File list`.

| e.g.) Description example in a Playbook

.. code-block:: yaml

   - copy: src={{ CPF_SAMPLE }} dest=/tmp/SAMPLE.txt


.. _ansible_common_ita_original_variable:

ITA original variables
^^^^^^^^^^^^^^^^^^^^^^

| Variables defined uniquely by ITA.

Device list
***********

|  The following items of :menuselection:`Basic Console --> Device list` can be handled as variables.

.. list-table::
   :widths: 50 80
   :header-rows: 1
   :align: left

   * - Item name
     - Variable name
   * - Host name
     - __inventory_hostname__
   * - DNS host name
     - __dnshostname__
   * - IP address
     - __ipaddress__
   * - Protocol
     - __loginprotocol__
   * - Login user ID
     - __loginuser__
   * - Login password
     - __loginpassword__

.. tip::
  | The "__" before and after the variable name is two half-width underscores.

| These are variables that can be used when the items of :menuselection:`Ansible Common --> Device list` are set.\
  If the items are not set and the work is executed from :menuselection:`Each mode --> Work execution`, an error occurs.


Movement ID
***********

| The :menuselection:`Movement ID` of the :menuselection:`Each mode --> Movement list` selected at work execution can be handled as a variable.

.. list-table::
   :widths: 50 80
   :header-rows: 1
   :align: left

   * - Item name
     - Variable name
   * - Movement ID
     - __movement_id__

Operation
*********

| The :menuselection:`Operation ID` of the :menuselection:`Basic Console --> Operation list` selected at work execution can be handled as a variable.

.. list-table::
   :widths: 50 80
   :header-rows: 1
   :align: left

   * - Item name
     - Variable name
   * - Operation
     - __operation__
   * - Scheduled operation date and time
     - __operation_datetime__
   * - Operation ID
     - __operation_id__
   * - Operation name
     - __operation_name__


| Set value : "YYYY/MM/DD HH:MM"_"Operation ID":"Operation name"
| YYYY/MM/DD HH:MM: The :menuselection:`Scheduled date for execution` of :menuselection:`Basic Console --> Operation list`
| Operation ID: The :menuselection:`Operation ID` of :menuselection:`Basic Console --> Operation list`
| Operation name: The :menuselection:`Operation name` of :menuselection:`Basic Console --> Operation list`
|

Execution instance ID
*********************

| The :menuselection:`Execution No.` of the :menuselection:`Each mode --> Check operation status` generated at work execution can be handled as a variable.

.. list-table::
   :widths: 50 80
   :header-rows: 1
   :align: left

   * - Item name
     - Variable name
   * - Execution instance ID
     - __execution_no__


Conductor instance ID
*********************

| The :menuselection:`Conductor instance ID` of :menuselection:`Conductor --> Conductor confirmation` generated at Conductor execution can be handled as a variable.
| For details about Conductor, refer to ":doc:`../it_automation_base/conductor`".

.. list-table::
   :widths: 50 80
   :header-rows: 1
   :align: left

   * - Item name
     - Variable name
   * - Conductor instance ID
     - __conductor_id__

| __conductor_id__ is a variable that can be used when Conductor is executed.
|  If the work is executed from :menuselection:`Each mode --> Work execution`, an error occurs.
|

Data linkage
************

| The working directory path at work execution can be handled as the following variable.

.. list-table::
   :widths: 50 80
   :header-rows: 1
   :align: left

   * - Item name
     - Variable name
   * - Working directory path
     - __workflowdir__

| By creating a file under the working directory path in a Playbook, you can download the file from the :menuselection:`Result data` of :menuselection:`Each mode --> Execution list`.
|

| The directory path shared by each Movement at Conductor execution can be handled as the following variable.

.. list-table::
   :widths: 50 80
   :header-rows: 1
   :align: left

   * - Item name
     - Variable name
   * - Conductor working directory path
     - __conductor_workflowdir__

| By creating a file under the Conductor working directory path in a Playbook, files can be shared between Movements in Conductor.
| If the work is executed from :menuselection:`Each mode --> Work execution`, the same path as __workflowdir__ is set.
|

.. warning::
  | Files cannot be shared via __conductor_workflowdir__ between Movements executed in parallel using a Parallel branch.
  | File sharing via __conductor_workflowdir__ is possible only with subsequent Movements that are not in a parallel relationship.


|
| The file path of the status file referenced by the :menuselection:`Status file branch node` in :menuselection:`Conductor --> Conductor class edit/execute` can be handled as the following variable.
| For details about the :menuselection:`Status file branch node`, refer to ":doc:`../it_automation_base/conductor`".

.. list-table::
   :widths: 50 80
   :header-rows: 1
   :align: left

   * - Item name
     - Variable name
   * - Status file path
     - __movement_status_filepath__

|

| Each file path used by the collection function can be handled as the following variables.
| For details about the collection function, refer to ":doc:`./collect`".

.. list-table::
   :widths: 50 80
   :header-rows: 1
   :align: left

   * - Item name
     - Variable name
   * - Path of "_parameters" in the working directory (in)
     - __parameters_dir_for_epc__
   * - Path of "_parameters_file" in the working directory (in)
     - __parameters_file_dir_for_epc__
   * - Path of "_parameters" in the work result directory (out)
     - __parameter_dir__
   * - Path of "_parameters_file" in the work result directory (out)
     - __parameters_file_dir__

| "_parameters": For storing source files (parameters)
| "_parameters_file": For storing collected files
| * File placement when the parameter target is a file upload column
|

Organization management
***********************

| Values used for organization management can be handled as the following variables.

.. list-table::
   :widths: 50 80
   :header-rows: 1
   :align: left

   * - Item name
     - Variable name
   * - Organization ID
     - __organization_id__
   * - Workspace ID
     - __workspace_id__
   * - Public endpoint for services
     - __external_url__

Extracting Variables and Registering Concrete Values
----------------------------------------------------


.. _ansible_common_var_listup:

Materials Subject to Variable Extraction
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| When a material subject to variable extraction is registered, variables are extracted from the registered information.

.. table:: Menus and Items Subject to Variable Extraction
   :widths: 20 40 20 20 20 60
   :align: left

   +-----------------------+--------------------------------------+----------------+----------------+--------------------+---------------------------------------------------------------------------------+
   | Menu                  | Item                                 |                         Mode                         | Format for variable extraction                                                  |
   |                       |                                      +----------------+----------------+--------------------+                                                                                 |
   |                       |                                      | Ansible-Legacy | Ansible-Pioneer| Ansible-LegacyRole |                                                                                 |
   +=======================+======================================+================+================+====================+=================================================================================+
   | Playbook files        | Playbook Material                    | ○              | ×              | ×                  | For details, see :ref:`ansible_common_legacy_var_listup`.                       |
   +-----------------------+--------------------------------------+----------------+----------------+--------------------+---------------------------------------------------------------------------------+
   | Dialog File           | Dialog File Material                 | ×              | ○              | ×                  | For details, see :ref:`ansible_common_pioneer_var_listup`.                      |
   | Collection            |                                      |                |                |                    |                                                                                 |
   +-----------------------+--------------------------------------+----------------+----------------+--------------------+---------------------------------------------------------------------------------+
   | Role package list     | Role package file (ZIP format)       | ×              | ×              | ○                  | For details, see :ref:`ansible_common_legacyrole_var_listup`.                   |
   | Management            |                                      |                |                |                    |                                                                                 |
   +-----------------------+--------------------------------------+----------------+----------------+--------------------+---------------------------------------------------------------------------------+
   | Template Management   | Variable Definition                  | ○              | ○              | ○                  | For details, see :ref:`ansible_common_template_list`.                           |
   +-----------------------+--------------------------------------+----------------+----------------+--------------------+---------------------------------------------------------------------------------+
   | Device List           | Inventory File Additional Options    | ○              | ×              | ○                  | For details, see :ref:`ansible_common_option_var_listup`.                       |
   +-----------------------+--------------------------------------+----------------+----------------+--------------------+---------------------------------------------------------------------------------+
   | Movement List         | Header Section                       | ○              | ×              | ○                  | For details, see :ref:`ansible_common_option_var_listup`.                       |
   +-----------------------+--------------------------------------+----------------+----------------+--------------------+---------------------------------------------------------------------------------+
   | Parameter Sheet       | Items for which Template Management  | ○              | ○              | ○                  | For details, see :ref:`ansible_common_template_list`.                           |
   |                       | is selected from a pull-down         |                |                |                    |                                                                                 |
   +-----------------------+--------------------------------------+----------------+----------------+--------------------+---------------------------------------------------------------------------------+

.. tip:: |  ○: Extraction target  ×: Not an extraction target

.. _ansible_common_legacy_var_listup:

Variable Types and Formats Subject to Extraction in Playbook Materials
**********************************************************************

| The types and formats of variables subject to variable extraction in :menuselection:`Playbook Material` under :menuselection:`Ansible-Legacy --> Playbook files` are shown in the following table.

.. table::  Variable Types and Formats Subject to Extraction in Playbook Materials
   :widths: 4 8 16
   :align: left

   +-------------------------------+--------------------------------------+------------------------------------------------------------------------------------------+
   | Variable                      | Format                               | Concrete value setting                                                                   |
   +===============================+======================================+==========================================================================================+
   | Normal variable               | .. code-block:: yaml                 | Register concrete values from :menuselection:`Ansible-Legacy --> Substitution Value      |
   |                               |                                      | Auto-Registration Settings`. If :menuselection:`Substitution Order` in                   |
   | Multi-value variable          |    {{△vvv△}}                         | :menuselection:`Ansible-Legacy --> Substitution Value Auto-Registration Settings` is     |
   |                               |                                      | entered, the variable is treated as a multi-value variable.                              |
   |                               |    {{△vvv△|△filter△}}                |                                                                                          |
   |                               |                                      |                                                                                          |
   +-------------------------------+--------------------------------------+------------------------------------------------------------------------------------------+
   | Global variable               | .. code-block:: yaml                 | Register concrete values from :menuselection:`Ansible Common --> Global variable list`.  |
   |                               |                                      |                                                                                          |
   |                               |    {{△GBL_xxx△}}                     |                                                                                          |
   |                               |                                      |                                                                                          |
   |                               |    {{△GBL_xxx△|△filter△}}            |                                                                                          |
   |                               |                                      |                                                                                          |
   +-------------------------------+--------------------------------------+------------------------------------------------------------------------------------------+
   | Global variable               | .. code-block:: yaml                 | Register concrete values from :menuselection:`Ansible Common -->                         |
   | (Sensitive)                   |                                      | Global variable list (sensitiv)`.                                                        |
   |                               |    {{△GBL_xxx△}}                     |                                                                                          |
   |                               |                                      |                                                                                          |
   |                               |    {{△GBL_xxx△|△filter△}}            |                                                                                          |
   |                               |                                      |                                                                                          |
   +-------------------------------+--------------------------------------+------------------------------------------------------------------------------------------+
   | Template embed                | .. code-block:: yaml                 | Register concrete values from :menuselection:`Ansible Common --> Template Management`.   |
   | variable                      |                                      |                                                                                          |
   |                               |    {{△TPF_xxx△}}                     |                                                                                          |
   |                               |                                      |                                                                                          |
   |                               |    {{△TPF_xxx△|△filter△}}            |                                                                                          |
   |                               |                                      |                                                                                          |
   +-------------------------------+--------------------------------------+------------------------------------------------------------------------------------------+
   | File embed                    | .. code-block:: yaml                 | Register concrete values from :menuselection:`Ansible Common --> File list`.             |
   | variable                      |                                      |                                                                                          |
   |                               |    {{△CPF_xxx△}}                     |                                                                                          |
   |                               |                                      |                                                                                          |
   |                               |    {{△CPF_xxx△|△filter△}}            |                                                                                          |
   |                               |                                      |                                                                                          |
   +-------------------------------+--------------------------------------+------------------------------------------------------------------------------------------+
   | ITA-specific                  |                                      | For details, see :ref:`ansible_common_ita_original_variable`.                            |
   | variable                      |                                      |                                                                                          |
   +-------------------------------+--------------------------------------+------------------------------------------------------------------------------------------+

.. tip:: | Notes on variable names
    | △: Half-width space
    | vvv: Half-width alphanumeric characters and underscores ( _ ), up to 255 bytes
    | xxx: Half-width alphanumeric characters and underscores ( _ ), up to 251 bytes


.. _ansible_common_pioneer_var_listup:

Variable Types and Formats Subject to Extraction in Dialog File Materials
*************************************************************************

| The types and formats of variables subject to variable extraction in :menuselection:`Dialog File Material` under :menuselection:`Ansible-Pioneer --> Dialog File Collection` are shown in the following table.

.. table::  Variable Types and Formats Subject to Extraction in Dialog File Materials
   :widths: 4 8 16
   :align: left

   +-------------------------------+--------------------------------------+------------------------------------------------------------------------------------------+
   | Variable                      | Format                               | Concrete value setting                                                                   |
   +===============================+======================================+==========================================================================================+
   | Normal variable               | .. code-block:: yaml                 | Register concrete values from :menuselection:`Ansible-Pioneer --> Substitution Value     |
   |                               |                                      | Auto-Registration Settings`. If :menuselection:`Substitution Order` in                   |
   | Multi-value variable          |    {{△vvv△}}                         | :menuselection:`Ansible-Pioneer --> Substitution Value Auto-Registration Settings` is    |
   |                               |                                      | entered, the variable is treated as a multi-value variable.                              |
   +-------------------------------+--------------------------------------+------------------------------------------------------------------------------------------+
   | Global variable               | .. code-block:: yaml                 | Register concrete values from :menuselection:`Ansible Common --> Global variable list`.  |
   |                               |                                      |                                                                                          |
   |                               |    {{△GBL_xxx△}}                     |                                                                                          |
   |                               |                                      |                                                                                          |
   +-------------------------------+--------------------------------------+------------------------------------------------------------------------------------------+
   | Global variable               | .. code-block:: yaml                 | Register concrete values from :menuselection:`Ansible Common -->                         |
   | (Sensitive)                   |                                      | Global variable list (sensitiv)`.                                                        |
   |                               |    {{△GBL_xxx△}}                     |                                                                                          |
   |                               |                                      |                                                                                          |
   +-------------------------------+--------------------------------------+------------------------------------------------------------------------------------------+
   | Template embed                | .. code-block:: yaml                 | Register concrete values from :menuselection:`Ansible Common --> Template Management`.   |
   | variable                      |                                      |                                                                                          |
   |                               |    {{△TPF_xxx△}}                     |                                                                                          |
   |                               |                                      |                                                                                          |
   +-------------------------------+--------------------------------------+------------------------------------------------------------------------------------------+
   | File embed                    | .. code-block:: yaml                 | Register concrete values from :menuselection:`Ansible Common --> File list`.             |
   | variable                      |                                      |                                                                                          |
   |                               |    {{△CPF_xxx△}}                     |                                                                                          |
   |                               |                                      |                                                                                          |
   +-------------------------------+--------------------------------------+------------------------------------------------------------------------------------------+
   | ITA-specific                  |                                      | For details, see :ref:`ansible_common_ita_original_variable`.                            |
   | variable                      |                                      |                                                                                          |
   +-------------------------------+--------------------------------------+------------------------------------------------------------------------------------------+

.. tip:: | Notes on variable names
    | △: Half-width space
    | vvv: Half-width alphanumeric characters and underscores ( _ ), up to 255 bytes
    | xxx: Half-width alphanumeric characters and underscores ( _ ), up to 251 bytes


.. _ansible_common_legacyrole_var_listup:

Variable Types and Formats Subject to Extraction in Role Package Files (ZIP Format)
***********************************************************************************

| The types and formats of variables subject to variable extraction in :menuselection:`Role Package File (ZIP Format)` under :menuselection:`Ansible-LegacyRole --> Role package list` are shown in the following table.

.. table::  Variable Types and Formats Subject to Extraction in Role Package Files (ZIP Format)
   :widths: 4 8 2 4 4 4 24
   :align: left

   +-----------------+------------------------------------------+--------------+--------------+--------------+-------+------------------------------------------------------------+
   | Variable name   | Format                                   | ITA readme   | Directory in role package           | Concrete value setting                                     |
   |                 |                                          |              |                                     |                                                            |
   |                 |                                          |              |                                     |                                                            |
   |                 |                                          |              |                                     |                                                            |
   |                 |                                          +              +--------------+--------------+-------+                                                            |
   |                 |                                          |              | defaults     | tasks        | Other |                                                            |
   |                 |                                          |              |              |              |       |                                                            |
   |                 |                                          |              |              | templates    |       |                                                            |
   |                 |                                          |              |              |              |       |                                                            |
   |                 |                                          |              |              | handlers     |       |                                                            |
   |                 |                                          |              |              |              |       |                                                            |
   |                 |                                          |              |              | meta         |       |                                                            |
   |                 |                                          |              |              |              |       |                                                            |
   +=================+==========================================+==============+==============+==============+=======+============================================================+
   | Normal variable | e.g.)                                    | ○            | ○            | ×            | ×     | Register concrete values from                              |
   |                 |                                          |              |              |              |       | :menuselection:`Ansible-LegacyRole --> Substitution Value  |
   |                 | .. code-block:: yaml                     |              |              |              |       | Auto-Registration Settings`.                               |
   |                 |                                          |              |              |              |       |                                                            |
   |                 |    vvv: value                            |              |              |              |       |                                                            |
   |                 |                                          |              |              |              |       |                                                            |
   |                 | Concrete value is optional.              |              |              |              |       |                                                            |
   |                 |                                          |              |              |              |       |                                                            |
   +-----------------+------------------------------------------+              +              +              |       +                                                            +
   | Multiple-value  | e.g.)                                    |              |              |              |       |                                                            |
   | variable        |                                          |              |              |              |       |                                                            |
   |                 | .. code-block:: yaml                     |              |              |              |       |                                                            |
   |                 |                                          |              |              |              |       |                                                            |
   |                 |    vvv:                                  |              |              |              |       |                                                            |
   |                 |      - value                             |              |              |              |       |                                                            |
   |                 |    vvv: []                               |              |              |              |       |                                                            |
   |                 |                                          |              |              |              |       |                                                            |
   |                 | Concrete value is optional.              |              |              |              |       |                                                            |
   |                 |                                          |              |              |              |       |                                                            |
   +-----------------+------------------------------------------+              +              +              |       +                                                            +
   | Nested variable | e.g.)                                    |              |              |              |       |                                                            |
   |                 |                                          |              |              |              |       |                                                            |
   |                 | .. code-block:: yaml                     |              |              |              |       |                                                            |
   |                 |                                          |              |              |              |       |                                                            |
   |                 |    vvv:                                  |              |              |              |       |                                                            |
   |                 |      - item1: value1  ← member var.      |              |              |              |       |                                                            |
   |                 |        item2: value2  ← member var.      |              |              |              |       |                                                            |
   |                 |    vvv:                                  |              |              |              |       |                                                            |
   |                 |      - array:                            |              |              |              |       |                                                            |
   |                 |          - item1: value1 ← member var.   |              |              |              |       |                                                            |
   |                 |            item2: value2 ← member var.   |              |              |              |       |                                                            |
   |                 |                                          |              |              |              |       |                                                            |
   |                 | Concrete value is optional.              |              |              |              |       |                                                            |
   |                 |                                          |              |              |              |       |                                                            |
   +-----------------+------------------------------------------+--------------+--------------+--------------+-------+------------------------------------------------------------+
   | Global variable | .. code-block:: yaml                     | ×            | ×            | ○            | ×     | Register concrete values from                              |
   |                 |                                          |              |              |              |       | :menuselection:`Ansible Common --> Global variable list`.  |
   |                 |    {{△GBL_xxx△}}                         |              |              |              |       |                                                            |
   |                 |                                          |              |              |              |       |                                                            |
   |                 |    {{△GBL_xxx△|△filter  △}}              |              |              |              |       |                                                            |
   +-----------------+------------------------------------------+              +              +              |       +------------------------------------------------------------+
   | Global variable | .. code-block:: yaml                     |              |              |              |       | Register concrete values from                              |
   | (Sensitive)     |                                          |              |              |              |       | :menuselection:`Ansible Common -->                         |
   |                 |    {{△GBL_xxx△}}                         |              |              |              |       | Global variable list (sensitiv)`.                          |
   |                 |                                          |              |              |              |       |                                                            |
   |                 |    {{△GBL_xxx△|△filter  △}}              |              |              |              |       |                                                            |
   +-----------------+------------------------------------------+              +              +              |       +------------------------------------------------------------+
   | Template embed  | .. code-block:: yaml                     |              |              |              |       | Register concrete values from                              |
   | variable        |                                          |              |              |              |       | :menuselection:`Ansible Common --> Template Management`.   |
   |                 |    {{△TPF_xxx△}}                         |              |              |              |       |                                                            |
   |                 |                                          |              |              |              |       |                                                            |
   |                 |    {{△TPF_xxx△|△filter  △}}              |              |              |              |       |                                                            |
   +-----------------+------------------------------------------+              +              +              |       +------------------------------------------------------------+
   | File embed      | .. code-block:: yaml                     |              |              |              |       | Register concrete values from                              |
   | variable        |                                          |              |              |              |       | :menuselection:`Ansible Common --> File list`.             |
   |                 |    {{△CPF_xxx△}}                         |              |              |              |       |                                                            |
   |                 |                                          |              |              |              |       |                                                            |
   |                 |    {{△CPF_xxx△|△filter  △}}              |              |              |              |       |                                                            |
   +-----------------+------------------------------------------+              +              +              |       +------------------------------------------------------------+
   | ITA-specific    |                                          |              |              |              |       | For details, see                                           |
   | variable        |                                          |              |              |              |       | :ref:`ansible_common_ita_original_variable`.               |
   +-----------------+------------------------------------------+--------------+--------------+--------------+-------+------------------------------------------------------------+

.. tip:: |  ○: Target of variable definition extraction   ×: Not a target of variable definition extraction

.. tip:: | Notes on variable names
    | △: Half-width space
    | vvv: Half-width alphanumeric characters and underscores ( _ ), up to 255 bytes
    | xxx: Half-width alphanumeric characters and underscores ( _ ), up to 251 bytes
    | For member variables, ASCII characters (0x20 to 0x7e) can be used except for the following 7 characters.
    | " . [ ] ' \\ :
    | Note that some characters cannot be used at the beginning of a variable name unless it is enclosed in quotation marks.
    | For details, refer to Yaml syntax in the official Ansible manual.

.. _ansible_common_option_var_listup:

Variable Types and Formats Subject to Extraction in Parameter Values of Inventory File Additional Options and Header Section
****************************************************************************************************************************

| The types and formats of variables subject to variable extraction in the parameter values of :menuselection:`Inventory File Additional Options` under :menuselection:`Ansible Common --> Device List` and :menuselection:`Header Section` under :menuselection:`Each Mode --> Movement List` are shown in the following table.

.. table:: Variable Types and Formats Subject to Extraction in Parameter Values
   :widths: 25 15 30 80
   :align: left

   +------------------------+----------+-------------------------------+-------------------------------------------------------------------------------------------------------------------------------+
   | Type                   | Usable   | Format                        | Concrete value setting                                                                                                        |
   +========================+==========+===============================+===============================================================================================================================+
   | Normal variable        | ○        | .. code-block:: yaml          | - For Ansible-Legacy                                                                                                          |
   |                        |          |                               |                                                                                                                               |
   | Multi-value variable   |          |    {{△vvv△}}                  | Normal variables and multi-value variables are supported.                                                                     |
   |                        |          |                               |                                                                                                                               |
   | Nested variable        |          |    {{△vvv△|△filter△}}         | If :menuselection:`Substitution Order` in :menuselection:`Ansible-Legacy --> Substitution Value Auto-Registration Settings`   |
   |                        |          |                               | is entered, the variable is treated as a multi-value variable.                                                                |
   |                        |          |                               |                                                                                                                               |
   |                        |          |                               | - For Ansible-LegacyRole                                                                                                      |
   |                        |          |                               |                                                                                                                               |
   |                        |          |                               | Normal variables, multi-value variables, and nested variables are supported.                                                  |
   |                        |          |                               |                                                                                                                               |
   |                        |          |                               | If a variable with the same name is defined in the role package registered in :menuselection:`Role Package File (ZIP Format)` |
   |                        |          |                               | under :menuselection:`Ansible-LegacyRole --> Role package list`, or in :menuselection:`Variable Definition` under             |
   |                        |          |                               | :menuselection:`Ansible Common --> Template Management`, it is treated as a variable of the defined type.                     |
   |                        |          |                               |                                                                                                                               |
   |                        |          |                               | If the variable is not defined, it is treated as a normal variable.                                                           |
   |                        |          |                               |                                                                                                                               |
   |                        |          |                               | Register concrete values from :menuselection:`Ansible-LegacyRole --> Substitution Value Auto-Registration Settings`.          |
   |                        |          |                               |                                                                                                                               |
   +------------------------+----------+-------------------------------+-------------------------------------------------------------------------------------------------------------------------------+
   | Global variable        | ×        |                               |                                                                                                                               |
   +------------------------+----------+-------------------------------+-------------------------------------------------------------------------------------------------------------------------------+
   | Global variable        | ×        |                               |                                                                                                                               |
   | (Sensitive)            |          |                               |                                                                                                                               |
   +------------------------+----------+-------------------------------+-------------------------------------------------------------------------------------------------------------------------------+
   | File embed variable    | ×        |                               |                                                                                                                               |
   +------------------------+----------+-------------------------------+-------------------------------------------------------------------------------------------------------------------------------+
   | Template embed variable| ×        |                               |                                                                                                                               |
   +------------------------+----------+-------------------------------+-------------------------------------------------------------------------------------------------------------------------------+
   | ITA-specific variable  | ○        |                               | For details, see :ref:`ansible_common_ita_original_variable`.                                                                 |
   +------------------------+----------+-------------------------------+-------------------------------------------------------------------------------------------------------------------------------+

.. tip:: | Notes on variable names
    | △: Half-width space
    | vvv: Half-width alphanumeric characters and underscores ( _ ), up to 255 bytes


Concrete Values of Variables
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Ansible-Legacy
**************

| Concrete values of extracted variables are set by entering the concrete values in items of a parameter sheet and linking them to each variable in :menuselection:`Ansible-Legacy --> Substitution Value Auto-Registration Settings`. They are output to the host variable file when a work is executed.
| The following figure shows the relationship up to the point where the concrete values of variables are output to the host variable file via :menuselection:`Ansible-Legacy --> Substitution value list` when a work is executed.
| For details on parameter sheets, see ":doc:`../create_param/menu_creation`".

.. figure:: /images/ja/diagram/hensuu_nukidashi_legacy.png
   :alt: Ansible-Legacy flow until concrete values of variables are output to the host variable file
   :width: 800px

   Ansible-Legacy flow until concrete values of variables are output to the host variable file

| ① By ":ref:`ansible_common_var_listup`", variables are extracted from the materials subject to variable extraction and become selectable in :menuselection:`Ansible-Legacy --> Substitution Value Auto-Registration Settings`.
| ② Register the concrete values of the variables to be linked in the items of the parameter sheet.
| ③ In :menuselection:`Ansible-Legacy --> Substitution Value Auto-Registration Settings`, register the links between the parameter sheet items and the variables.
| ④ When a work is executed, the information on the parameter sheet items and variables linked in :menuselection:`Ansible-Legacy --> Substitution Value Auto-Registration Settings` is reflected in :menuselection:`Ansible-Legacy --> Substitution value list` and output to the host variable file.


Ansible-Pioneer
***************

| Concrete values of extracted variables are set by entering the concrete values in items of a parameter sheet and linking them to each variable in :menuselection:`Ansible-Pioneer --> Substitution Value Auto-Registration Settings`. They are output to the host variable file when a work is executed.
| The following figure shows the relationship up to the point where the concrete values of variables are output to the host variable file via :menuselection:`Ansible-Pioneer --> Substitution value list` when a work is executed.

.. figure:: /images/ja/diagram/hensuu_nukidashi_pioneer.png
   :alt: Ansible-Pioneer flow until concrete values of variables are output to the host variable file
   :width: 800px

   Ansible-Pioneer flow until concrete values of variables are output to the host variable file

| ① By ":ref:`ansible_common_var_listup`", variables are extracted from the materials subject to variable extraction and become selectable in :menuselection:`Ansible-Pioneer --> Substitution Value Auto-Registration Settings`.
| ② Register the concrete values of the variables to be linked in the items of the parameter sheet.
| ③ In :menuselection:`Ansible-Pioneer --> Substitution Value Auto-Registration Settings`, register the links between the parameter sheet items and the variables.
| ④ When a work is executed, the information on the parameter sheet items and variables linked in :menuselection:`Ansible-Pioneer --> Substitution Value Auto-Registration Settings` is reflected in :menuselection:`Ansible-Pioneer --> Substitution value list` and output to the host variable file.

.. _ansible_common_legacy_role_var_value:

Ansible-LegacyRole
******************

| Concrete values of extracted variables are set by entering the concrete values in items of a parameter sheet and linking them to each variable in :menuselection:`Ansible-LegacyRole --> Substitution Value Auto-Registration Settings`. They are output to the host variable file when a work is executed.
| The following figure shows the relationship up to the point where the concrete values of variables are output to the host variable file via :menuselection:`Ansible-LegacyRole --> Substitution value list` when a work is executed.

.. figure:: /images/ja/diagram/hensuu_nukidashi_legacyrole.png
   :alt: Ansible-LegacyRole flow until concrete values of variables are output to the host variable file
   :width: 800px

   Ansible-LegacyRole flow until concrete values of variables are output to the host variable file

| ① By ":ref:`ansible_common_var_listup`", variables are extracted from the materials subject to variable extraction and become selectable in :menuselection:`Ansible-LegacyRole --> Substitution Value Auto-Registration Settings`.
| ② Register the concrete values of the variables to be linked in the items of the parameter sheet.
| ③ In :menuselection:`Ansible-LegacyRole --> Substitution Value Auto-Registration Settings`, register the links between the parameter sheet items and the variables.
| ④ When a work is executed, the information on the parameter sheet items and variables linked in :menuselection:`Ansible-LegacyRole --> Substitution Value Auto-Registration Settings` is reflected in :menuselection:`Ansible-LegacyRole --> Substitution value list` and output to the host variable file.

|  The concrete values of variables registered in :menuselection:`Ansible-LegacyRole --> Substitution Value Auto-Registration Settings` are output to the host variable definition file (host_vars).
| As a result, the priority of the concrete values of variables handled by Ansible is as follows.

#. | Values in the host variable definition file
#. | Values defined in the defaults variable definition file


Ansible Common Menu Structure
=============================

| This chapter describes the menu structure of Ansible Common.

Menu/Screen List
----------------

.. include:: ../../include/ansible_option_ansible-common-console-menu.rst

.. tip:: | \*1 Hidden menus are menus used for internal processing.
   | They are set as menus that are not displayed when ITA is installed.
   | To display a hidden menu, perform the restore process for each menu in :menuselection:`Management Console --> Role/Menu Link Management`. For details, refer to ":doc:`../it_automation_base/management_console`".
   | Do not register data in menus used for internal processing.


Menu Operation Instructions
===========================

| This chapter describes how to operate the Ansible Common menus.


.. _ansible_common_device_list:

Device List
-----------

#. |  Maintain (view/register/update/discard) information about target devices.
   |  When ITA is installed, the device "localhost" for local execution is registered in the Device List.
   |  When you specify "localhost" and execute a work, the work is executed within the ansible host.
   |  "localhost" cannot be used with Pioneer.

   .. figure:: /images/ja/ansible_common/devaicelist/devicelist_v2_5.png
      :width: 800px
      :alt: Submenu screen (Device List)

      Submenu screen (Device List)

#. |  Use the :guilabel:`Register` button to register information about a target device.

   .. figure:: /images/ja/ansible_common/devaicelist/registration_device_list_v2_5.gif
      :width: 800px
      :alt: Registration screen (Device List)

      Registration screen (Device List)


#. | The items on the registration screen are as follows.

   .. table:: Registration screen item list (Device List)
      :widths: 8 8 8 8 18 12 12 12
      :align: left

      +-----------------------------------+--------------------------------------------------------+-----------+--------------+-----------------+
      | Item                              | Description                                            | Required  | Input Method | Constraints     |
      |                                   |                                                        |           |              |                 |
      +===================================+========================================================+===========+==============+=================+
      | Managed system item number        | An auto-numbered 36-digit string is displayed.         | \-        | Auto input   | \-              |
      +-----------------------------------+--------------------------------------------------------+-----------+--------------+-----------------+
      | HW Device Type                    | Select the type of HW device.                          | \-        | List select  | As described    |
      |                                   |                                                        |           |              | in Description  |
      |                                   | + | NW (Network)                                       |           |              |                 |
      |                                   | + | ST (Storage)                                       |           |              |                 |
      |                                   | + | SV (Server)                                        |           |              |                 |
      |                                   |                                                        |           |              |                 |
      +-----------------------------------+--------------------------------------------------------+-----------+--------------+-----------------+
      | Host Name                         | Enter the host name.                                   | ○         | Manual input | Max 255 bytes   |
      |                                   |                                                        |           |              |                 |
      |                                   | It is treated as the inventory host during             |           |              |                 |
      |                                   | Ansible execution.                                     |           |              |                 |
      +-----------------------------------+--------------------------------------------------------+-----------+--------------+-----------------+
      | DNS Host Name                     | Enter a name that can be resolved to a host            | \-        | Manual input | Max 255 bytes   |
      |                                   | name using a DNS server.                               |           |              |                 |
      +-----------------------------------+--------------------------------------------------------+-----------+--------------+-----------------+
      | IP Address                        | Enter the IP address (IPv4 format,                     | \-        | Manual input | Max 15 bytes    |
      |                                   | xxx.xxx.xxx.xxx).                                      |           |              |                 |
      +-----------------+-----------------+--------------------------------------------------------+-----------+--------------+-----------------+
      | Login           | User            | Enter the login user.                                  | \-        | Manual input | Max 255 bytes   |
      | password        |                 |                                                        |           |              |                 |
      |                 +-----------------+--------------------------------------------------------+-----------+--------------+-----------------+
      |                 | Password        | Enter the password.                                    | \-        | Manual input | Max 255 bytes   |
      +-----------------+-----------------+--------------------------------------------------------+-----------+--------------+-----------------+
      | ssh             | ssh private key | Enter the private key file when performing key         | \-        | File select  | Max size        |
      | key auth        | file            | authentication by specifying an ssh private key file.  |           |              | 100 MB          |
      | info            |                 |                                                        |           |              |                 |
      |                 |                 | The uploaded file is encrypted and stored.             |           |              |                 |
      |                 |                 |                                                        |           |              |                 |
      |                 |                 |                                                        |           |              |                 |
      |                 |                 | * It cannot be downloaded after registration.          |           |              |                 |
      |                 +-----------------+--------------------------------------------------------+-----------+--------------+-----------------+
      |                 | Passphrase      | If a passphrase is set for the ssh private key file,   | \-        | Manual input | Max 255 bytes   |
      |                 |                 | enter the passphrase.                                  |           |              |                 |
      +--------+--------+-----------------+--------------------------------------------------------+-----------+--------------+-----------------+
      | Ansib\ | Legacy\| Authentication  | Select the authentication method used when             | \-        | List select  | As described    |
      | le \   | /Role \| Method          | Ansible core, Ansible Automation Controller, or        |           |              | in Description  |
      | usage \| usage \|                 | Ansible Execution Agent connects to the target.        |           |              |                 |
      | info   | info   |                 |                                                        |           |              |                 |
      |        |        |                 | + | Password authentication                            |           |              |                 |
      |        |        |                 |   | Entering the login password is required.           |           |              |                 |
      |        |        |                 |                                                        |           |              |                 |
      |        |        |                 | + | Key authentication (without passphrase)            |           |              |                 |
      |        |        |                 |   | Uploading the ssh private key file (id_rsa) is     |           |              |                 |
      |        |        |                 |     required.                                          |           |              |                 |
      |        |        |                 |                                                        |           |              |                 |
      |        |        |                 | + | Key authentication (with passphrase)               |           |              |                 |
      |        |        |                 |   | Uploading the ssh private key file (id_rsa) and    |           |              |                 |
      |        |        |                 |     entering the passphrase are required.              |           |              |                 |
      |        |        |                 |                                                        |           |              |                 |
      |        |        |                 | + | Password authentication (winrm)                    |           |              |                 |
      |        |        |                 |   | Enter the WinRM connection information as needed.  |           |              |                 |
      |        |        |                 |                                                        |           |              |                 |
      |        |        |                 | + | Certificate authentication (winrm)                 |           |              |                 |
      |        |        |                 |   | Uploading the winrm public key file and the winrm  |           |              |                 |
      |        |        |                 |     private key file is required.                      |           |              |                 |
      |        |        +--------+--------+--------------------------------------------------------+-----------+--------------+-----------------+
      |        |        | WinRM  | Port   | Enter the port number used for a WinRM connection to   | \-        | Manual input | 0 to 65,535     |
      |        |        | Conn.  | number | Windows Server.                                        |           |              |                 |
      |        |        | Info   |        |                                                        |           |              |                 |
      |        |        |        |        | If not entered, the default (5985: http) is used for   |           |              |                 |
      |        |        |        |        | the connection.                                        |           |              |                 |
      |        |        |        +--------+--------------------------------------------------------+-----------+--------------+-----------------+
      |        |        |        | winrm  | Enter the public key file "ansible_winrm_cert_pem"     | \-        | File select  | Max size        |
      |        |        |        | public | for a WinRM connection to Windows Server using         |           |              | 100 MB          |
      |        |        |        | key    | certificate authentication.                            |           |              |                 |
      |        |        |        | file   | * It cannot be downloaded after registration.          |           |              |                 |
      |        |        |        +--------+--------------------------------------------------------+-----------+--------------+-----------------+
      |        |        |        | winrm  | Enter the private key file "ansible_winrm_cert_key_pem"| \-        | File select  | Max size        |
      |        |        |        | private| for a WinRM connection to Windows Server using         |           |              | 100 MB          |
      |        |        |        | key    | certificate authentication.                            |           |              |                 |
      |        |        |        | file   | * It cannot be downloaded after registration.          |           |              |                 |
      |        +--------+--------+--------+--------------------------------------------------------+-----------+--------------+-----------------+
      |        | Pioneer| Protocol        | Select the protocol used when Pioneer connects to      | \-        | List select  | As described    |
      |        | usage  |                 | the target.                                            |           |              | in Description  |
      |        | info   |                 |                                                        |           |              |                 |
      |        |        |                 | + | ssh                                                |           |              |                 |
      |        |        |                 |   | For :menuselection:`Authentication Method`,        |           |              |                 |
      |        |        |                 |     select a method other than password                |           |              |                 |
      |        |        |                 |     authentication (winrm).                            |           |              |                 |
      |        |        |                 |                                                        |           |              |                 |
      |        |        |                 | + | telnet                                             |           |              |                 |
      |        |        |                 |   | Connects using telnet without using the            |           |              |                 |
      |        |        |                 |     authentication method selected in                  |           |              |                 |
      |        |        |                 |     :menuselection:`Authentication Method`.            |           |              |                 |
      |        |        |                 |   | Entering :menuselection:`User` and                 |           |              |                 |
      |        |        |                 |     :menuselection:`Password` is required.             |           |              |                 |
      |        |        |                 |                                                        |           |              |                 |
      |        |        +-----------------+--------------------------------------------------------+-----------+--------------+-----------------+
      |        |        | OS Type         | Select the OS of the target.                           | \-        | List select  | As described    |
      |        |        |                 |                                                        |           |              | in Description  |
      |        |        |                 | OS types are registered from :menuselection:`Ansible-  |           |              |                 |
      |        |        |                 | Pioneer --> OS Type`.                                  |           |              |                 |
      |        |        +-----------------+--------------------------------------------------------+-----------+--------------+-----------------+
      |        |        | LANG            | Select the LANG of the :menuselection:`Login User`.    | \-        | List select  | As described    |
      |        |        |                 |                                                        | \-        |              | in Description  |
      |        |        |                 |                                                        |           |              |                 |
      |        |        |                 | If not selected, the default "utf-8" is used.          |           |              |                 |
      |        +--------+-----------------+--------------------------------------------------------+-----------+--------------+-----------------+
      |        | Connection Options       | Enter options to set when connecting to the            | \-        | Manual input | Max 4000 bytes  |
      |        |                          | target.                                                |           |              |                 |
      |        |                          |                                                        |           |              |                 |
      |        |                          | + | For ssh connections                                |           |              |                 |
      |        |                          |   | Enter ssh options other than those set in          |           |              |                 |
      |        |                          |     :file:`/etc/ansible.cfg/ssh_args` and              |           |              |                 |
      |        |                          |     :file:`/etc/ansible/ansible.cfg`.                  |           |              |                 |
      |        |                          |                                                        |           |              |                 |
      |        |                          |                                                        |           |              |                 |
      |        |                          | + | For telnet connections                             |           |              |                 |
      |        |                          |   | Enter options for the telnet connection.           |           |              |                 |
      |        |                          |                                                        |           |              |                 |
      |        +--------------------------+--------------------------------------------------------+-----------+--------------+-----------------+
      |        | Inventory File           | If there are parameters to add to the inventory file   | \-        | Manual input | Max 4000 bytes  |
      |        | Additional Options       | created by ITA, enter them in yaml format.             |           |              |                 |
      |        |                          |                                                        |           |              |                 |
      |        |                          | Note that this is not applied in Ansible-Pioneer.      |           |              |                 |
      |        |                          |                                                        |           |              |                 |
      |        |                          |                                                        |           |              |                 |
      |        |                          | For the inventory file created by ITA, refer to        |           |              |                 |
      |        |                          | ":ref:`ansible_common_inventory_file`".                |           |              |                 |
      |        |                          |                                                        |           |              |                 |
      |        |                          |                                                        |           |              |                 |
      |        |                          | e.g.)                                                  |           |              |                 |
      |        |                          |                                                        |           |              |                 |
      |        |                          | .. code-block:: yaml                                   |           |              |                 |
      |        |                          |                                                        |           |              |                 |
      |        |                          |    ansible_connection: network_cli                     |           |              |                 |
      |        |                          |    ansible_network_os: ios                             |           |              |                 |
      |        |                          |    ansible_become: yes                                 |           |              |                 |
      |        |                          |    ansible_become_method: enable                       |           |              |                 |
      |        |                          |                                                        |           |              |                 |
      |        |                          | Each parameter value can also be written as a variable.|           |              |                 |
      |        |                          |                                                        |           |              |                 |
      |        |                          | .. code-block:: yaml                                   |           |              |                 |
      |        |                          |                                                        |           |              |                 |
      |        |                          |    ansible_become_password: '{{△vvv△}}'                |           |              |                 |
      |        |                          |                                                        |           |              |                 |
      |        |                          |    △: half-width space                                 |           |              |                 |
      |        |                          |    ': Always enclose in single or double quotes.       |           |              |                 |
      |        |                          |                                                        |           |              |                 |
      |        |                          | For details on writing parameter values as variables,  |           |              |                 |
      |        |                          | refer to ":ref:`ansible_common_option_var_listup`".    |           |              |                 |
      |        |                          |                                                        |           |              |                 |
      |        |                          |                                                        |           |              |                 |
      |        |                          | Specific values of variables are registered from       |           |              |                 |
      |        |                          | :menuselection:`Each mode --> Substitution Value       |           |              |                 |
      |        |                          | Auto-Registration Settings`.                           |           |              |                 |
      |        +--------+-----------------+--------------------------------------------------------+-----------+--------------+-----------------+
      |        | Ansi\  | Instance        | If Ansible Automation Controller is configured as a    | \-        | List select  | As described    |
      |        | ble \  | Group Name \*1  | cluster, select the instance group in which to         |           |              | in Description  |
      |        | Autom\ |                 | execute.                                               |           |              |                 |
      |        | ation \|                 |                                                        |           |              |                 |
      |        | Contr\ |                 | If not selected, the default instance group set in     |           |              |                 |
      |        | oller \|                 | Ansible Automation Controller is used.                 |           |              |                 |
      |        | usage \|                 |                                                        |           |              |                 |
      |        | info   |                 | If Ansible Automation Controller is not configured as  |           |              |                 |
      |        |        |                 | a cluster, you can leave this unselected.              |           |              |                 |
      |        |        |                 |                                                        |           |              |                 |
      |        |        +-----------------+--------------------------------------------------------+-----------+--------------+-----------------+
      |        |        | Connection Type | Select the connection type of the Ansible              | ○         | List select  | As described    |
      |        |        |                 | Automation Controller credentials.                     |           |              | in Description  |
      |        |        |                 |                                                        |           |              |                 |
      |        |        |                 | Normally, select "machine".                            |           |              |                 |
      |        |        |                 |                                                        |           |              |                 |
      |        |        |                 | Select "Network" for a Network OS, etc., for which     |           |              |                 |
      |        |        |                 | "ansible_connection must be set to local".             |           |              |                 |
      |        |        |                 |                                                        |           |              |                 |
      |        |        |                 |                                                        |           |              |                 |
      |        |        |                 | + | When "Network" is selected                         |           |              |                 |
      |        |        |                 |   | You must set Platform Options (other than          |           |              |                 |
      |        |        |                 |     ansible_connection) in                             |           |              |                 |
      |        |        |                 |     :menuselection:`Inventory File Additional Options`.|           |              |                 |
      |        |        |                 |                                                        |           |              |                 |
      |        |        |                 |                                                        |           |              |                 |
      |        |        |                 | e.g.)                                                  |           |              |                 |
      |        |        |                 |                                                        |           |              |                 |
      |        |        |                 | Example of Inventory File Additional Options setting   |           |              |                 |
      |        |        |                 |                                                        |           |              |                 |
      |        |        |                 | Setting values when the Network OS is "ios"            |           |              |                 |
      |        |        |                 |                                                        |           |              |                 |
      |        |        |                 | .. code-block:: yaml                                   |           |              |                 |
      |        |        |                 |                                                        |           |              |                 |
      |        |        |                 |    ansible_network_os: ios                             |           |              |                 |
      |        |        |                 |    ansible_become: yes                                 |           |              |                 |
      |        |        |                 |    ansible_become_method: enable                       |           |              |                 |
      |        |        |                 |                                                        |           |              |                 |
      |        |        |                 | For details on connection types, refer to the user     |           |              |                 |
      |        |        |                 | guide in the official Ansible Automation Controller    |           |              |                 |
      |        |        |                 | manual.                                                |           |              |                 |
      |        |        |                 |                                                        |           |              |                 |
      |        |        |                 | For details on the relationship between Network OS     |           |              |                 |
      |        |        |                 | and ansible_connection and on Platform Options,        |           |              |                 |
      |        |        |                 | refer to Platform Options in the official Ansible      |           |              |                 |
      |        |        |                 | documentation.                                         |           |              |                 |
      +--------+--------+-----------------+--------------------------------------------------------+-----------+--------------+-----------------+
      | Remarks                           | Free-form field.                                       | \-        | Manual input | Max 4000 bytes  |
      +-----------------------------------+--------------------------------------------------------+-----------+--------------+-----------------+

   .. tip:: | \*1 Select from the data acquired in ":ref:`ansible_common_aac_sync`".


.. _ansible_common_interface_information:

Interface Information
---------------------

#. | Select which execution engine to use (Ansible Core, Ansible Automation Controller, Ansible Execution Agent, or Ansible Automation Platform(Cloud)), and maintain (view/update) the connection interface information for the execution engine server.

   .. figure:: /images/ja/ansible_common/Interface_information/interface_information_v2_10.png
      :width: 800px
      :alt: Submenu screen (Interface Information)

      Submenu screen (Interface Information)

#. | Use the :guilabel:`Edit` button to update the interface information.

   .. figure:: /images/ja/ansible_common/Interface_information/registration_interface_information_v2.10.gif
      :width: 800px
      :alt: Registration screen (Interface Information)

      Registration screen (Interface Information)


#. | The items on the registration screen are as follows.

   .. table:: Registration screen item list (Interface Information)
      :widths: 8 8 8 40 8 8 10
      :align: left


      +-----------------+--------+--------+---------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      | Item                              | Description                                                   | Required  | Input Method | Constraints                                           |
      |                                   |                                                               |           |              |                                                       |
      +=================+========+========+===============================================================+===========+==============+=======================================================+
      | Item No.                          | An auto-numbered 36-digit string is displayed.                | \-        | Auto input   | \-                                                    |
      +-----------------+--------+--------+---------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      | Execution Engine                  | Select the engine to execute from the                         | ○         | List select  | As described in Description.                          |
      |                                   | following four types.                                         |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      |                                   | + | Ansible Core                                              |           |              |                                                       |
      |                                   | + | Ansible Automation Controller                             |           |              |                                                       |
      |                                   | + | Ansible Execution Agent                                   |           |              |                                                       |
      |                                   | + | Ansible Automation Platform(Cloud)                        |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      +-----------------+--------+--------+---------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      | Ansible         | Representative  | Varies depending on the Ansible Automation Platform version.  | \-        | List select  | Required when :menuselection:`Execution Engine` is    |
      | Automation      | Host            |                                                               |           |              | Ansible Automation Controller                         |
      | Controller      |                 | + | For Ansible Automation Platform 2.4                       |           |              |                                                       |
      | Interface       |                 |                                                               |           |              |                                                       |
      |                 |                 | From :menuselection:`Ansible Common --> Ansible               |           |              |                                                       |
      |                 |                 | Automation Platform Node List`, select the                    |           |              |                                                       |
      |                 |                 | Ansible Automation Controller that communicates with ITA.     |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 | + | For Ansible Automation Platform 2.5                       |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 | From :menuselection:`Ansible Common --> Ansible               |           |              |                                                       |
      |                 |                 | Automation Platform Node List`, select the                    |           |              |                                                       |
      |                 |                 | Platform Gateway that communicates with ITA.                  |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 | + | For Ansible Automation Platform(Cloud)                    |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 | From :menuselection:`Ansible Common --> Ansible               |           |              |                                                       |
      |                 |                 | Automation Platform Node List`, select the                    |           |              |                                                       |
      |                 |                 | Platform Gateway that communicates with ITA.                  |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 +--------+--------+---------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      |                 | Protocol        | Enter either "http" or "https" as the connection              | \-        | Manual input | Required when :menuselection:`Execution Engine` is    |
      |                 |                 | protocol with Ansible Automation Controller/Platform          |           |              | Ansible Automation Controller                         |
      |                 |                 | Gateway.                                                      |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 +--------+--------+---------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      |                 | Port            | Enter the port of the connection protocol with                | \-        | Manual input | Required when :menuselection:`Execution Engine` is    |
      |                 |                 | Ansible Automation Controller/Platform Gateway.               |           |              | Ansible Automation Controller                         |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 | Normally, enter https (443).                                  |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 +--------+--------+---------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      |                 | Organization    | Select the organization name registered in                    | \-        | List select  | Required when :menuselection:`Execution Engine` is    |
      |                 | Name \*1        | Ansible Automation Controller/Platform Gateway.               |           |              | Ansible Automation Controller                         |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 +--------+--------+---------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      |                 | Authentication  | Enter the authentication token of the user who                |           |              | Max 255 bytes                                         |
      |                 | Token           | connects to Ansible Automation Controller/Platform Gateway.   |           |              |                                                       |
      |                 |                 |                                                               |           |              | Required when :menuselection:`Execution Engine` is    |
      |                 |                 |                                                               |           |              | Ansible Automation Controller                         |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 +--------+--------+---------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      |                 | REST API Timeout| Enter the timeout value used when ITA issues a                | \-        | Manual input | 60 to 3,600                                           |
      |                 | Value (unit:    | RestAPI call to Ansible Automation Controller/Platform        |           |              |                                                       |
      |                 | seconds)        | Gateway during work execution.                                |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 | Normally, about 60 seconds is recommended.                    |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 | If not entered, the default value (60) is used.               |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 +--------+--------+---------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      |                 | Proxy Address   | Enter the address of the proxy server.                        | \-        | Manual input | Max 255 bytes                                         |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 | If ITA is in a proxy environment, this setting may be         |           |              |                                                       |
      |                 |                 | required for connectivity to Ansible Automation               |           |              |                                                       |
      |                 |                 | Controller/Platform Gateway.                                  |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 | If the URL of the proxy server is                             |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 | \http://proxy.gate.co.jp:8080,                                |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 | enter http://proxy.gate.co.jp in Address.                     |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 |                 | Enter 8080 in Port.                                           |           |              |                                                       |
      |                 |                 |                                                               |           |              |                                                       |
      |                 +--------+--------+---------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      |                 | Proxy Port      | Enter the port of the proxy server.                           | \-        | Manual input | 1 to 65,535                                           |
      |                 |                 |                                                               |           |              |                                                       |
      +-----------------+--------+--------+---------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      | Delete runtime data               | Select whether to delete the data resources                   | \-        | List select  | Required when :menuselection:`Execution Engine` is    |
      |                                   | temporarily generated within Ansible Automation               |           |              | Ansible Automation Controller or                      |
      |                                   | Platform or Ansible Execution Agent during work               |           |              | Ansible Execution Agent                               |
      |                                   | execution after the work ends.                                |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      |                                   | They are deleted when "True" is selected.                     |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      |                                   | For details on the data resources that are deleted, refer to  |           |              |                                                       |
      |                                   | ":ref:`ansible_common_aac_resources_list`".                   |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      +-----------------+--------+--------+---------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      | Ansible-vault Password            | Enter the password used when encrypting specific values of    | \-        | Manual input | Max 64 bytes                                          |
      |                                   | variables with the ansible-vault command.                     |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      |                                   | If not entered, the default value is used.                    |           |              |                                                       |
      +-----------------+--------+--------+---------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      | Option Parameters                 | Enter option parameters common to Movements.                  | \-        | Manual input | Max 4000 bytes                                        |
      |                                   |                                                               |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      |                                   | For details on option parameters, refer to                    |           |              |                                                       |
      |                                   | ":ref:`ansible_common_option_parameter_list`".                |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      |                                   | + | When :menuselection:`Execution Engine` is                 |           |              |                                                       |
      |                                   |     "Ansible Core" or "Ansible Execution Agent"               |           |              |                                                       |
      |                                   |   | Enter the option parameters of the ansible-playbook       |           |              |                                                       |
      |                                   |     command.                                                  |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      |                                   | + | When :menuselection:`Execution Engine` is                 |           |              |                                                       |
      |                                   |     "Ansible Automation Controller" or                        |           |              |                                                       |
      |                                   |     "Ansible Automation Platform(Cloud)"                      |           |              |                                                       |
      |                                   |   | Enter the job template parameters.                        |           |              |                                                       |
      |                                   |   | For details on job templates, refer to the user guide     |           |              |                                                       |
      |                                   |     in the official Ansible Automation Platform manual.       |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      |                                   | Movement-specific option parameters are entered from          |           |              |                                                       |
      |                                   | :menuselection:`Each mode --> Movement List`.                 |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      +-----------------+--------+--------+---------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      | NULL Linkage                      | Select whether to register a NULL (blank) value in            | ○         | List select  | As described in Description.                          |
      |                                   | :menuselection:`Each mode --> Substitution value list`        |           |              |                                                       |
      |                                   | when the specific value of a Parameter Sheet is NULL          |           |              |                                                       |
      |                                   | (blank) in :menuselection:`Each mode --> Substitution         |           |              |                                                       |
      |                                   | Value Auto-Registration Settings`.                            |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      |                                   | This value is applied when :menuselection:`NULL Linkage`      |           |              |                                                       |
      |                                   | in :menuselection:`Each mode --> Substitution Value           |           |              |                                                       |
      |                                   | Auto-Registration Settings` is not selected.                  |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      |                                   | + | True                                                      |           |              |                                                       |
      |                                   |   | Registration is performed in :menuselection:`Each         |           |              |                                                       |
      |                                   |     mode --> Substitution value list` regardless              |           |              |                                                       |
      |                                   |     of the value in the Parameter Sheet.                      |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      |                                   | + | False                                                     |           |              |                                                       |
      |                                   |   | Registration is performed in :menuselection:`Each         |           |              |                                                       |
      |                                   |     mode --> Substitution value list` only if                 |           |              |                                                       |
      |                                   |     a value is entered in the Parameter Sheet.                |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      |                                   | If not selected, "False" is applied.                          |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      +-----------------+--------+--------+---------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      | Status Monitoring Interval        | Enter the refresh interval of the information displayed in    | ○         | Manual input | 1,000 to 2,147,483,647                                |
      | (unit: milliseconds)              | :menuselection:`Each mode --> Check operation status`.        |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      |                                   | Normally, about 1000 milliseconds is recommended.             |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      +-----------------+--------+--------+---------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      | Progress Display Lines            | Enter the maximum number of execution/error log lines         | ○         | Manual input | 0 to 2,147,483,647                                    |
      |                                   | shown in                                                      |           |              |                                                       |
      |                                   | :menuselection:`Each mode --> Check operation status`.        |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      |                                   | When :menuselection:`Status` is one of the following,         |           |              |                                                       |
      |                                   | the last specified number of log lines are output.            |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      |                                   | + | "Not executed"                                            |           |              |                                                       |
      |                                   | + | "Preparing"                                               |           |              |                                                       |
      |                                   | + | "Ready"                                                   |           |              |                                                       |
      |                                   | + | "Waiting for execution"                                   |           |              |                                                       |
      |                                   | + | "Running"                                                 |           |              |                                                       |
      |                                   | + | "Running (delayed)"                                       |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      |                                   | When :menuselection:`Status` is one of the following,         |           |              |                                                       |
      |                                   | all logs are output.                                          |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      |                                   | + | "Completed"                                               |           |              |                                                       |
      |                                   | + | "Completed (error)"                                       |           |              |                                                       |
      |                                   | + | "Unexpected error"                                        |           |              |                                                       |
      |                                   | + | "Emergency stop"                                          |           |              |                                                       |
      |                                   | + | "Not executed (reserved)"                                 |           |              |                                                       |
      |                                   | + | "Reservation canceled"                                    |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      |                                   | Tuning is required for each environment, but normally about   |           |              |                                                       |
      |                                   | 1000 lines is recommended.                                    |           |              |                                                       |
      |                                   |                                                               |           |              |                                                       |
      +-----------------+--------+--------+---------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+
      | Remarks                           | Free-form field.                                              | \-        | Manual input | Max 4000 bytes                                        |
      |                                   |                                                               |           |              |                                                       |
      +-----------------+--------+--------+---------------------------------------------------------------+-----------+--------------+-------------------------------------------------------+


   .. tip:: | \*1 Select from the data acquired in ":ref:`ansible_common_aac_sync`".


.. _ansible_common_ansible_automation_controller_hosts:

Ansible Automation Platform Node List
-------------------------------------

#. | Maintain (view/register/update/discard) the information required to execute the REST API against Ansible Automation Platform and the information required to link the build materials to Ansible Automation Platform.
   | In a cluster configuration, register all of the configured nodes.
   | However, it is not necessary to register hop nodes of Ansible Automation Platform.


   .. tip::
      | For Ansible Automation Platform 2.5, register the Platform Gateway and the Execution Nodes (including Hybrid Nodes).
      | It is not necessary to register Controller Nodes or Hop Nodes.

   .. figure:: /images/ja/ansible_common/ansible_automation_controller/ansible_automation_controller_host_list.png
      :width: 800px
      :alt: Submenu screen (Ansible Automation Platform Node List)

      Submenu screen (Ansible Automation Platform Node List)

#. | Register the Ansible Automation Platform node information using the :guilabel:`Register` button.

#. | The items on the registration screen are as follows.

| The values to be set differ depending on the version of Ansible Automation Platform, so specify the appropriate version.

.. tabs::

   .. tab:: Ansible Automation Platform 2.4


      .. table:: Registration screen item list (Ansible Automation Platform Node List)
         :align: left

         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | Item                                                | Description                                                | Required | Input method    | Constraints                              |
         |                                                     |                                                            |          |                 |                                          |
         +=====================================================+============================================================+==========+=================+==========================================+
         | Item No.                                            | A 36-character string automatically numbered at            | \-       | Automatic input | \-                                       |
         |                                                     | registration is displayed.                                 |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | Host                                                | Enter the host name (or IP address) of the Controller      | ○        | Manual input    | Maximum length 255 bytes                 |
         |                                                     | Node/Execution Node/Hybrid Node of Ansible Automation      |          |                 |                                          |
         |                                                     | Platform.                                                  |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | Authentication method                               | Select the authentication method used when connecting to   | ○        | List selection  | As described in the Description column.  |
         |                                                     | the Execution Node/Hybrid Node via file transfer (scp).    |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     | + | Password authentication                                |          |                 |                                          |
         |                                                     |   | Entering a password is required.                       |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     | + | Key authentication (without passphrase)                |          |                 |                                          |
         |                                                     |   | Uploading the ssh private key file                     |          |                 |                                          |
         |                                                     |     (id_rsa) is required.                                  |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     | + | Key authentication (with passphrase)                   |          |                 |                                          |
         |                                                     |   | Uploading the ssh private key file                     |          |                 |                                          |
         |                                                     |     (id_rsa) and entering the passphrase are               |          |                 |                                          |
         |                                                     |     required.                                              |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | User                                                | Enter the login user used when connecting to the Execution | ○        | Manual input    | Maximum length 255 bytes                 |
         |                                                     | Node/Hybrid Node via file transfer (scp).                  |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     | It is recommended to enter the awx user generated when     |          |                 |                                          |
         |                                                     | Ansible Automation Platform is installed.                  |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | Password                                            | Enter the login password used when connecting to the       | ○        | Manual input    | Maximum length 400 bytes                 |
         |                                                     | Execution Node/Hybrid Node via file transfer (scp).        |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     | Required if password authentication is selected as the     |          |                 |                                          |
         |                                                     | authentication method.                                     |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     | It is recommended to enter the password set for the awx    |          |                 |                                          |
         |                                                     | user generated when Ansible Automation Platform is         |          |                 |                                          |
         |                                                     | installed.                                                 |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         +--------------------------+--------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | ssh key credentials      | ssh private key file     | Enter the private key file used when connecting to the     | \-       | File selection  | Maximum size 100 MB                      |
         | information              |                          | Execution Node/Hybrid Node via file transfer (scp).        |          |                 |                                          |
         |                          |                          |                                                            |          |                 |                                          |
         |                          |                          | The uploaded file is encrypted and stored.                 |          |                 |                                          |
         |                          |                          |                                                            |          |                 |                                          |
         |                          |                          | It cannot be downloaded after registration.                |          |                 |                                          |
         |                          |                          |                                                            |          |                 |                                          |
         |                          |                          |                                                            |          |                 |                                          |
         |                          +--------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         |                          | Passphrase               | If a passphrase is set for the ssh private key file, enter | \-       | Manual input    | Maximum length 255 bytes                 |
         |                          |                          | the passphrase.                                            |          |                 |                                          |
         |                          |                          |                                                            |          |                 |                                          |
         +--------------------------+--------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | Port                                                | You can specify the port number used when connecting to    | \-       | Manual input    | Numeric                                  |
         |                                                     | the Execution Node/Hybrid Node via file transfer (scp).    |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     | The default is 22.                                         |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | Execution node                                      | Select "True" if the target host is an "execution node" in | \-       | List selection  | As described in the Description column.  |
         |                                                     | an Ansible Automation Controller built in a cluster        |          |                 |                                          |
         |                                                     | configuration.                                             |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | Remarks                                             | Free-form field.                                           | \-       | Manual input    | Maximum length 400 bytes                 |
         |                                                     |                                                            |          |                 |                                          |
         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+

   .. tab:: Ansible Automation Platform 2.5


      .. table:: Registration screen item list (Ansible Automation Platform Node List)
         :align: left

         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | Item                                                | Description                                                | Required | Input method    | Constraints/Remarks                      |
         |                                                     |                                                            |          |                 |                                          |
         +=====================================================+============================================================+==========+=================+==========================================+
         | Item No.                                            | A 36-character string automatically numbered at            | \-       | Automatic input | \-                                       |
         |                                                     | registration is displayed.                                 |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | Host                                                | Enter the host name (or IP address) of the Platform        | ○        | Manual input    | Maximum length 255 bytes                 |
         |                                                     | Gateway/Execution Node (Hybrid Node) of Ansible Automation |          |                 |                                          |
         |                                                     | Platform.                                                  |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | Authentication method                               | Select the authentication method used when connecting to   | ○        | List selection  | Platform Gateway does not use this       |
         |                                                     | the Execution Node (Hybrid Node) via file transfer (scp).  |          |                 | setting.                                 |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     | + | Password authentication                                |          |                 |                                          |
         |                                                     |   | Entering a password is required.                       |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     | + | Key authentication (without passphrase)                |          |                 |                                          |
         |                                                     |   | Uploading the ssh private key file                     |          |                 |                                          |
         |                                                     |     (id_rsa) is required.                                  |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     | + | Key authentication (with passphrase)                   |          |                 |                                          |
         |                                                     |   | Uploading the ssh private key file                     |          |                 |                                          |
         |                                                     |     (id_rsa) and entering the passphrase are               |          |                 |                                          |
         |                                                     |     required.                                              |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | User                                                | Enter the login user used when connecting to the Execution | ○        | Manual input    | Maximum length 255 bytes                 |
         |                                                     | Node (Hybrid Node) via file transfer (scp).                |          |                 |                                          |
         |                                                     |                                                            |          |                 | Platform Gateway does not use this       |
         |                                                     | It is recommended to enter the awx user generated when     |          |                 | setting.                                 |
         |                                                     | Ansible Automation Platform is installed.                  |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | Password                                            | Enter the login password used when connecting to the       | \-       | Manual input    | Maximum length 400 bytes                 |
         |                                                     | Execution Node (Hybrid Node) via file transfer (scp).      |          |                 |                                          |
         |                                                     |                                                            |          |                 | Platform Gateway does not use this       |
         |                                                     | Required if password authentication is selected as the     |          |                 | setting.                                 |
         |                                                     | authentication method.                                     |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     | It is recommended to enter the password set for the awx    |          |                 |                                          |
         |                                                     | user generated when Ansible Automation Platform is         |          |                 |                                          |
         |                                                     | installed.                                                 |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         +--------------------------+--------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | ssh key credentials      | ssh private key file     | Enter the private key file used when connecting to the     | \-       | File selection  | Maximum size 100 MB                      |
         | information              |                          | Execution Node (Hybrid Node) via file transfer (scp).      |          |                 |                                          |
         |                          |                          |                                                            |          |                 | Platform Gateway does not use this       |
         |                          |                          | The uploaded file is encrypted and stored.                 |          |                 | setting.                                 |
         |                          |                          |                                                            |          |                 |                                          |
         |                          |                          | It cannot be downloaded after registration.                |          |                 |                                          |
         |                          |                          |                                                            |          |                 |                                          |
         |                          |                          |                                                            |          |                 |                                          |
         |                          +--------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         |                          | Passphrase               | If a passphrase is set for the ssh private key file, enter | \-       | Manual input    | Maximum length 255 bytes                 |
         |                          |                          | the passphrase.                                            |          |                 |                                          |
         |                          |                          |                                                            |          |                 | Platform Gateway does not use this       |
         |                          |                          |                                                            |          |                 | setting.                                 |
         |                          |                          |                                                            |          |                 |                                          |
         +--------------------------+--------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | Port                                                | You can specify the port number used when connecting to    | \-       | Manual input    | Numeric                                  |
         |                                                     | the Execution Node (Hybrid Node) via file transfer (scp).  |          |                 |                                          |
         |                                                     |                                                            |          |                 | Platform Gateway does not use this       |
         |                                                     | The default is 22.                                         |          |                 | setting.                                 |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | Execution node                                      | Select according to the type of the target node.           | \-       | List selection  | \-                                       |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     | + | For Platform Gateway, select "False".                  |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     | + | For Execution Node (Hybrid Node), select "True".       |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | Remarks                                             | Free-form field.                                           | \-       | Manual input    | Maximum length 400 bytes                 |
         |                                                     |                                                            |          |                 |                                          |
         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+


   .. tab:: Ansible Automation Platform(Cloud)


      .. table:: Registration screen item list (Ansible Automation Platform Node List)
         :align: left

         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | Item                                                | Description                                                | Required | Input method    | Constraints/Remarks                      |
         |                                                     |                                                            |          |                 |                                          |
         +=====================================================+============================================================+==========+=================+==========================================+
         | Item No.                                            | A 36-character string automatically numbered at            | \-       | Automatic input | \-                                       |
         |                                                     | registration is displayed.                                 |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | Host                                                | Enter the host name (or IP address) of the Platform        | ○        | Manual input    | Maximum length 255 bytes                 |
         |                                                     | Gateway/Execution Node (Hybrid Node) of Ansible Automation |          |                 |                                          |
         |                                                     | Platform.                                                  |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | Authentication method                               | Select the authentication method used when connecting to   | \-       | List selection  | Platform Gateway does not use this       |
         |                                                     | the Execution Node (Hybrid Node) via file transfer (scp).  |          |                 | setting.                                 |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     | + | Password authentication                                |          |                 |                                          |
         |                                                     |   | Entering a password is required.                       |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     | + | Key authentication (without passphrase)                |          |                 |                                          |
         |                                                     |   | Uploading the ssh private key file                     |          |                 |                                          |
         |                                                     |     (id_rsa) is required.                                  |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     | + | Key authentication (with passphrase)                   |          |                 |                                          |
         |                                                     |   | Uploading the ssh private key file                     |          |                 |                                          |
         |                                                     |     (id_rsa) and entering the passphrase are               |          |                 |                                          |
         |                                                     |     required.                                              |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | User                                                | Enter the login user used when connecting to the Execution | ○        | Manual input    | Maximum length 255 bytes                 |
         |                                                     | Node (Hybrid Node) via file transfer (scp).                |          |                 |                                          |
         |                                                     |                                                            |          |                 | Platform Gateway does not use this       |
         |                                                     | It is recommended to enter the awx user generated when     |          |                 | setting.                                 |
         |                                                     | Ansible Automation Platform is installed.                  |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | Password                                            | Enter the login password used when connecting to the       | \-       | Manual input    | Maximum length 400 bytes                 |
         |                                                     | Execution Node (Hybrid Node) via file transfer (scp).      |          |                 |                                          |
         |                                                     |                                                            |          |                 | Platform Gateway does not use this       |
         |                                                     | Required if password authentication is selected as the     |          |                 | setting.                                 |
         |                                                     | authentication method.                                     |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     | It is recommended to enter the password set for the awx    |          |                 |                                          |
         |                                                     | user generated when Ansible Automation Platform is         |          |                 |                                          |
         |                                                     | installed.                                                 |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         +--------------------------+--------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | ssh key credentials      | ssh private key file     | Enter the private key file used when connecting to the     | \-       | File selection  | Maximum size 100 MB                      |
         | information              |                          | Execution Node (Hybrid Node) via file transfer (scp).      |          |                 |                                          |
         |                          |                          |                                                            |          |                 | Platform Gateway does not use this       |
         |                          |                          | The uploaded file is encrypted and stored.                 |          |                 | setting.                                 |
         |                          |                          |                                                            |          |                 |                                          |
         |                          |                          | It cannot be downloaded after registration.                |          |                 |                                          |
         |                          |                          |                                                            |          |                 |                                          |
         |                          |                          |                                                            |          |                 |                                          |
         |                          +--------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         |                          | Passphrase               | If a passphrase is set for the ssh private key file, enter | \-       | Manual input    | Maximum length 255 bytes                 |
         |                          |                          | the passphrase.                                            |          |                 |                                          |
         |                          |                          |                                                            |          |                 | Platform Gateway does not use this       |
         |                          |                          |                                                            |          |                 | setting.                                 |
         |                          |                          |                                                            |          |                 |                                          |
         +--------------------------+--------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | Port                                                | You can specify the port number used when connecting to    | \-       | Manual input    | Numeric                                  |
         |                                                     | the Execution Node (Hybrid Node) via file transfer (scp).  |          |                 |                                          |
         |                                                     |                                                            |          |                 | Platform Gateway does not use this       |
         |                                                     | The default is 22.                                         |          |                 | setting.                                 |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | Execution node                                      | Select according to the type of the target node.           | \-       | List selection  | \-                                       |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     | + | For Platform Gateway, select "False".                  |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     | + | For Execution Node (Hybrid Node), select "True".       |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         |                                                     |                                                            |          |                 |                                          |
         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+
         | Remarks                                             | Free-form field.                                           | \-       | Manual input    | Maximum length 400 bytes                 |
         |                                                     |                                                            |          |                 |                                          |
         +-----------------------------------------------------+------------------------------------------------------------+----------+-----------------+------------------------------------------+

.. note::
   | When "Ansible Automation Platform (Cloud)" is selected for :menuselection:`Execution Engine` in :menuselection:`Ansible Common --> Interface Information`, no input other than Host is required.


.. _ansible_common_global_variable_list:

Global variable list
--------------------------

#. | Maintain (view/register/update/discard) the global variable names that are commonly used in Playbooks and dialogue files.

   .. figure:: /images/ja/ansible_common/global_variable/global_variable_list.png
      :width: 800px
      :alt: Submenu screen (Global variable list)

      Submenu screen (Global variable list)

#. | Register a global variable using the :guilabel:`Register` button.

   .. figure:: /images/ja/ansible_common/global_variable/global_variable_list.gif
      :width: 800px
      :alt: Registration screen (Global variable list)

      Registration screen (Global variable list)

#. | The items on the registration screen are as follows.

   .. list-table:: Registration screen item list (Global variable list)
      :widths: 20 80 10 10 10
      :header-rows: 1
      :align: left

      * - Item
        - Description
        - Required
        - Input method
        - Constraints
      * - Item No.
        - | A 36-character string automatically numbered at registration is displayed.
        - \-
        - Automatic input
        - \-
      * - Global variable name
        - | Enter the variable name.
          | Enter the variable name in the format "GBL_****".
          | \****: Alphanumeric characters and underscores ( _ ) can be used. (Minimum: 1 byte, maximum: 255 bytes)
        - ○
        - Manual input
        - As described in the Description column.
      * - Specific value
        - Enter the specific value. Multi-line specific values can also be entered, but if a multi-line specific value is set for a global variable used in a Pioneer dialogue file, an error occurs when the work is executed.
        - \-
        - Manual input
        - Maximum length 4000 bytes
      * - Variable name description
        - Enter a description or comment for the variable.
        - \-
        - Manual input
        - Maximum length 4000 bytes
      * - Remarks
        - Free-form field.
        - \-
        - Manual input
        - Maximum length 4000 bytes


.. tip:: Uniqueness of global variable names

   In :menuselection:`Ansible Common --> Global variable list` and :menuselection:`Ansible Common --> Global variable list (sensitiv)`,
   the **global variable name** must be unique.
   The same :menuselection:`Global variable name` cannot be registered in both of these menus.

.. _ansible_common_global_variable_list_for_sensitiv:

Global variable list (sensitiv)
--------------------------------------

#. | With this function, you can view, register, update, and discard global variables that are commonly used in Playbooks and dialogue files.
   | They can be used in the same way as normal global variables, but the global variables registered in this menu are encrypted and stored.
   | When Ansible is executed, they are used securely through `ansible-vault`.

   .. figure:: /images/ja/ansible_common/global_variable/global_variable_list_for_sensitiv_v2-6.png
      :width: 800px
      :alt: Submenu screen (Global variable list (sensitiv))

      Submenu screen (Global variable list (sensitiv))

#. | Register a global variable using the :guilabel:`Register` button.

   .. figure:: /images/ja/ansible_common/global_variable/global_variable_list_for_sensitiv_v2-6.gif
      :width: 800px
      :alt: Registration screen (Global variable list (sensitiv))

      Registration screen (Global variable list (sensitiv))

#. | The items on the registration screen are as follows.

   .. list-table:: Registration screen item list (Global variable list)
      :widths: 20 80 10 10 10
      :header-rows: 1
      :align: left

      * - Item
        - Description
        - Required
        - Input method
        - Constraints
      * - Item No.
        - | A 36-character string automatically numbered at registration is displayed.
        - \-
        - Automatic input
        - \-
      * - Global variable name
        - | Enter the variable name.
          | Enter the variable name in the format "GBL_****".
          | \****: Alphanumeric characters and underscores ( _ ) can be used. (Minimum: 1 byte, maximum: 255 bytes)
        - ○
        - Manual input
        - As described in the Description column.
      * - Specific value
        -  | Enter the specific value. Multi-line specific values can also be entered, but if a multi-line specific value is set for a global variable used in a Pioneer dialogue file, an error occurs when the work is executed.
           | The entered value is encrypted and stored, and is used securely through `ansible-vault` when Ansible is executed.
           | While entering, you can toggle the display/hiding of the entered content with the icon on the right side of the input field to check it.
           | Note that when updating, the currently stored value cannot be viewed.
        - \-
        - Manual input
        - Maximum length 4000 bytes
      * - Variable name description
        - Enter a description or comment for the variable.
        - \-
        - Manual input
        - Maximum length 4000 bytes
      * - Remarks
        - Free-form field.
        - \-
        - Manual input
        - Maximum length 4000 bytes

.. tip:: Uniqueness of global variable names

   In :menuselection:`Ansible Common --> Global variable list` and :menuselection:`Ansible Common --> Global variable list (sensitiv)`,
   the **global variable name** must be unique.
   The same :menuselection:`Global variable name` cannot be registered in both of these menus.


.. _ansible_common_file_list:

File list
---------------


#. | Maintain (view/register/update/discard) the file materials and file embedding variables that are commonly used in Playbooks and dialogue files.
   | By registering file materials in advance, you can specify the file materials used in a Playbook by their file embedding variable names.

   .. figure:: /images/ja/ansible_common/file_management/contents_list.png
      :width: 800px
      :alt: Submenu screen (File list)

      Submenu screen (File list)

#. | Register a file embedding variable using the :guilabel:`Register` button.

   .. figure:: /images/ja/ansible_common/file_management/contents_list.gif
      :width: 800px
      :alt: Registration screen (File list)

      Registration screen (File list)


#. | The items on the registration screen are as follows.

   .. list-table:: Registration screen item list (File list)
      :widths: 15 50 5 10 20
      :header-rows: 1
      :align: left

      * - Item
        - Description
        - Required
        - Input method
        - Constraints
      * - Template ID
        - | A 36-character string automatically numbered at registration is displayed.
        - \-
        - Automatic input
        - \-
      * - File embedding variable name
        - | Enter the name of the variable to be embedded in the Playbook.
          | Enter the variable name in the format "CPF_****".
          | \****\: Alphanumeric characters and underscores ( _ ) can be used. (Minimum: 1 byte, maximum: 255 bytes)
        - ○
        - Manual input
        - As described in the Description column.
      * - File material
        - Upload the file material.
        - ○
        - File registration
        - Maximum size 100 MB
      * - Remarks
        - Free-form field.
        - \-
        - Manual input
        - Maximum length 4000 bytes


.. tip:: | **Example of using file embedding variables in Ansible-Legacy and Ansible-LegacyRole**
   | To use a file material registered in :menuselection:`Ansible Common --> File list` in a Playbook, write its file embedding variable name.
   | Note: If the file name contains spaces or similar characters and is not properly enclosed in quotation marks, an error may occur when the work is executed.


   | e.g.)

   - | To copy the hosts file registered in :menuselection:`Ansible Common --> File list` to /etc/ on the target server by using a file embedding variable

     #. | Register the hosts file from :menuselection:`Ansible Common --> File list`.

        .. list-table:: Registered contents of File list
           :widths: 30 40
           :header-rows: 1
           :align: left

           * - File embedding variable name
             - File material
           * - CPF_hosts
             - hosts


     #. | Write the Playbook as follows.
        | Note: Also specify the file name in dest. If no file name is specified, the file is processed with a name in which the ITA management number is prefixed to the file name of the registered file material.
        | For example, if dest=/etc/ is specified, the file name becomes /etc/(36-character string)_hosts.

        | **Playbook description**

        .. code-block:: yaml

           - copy: src='{{ CPF_hosts }}' dest=/etc/hosts

   - | To extract the tool.tgz file registered in :menuselection:`Ansible Common --> File list` to /usr/local/bin/ on the target server by using a file embedding variable

     #. | Register the tool.tgz file from :menuselection:`Ansible Common --> File list`.

        .. list-table:: Registered contents of File list
           :widths: 30 40
           :header-rows: 1
           :align: left

           * - File embedding variable name
             - File material
           * - CPF_tool_tgz
             - tool.tgz


     #. | Write the Playbook as follows.

        | **Playbook description**

        .. code-block:: yaml

           - unarchive: src={{ CPF_tool_tgz }} dest=/usr/local/bin

.. tip:: | **Example of using file embedding variables in Ansible-Pioneer**
   | To use a file material registered in :menuselection:`Ansible Common --> File list` in a dialogue file, write the file embedding variable name in the dialogue file.
   | Note: If the file name contains spaces or similar characters and is not properly enclosed in quotation marks, an error may occur when the work is executed.


   | e.g.)

   - | To copy the hosts file registered in :menuselection:`Ansible Common --> File list` to /etc/ on the target server by using a file embedding variable

     #. | Register the hosts file from :menuselection:`Ansible Common --> File list`.

        .. list-table:: Registered contents of File list
           :widths: 30 40
           :header-rows: 1
           :align: left

           * - File embedding variable name
             - File material
           * - CPF_hosts
             - hosts


     #. | Write the dialogue file as follows.
        | Note: Also specify the file name for the transfer destination. If no file name is specified, the file is processed with a name in which the ITA management number is prefixed to the file name of the registered file material.
        | For example, if /etc/. is specified, the file name becomes /etc/(36-character string)_hosts.

        | **Dialogue file description**

        .. code-block:: yaml

          conf:
            # Adjust the timer value according to the file size
            timeout: 60
          exec_list:
            # Login password authentication to the target device
            - expect: 'password:'
              exec: '{{ __loginpassword__ }}'
            # Transfer the file placed on the AAC side to the work target from the work target side with the scp command
            - expect: '{{ __loginuser__ }}@{{ __dnshostname__ }}'
              exec: 'scp -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null {{ VAR_scp_user }}@{{ VAR_aac_host }}:{{ CPF_hosts }} /etc/hosts'
            # Password login authentication for the scp command (AAC side)
            - expect: 'password:'
              exec: '{{ VAR_scp_user_password }}'
            # End of the dialogue file
            - expect: '{{ __loginuser__ }}@{{ __dnshostname__ }}'
              exec: exit

        .. list-table:: Specific values of variables
           :widths: 30 40
           :header-rows: 1
           :align: left

           * - Variable
             - Specific value
           * - VAR_scp_user
             - awx
           * - VAR_scp_user_password
             - Password of the awx user
           * - VAR_aac_host
             - Ansible Automation Controller


.. tip:: | **Registering large files**
   | When sending a large file, the error message "Authentication failed." may be displayed.
   | This occurs because the authentication process for file registration is delayed by multiple factors such as the following, and the access token expires.
   | - Network line conditions
   | - Security checks or filtering by network devices along the communication path
   |
   | In such cases, check :ref:`access_token_lifespan_change` and change the validity period as needed.


.. _ansible_common_template_list:

Template Management
-------------------

#. | Maintain (view/register/update/discard) template file materials and template embedded variables that are used in common by Playbooks and dialog files.
   | By registering template file materials, you can specify the template file material to be used in a Playbook by using a template embedded variable.

   .. figure:: /images/ja/ansible_common/template_management/template_list.png
      :width: 800px
      :alt: Submenu screen (Template Management)

      Submenu screen (Template Management)

#. | Register a template embedded variable by using the :guilabel:`Register` button.

   .. figure:: /images/ja/ansible_common/template_management/template_list.gif
      :width: 800px
      :alt: Registration screen (Template Management)

      Registration screen (Template Management)


#. | The items on the registration screen are as follows.

   .. list-table:: Registration screen items (Template Management)
      :widths: 15 50 5 10 20
      :header-rows: 1
      :align: left

      * - Item
        - Description
        - Required
        - Input method
        - Constraints
      * - Template ID
        - | A 36-character string that is automatically numbered at registration is displayed.
        - \-
        - Auto-input
        - \-
      * - Template embedded variable name
        - | Enter the name of the variable to be embedded in the Playbook.
          | Enter the variable name in the format "TPF\_****".
          | \****\: Alphanumeric characters and underscores ( _ ) can be used. (Minimum: 1 byte, maximum: 255 bytes)
        - ○
        - Manual input
        - As described in the Description column.
      * - Template material
        - Upload the template file material to be used in the Playbook.
        - ○
        - File registration
        - | Text format
          | Maximum size: 100 MB
      * - Variable definition
        - | Define the variables used in the template file material.
          | There are five types of variables that can be used in a template file material. \*1
        - \-
        - Manual input
        - Maximum length: 4000 bytes
      * - Remarks
        - Free-form field.
        - \-
        - Manual input
        - Maximum length: 4000 bytes


.. warning:: | **Timing of extracting variables from the variable definition of a template**
   | Variables are extracted from the variable definition of a template by internal processing. Specific values for the extracted variables can be registered in :menuselection:`Each mode --> Substitution Value Auto-Registration Settings`.
   | The extraction is not performed in real time, so it **may take some time** before the variables can be handled in :menuselection:`Each mode --> Substitution Value Auto-Registration Settings`.

.. tip:: | \*1 **Notes on variable definitions**
   | Variables used in a template file must be entered in :menuselection:`Variable definition`.
   | There are five types of variables that can be used in a template file. Notes on variable definitions are as follows.
   | If a variable with the same name is defined in a default variable definition file or similar, the variable structure must match. If the variable structures do not match, an error occurs at registration.

   .. table:: Notes on variable definitions
      :widths: 10 30
      :align: left


      +--------------------------+------------------------------------------------------------------+
      | T                        | N                                                                |
      | y                        | o                                                                |
      | p                        | t                                                                |
      | e                        | e                                                                |
      |                          | s                                                                |
      +==========================+==================================================================+
      | Normal variable          | The specific value can be omitted.                               |
      |                          |                                                                  |
      |                          | e.g.)                                                            |
      |                          |                                                                  |
      |                          | .. code-block:: yaml                                             |
      |                          |                                                                  |
      |                          |    vvv: value                                                    |
      |                          |                                                                  |
      +--------------------------+------------------------------------------------------------------+
      | Multiple-value variable  | The specific value can be omitted.                               |
      |                          |                                                                  |
      |                          | e.g.)                                                            |
      |                          |                                                                  |
      |                          | .. code-block:: yaml                                             |
      |                          |                                                                  |
      |                          |    vvv:                                                          |
      |                          |      - vaule                                                     |
      |                          |    vvv: []                                                       |
      |                          |                                                                  |
      +--------------------------+------------------------------------------------------------------+
      | Nested variable          | A hierarchical variable structure can be defined.                |
      |                          |                                                                  |
      |                          | e.g.)                                                            |
      |                          |                                                                  |
      |                          | .. code-block:: yaml                                             |
      |                          |                                                                  |
      |                          |    vvv:                                                          |
      |                          |      - item1: value       ← member variable                      |
      |                          |        item2:             ← member variable                      |
      |                          |    vvv:                                                          |
      |                          |      - array:                                                    |
      |                          |          - item1: value   ← member variable                      |
      |                          |            item2:         ← member variable                      |
      |                          |                                                                  |
      |                          | A template that defines nested variables can be used only        |
      |                          | with Ansible-LegacyRole.                                         |
      |                          |                                                                  |
      |                          | If a variable with the same name is defined in a default         |
      |                          | variable definition file or similar, the variable                |
      |                          | structure must match. If the variable structures do not match,   |
      |                          | an error occurs at registration.                                 |
      +--------------------------+------------------------------------------------------------------+
      | Global variable          | The specific value can be omitted.                               |
      |                          |                                                                  |
      |                          | e.g.)                                                            |
      |                          |                                                                  |
      |                          | .. code-block:: yaml                                             |
      |                          |                                                                  |
      |                          |    GBL_xxx: vaule                                                |
      |                          |    GBL_xxx_2:                                                    |
      |                          |                                                                  |
      +--------------------------+------------------------------------------------------------------+
      | ITA-specific variable    | Variable definition is not required.                             |
      +--------------------------+------------------------------------------------------------------+


.. tip:: | Supplementary notes on variable names
    | vvv: Alphanumeric characters and underscores ( _ ) within 255 bytes
    | xxx: Alphanumeric characters and underscores ( _ ) within 251 bytes
    | For member variables, ASCII characters (0x20 to 0x7e) can be used, except for the following 7 characters.
    | " . [ ] ' \\ :
    | Note that there are some characters that cannot be used at the beginning of a variable name unless it is enclosed in quotation marks.
    | For details, refer to the YAML syntax in the official Ansible documentation.

.. include:: ../../include/ansible_option_template_list_legacy_example.rst

.. include:: ../../include/ansible_option_template_list_pioneer_example.rst

.. _ansible_execution_environment_definition_template_list:

Execution environment definition template list
----------------------------------------------------

#. | Maintain (view/register/update/discard) template files of the execution environment definition file (execution-environment.yml) used when building the execution environment (container) with ansible-builder in the Ansible Execution Agent.
   | For details on template files, refer to ":ref:`ansible_common_environment_definition_make`".
   | When ITA is installed, template files to which Python modules and Ansible Galaxy collections can be added are registered.

   .. figure:: /images/ja/ansible_common/execution_environment_definition_template_list/execution_environment_definition_template_list.png
      :width: 800px
      :alt: Submenu screen (Execution environment definition template list)

      Submenu screen (Execution environment definition template list)

#. | Register an execution environment definition template by using the :guilabel:`Register` button.

   .. figure:: /images/ja/ansible_common/execution_environment_definition_template_list/execution_environment_definition_template_list.gif
      :width: 800px
      :alt: Registration screen (Execution environment definition template list)

      Registration screen (Execution environment definition template list)

#. | The items on the registration screen are as follows.

   .. list-table:: Registration screen items (Execution environment definition template list)
      :widths: 20 80 10 10 10
      :header-rows: 1
      :align: left

      * - Item
        - Description
        - Required
        - Input method
        - Constraints
      * - Item No.
        - | A 36-character string that is automatically numbered at registration is displayed.
        - \-
        - Auto-input
        - \-
      * - Template name
        - | Enter the template name.
        - ○
        - Manual input
        - Maximum length: 255 bytes
      * - Template file
        - | Enter the template file of the execution environment definition file (execution-environment.yml) used when building the execution environment (container) with ansible-builder.
        - ○
        - File registration
        - | Jinja2 template format
          | Maximum size: 100 MB
      * - Remarks
        - Free-form field.
        - \-
        - Manual input
        - Maximum length: 4000 bytes


.. _ansible_execution_environment_list:

Execution environment list
--------------------------------

#. | Manage (view/register/update/discard) the association between the template file of the execution environment definition file (execution-environment.yml) registered in :menuselection:`Ansible Common --> Execution environment definition template list` and the :menuselection:`parameter sheet "Execution Environment Parameter Definition"`.
   | For the :menuselection:`parameter sheet "Execution Environment Parameter Definition"`, refer to ":ref:`ansible_common_environment_definition_make`".
   | When ITA is installed, the :menuselection:`parameter sheet "Execution Environment Parameter Definition"`, in which the parameters to be embedded in the execution environment definition template file are registered, is registered, and the association between the :menuselection:`parameter sheet "Execution Environment Parameter Definition"` and :menuselection:`Ansible Common --> Execution environment definition template list` is also registered.

   .. figure:: /images/ja/ansible_common/execution_environment_list/execution_environment_list.png
      :width: 800px
      :alt: Submenu screen (Execution environment list)

      Submenu screen (Execution environment list)

#. | Register an execution environment by using the :guilabel:`Register` button.

   .. figure:: /images/ja/ansible_common/execution_environment_list/execution_environment_list.gif
      :width: 800px
      :alt: Registration screen (Execution environment list)

      Registration screen (Execution environment list)

#. | The items on the registration screen are as follows.

   .. table:: Registration screen items (Execution environment list)
      :align: left


      +------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------+------------------+------------------------------------------+
      | I                                        | D                                                                                                                                                                                                      | R          | I                | C                                        |
      | t                                        | e                                                                                                                                                                                                      | e          | n                | o                                        |
      | e                                        | s                                                                                                                                                                                                      | q          | p                | n                                        |
      | m                                        | c                                                                                                                                                                                                      | u          | u                | s                                        |
      |                                          | r                                                                                                                                                                                                      | i          | t                | t                                        |
      |                                          | i                                                                                                                                                                                                      | r          |                  | r                                        |
      |                                          | p                                                                                                                                                                                                      | e          | m                | a                                        |
      |                                          | t                                                                                                                                                                                                      | d          | e                | i                                        |
      |                                          | i                                                                                                                                                                                                      |            | t                | n                                        |
      |                                          | o                                                                                                                                                                                                      |            | h                | t                                        |
      |                                          | n                                                                                                                                                                                                      |            | o                | s                                        |
      |                                          |                                                                                                                                                                                                        |            | d                |                                          |
      +==========================================+========================================================================================================================================================================================================+============+==================+==========================================+
      | Item No.                                 | A 36-character string that is automatically numbered at registration is displayed.                                                                                                                     | \-         | Auto-input       | \-                                       |
      +------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------+------------------+------------------------------------------+
      | Execution environment name               | Enter the execution environment name.                                                                                                                                                                  | ○          | Manual input     | Maximum length: 255 bytes                |
      +------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------+------------------+------------------------------------------+
      | Execution environment build method       | Select whether to build the execution environment (container) with ansible-builder in the Ansible Execution Agent when executing a work.                                                               | ○          | List selection   | As described in the Description column.  |
      |                                          |                                                                                                                                                                                                        |            |                  |                                          |
      |                                          | + | ITA                                                                                                                                                                                                |            |                  |                                          |
      |                                          |   | If "ITA" is selected, the execution environment (container) is built with ansible-builder.                                                                                                         |            |                  |                                          |
      |                                          |   | :menuselection:`Execution environment definition name` and :menuselection:`Template name` are required.                                                                                            |            |                  |                                          |
      |                                          | + | Manual                                                                                                                                                                                             |            |                  |                                          |
      |                                          |   | If "Manual" is selected, the execution environment (container) is not built with ansible-builder.                                                                                                  |            |                  |                                          |
      |                                          |   | An execution environment (container image) built outside ITA must be loaded into the Ansible Execution Agent before the work is executed.                                                          |            |                  |                                          |
      |                                          |                                                                                                                                                                                                        |            |                  |                                          |
      +------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------+------------------+------------------------------------------+
      | Tag name                                 | Enter the name of the image to be built as the execution environment (container) with ansible-builder.                                                                                                 | ○          | Manual input     | Maximum length: 255 bytes                |
      |                                          |                                                                                                                                                                                                        |            |                  |                                          |
      |                                          | + | When "ITA" is selected for :menuselection:`Execution environment build method`                                                                                                                     |            |                  |                                          |
      |                                          |   | The image name follows the naming convention below.                                                                                                                                                |            |                  |                                          |
      |                                          |   |   Image name naming convention                                                                                                                                                                     |            |                  |                                          |
      |                                          |   |   {{organization_id}}_{{workspace_id}}_"entered tag name"                                                                                                                                          |            |                  |                                          |
      |                                          | + | When "Manual" is selected for :menuselection:`Execution environment build method`                                                                                                                  |            |                  |                                          |
      |                                          |   | The entered tag name is used as the image name.                                                                                                                                                    |            |                  |                                          |
      |                                          |                                                                                                                                                                                                        |            |                  |                                          |
      +------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------+------------------+------------------------------------------+
      | Execution environment definition name    | The menu name and record name of the :menuselection:`parameter sheet "Execution Environment Parameter Definition"`                                                                                     | ○          | List selection   | As described in the Description column.  |
      |                                          | registered in the parameter sheet created for :menuselection:`Execution environment definition template list` are displayed.                                                                           |            |                  |                                          |
      |                                          | Select from the list.                                                                                                                                                                                  |            |                  |                                          |
      +------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------+------------------+------------------------------------------+
      | Template name                            | :menuselection:`Template name` registered in :menuselection:`Execution environment definition template list` is displayed.                                                                             | ○          | List selection   | As described in the Description column.  |
      |                                          | Select a template name.                                                                                                                                                                                |            |                  |                                          |
      +------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------+------------------+------------------------------------------+
      | Remarks                                  | Free-form field.                                                                                                                                                                                       | ○          | Manual input     | Maximum length: 255 bytes                |
      +------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------+------------------+------------------------------------------+


.. _ansible_agent_list:

Agent list
----------------

#. | You can view the agent names and version information of the Ansible Execution Agents connected to ITA.

   .. figure:: /images/ja/ansible_common/ansible_agent_list/ansible_agent_list.png
      :width: 800px
      :alt: Submenu screen (Agent list)

      Submenu screen (Agent list)

#. | The items on the view screen are as follows.

   .. table:: View screen items (Agent list)
      :align: left


      +------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------+
      | I                                        | D                                                                                                                                                                                                      | C                            |
      | t                                        | e                                                                                                                                                                                                      | o                            |
      | e                                        | s                                                                                                                                                                                                      | n                            |
      | m                                        | c                                                                                                                                                                                                      | s                            |
      |                                          | r                                                                                                                                                                                                      | t                            |
      |                                          | i                                                                                                                                                                                                      | r                            |
      |                                          | p                                                                                                                                                                                                      | a                            |
      |                                          | t                                                                                                                                                                                                      | i                            |
      |                                          | i                                                                                                                                                                                                      | n                            |
      |                                          | o                                                                                                                                                                                                      | t                            |
      |                                          | n                                                                                                                                                                                                      | s                            |
      +==========================================+========================================================================================================================================================================================================+==============================+
      | Item No.                                 | A 36-character string that is automatically numbered at registration is displayed.                                                                                                                     | \-                           |
      +------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------+
      | Agent name                               | The agent name of the Ansible Execution Agent is displayed.                                                                                                                                            | \-                           |
      +------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------+
      | Version                                  | The version of the Ansible Execution Agent is displayed.                                                                                                                                               | \-                           |
      +------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------+
      | Status                                   | One of the following statuses is displayed.                                                                                                                                                            | \-                           |
      |                                          |                                                                                                                                                                                                        |                              |
      |                                          | + | Normal (latest)                                                                                                                                                                                    |                              |
      |                                          |   | The version of the Ansible Execution Agent matches the ITA version, and integration with the Ansible Execution Agent is working normally.                                                          |                              |
      |                                          | + | Normal (update available)                                                                                                                                                                          |                              |
      |                                          |   | The version of the Ansible Execution Agent does not match the ITA version but is compatible, so integration with the Ansible Execution Agent is working normally.                                  |                              |
      |                                          |     However, upgrading the Ansible Execution Agent is recommended.                                                                                                                                     |                              |
      |                                          | + | Not connectable (update required)                                                                                                                                                                  |                              |
      |                                          |   | The version of the Ansible Execution Agent does not match the ITA version and is not compatible, so integration with the Ansible Execution Agent is not possible.                                  |                              |
      |                                          |     Upgrade the Ansible Execution Agent.                                                                                                                                                               |                              |
      |                                          |                                                                                                                                                                                                        |                              |
      +------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------+
      | Remarks                                  | Free-form field.                                                                                                                                                                                       | Free-form field.             |
      +------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------+


.. _ansible_common_unmanaged_var_list:

Not managed variable list
-------------------------

#. | Maintain (view/update/discard/restore) variables extracted in ":ref:`ansible_common_var_listup`" that you do not want to be displayed in :menuselection:`Movement name:Variable name` of :menuselection:`Each mode --> Substitution Value Auto-Registration Settings`.
   | Ansible magic variables are registered when ITA is installed.

   .. figure:: /images/ja/ansible_common/unmanaged_variables/unmanaged_var_list.png
      :width: 800px
      :alt: Submenu screen (Not managed variable list)

      Submenu screen (Not managed variable list)

#. | Register an unmanaged variable by using the :guilabel:`Register` button.

   .. figure:: /images/ja/ansible_common/unmanaged_variables/unmanaged_var_list.gif
      :width: 800px
      :alt: Registration screen (Not managed variable list)

      Registration screen (Not managed variable list)

#. | The items on the registration screen are as follows.

   .. list-table:: Registration screen items (Not managed variable list)
      :widths: 30 120 30 30 30
      :header-rows: 1
      :align: left

      * - Item
        - Notes
        - Required
        - Input method
        - Constraints
      * - Item No.
        - | A 36-character string that is automatically numbered at registration is displayed.
        - \-
        - Auto-input
        - \-
      * - Variable name
        - |  Enter the name of the variable that you do not want to be displayed in :menuselection:`Movement name:Variable name` of :menuselection:`Each mode --> Substitution Value Auto-Registration Settings`.
          | The variable name can be written as a regular expression.
          | e.g.) \ansible_\*  \*: wildcard
          |       \ansible_\[0\-9a\-zA\-Z]\*
        - ○
        - Manual input
        - Maximum length: 255 bytes
      * - Remarks
        - Free-form field.
        - \-
        - Manual input
        - Maximum length: 4000 bytes



.. _ansible_common_aap_cloud_link_assets:

Materials for Ansible Automation Platform (Cloud) Integration
-------------------------------------------------------------

#. | This is a menu for internal processing used when executing a work with the Ansible Automation Platform (Cloud) method.
   | Resources are registered and managed automatically.

.. warning::
   | Records in this menu are registered and updated automatically by internal processing.
   | Manual editing is not recommended.

.. note::
   | This menu is hidden by default.
   | To use it, refer to :ref:`role_menu_link` and enable it in the role-menu association.

.. figure:: /images/ja/ansible_common/aap_cloud_link_assets/aap_cloud_link_assets_list.drawio.png
   :width: 800px
   :alt: Submenu screen (AAP (Cloud) Link Assets)

   Submenu screen (AAP (Cloud) Link Assets)

Registration Screen Items
^^^^^^^^^^^^^^^^^^^^^^^^^

.. list-table:: Registration screen items (AAP (Cloud) Link Assets)
   :align: left
   :header-rows: 1

   * - Item
     - Description
     - Required
     - Input method
     - Constraints
   * - Item No.
     - The UUID that is automatically numbered at registration is displayed.
     - ○
     - Auto-input
     - \-
   * - Material name
     - A material name corresponding to the work execution number is generated automatically.
     - ○
     - Auto-input
     - \-
   * - Description
     - Description field.
     - \-
     - Maximum length: 255 bytes
     - \-
   * - Description (en)
     - Description field.
     - \-
     - Maximum length: 255 bytes
     - \-
   * - Remarks
     - Free-form field.
     - \-
     - Manual input
     - Maximum length: 4000 bytes

API Endpoints
^^^^^^^^^^^^^

| In the material method of Ansible Automation Platform (Cloud), the following API endpoints are used to obtain resources and send results.

.. list-table:: API endpoint list
   :widths: 10 50 40
   :header-rows: 1
   :align: left

   * - Method
     - Endpoint
     - Purpose
   * - GET
     - /api/{organization_id}/workspaces/{workspace_id}/aap/{execution_no}/populated_data
     - Obtain ITA-specific materials
   * - POST
     - /api/{organization_id}/workspaces/{workspace_id}/aap/{execution_no}/result_data
     - Send result files

.. note::
   | Access to these API endpoints requires the same permissions as the execution agent.


.. _operational_flow_of_ansible_automation_platform_cloud_approach:

Operation Flow of the Ansible Automation Platform (Cloud) Material Integration Method
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| In the material integration method of Ansible Automation Platform (Cloud), resource integration is performed in the following steps.

.. figure:: /images/ja/ansible_common/aap_cloud_link_assets/aapcloud_file_link.drawio.png
   :width: 800px
   :alt: Operation flow of the Ansible Automation Platform (Cloud) material integration method

   Operation flow of the Ansible Automation Platform (Cloud) material integration method

1. **Work execution instruction**

   | ITA instructs the AAP Platform Gateway, via the REST API, to create resources on AAP and execute the work.

2. **Input data acquisition**

   | A Playbook on the AAP Execution Node sends a GET request to the ITA API.

   - | This is performed from localhost on the EE (Execution Environment).
   - | ITA-specific materials (input data) are obtained as a zip file and extracted.

3. **Playbook execution**

   | The Playbook is executed on the AAP Execution Node.
   | The work for the Managed Node is executed by using the obtained input data.

4. **Result data transmission**

   | After the Playbook execution is completed, the AAP Execution Node sends a POST request to the ITA API (⑨).

   - | This is performed from localhost on the EE (Execution Environment).
   - | Materials managed on ITA and result files (such as the Conductor directory) are sent as a zip file.

5. **Work result confirmation**

   | Check the work execution result in ITA.


.. note::
   | The Ansible Automation Platform (Cloud) material integration method uses pull-type communication from AAP to ITA, unlike the conventional SSH/SCP method.
   | For network requirements, refer to :doc:`../../configuration/ansible/ansible_automation_platform`.
   | A service account is used for the API. For service accounts, refer to :ref:`service_account_settings`.


Appendix
========

.. _ansible_common_environment_definition_make:

How to Use the Template File Registered in :menuselection:`Ansible Common --> Execution environment definition template list` and the :menuselection:`Parameter Sheet "Execution Environment Parameter Definition"`
-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

.. include:: ../../include/ansible_common_environment_definition_make.rst


.. _ansible_common_backyard_content:

BackYard Content
----------------


.. _ansible_common_aac_sync:

Ansible Automation Controller Data Synchronization
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| When "Ansible Automation Controller" is selected for :menuselection:`Execution engine` in :menuselection:`Ansible Common --> Interface Information`, the resources registered in Ansible Automation Controller are obtained.

.. list-table:: Resources obtained from Ansible Automation Controller and their usage
   :widths: 10 50
   :header-rows: 1
   :align: left

   * - Resource
     - Usage
   * - Organization name
     - | Used in the list selection of :menuselection:`Organization name` in :menuselection:`Ansible Common --> Interface Information`.
       | The organization names available to the user whose :menuselection:`Authentication token` is entered in :menuselection:`Ansible Common --> Interface Information` are displayed in the list.
   * - Instance group
     - | Used in the list selection of :menuselection:`Instance group` in :menuselection:`Ansible Common --> Device List`.
       |  The instance groups available to the organization selected in :menuselection:`Organization name` of :menuselection:`Ansible Common --> Interface Information` are displayed in the list.
   * - Execution environment
     - | Used in the list selection of :menuselection:`Execution environment` in :menuselection:`Each mode --> Movement List`.
       | The execution environments available to the organization selected in :menuselection:`Organization name` of :menuselection:`Ansible Common --> Interface Information` are displayed in the list.


.. _ansible_common_inventory_file:

Inventory File Created by ITA
-----------------------------

| This section describes the inventory file created by ITA.
| The inventory file created by ITA is shown below.

.. code-block:: yaml

   all:
     children:
       hostgroups:
         hosts:
           Inventory_host:
             Inventory_host_parameters:
             Inventory_host_option_parameters:


| For Inventory_host, the :menuselection:`Host name` of :menuselection:`Ansible Common --> Device List` is set.
| For Inventory_host_option_parameters, the :menuselection:`Inventory file additional options` of :menuselection:`Ansible Common --> Device List` is set.
| The parameters set in Inventory_host_parameters are shown below.
| Parameters whose corresponding item for the set value is blank are not set in Inventory_host_parameters.


.. table::   List of parameters set in Inventory_host_parameters
   :widths: 30 20 20 20 20 20 20 50
   :align: left


   +-------------------------------+-----------------------+------------------------+------------------------+------------------------+-----------------------+-----------------------+-----------------------------------------------------------------------------------------------------------------------------+
   | Parameter name                | :menuselection:`Authentication method` of :menuselection:`Ansible Common --> Device List`                                                        | Setting value                                                                                                               |
   +                               +-----------------------+------------------------+------------------------+------------------------+-----------------------+-----------------------+                                                                                                                             +
   |                               | Password              | Key                    | Key                    | Key                    | Password              | Certificate           |                                                                                                                             |
   |                               | authentication        | authentication         | authentication         | authentication         | authentication        | authentication        |                                                                                                                             |
   |                               |                       | (no passphrase)        | (with passphrase)      | (key exchanged)        | (winrm)               | (winrm)               |                                                                                                                             |
   +===============================+=======================+========================+========================+========================+=======================+=======================+=============================================================================================================================+
   | ansible_host                  | ○                     | ○                      | ○                      | ○                      | ○                     | ○                     | :menuselection:`DNS host` or :menuselection:`DNS host IP address` of :menuselection:`Ansible Common --> Device List`,       |
   |                               |                       |                        |                        |                        |                       |                       | determined by the selection in :menuselection:`Host specific format` of :menuselection:`Each mode --> Movement List`.       |
   +-------------------------------+-----------------------+------------------------+------------------------+------------------------+-----------------------+-----------------------+-----------------------------------------------------------------------------------------------------------------------------+
   | ansible_user                  | ○                     | ○                      | ○                      | ○                      | ○                     |                       | :menuselection:`Login user` of :menuselection:`Ansible Common --> Device List`                                              |
   +-------------------------------+-----------------------+------------------------+------------------------+------------------------+-----------------------+-----------------------+-----------------------------------------------------------------------------------------------------------------------------+
   | ansible_password              | ○                     |                        |                        |                        | ○                     |                       | :menuselection:`Login password` of :menuselection:`Ansible Common --> Device List`                                          |
   +-------------------------------+-----------------------+------------------------+------------------------+------------------------+-----------------------+-----------------------+-----------------------------------------------------------------------------------------------------------------------------+
   | ansible_ssh_private_key_file  |                       | ○                      | ○                      |                        |                       |                       | :menuselection:`SSH private key file` of :menuselection:`Ansible Common --> Device List`                                    |
   +-------------------------------+-----------------------+------------------------+------------------------+------------------------+-----------------------+-----------------------+-----------------------------------------------------------------------------------------------------------------------------+
   | ansible_ssh_extra_args        | ○                     | ○                      | ○                      | ○                      |                       |                       | :menuselection:`Connection options` of :menuselection:`Ansible Common --> Device List`                                      |
   +-------------------------------+-----------------------+------------------------+------------------------+------------------------+-----------------------+-----------------------+-----------------------------------------------------------------------------------------------------------------------------+
   | ansible_connection:           |                       |                        |                        |                        | ○                     | ○                     | winrm                                                                                                                       |
   +-------------------------------+-----------------------+------------------------+------------------------+------------------------+-----------------------+-----------------------+-----------------------------------------------------------------------------------------------------------------------------+
   | ansible_port                  |                       |                        |                        |                        | ○                     | ○                     | :menuselection:`WinRM connection information --> Port number` of :menuselection:`Ansible Common --> Device List`            |
   +-------------------------------+-----------------------+------------------------+------------------------+------------------------+-----------------------+-----------------------+-----------------------------------------------------------------------------------------------------------------------------+
   | ansible_winrm_cert_pem        |                       |                        |                        |                        | ○                     | ○                     | :menuselection:`WinRM connection information --> WinRM public key file` of :menuselection:`Ansible Common --> Device List`  |
   +-------------------------------+-----------------------+------------------------+------------------------+------------------------+-----------------------+-----------------------+-----------------------------------------------------------------------------------------------------------------------------+
   | ansible_winrm_cert_key_pem    |                       |                        |                        |                        | ○                     | ○                     | :menuselection:`WinRM connection information --> WinRM private key file` of :menuselection:`Ansible Common --> Device List` |
   +-------------------------------+-----------------------+------------------------+------------------------+------------------------+-----------------------+-----------------------+-----------------------------------------------------------------------------------------------------------------------------+


.. tip:: | ○: Set target


.. _ansible_common_option_parameter_list:

Option Parameter List
---------------------

.. include:: ../../include/ansible_option_option_parameter_list.rst


.. _ansible_common_aac_resources_list:

Data Resources Deleted by Delete runtime data
-------------------------------------------------

.. include:: ../../include/ansible_option_data-resources-deleted.rst


.. _ansible_common_ita_org_var_ipoint_note:

Notes on Using ITA-Specific Variables in Ansible Automation Controller
----------------------------------------------------------------------

.. include:: ../../include/ansible_option_using-ita-proprietary-variables-in-aac.rst
