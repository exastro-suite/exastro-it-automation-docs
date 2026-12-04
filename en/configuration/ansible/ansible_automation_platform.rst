===========================
Ansible Automation Platform
===========================

Introduction
============

| This guide aims to explain the system configuration and system requirements needed to operate Exastro IT Automation (hereinafter referred to as ITA)'s Ansible connectivity function (hereinafter referred to as Ansible driver).
| This guide explains the system configuration and system requirements when using Ansible Automation Platform as the execution engine.


System configuration
====================

| The Ansible driver is a standard function available when Exastro IT Automation is installed.
| For instructions on how to install Exastro IT Automation, please see :doc:`../../installation/index`.
|
| If scale-out of the Ansible execution server is required, we recommend a configuration using Ansible Automation Platform.
|
| The following describes the configuration patterns and configuration images of Ansible Automation Platform.

.. _aap_system_design:

System configuration pattern
----------------------------

| Ansible Automation Controller allows operation with extended functions for Ansible execution and a configuration with improved availability.

.. warning::
   | Dedicated servers separate from the ITA system and Ansible Core must be prepared.
   | In addition, Ansible Core (Ansible driver (Agent)) is required because the Playbooks to be executed are encrypted using Ansible Vault.

| The following describes the main configuration patterns and configuration images for using the Ansible driver functions.
| ※ The configuration diagrams omit the ITA system.

.. list-table:: System configuration pattern
   :widths: 5 50 80 25
   :header-rows: 1
   :align: left

   * - No
     - Configuration
     - Description
     - Ansible scale-out
   * - 1
     - | Ansible Automation Platform (Hybrid pattern)
     - | A configuration in which the Ansible Control node itself executes operations on the Managed nodes that are the execution targets.
       | While simple, this configuration requires communication to each Managed node.
     - Yes
   * - 2
     - Ansible Automation Platform (Separate Execution node pattern)
     - | A configuration in which the Ansible Control node works with the Ansible Execution node, and the Ansible Execution node executes operations on each Managed node that is an execution target.
       | The configuration is more complicated, but communication only needs to be possible from the Ansible Control node to the Ansible Execution node, so communication settings for each Managed node are not required.
     - Yes
   * - 3
     - Ansible Automation Platform (Material pull pattern)
     - | A configuration that performs resource linkage using IaC, targeting AAP 2.5 or later and Red Hat Ansible Automation Platform (Managed Service).
       | SSH connection from ITA to AAP is not required, and a configuration that allows only outbound communication from the Ansible Execution Environment to the Platform Gateway is possible.
       | This is a pull-type communication method in which the ITA API is called from the AAP execution node to link ITA-specific resources.
       | Communication from both ITA and Ansible Automation Platform to GitLab must be possible.
     - Yes

.. tabs::

   .. tab:: AAP 2.5 (Hybrid)

      Ansible Automation Platform 2.5 (Hybrid pattern) is described below.

      .. figure:: /images/ja/diagram/aap25_hybrid.drawio.png
         :alt: Ansible Automation Platform 2.5 (Hybrid pattern)
         :width: 900px

         Ansible Automation Platform 2.5 (Hybrid pattern)

      | ※For details on communication within the Ansible Automation Platform configuration, please also refer to
      | 　`Chapter 6. Network ports and protocols | Planning your installation | Red Hat Ansible Automation Platform | 2.5 | Red Hat Documentation <https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.5/html/planning_your_installation/ref-network-ports-protocols_planning>`_.

      .. list-table:: System communication requirements
         :widths: 10 20 20 40 100
         :header-rows: 1
         :align: left

         * - | Number
           - FROM
           - TO
           - | Protocol
             | [Port number ※1]
           - Main application
         * - ①
           - ITA system
           - Platform Gateway
           - | http(s)
             | [80(443)/tcp]
           - Control communication to Ansible Automation Platform
         * - ②
           - ITA system
           - Hybrid Node
           - ssh [22/tcp]
           - Transfer materials to the ITA operation directory (/var/lib/exastro)
         * - ③
           - ITA system
           - GitLab
           - | http(s)
             | [80(443)/tcp]
           - Synchronize AnsibleProject (Playbook/Role/Inventory, etc.)
         * - ④
           - Hybrid Node
           - Managed node (work target)
           - | Any
             | (ssh [22/tcp] WinRM [5985-5986/tcp] telnet [23/tcp] etc. ※2)
           - Connection for Ansible execution
         * - ⑤
           - Hybrid Node
           - GitLab
           - | http(s)
             | [80(443)/tcp]
           - Synchronize AnsibleProject (Playbook/Role/Inventory, etc.)

      | ※1 Port numbers are standard port numbers for each protocol and may differ depending on the environment.
      | ※2 The protocols for the communication ④ are typical examples. The protocol used may differ depending on the Ansible module.

   .. tab:: AAP 2.5 (Separate Execution node)

      Ansible Automation Platform 2.5 (Separate Execution node pattern) is described below.

      .. figure:: /images/ja/diagram/aap25_divide.drawio.png
         :alt: Ansible Automation Platform 2.5 (Separate Execution node pattern)
         :width: 1200px

         Ansible Automation Platform 2.5 (Separate Execution node pattern)

      | ※For details on communication within the Ansible Automation Platform configuration, please also refer to
      | 　`Chapter 6. Network ports and protocols | Planning your installation | Red Hat Ansible Automation Platform | 2.5 | Red Hat Documentation <https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.5/html/planning_your_installation/ref-network-ports-protocols_planning>`_.

      .. list-table:: System communication requirements
         :widths: 10 20 20 40 100
         :header-rows: 1
         :align: left

         * - | Number
           - FROM
           - TO
           - | Protocol
             | [Port number ※1]
           - Main application
         * - ①
           - ITA system
           - Platform Gateway
           - | http(s)
             | [80(443)/tcp]
           - Control communication to Ansible Automation Platform
         * - ②
           - ITA system
           - Execution Node
           - ssh [22/tcp]
           - Transfer materials to the ITA operation directory (/var/lib/exastro)
         * - ③
           - ITA system
           - GitLab
           - | http(s)
             | [80(443)/tcp]
           - Synchronize AnsibleProject (Playbook/Role/Inventory, etc.)
         * - ④
           - Execution Node
           - Managed node (work target)
           - | Any
             | (ssh [22/tcp] WinRM [5985-5986/tcp] telnet [23/tcp] etc. ※2)
           - Connection for Ansible execution
         * - ⑤
           - Controller Node
           - GitLab
           - | http(s)
             | [80(443)/tcp]
           - Synchronize AnsibleProject (Playbook/Role/Inventory, etc.)

      | ※1 Port numbers are standard port numbers for each protocol and may differ depending on the environment.
      | ※2 The protocols for the communication ④ are typical examples. The protocol used may differ depending on the Ansible module.

   .. tab:: AAP (Material pull)

      .. note::
         | The execution engine "Ansible Automation Platform (Cloud)" targets AAP 2.5 or later and Red Hat Ansible Automation Platform (Managed Service).

      The case of outbound communication only from EE to AAP for Ansible Automation Platform (Cloud) is described below.

      | This configuration supports both the Hybrid pattern and the Separate Execution node pattern.
      | In either pattern, a configuration that allows only outbound communication from the Execution Node to the Platform Gateway is possible.

      .. figure:: /images/ja/diagram/aapcloud_hybrid.drawio.png
         :alt: AAP pull type Hybrid pattern
         :align: center
         :width: 800px

      .. figure:: /images/ja/diagram/aapcloud_divide.drawio.png
         :alt: AAP pull type Separate Execution node pattern
         :align: center
         :width: 800px


      .. list-table:: System communication requirements (common to Hybrid pattern and Separate Execution node pattern)
         :widths: 5 25 25 15 40
         :header-rows: 1
         :align: left

         * - | Number
           - FROM
           - TO
           - | Protocol
             | [Port number ※1]
           - Main application
         * - ①
           - ITA system
           - Platform Gateway
           - | http(s)
             | [80(443)/tcp]
           - Control communication to Ansible Automation Platform
         * - ②
           - ITA system
           - GitLab
           - | http(s)
             | [80(443)/tcp]
           - Synchronize AnsibleProject (Playbook/Role/Inventory, etc.)
         * - ③
           - Controller Node
           - GitLab
           - | http(s)
             | [80(443)/tcp]
           - | Synchronize AnsibleProject (Playbook/Role/Inventory, etc.)
             | ※For Ansible Automation Platform (Cloud), AAP must be able to communicate with GitLab
         * - ④
           - Execution Node
           - ITA API
           - | http(s)
             | [80(443)/tcp]
           - | Obtain ITA-specific materials
             | Performed from localhost on the EE
             | Endpoint: GET /api/{org_id}/workspaces/{ws_id}/aap/{exec_no}/populated_data
             | Material link by the IaC method (input data, etc.)
         * - ⑤
           - Execution Node
           - Managed node (work target)
           - | Any
             | (ssh [22/tcp] WinRM [5985-5986/tcp] telnet [23/tcp] etc. ※2)
           - Connection for Ansible execution
         * - ⑥
           - Execution Node
           - ITA API
           - | http(s)
             | [80(443)/tcp]
           - | Send result files
             | Send materials and result files managed on ITA (Conductor directory, etc.)
             | Endpoint: POST /api/{org_id}/workspaces/{ws_id}/aap/{exec_no}/result_data

      | ※1 Port numbers are standard port numbers for each protocol and may differ depending on the environment.
      | ※2 The protocols for the communication ⑤ are typical examples. The protocol used may differ depending on the Ansible module.


   .. tab:: AAP 2.4 (Hybrid)

      Ansible Automation Platform 2.4 (Hybrid pattern) is described below.

      .. figure:: /images/ja/diagram/aap24_hybrid.drawio.png
         :alt: Ansible Automation Platform 2.4 (Hybrid pattern)
         :width: 900px

         Ansible Automation Platform 2.4 (Hybrid pattern)

      | ※For details on communication within the Ansible Automation Platform configuration, please also refer to
      | 　`Chapter 5. Network ports and protocols | Red Hat Ansible Automation Platform planning guide | Red Hat Ansible Automation Platform | 2.4 | Red Hat Documentation <https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.4/html/red_hat_ansible_automation_platform_planning_guide/ref-network-ports-protocols_planning>`_.

      .. list-table:: System communication requirements
         :widths: 10 20 20 40 100
         :header-rows: 1
         :align: left

         * - | Number
           - FROM
           - TO
           - | Protocol
             | [Port number ※1]
           - Main application
         * - ①
           - ITA system
           - Hybrid Node
           - | http(s)
             | [80(443)/tcp]
           - Control communication to Ansible Automation Platform
         * - ②
           - ITA system
           - Hybrid Node
           - ssh [22/tcp]
           - Transfer materials to the ITA operation directory (/var/lib/exastro)
         * - ③
           - ITA system
           - GitLab
           - | http(s)
             | [80(443)/tcp]
           - Synchronize AnsibleProject (Playbook/Role/Inventory, etc.)
         * - ④
           - Hybrid Node
           - Managed node (work target)
           - | Any
             | (ssh [22/tcp] WinRM [5985-5986/tcp] telnet [23/tcp] etc. ※2)
           - Connection for Ansible execution
         * - ⑤
           - Hybrid Node
           - GitLab
           - | http(s)
             | [80(443)/tcp]
           - Synchronize AnsibleProject (Playbook/Role/Inventory, etc.)

      | ※1 Port numbers are standard port numbers for each protocol and may differ depending on the environment.
      | ※2 The protocols for the communication ④ are typical examples. The protocol used may differ depending on the Ansible module.

   .. tab:: AAP 2.4 (Separate Execution node)

      Ansible Automation Platform 2.4 (Separate Execution node pattern) is described below.

      .. figure:: /images/ja/diagram/aap24_divide.drawio.png
         :alt: Ansible Automation Platform 2.4 (Separate Execution node pattern)
         :width: 1200px

         Ansible Automation Platform 2.4 (Separate Execution node pattern)

      | ※For details on communication within the Ansible Automation Platform configuration, please also refer to
      | 　`Chapter 5. Network ports and protocols | Red Hat Ansible Automation Platform planning guide | Red Hat Ansible Automation Platform | 2.4 | Red Hat Documentation <https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.4/html/red_hat_ansible_automation_platform_planning_guide/ref-network-ports-protocols_planning>`_.

      .. list-table:: System communication requirements
         :widths: 10 20 20 40 100
         :header-rows: 1
         :align: left

         * - | Number
           - FROM
           - TO
           - | Protocol
             | [Port number ※1]
           - Main application
         * - ①
           - ITA system
           - Controller Node
           - | http(s)
             | [80(443)/tcp]
           - Control communication to Ansible Automation Platform
         * - ②
           - ITA system
           - Execution Node
           - ssh [22/tcp]
           - Transfer materials to the ITA operation directory (/var/lib/exastro)
         * - ③
           - ITA system
           - GitLab
           - | http(s)
             | [80(443)/tcp]
           - Synchronize AnsibleProject (Playbook/Role/Inventory, etc.)
         * - ④
           - Execution Node
           - Managed node (work target)
           - | Any
             | (ssh [22/tcp] WinRM [5985-5986/tcp] telnet [23/tcp] etc. ※2)
           - Connection for Ansible execution
         * - ⑤
           - Controller Node
           - GitLab
           - | http(s)
             | [80(443)/tcp]
           - Synchronize AnsibleProject (Playbook/Role/Inventory, etc.)

      | ※1 Port numbers are standard port numbers for each protocol and may differ depending on the environment.
      | ※2 The protocols for the communication ④ are typical examples. The protocol used may differ depending on the Ansible module.


System requirements
===================

| The system requirements for the Ansible driver conform to those of the Exastro IT Automation system. Please see :doc:`System requirements for the Kubernetes cluster<../kubernetes/kubernetes>`.

| This section describes the system requirements for Ansible Automation Platform.

..  include:: ../../include/aap_versions.rst


Playbook link
=============

| This section describes the Playbook link between ITA and Ansible Automation Platform.

Differences in Playbook link depending on the execution engine

- Ansible Automation Controller
- Ansible Automation Platform (Cloud)

.. tabs::

   .. tab:: Ansible Automation Controller

      .. figure:: /images/ja/diagram/playbook_link_between_aap_and_container.drawio.png
         :alt: Playbook link diagram between ITA and Ansible Automation Platform 2.x
         :width: 600px

      Playbook link diagram between ITA and Ansible Automation Platform 2.x

      - ① Extract the set of Playbooks
      - ② Create a Git repository that links the set of Playbooks with Ansible Automation Controller
      - ③ Generate the data resources required for Playbook execution (including Git connection information) via the REST API
      - ④ Transfer the set of Playbooks to the ITA operation directory by file transfer (scp)
      - ⑤ Link the Git repository created in ITA to the SCM management directory

   .. tab:: Ansible Automation Platform (Cloud)

      .. figure:: /images/ja/diagram/playbook_link_between_aaponcloud_and_container.drawio.png
         :alt: Playbook link diagram between ITA and Ansible Automation Platform (pull type)
         :width: 600px

      Playbook link diagram between ITA and Ansible Automation Platform (Cloud)

      - ① Extract the set of Playbooks
      - ② Create a Git repository that links the set of Playbooks with Ansible Automation Platform
      - ③ Generate the data resources required for Playbook execution (including Git connection information) via the REST API
      - ④ Link the Git repository created in ITA to the SCM management directory
      - ⑤ Link ITA-specific materials to the execution node (http[s]) (the execution node obtains the materials from ITA)

      .. note::
         |  For the link of ITA-specific materials in ⑤, see :ref:`operational_flow_of_ansible_automation_platform_cloud_approach`.


Initial settings
================

| After installing Ansible Automation Platform, configure the following settings depending on the execution engine.

.. list-table:: Ansible Core system requirements
   :widths: 45 35 20
   :header-rows: 1
   :align: center

   * - Setting
     - Ansible Automation Controller
     - Ansible Automation Platform (Cloud)
   * - ITA operation directory preparation
     - ○
     - ×
   * - ITA operation directory publication
     - ○
     - ×
   * - Ansible Automation Platform file transfer user preparation
     - ○
     - ×
   * - Preparation of a user for Git linked with Ansible Automation Platform
     - ○
     - ○
   * - Proxy settings
     - △
     - ×


| ○: Required　×: Not required　△: Required depending on user conditions



ITA operation directory and file transfer user preparation
----------------------------------------------------------

| Create the ITA operation directory on the Execution Node of Ansible Automation Platform.
| For cluster configurations, create the directory on all the configured Execution Nodes.
| The directory does not need to be created on the Platform Gateway (2.5 only), Controller Node, or Hop Node of Ansible Automation Platform.
|

.. list-table:: ITA operation directory information
   :widths: 35 120
   :header-rows: 1
   :align: left

   * - Item
     - Setting value
   * - Directory path
     - /var/lib/exastro
   * - Owner/Group
     - awx:awx
   * - Permission
     - 0755


ITA operation directory publication
-----------------------------------

| Log in to Ansible Automation Platform through your browser and set :file:`/var/lib/exastro/` in :menuselection:`Settings --> Job --> Paths to expose to isolated jobs`.

.. figure:: /images/ja/diagram/publish_ita_operation_director.png
   :width: 600px


Ansible Automation Platform file transfer user preparation
----------------------------------------------------------

| When generating Ansible Automation Platform projects from ITA, you must transfer a set of Playbook files to the following directory in Ansible Automation Platform.
| Prepare a Linux user for file transfers.
| ※We recommend setting a password for the awx user generated when Ansible Automation Platform is installed and using that user.

| ・ITA operation directory (/var/lib/exastro)


| The prepared Linux user needs to be registered in the ITA system.
| Please refer to :ref:`ansible_common_ansible_automation_controller_hosts` and register the user.


Preparing a user for GitLab linked with Ansible Automation Platform
-------------------------------------------------------------------

| The SCM type for projects generated from ITA to Ansible Automation Platform is Git.
| The destination Git repository is created on the external GitLab server specified when ITA was built.
|
| An access token that can create and operate users is required.
| For the setting method, see :ref:`installation_kubernetes_gitlablinkage`.



Proxy settings
--------------

| Depending on the Ansible Automation Platform settings, an execution environment container image is downloaded from a website specified by Red Hat when running operations.
| Log in to Ansible Automation Platform through your browser, access :menuselection:`Settings --> Job --> Extra environment variables` and configure the following environment variables.

-  https_proxy
-  http_proxy
-  no_proxy
-  HTTPS_PROXY
-  HTTP_PROXY
-  NO_PROXY

.. figure:: /images/ja/diagram/proxy_settings.png
   :width: 600px

.. warning::
  | If Ansible Automation Platform is running in a Proxy environment, Proxy settings need to be configured in Ansible Automation Platform. Running operations without Proxy settings might make it impossible to obtain the cause of errors.


Adding Organizations
=========================

.. _platform_make_organization:

Create Organizations
--------------------

| Create an Organization.
| Log in as admin (administrator) to Ansible Automation Platform.
|

#. | Click the :guilabel:`Add` button under :menuselection:`Access --> Organization`.
#. | Fill out the corresponding items and click :guilabel:`Save`.
   |
   | See the table below for the required items and their values.

.. list-table::
   :widths: 35 80 80
   :header-rows: 1
   :align: left

   * - Item
     - Set value
     - Remarks
   * - Name
     - (User-set name)
     -
   * - Instance group
     - ※Leave as unselected
     - Set with ":ref:`platform_connection_instance` "


.. _make_application:

Register Application
--------------------

| Register Application for paying out connection tokens.
| Log in as admin (administrator) to Ansible Automation Platform.
|

#. | Click the :guilabel:`Add` button under :menuselection:`Management --> Application`.
#. | Fill out the corresponding items and click :guilabel:`Save`.
   |
   | See the table below for the required items and their values.

.. list-table::
   :widths: 35 80 80
   :header-rows: 1
   :align: left

   * - Item
     - Set value
     - Remarks
   * - Name
     - (User-set name)
     - Use with「 :ref:`platform_output_token` 」
   * - Organization
     - Select organization created here:" :ref:`platform_make_organization` "
     -
   * - Authentication grant type
     - Select Resource owner password base
     -
   * - Client type
     - Secret
     -

.. _platform_architecture_user:

Create user
------------

| Create user for Organization.
| Log in as admin (administrator) to Ansible Automation Platform.
|

#. | Click the :guilabel:`Add` button under :menuselection:`Access --> User`.
#. | Fill out the corresponding items and click :guilabel:`Save`.
   |
   | See the table below for the required items and their values.


.. list-table::
   :widths: 35 80 80
   :header-rows: 1
   :align: left

   * - Item
     - Set value
     - Remarks
   * - Name
     - (User-set name)
     -
   * - Password
     - (User-set password)
     -
   * - Confirm Password
     - (User-set password)
     -
   * - User type
     - Select Standard user
     -
   * - Organization
     - Select organization created here: ":ref:`platform_make_organization` "
     -

.. _platform_organization_roles:

Configure Roles
---------------

| Configure roles that will link the Users to the Organizations.
| Log in as admin (administrator) to Ansible Automation Platform.
|

#. | Click the username you created in :ref:`platform_architecture_user`  under :menuselection:`Access --> User`.
#. | This will move you to the User details menu. Select "Role" and click the :guilabel:`Add` button.
#. | Follow the instructions below and add the required user permissions.

   #. | When adding Resource types, select "Organization" and click the :guilabel:`Next` button.
   #. | When selecting List items, select the organization created in :ref:`platform_make_organization` and click the :guilabel:`Next` button.
      | ※Do not grant any roles to organizations that were not created in :ref:`platform_make_organization`.
   #. | When selecting role, select both "Admin" and "Member" and click :guilabel:`Save`.



.. _platform_output_token:

Authentication token pay-out
----------------------------

| Log in as :ref:`platform_architecture_user` to Ansible Automation Platform.
|

#. | Press the :guilabel:`Add` button under :menuselection:`Access --> User`.
#. | Fill out the corresponding items and click :guilabel:`Save`.
   |
   | See the table below for the required items and their values.

.. list-table::
   :widths: 35 50 30
   :header-rows: 1
   :align: left

   * - Item
     - Set value
     - Remarks
   * - Application
     - Select application created here: " :ref:`make_application` ""
     -
   * - Range
     - Select Write
     -

Add Workspaces
==========================

Create Instance
----------------------

| This section describes how to create and build an instance. For the specific build procedure, please refer to the documentation of Red Hat and the service provider.

#. Log in to Red Hat Ansible Automation Platform.
#. In the navigation panel, select Instances and click Create instance.
#. In the Host name field, enter the domain name or IP address of the execution node and click Create instance.
#. Click the download icon next to Install bundle.
#. Edit the inventory.
#. Install receptor.

.. note::
    | The procedure for adding an instance differs depending on the deployment method (installation architecture) of Ansible Automation Platform.
    | Create and integrate the instance according to the environment you built and the service you use.

.. _platform_ansible_execution_environment:

Integrate Instance
----------------------

| Integrate the instance, the Ansible Execution Environment (hereinafter also written as Ansible ee).


Create Instance groups
------------------------

| ※ If there already is an instance group to which the integrated instance (Ansible ee) is to be added, proceed to the next step, :ref:`platform_add_insetance`.

| Log in as admin (administrator) to Ansible Automation Platform.
|

#. | Select the Instance group you are adding the Ansible ee Instance in :ref:`platform_ansible_execution_environment` under :menuselection:`Management --> Instance group`.
#. | Fill out the corresponding items and click :guilabel:`Save`.
   |
   | See the table below for the required items and their values.

.. list-table::
   :widths: 35 30 50
   :header-rows: 1
   :align: left

   * - Item
     - Set value
     - Remarks
   * - Name
     - (User-set name)
     - See the following for rules regarding names.


.. _platform_add_insetance:

Add Instance to Instance group
----------------------------------------

| Add the Ansible ee instance from :ref:`platform_ansible_execution_environment` to the Instance group.
| Log in as admin (administrator) to Ansible Automation Platform.
|

#. | Select the Instance group you are adding the Ansible ee Instance in :ref:`platform_ansible_execution_environment` under :menuselection:`Management --> Instance group`.
#. | This will move you to the Instance group details menu. Press the :menuselection:`Instance` tab and click the :guilabel:`Associate` button.
#. | This will move you to the Instance selection menu. the Ansible ee Instance should be displayed. Select it and press the :guilabel:`Save` button.


.. _platform_connection_instance:

Link Organization and Instance group
------------------------------------

|  Link the Instance group from earlier with the organization created in :ref:`platform_make_organization`.
|  Log in as admin (administrator) to Ansible Automation Platform.
|

#. | Go to :menuselection:`Access --> Organization` and select the name of the Organization created in :ref:`platform_make_organization`.
#. | This will move you to the Details menu. Press the :guilabel:`Edit` button.
#. | This will move you to the Edit menu. Select the Instance group from earlier and click the :guilabel:`Save` button.
   | ※Multiple selectable


Register Authentication token and Organization to ITA
-----------------------------------------------------

| Register the Authentication token created in :ref:`platform_output_token` and the Organization created in :ref:`platform_make_organization` to :menuselection:`Ansible common --> Interface information`

.. warning:: | When registering Organization names, make sure to open interface information,  and select the name of the Organization created in ":ref:`platform_make_organization`" approximately 1 minute after registering the Authentication token.

  ※The Backyard collects the organizations associated with the users corresponding to each authentication token and displays them in the pull-down.


.. note:: | If a user created in the " :ref:`platform_organization_roles`" section has been granted multiple organization roles, a randomly selected organization will be used as the default value.


.. _about_ansible_automation_platform_cloud:

About Ansible Automation Platform (Cloud)
=========================================

Configuration example in a cloud environment
--------------------------------------------

| Ansible Automation Platform (Cloud) is suitable for using AAP in a cloud environment.
| A configuration example in an AWS environment is shown below (the same approach can be applied to other cloud providers).
| This is an example of Ansible Automation Platform on AWS with GitLab built in a cloud environment.


.. figure:: /images/ja/configuration/ansible/ansible_overview_sample_aap_on_aws_diagram.drawio.png
   :alt:  Configuration example when using Ansible Automation Platform on AWS
   :width: 900px

   Configuration example when using Ansible Automation Platform on AWS

.. warning::
   | The communications shown with red lines cross the network boundaries between AAP on AWS, GitLab.com, and the intranet environment.
   | Before deployment, check the configuration and settings used when building ITA, verify connectivity of each communication path, and confirm that the communication requirements for Firewall, Proxy, DNS, etc. are satisfied.



**Features of the network configuration:**

- Outbound communication from the Execution Node to the Platform Gateway is allowed
- SSH connection from ITA to AAP is not required
- Outbound communication [HTTP(S)] from the Execution Node to the ITA API is allowed
- Communication from AAP to GitLab is allowed

.. note::
  | The environment must be built in a configuration that allows connection from AAP in the cloud environment to GitLab.


Material link method for ITA-specific materials by execution engine
--------------------------------------------------------------------

.. list-table:: Comparison of material link methods
   :widths: 25 40 35
   :header-rows: 1
   :align: left

   * - Item
     - Ansible Automation Controller
     - Ansible Automation Platform (Cloud)
   * - Link method for ITA-specific materials
     - SSH method
     - IaC method
   * - SSH connection from ITA to AAP (Execution Node)
     - Required
     - Not required
   * - Material transfer direction
     - Push from ITA to AAP
     - Pull from AAP to ITA
   * - Material transfer protocol
     - SSH/SCP
     - HTTPS (REST API)
   * - ITA operation directory
     - Required on the AAP side
     - Not required
   * - File transfer user
     - Required on the AAP side
     - Not required
   * - Communication direction of the Execution Node
     - Inbound (SSH receive)
     - Outbound only
   * - Playbook description
     - No change
     - No change

.. note::
   | Regarding Playbook descriptions, there is no difference between execution engines for Playbooks that use ITA-specific variables.
   | The only difference is the material link method for ITA-specific materials; the behavior during Ansible execution is the same.


Enabling the material menu for Ansible Automation Platform (Cloud) link
-----------------------------------------------------------------------

| To customize the IaC used with the Ansible Automation Platform (Cloud) method, you must enable the "Ansible Automation Platform (Cloud) link materials" menu in the role/menu link.
| This menu is for internal processing, so it is hidden by default.

| To display hidden menus, restore each menu in :menuselection:`Management console --> Role/menu link management`. For details, see :ref:`role_menu_link`.

.. warning::
   | The Ansible Automation Platform (Cloud) link materials menu is used for material linking during operation execution.
   | Changing it may affect operation execution, so manual editing is not recommended.
   | If you make changes, do so while taking the impact on material link processing into consideration.
