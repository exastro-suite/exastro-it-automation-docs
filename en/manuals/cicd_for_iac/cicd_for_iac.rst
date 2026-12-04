================================
CI/CD For IaC Function
================================

Introduction
************

| This document explains the functions of the CI/CD For IaC function and how to operate it.


Definition of Terms
*******************

| The following terms are used in this document.

.. table:: Description of terms

   +------------------------+------------------------------------------------------------+
   | Term                   | Description                                                |
   +========================+============================================================+
   | ITA                    | Abbreviation of "Exastro IT Automation".                   |
   +------------------------+------------------------------------------------------------+
   | Link Source Asset      | Refers to the assets in the Git repository linked by the   |
   |                        | CI/CD For IaC function.                                    |
   +------------------------+------------------------------------------------------------+
   | Link Target Asset      | Refers to the assets uploaded from the following menus of  |
   |                        | the ITA linking drivers "Ansible-Driver",                  |
   |                        | "Terraform-Cloud/EP-Driver", and "Terraform-CLI-Driver".   |
   |                        |                                                            |
   |                        | - Ansible-Legacy/Playbook Files                            |
   |                        |                                                            |
   |                        | - Ansible-Pioneer/Dialog Files                             |
   |                        |                                                            |
   |                        | - Ansible-LegacyRole/Role package list                     |
   |                        |                                                            |
   |                        | - Ansible Common/File list                                 |
   |                        |                                                            |
   |                        | - Ansible Common/Template Management                       |
   |                        |                                                            |
   |                        | - Terraform-Cloud-EP/Module Files                          |
   |                        |                                                            |
   |                        | - Terraform-Cloud-EP/Policy list                           |
   |                        |                                                            |
   |                        | - Terraform-CLI/Module Files                               |
   +------------------------+------------------------------------------------------------+


Overview of the CI/CD For IaC Function
**************************************

Function Overview
=================

| The CI/CD For IaC function is broadly divided into two functions.

#. | Git integration function

   | Creates a clone of the Git repository in ITA.
   | Through the clone, updates to the link source assets are detected periodically and a list is created in the ITA "Remote repository file" menu.

#. | Asset linking function

   | Registers the link between link source assets and link target assets, and registers the operation and Movement used to verify the operation of the link target assets.
   | When a link source asset is updated, the link target asset is updated automatically, and work is executed with the operation and Movement used for operation verification.


Function Overview Diagram
=========================

| The overview diagram of the CI/CD For IaC function is shown below.


.. image:: /images/ja/cicd_for_iac/CICD_overviews.png
   :width: 800px

CI/CD For IaC Function Menu Structure
*************************************

| This chapter explains the menu structure of the CI/CD For IaC function.


Menu/Screen List
================

| The menu list of the CI/CD For IaC function is described below.

.. table:: Table 2.1-1 CI/CD For IaC Function Menu List

   +--------+----------------+--------------------------+------------------------------------------+
   | **No** | **Menu Group** | **Menu/Screen**          | **Overview**                             |
   +========+================+==========================+==========================================+
   | 1      | CI/CD For IaC  | Remote Repository        | Manages Git repository information       |
   +--------+                +--------------------------+------------------------------------------+
   | 2      |                | Remote repository file   | Manages asset information of the Git     |
   |        |                |                          | repository                               |
   |        |                |                          |                                          |
   |        |                |                          | ※ This menu is hidden at the time of     |
   |        |                |                          | installation.                            |
   +--------+                +--------------------------+------------------------------------------+
   | 3      |                | File link                | Manages linking information between link |
   |        |                |                          | source assets and link target assets     |
   +--------+----------------+--------------------------+------------------------------------------+



How to Use the CI/CD For IaC Function
*************************************

| This section explains how to use the CI/CD For IaC function.

Work Flow
=========

| The standard work flow of the CI/CD For IaC function is as follows.
| Details of each task are described in the following sections.

.. image:: /images/ja/cicd_for_iac/CICD_flow.png
   :width: 5.68819in
   :height: 3.35972in


**Work flow details and references**

#. | Register a remote repository
   | Register the information of the Git repository to be linked.
   | For details, see the ":ref:`cicd_for_iac_remote_repository`" menu.

#. | Register an asset link
   | Register the link between the link source asset and the link target asset.
   | For details, see the ":ref:`cicd_for_iac_file_link`" menu.

#. | Register operation + Movement information in the asset link
   | To verify the operation of an updated link target asset, register an operation and a Movement.
   | For details, see the ":ref:`cicd_for_iac_file_link`" menu.

#. | Check automatic asset updates and operation verification
   | Confirm that the link target asset is updated automatically every time the link source asset is updated.
   | Also, if an operation and a Movement are registered, confirm that work execution is performed automatically.
   | For details, see the ":ref:`cicd_for_iac_file_link`" menu.


CI/CD For IaC Function Menu Operation Instructions
**************************************************

| This chapter explains the menu operations of the CI/CD For IaC function.



CI/CD For IaC Menus
===================

| This section describes the operation of the menus displayed when the CI/CD For IaC function is installed.

.. _cicd_for_iac_remote_repository:

Remote Repository
-----------------

1. | In the "Remote Repository" menu, register the information of the Git repository to be linked.

.. figure:: /images/ja/cicd_for_iac/remote_repository_menu.png
   :width: 800px
   :alt: Submenu screen (Remote Repository)

   Submenu screen (Remote Repository)

2. | The input items of the Remote Repository screen are as follows.

   .. table:: Remote Repository screen input item list

      +----------------+--------------+------------------------------------------------+--------------+----------------+----------------------+
      | **Item**                      | **Description**                                | **Required** | **Input        | **Constraints**      |
      |                               |                                                |              | Format**       |                      |
      +================+==============+================================================+==============+================+======================+
      | Remote Repository Name        | Enter a name that indicates the remote         | ○            | Manual input   | Maximum length 255   |
      |                               | repository in each menu of the CI/CD For IaC   |              |                | bytes                |
      |                               | function.                                      |              |                |                      |
      +----------------+--------------+------------------------------------------------+--------------+----------------+----------------------+
      | Remote Repository (URL)       | Enter the URL of the Git repository to specify | ○            | Manual input   | Maximum length 255   |
      |                               | in the git clone command.                      |              |                | bytes                |
      +----------------+--------------+------------------------------------------------+--------------+----------------+----------------------+
      | Branch                        | Enter the branch name of the Git repository to | \-           | Manual input   | Maximum length 255   |
      |                               | specify in the git clone command.              |              |                | bytes                |
      |                               |                                                |              |                |                      |
      |                               | If left blank, the default branch is           |              |                |                      |
      |                               | specified.                                     |              |                |                      |
      +----------------+--------------+------------------------------------------------+--------------+----------------+----------------------+
      | Protocol                      | Select the protocol used to connect to the Git | ○            | List selection |                      |
      |                               | repository.                                    |              |                |                      |
      |                               |                                                |              |                |                      |
      |                               | ● https                                        |              |                |                      |
      |                               |                                                |              |                |                      |
      |                               | Select this when connecting to the remote Git  |              |                |                      |
      |                               | repository over https.                         |              |                |                      |
      |                               |                                                |              |                |                      |
      |                               | ● ssh password authentication                  |              |                |                      |
      |                               |                                                |              |                |                      |
      |                               | Select this when connecting to the remote Git  |              |                |                      |
      |                               | repository with ssh password authentication.   |              |                |                      |
      |                               |                                                |              |                |                      |
      |                               | ● ssh key authentication (no passphrase)       |              |                |                      |
      |                               | ※ Currently unavailable.                       |              |                |                      |
      |                               |                                                |              |                |                      |
      |                               | Select this when connecting to the remote Git  |              |                |                      |
      |                               | repository with ssh key authentication.        |              |                |                      |
      |                               |                                                |              |                |                      |
      |                               | ● ssh key authentication (with passphrase)     |              |                |                      |
      |                               | ※ Currently unavailable.                       |              |                |                      |
      |                               |                                                |              |                |                      |
      |                               | Select this when connecting to the remote Git  |              |                |                      |
      |                               | repository with ssh key authentication using a |              |                |                      |
      |                               | passphrase.                                    |              |                |                      |
      +----------------+--------------+------------------------------------------------+--------------+----------------+----------------------+
      | Visibility Type               | Select the Visibility type (Public/Private) of | \-           | List selection |                      |
      |                               | the Git repository.                            |              |                |                      |
      |                               | If https is selected as the protocol,          |              |                |                      |
      |                               | selecting the Visibility type is required.     |              |                |                      |
      +----------------+--------------+------------------------------------------------+--------------+----------------+----------------------+
      | Git Account    | User         | Enter the user requested when the git clone    | \-           | Manual input   | Maximum length 255   |
      |                |              | command is executed.                           |              |                | bytes                |
      |                |              | If Private is selected as the Visibility type, |              |                |                      |
      |                |              | entering the user is required.                 |              |                |                      |
      |                +--------------+------------------------------------------------+--------------+----------------+----------------------+
      |                | Password     | Enter the password requested when the git      | \-           | Manual input   | Maximum length 255   |
      |                |              | clone command is executed.                     |              |                | bytes                |
      |                |              |                                                |              |                |                      |
      |                |              | If Private is selected as the Visibility type, |              |                |                      |
      |                |              | entering the password is required.             |              |                |                      |
      |                |              |                                                |              |                |                      |
      |                |              | Note that GitHub discontinued password         |              |                |                      |
      |                |              | authentication on August 13, 2021.             |              |                |                      |
      |                |              |                                                |              |                |                      |
      |                |              | `Reference URL                                 |              |                |                      |
      |                |              | <https://github.blog/2020-12-15-               |              |                |                      |
      |                |              | token-authentication-requirements-for-         |              |                |                      |
      |                |              | git-operations/>`__                            |              |                |                      |
      |                |              |                                                |              |                |                      |
      |                |              | If you use GitHub, where password              |              |                |                      |
      |                |              | authentication has been discontinued, create a |              |                |                      |
      |                |              | personal access token yourself and enter it as |              |                |                      |
      |                |              | the password of the Git account information.   |              |                |                      |
      |                |              |                                                |              |                |                      |
      |                |              | `How to create a personal access token         |              |                |                      |
      |                |              | <https://docs.github.com/en/authentication/    |              |                |                      |
      |                |              | keeping-your-account-and-data-secure/          |              |                |                      |
      |                |              | creating-a-personal-access-token>`__           |              |                |                      |
      +----------------+--------------+------------------------------------------------+--------------+----------------+----------------------+
      | ssh Connection | Password     | Enter the password of the Linux user requested | \-           | Manual input   | Maximum length 255   |
      | Info           |              | when the git clone command is executed.        |              |                | bytes                |
      |                |              |                                                |              |                |                      |
      |                |              | If ssh password authentication is selected as  |              |                |                      |
      |                |              | the protocol, entering the password is         |              |                |                      |
      |                |              | required.                                      |              |                |                      |
      |                +--------------+------------------------------------------------+--------------+----------------+----------------------+
      |                | Passphrase   | Enter the passphrase set for the key file      | \-           | Manual input   | Maximum length 255   |
      |                |              | requested when the git clone command is        |              |                | bytes                |
      |                |              | executed.                                      |              |                |                      |
      |                |              |                                                |              |                |                      |
      |                |              | If ssh key authentication is selected as the   |              |                |                      |
      |                |              | protocol, entering the passphrase is required. |              |                |                      |
      |                +--------------+------------------------------------------------+--------------+----------------+----------------------+
      |                | Connection   | Enter the parameters to set in the environment | \-           | Manual input   | Maximum length 4000  |
      |                | Parameters   | variable "GIT_SSH_COMMAND" when the git clone  |              |                | bytes                |
      |                |              | command is executed.                           |              |                |                      |
      |                |              |                                                |              |                |                      |
      |                |              | GIT_SSH_COMMAND is an environment variable     |              |                |                      |
      |                |              | that can be set in Git 2.3 and later.          |              |                |                      |
      |                |              | If the Git version installed on the ITA server |              |                |                      |
      |                |              | is older than Git 2.3, the configured          |              |                |                      |
      |                |              | parameters are disabled.                       |              |                |                      |
      |                |              |                                                |              |                |                      |
      |                |              | The environment variable "GIT_SSH_COMMAND" has |              |                |                      |
      |                |              | the following parameters set by default.       |              |                |                      |
      |                |              | The configured parameters are appended after   |              |                |                      |
      |                |              | them.                                          |              |                |                      |
      |                |              |                                                |              |                |                      |
      |                |              | UserKnownHostsFile=/dev/null -o                |              |                |                      |
      |                |              | StrictHostKeyChecking=no                       |              |                |                      |
      |                |              |                                                |              |                |                      |
      |                |              | Also, if core.sshCommand is not set in git     |              |                |                      |
      |                |              | config --global, the following parameters are  |              |                |                      |
      |                |              | set.                                           |              |                |                      |
      |                |              |                                                |              |                |                      |
      |                |              | ssh -o UserKnownHostsFile=/dev/null -o         |              |                |                      |
      |                |              | StrictHostKeyChecking=no                       |              |                |                      |
      |                |              |                                                |              |                |                      |
      |                |              | If core.sshCommand is set in git config        |              |                |                      |
      |                |              | --global, include the following parameters.    |              |                |                      |
      |                |              |                                                |              |                |                      |
      |                |              | -o UserKnownHostsFile=/dev/null -o             |              |                |                      |
      |                |              | StrictHostKeyChecking=no                       |              |                |                      |
      +----------------+--------------+------------------------------------------------+--------------+----------------+----------------------+
      | Proxy          | Address      | Enter the address of the proxy server.         | \-           | Manual input   | Maximum length 255   |
      |                |              |                                                |              |                | bytes                |
      |                |              | If ITA is in a proxy environment, this setting |              |                |                      |
      |                |              | may be required for connectivity to the Git    |              |                |                      |
      |                |              | server.                                        |              |                |                      |
      |                |              |                                                |              |                |                      |
      |                |              | If the URL of the proxy server is              |              |                |                      |
      |                |              | `http://proxy.gate.co.jp:8080`,                |              |                |                      |
      |                |              |                                                |              |                |                      |
      |                |              | enter `http://proxy.gate.co.jp` for Address.   |              |                |                      |
      |                |              |                                                |              |                |                      |
      |                |              | Enter 8080 for Port.                           |              |                |                      |
      |                +--------------+------------------------------------------------+--------------+----------------+----------------------+
      |                | port         | Enter the port of the proxy server.            | \-           | Manual input   |                      |
      |                |              |                                                |              |                |                      |
      |                |              | If ITA is in a proxy environment, this setting |              |                |                      |
      |                |              | may be required for connectivity to the Git    |              |                |                      |
      |                |              | server.                                        |              |                |                      |
      +----------------+--------------+------------------------------------------------+--------------+----------------+----------------------+
      | Remote         | Auto Sync    | Select whether to synchronize with the Git     | ○            | List selection | Initial value:       |
      | Repository     |              | repository automatically.                      |              |                | Enabled              |
      | Sync Info      |              |                                                |              |                |                      |
      |                |              | True: Synchronizes with the Git repository at  |              |                |                      |
      |                |              | the entered interval.                          |              |                |                      |
      |                |              |                                                |              |                |                      |
      |                |              | False: Does not synchronize with the Git       |              |                |                      |
      |                |              | repository automatically.                      |              |                |                      |
      |                +--------------+------------------------------------------------+--------------+----------------+----------------------+
      |                | Interval     | Enter the interval for automatically           | \-           | Manual input   | Unit: seconds        |
      |                | (sec)        | synchronizing with the Git repository.         |              |                |                      |
      |                |              |                                                |              |                |                      |
      |                |              | If left blank, the default is 60 seconds.      |              |                |                      |
      +----------------+--------------+------------------------------------------------+--------------+----------------+----------------------+
      | Communication  | Count        | Enter the number of times to retry             | \-           | Manual input   |                      |
      | Retry Info     |              | communication if communication with Git fails. |              |                |                      |
      |                |              | If left blank, the default is 3 times.         |              |                |                      |
      |                +--------------+------------------------------------------------+--------------+----------------+----------------------+
      |                | Interval     | Enter the interval for retrying communication  | \-           | Manual input   | Unit: ms             |
      |                | (ms)         | if communication with Git fails.               |              |                |                      |
      |                |              | If left blank, the default is 1000 ms.         |              |                |                      |
      +----------------+--------------+------------------------------------------------+--------------+----------------+----------------------+
      | Remarks                       | Free-form field.                               | \-           | Manual input   | Maximum length 4000  |
      |                               |                                                |              |                | bytes                |
      +----------------+--------------+------------------------------------------------+--------------+----------------+----------------------+


3. | The items that display the synchronization status with the remote repository are as follows.

   .. list-table:: Remote Repository screen sync status display item list
      :widths: 5 20 5
      :header-rows: 1
      :align: left

      * - Item
        - Description
        - Remarks
      * - Status
        - | The synchronization status with the Git repository is displayed in the following 4 states.
          | Blank: The state after a record is newly registered, updated, or restored from discard
          | Normal: The state where synchronization with the Git repository is performed normally
          | Error: The state where an error occurred in synchronization with the Git repository
          | Resume: The state where the Resume button was clicked
          | When the status becomes Error, synchronization with the Git repository stops.
          | To resume, click the Resume button or update the relevant record.
          | See ":ref:`cicd_for_iac_repository_register_notes`".
        -
      * - Detailed information
        - | If the status becomes Error, the cause of the error is displayed.
          | When you click the Resume button or update the relevant record, the Detailed information is cleared.
        -
      * - Last Date/Time
        - | The date/time when synchronization with the Git repository was last performed is displayed.
          | When you click the Resume button or update the relevant record, the last date/time is cleared.
        -
      * - Resume Button
        - | The button is enabled when the status is Error.
          | When you click the Resume button, the status becomes Resume.
        -

.. _cicd_for_iac_file_link:

File link
-------------

1. | In the "File link" menu, link the link source asset and the link target asset, and register the operation and Movement used to verify the operation of the link target asset.
   | When the link source asset is updated, the internal function automatically updates the link target asset, executes work with the operation and Movement used for operation verification, and displays the processing result.

.. figure:: /images/ja/cicd_for_iac/file_link_menu.png
   :width: 800px
   :alt: Submenu screen (File link)

   Submenu screen (File link)

2. | The input items of the File link screen are as follows.

   .. table:: File link screen input item list
      :widths: 8 8 8 25 12 12 12
      :align: left

      +----------------+-----------------+--------------+----------------------------------------------------------------+--------------+----------------+----------------------+
      | **Item**                                        | **Description**                                                | **Required** | **Input        | **Constraints**      |
      |                                                 |                                                                |              | Format**       |                      |
      +================+=================+==============+================================================================+==============+================+======================+
      | Link Target Asset Name                          | Enter the asset name registered in the link target asset.      | ○            | Manual input   | Maximum length 255   |
      |                                                 | Depending on the Link file type, this name is linked           |              |                | bytes                |
      |                                                 | to the item of the menu below.                                 |              |                |                      |
      |                                                 | The same input rules as the item of each menu apply. Enter the |              |                |                      |
      |                                                 | asset name according to the input rules of each item.          |              |                |                      |
      |                                                 |                                                                |              |                |                      |
      |                                                 | +--------------------------------+---------------------+       |              |                |                      |
      |                                                 | | Menu Name                      | Item Name           |       |              |                |                      |
      |                                                 | +================================+=====================+       |              |                |                      |
      |                                                 | | Ansible-Legacy/Playbook Files  | Playbook File Name  |       |              |                |                      |
      |                                                 | +--------------------------------+---------------------+       |              |                |                      |
      |                                                 | | Ansible-Pioneer/Dialog Files   | No applicable item  |       |              |                |                      |
      |                                                 | +--------------------------------+---------------------+       |              |                |                      |
      |                                                 | | Ansible-LegacyRole/Role        | Role Package Name   |       |              |                |                      |
      |                                                 | | package list                   |                     |       |              |                |                      |
      |                                                 | +--------------------------------+---------------------+       |              |                |                      |
      |                                                 | | Ansible Common/File list       | File Embedded       |       |              |                |                      |
      |                                                 | |                                | Variable Name       |       |              |                |                      |
      |                                                 | +--------------------------------+---------------------+       |              |                |                      |
      |                                                 | | Ansible Common/Template        | Template Embedded   |       |              |                |                      |
      |                                                 | | Management                     | Variable Name       |       |              |                |                      |
      |                                                 | +--------------------------------+---------------------+       |              |                |                      |
      |                                                 | | Terraform-Cloud-EP/Module      | Module File Name    |       |              |                |                      |
      |                                                 | | Files                          |                     |       |              |                |                      |
      |                                                 | +--------------------------------+---------------------+       |              |                |                      |
      |                                                 | | Terraform-Cloud-EP/Policy      | Policy Name         |       |              |                |                      |
      |                                                 | | Management                     |                     |       |              |                |                      |
      |                                                 | +--------------------------------+---------------------+       |              |                |                      |
      |                                                 | | Terraform-CLI/Module Files     | Module File Name    |       |              |                |                      |
      |                                                 | +--------------------------------+---------------------+       |              |                |                      |
      |                                                 |                                                                |              |                |                      |
      |                                                 | The linking process differs depending on conditions such as    |              |                |                      |
      |                                                 | whether the asset name entered in Link Target Asset Name is    |              |                |                      |
      |                                                 | already registered.                                            |              |                |                      |
      |                                                 | For details, see "4. Flow of Link Target Asset Update          |              |                |                      |
      |                                                 | Processing".                                                   |              |                |                      |
      |                                                 |                                                                |              |                |                      |
      |                                                 | Also, if you change the Link Target Asset Name, see "5. Notes  |              |                |                      |
      |                                                 | on Changing the Link Target Asset Name".                       |              |                |                      |
      +----------------+-----------------+--------------+----------------------------------------------------------------+--------------+----------------+----------------------+
      | Git Repository | Asset Path                     | A list of the asset paths of the remote repositories           | ○            | List selection |                      |
      | (From)         |                                | registered in the ":ref:`cicd_for_iac_remote_repository`" menu |              |                |                      |
      |                |                                | is displayed.                                                  |              |                |                      |
      |                |                                |                                                                |              |                |                      |
      |                |                                | If the Link file type is the "Ansible-LegacyRole/Role          |              |                |                      |
      |                |                                | Package Management" menu, see                                  |              |                |                      |
      |                |                                | ":ref:`cicd_for_iac_role_package_notes`".                      |              |                |                      |
      +----------------+-----------------+--------------+----------------------------------------------------------------+--------------+----------------+----------------------+
      | Exastro IT     | Link file type                 | Select the Link file type (menu).                              | ○            | List selection |                      |
      | Automation     |                                | The link target asset can be selected from the menus below.    |              |                |                      |
      | (To)           |                                | To select each menu, the driver corresponding to that menu     |              |                |                      |
      |                |                                | must be installed.                                             |              |                |                      |
      |                |                                |                                                                |              |                |                      |
      |                |                                | +--------------------------------+---------------------------+ |              |                |                      |
      |                |                                | | Menu Name                      | Driver Required to Be     | |              |                |                      |
      |                |                                | |                                | Installed                 | |              |                |                      |
      |                |                                | +================================+===========================+ |              |                |                      |
      |                |                                | | Ansible-Legacy/Playbook Files  | Ansible-Driver            | |              |                |                      |
      |                |                                | +--------------------------------+                           | |              |                |                      |
      |                |                                | | Ansible-Pioneer/Dialog Files   |                           | |              |                |                      |
      |                |                                | +--------------------------------+                           | |              |                |                      |
      |                |                                | | Ansible-LegacyRole/Role        |                           | |              |                |                      |
      |                |                                | | Package Management             |                           | |              |                |                      |
      |                |                                | +--------------------------------+                           | |              |                |                      |
      |                |                                | | Ansible Common/File list       |                           | |              |                |                      |
      |                |                                | +--------------------------------+                           | |              |                |                      |
      |                |                                | | Ansible Common/Template        |                           | |              |                |                      |
      |                |                                | | Management                     |                           | |              |                |                      |
      |                |                                | +--------------------------------+---------------------------+ |              |                |                      |
      |                |                                | | Terraform/Module Files         | Terraform-Cloud/EP-Driver | |              |                |                      |
      |                |                                | +--------------------------------+                           | |              |                |                      |
      |                |                                | | Terraform/Policy list          |                           | |              |                |                      |
      |                |                                | +--------------------------------+---------------------------+ |              |                |                      |
      |                |                                | | Terraform-CLI/Module Files     | Terraform-CLI-Driver      | |              |                |                      |
      |                |                                | +--------------------------------+---------------------------+ |              |                |                      |
      |                +-----------------+--------------+----------------------------------------------------------------+--------------+----------------+----------------------+
      |                | Template        | Variable     | If the "Ansible Common/Template Management" menu is selected   | \-           | Manual input   | Maximum length 4000  |
      |                | Management      | Definition   | as the Link file type, enter the variable definition           |              |                | bytes                |
      |                |                 |              | required for the asset.                                        |              |                |                      |
      |                |                 |              | If any menu other than "Ansible Common/Template Management" is |              |                |                      |
      |                |                 |              | selected, no input is required.                                |              |                |                      |
      |                +-----------------+--------------+----------------------------------------------------------------+--------------+----------------+----------------------+
      |                | Ansible-Pioneer | Dialog Type  | The dialog types registered in the "Ansible-Pioneer/Dialog     | \-           | List selection |                      |
      |                |                 |              | Type" menu are displayed in the list.                          |              |                |                      |
      |                |                 |              | If the "Ansible-Pioneer/Dialog Files" menu is selected as the  |              |                |                      |
      |                |                 |              | Link file type, select the dialog type of the link             |              |                |                      |
      |                |                 |              | target asset from the list.                                    |              |                |                      |
      |                |                 |              | If any menu other than "Ansible-Pioneer/Dialog Files" is       |              |                |                      |
      |                |                 |              | selected as the Link file type, no selection is                |              |                |                      |
      |                |                 |              | required.                                                      |              |                |                      |
      |                |                 +--------------+----------------------------------------------------------------+--------------+----------------+----------------------+
      |                |                 | OS Type      | The OS types registered in the "Ansible-Pioneer/OS Type" menu  | \-           | List selection |                      |
      |                |                 |              | are displayed in the list.                                     |              |                |                      |
      |                |                 |              | If the "Ansible-Pioneer/Dialog Files" menu is selected as the  |              |                |                      |
      |                |                 |              | Link file type, select the OS type of the link target          |              |                |                      |
      |                |                 |              | asset from the list.                                           |              |                |                      |
      |                |                 |              | If any menu other than "Ansible-Pioneer/Dialog Files" is       |              |                |                      |
      |                |                 |              | selected as the Link file type, no selection is                |              |                |                      |
      |                |                 |              | required.                                                      |              |                |                      |
      +----------------+-----------------+--------------+----------------------------------------------------------------+--------------+----------------+----------------------+
      | Asset Sync     | Auto Sync                      | Select whether to automatically update the link target asset   | ○            | List selection | Initial value:       |
      | Info           |                                | when the asset in the Git repository is updated.               |              |                | Enabled              |
      |                |                                |                                                                |              |                |                      |
      |                |                                | True: When the asset in the Git repository is updated, the     |              |                |                      |
      |                |                                | link target asset is updated automatically.                    |              |                |                      |
      |                |                                |                                                                |              |                |                      |
      |                |                                | False: Even if the asset in the Git repository is updated, the |              |                |                      |
      |                |                                | link target asset is not updated.                              |              |                |                      |
      +----------------+-----------------+--------------+----------------------------------------------------------------+--------------+----------------+----------------------+
      | Delivery       | Operation                      | A list of the operations registered in the                     | \-           | List selection |                      |
      | Information    |                                | "Basic Console/Input Operation List" menu is displayed.        |              |                |                      |
      |                |                                |                                                                |              |                |                      |
      |                |                                | Select the operation in which the Movement is executed when    |              |                |                      |
      |                |                                | the link target asset is updated.                              |              |                |                      |
      |                +-----------------+--------------+----------------------------------------------------------------+--------------+----------------+----------------------+
      |                | Movement                       | A list of the Movements registered in the                      | \-           | List selection |                      |
      |                |                                | "Basic Console/Movement List" menu is displayed.               |              |                |                      |
      |                |                                |                                                                |              |                |                      |
      |                |                                | Select the Movement to be executed when the link target asset  |              |                |                      |
      |                |                                | is updated.                                                    |              |                |                      |
      |                +-----------------+--------------+----------------------------------------------------------------+--------------+----------------+----------------------+
      |                | Dry Run                        | Select the mode in which the Movement is executed.             | \-           | List selection |                      |
      |                |                                |                                                                |              |                |                      |
      |                |                                | If True is selected, the Movement is executed in dry run mode  |              |                |                      |
      |                |                                | (dry run for the Ansible driver, Plan confirmation for the     |              |                |                      |
      |                |                                | Terraform driver).                                             |              |                |                      |
      |                |                                |                                                                |              |                |                      |
      |                |                                | If False or nothing is selected, it is not executed in dry run |              |                |                      |
      |                |                                | mode.                                                          |              |                |                      |
      +----------------+-----------------+--------------+----------------------------------------------------------------+--------------+----------------+----------------------+
      | Remarks                                         | Free-form field.                                               | \-           | Manual input   | Maximum length 4000  |
      |                                                 |                                                                |              |                | bytes                |
      +----------------+-----------------+--------------+----------------------------------------------------------------+--------------+----------------+----------------------+


3. | The items that display the synchronization status between the assets in the Git repository and the link target assets are as follows.

   .. table:: File link screen status display item list
      :widths: 1 2 6 1
      :align: left

      +--------------+------------------------+--------------------------------------------------------------+--------------+
      | **Item**                              | **Description**                                              | **Remarks**  |
      +==============+========================+==============================================================+==============+
      | Asset Sync   | Status                 | Displays the sync status of the link source asset and the    |              |
      | Info         |                        | link target asset in the following 4 states.                 |              |
      |              |                        |                                                              |              |
      |              |                        | Blank: The state after a record is newly registered,         |              |
      |              |                        | updated, or restored from discard.                           |              |
      |              |                        |                                                              |              |
      |              |                        | Normal: The state where the link source asset and the link   |              |
      |              |                        | target asset are synchronized normally.                      |              |
      |              |                        |                                                              |              |
      |              |                        | Error: The following two states are possible.                |              |
      |              |                        |                                                              |              |
      |              |                        | - A state where an error occurred in synchronizing the link  |              |
      |              |                        |   source asset and the link target asset                     |              |
      |              |                        |                                                              |              |
      |              |                        | - A state where work execution was attempted with the        |              |
      |              |                        |   configured operation and Movement by updating the link     |              |
      |              |                        |   target asset, but the work could not be executed ※1        |              |
      |              |                        |                                                              |              |
      |              |                        | Resume: The state where the Resume button was clicked        |              |
      |              |                        |                                                              |              |
      |              |                        | When the status becomes Error, synchronization of the link   |              |
      |              |                        | source asset and the link target asset stops. To resume,     |              |
      |              |                        | click the Resume button or update the relevant record.       |              |
      |              +------------------------+--------------------------------------------------------------+--------------+
      |              | Detailed information   | If the sync status of the link source asset and the link     |              |
      |              |                        | target asset becomes Error, the cause of the error is        |              |
      |              |                        | displayed.                                                   |              |
      |              |                        |                                                              |              |
      |              |                        | When you click the Resume button or update the relevant      |              |
      |              |                        | record, the Detailed information is cleared.                 |              |
      |              +------------------------+--------------------------------------------------------------+--------------+
      |              | Last Date/Time         | Displays the date/time when the link source asset and the    |              |
      |              |                        | link target asset were last synchronized.                    |              |
      |              |                        |                                                              |              |
      |              |                        | When you click the Resume button or update the relevant      |              |
      |              |                        | record, the last date/time is cleared.                       |              |
      |              +------------------------+--------------------------------------------------------------+--------------+
      |              | Resume Button          | The button is enabled when the status is Error.              |              |
      |              |                        |                                                              |              |
      |              |                        | When you click the Resume button, the status becomes Resume. |              |
      +--------------+------------------------+--------------------------------------------------------------+--------------+
      | Delivery     | Detailed information   | If work execution was attempted with the configured          |              |
      | Information  |                        | operation and Movement by updating the link target asset but |              |
      |              |                        | the work could not be executed, the cause of the error is    |              |
      |              |                        | displayed. ※1                                                |              |
      |              |                        |                                                              |              |
      |              |                        | Note that if the work execution could be performed, whether  |              |
      |              |                        | the execution result is an error ※2 is not determined.       |              |
      |              |                        | Click the Work Status Check button and check the execution   |              |
      |              |                        | result in the "Each Driver/Check operation status" menu.     |              |
      |              |                        |                                                              |              |
      |              |                        | When you click the Resume button or update the relevant      |              |
      |              |                        | record, the Detailed information is cleared.                 |              |
      |              +------------------------+--------------------------------------------------------------+--------------+
      |              | Work Instance No       | If work execution could be performed with the operation and  |              |
      |              |                        | Movement, the work instance No of the work execution is      |              |
      |              |                        | displayed.                                                   |              |
      |              |                        |                                                              |              |
      |              |                        | When you click the Resume button or update the relevant      |              |
      |              |                        | record, the work instance No is cleared.                     |              |
      |              +------------------------+--------------------------------------------------------------+--------------+
      |              | Work Status Check      | If work execution could be performed with the operation and  |              |
      |              | Button                 | Movement, the Work Status Check button is enabled.           |              |
      |              |                        |                                                              |              |
      |              |                        | When you click the Work Status Check button, the "Each       |              |
      |              |                        | Driver/Check operation status" menu is displayed, where      |              |
      |              |                        | you can check the status of the work execution.              |              |
      |              |                        |                                                              |              |
      |              |                        | For details on "Check operation status", see the "User       |              |
      |              |                        | Manual" of each driver.                                      |              |
      |              |                        |                                                              |              |
      |              |                        | When you click the Resume button or update the relevant      |              |
      |              |                        | record, the Work Status Check button is disabled.            |              |
      +--------------+------------------------+--------------------------------------------------------------+--------------+



| ※1 For example, when the operation or Movement has been discarded.
| ※2 For example, when the link target asset contains an error, or when information required for work execution is insufficient.

.. _cicd_for_iac_link_file_upload_flow:

1. | Flow of Link Target Asset Update Processing

   .. image:: /images/ja/cicd_for_iac/CICD_flow2.png
      :width: 600px

| ※1 If the Link file type is "Ansible-Pioneer/Dialog Files", the link target asset name is a combination of the dialog type and the OS type.
| ※2 If information required for work execution is insufficient, work execution may fail.
| ※3 Differences in items include Remarks. Also, Remarks is always updated as blank.
| ※4 Set "Error" in the "Asset Sync Info/Status" item and the error cause in the "Asset Sync Info/Detailed information" item of the ":ref:`cicd_for_iac_file_link`" menu.
| ※5 Set "Error" in the "Asset Sync Info/Status" item and the error cause in the "Delivery Information/Detailed information" item of the ":ref:`cicd_for_iac_file_link`" menu.
| ※6 Set "Normal" in the "Asset Sync Info/Status" item of the ":ref:`cicd_for_iac_file_link`" menu.

.. _cicd_for_iac_file_link_change_name:

1. | Notes on Changing the Link Target Asset Name
   | If you change the link target asset name, the record of the link target asset before the change remains as is, and a new record is created with the changed link target asset name.


CI/CD For IaC Hidden Menus
==========================

| This section describes the operation of the menus that are not displayed when the CI/CD For IaC function is installed.
| To access each menu, restore the menu in "Management Console/Role/Menu Link Management" so that it is displayed.


Remote repository file
------------------------

1. | The "Remote repository file" menu displays a list of link source assets.

   | The information displayed in the "Remote repository file" menu is updated by an internal function.
   | Do not add, update, or delete records.


.. figure:: /images/ja/cicd_for_iac/remote_repository_file_menu.png
   :width: 800px
   :alt: Submenu screen (Remote repository file)

   Submenu screen (Remote repository file)


1. | The display items of the Remote repository file screen are as follows.

   .. table:: Remote repository file screen item list

      +----------------------+------------------------------------------+--------------+----------------+------------------------+
      | **Item**             | **Description**                          | **Required** | **Input        | **Constraints**        |
      |                      |                                          |              | Format**       |                        |
      +======================+==========================================+==============+================+========================+
      | Remote Repository    | The remote repository name registered in | ○            | List selection |                        |
      | Name                 | the                                      |              |                |                        |
      |                      | ":ref:`cicd_for_iac_remote_repository`"  |              |                |                        |
      |                      | menu is displayed.                       |              |                |                        |
      +----------------------+------------------------------------------+--------------+----------------+------------------------+
      | Asset Path           | The asset path of the link source asset  | ○            | Manual input   | Maximum length 4096    |
      |                      | is displayed.                            |              |                | bytes                  |
      |                      |                                          |              |                |                        |
      |                      | The asset paths of remote repositories   |              |                |                        |
      |                      | whose "Sync Status" is set to "Error" in |              |                |                        |
      |                      | the                                      |              |                |                        |
      |                      | ":ref:`cicd_for_iac_remote_repository`"  |              |                |                        |
      |                      | menu are not displayed.                  |              |                |                        |
      +----------------------+------------------------------------------+--------------+----------------+------------------------+
      | Asset Type           | When the target is an Ansible-LegacyRole | ○            | List selection |                        |
      |                      | asset, "Roles directory" is entered;     |              |                |                        |
      |                      | otherwise, "File" is entered.            |              |                |                        |
      +----------------------+------------------------------------------+--------------+----------------+------------------------+

Appendix
********

.. _cicd_for_iac_repository_register_notes:

Notes on Registering Assets in the Git Repository
=================================================

| Notes on registering assets in the Git repository are described below.

#. | If you register a Git repository that contains an asset name of 256 bytes or more in the ":ref:`cicd_for_iac_remote_repository`" menu, the Git clone command terminates abnormally.

#. | If you register a Git repository that contains an asset name of 4096 bytes or more including the file path in the ":ref:`cicd_for_iac_remote_repository`" menu, the Git clone command terminates abnormally.


.. _cicd_for_iac_role_package_notes:

Notes on Registering Assets Linked to Role package list in the Git Repository
===================================================================================

| Notes on registering assets to be linked to the "Ansible-LegacyRole/Role package list" menu in the Git repository are described below.

#. | Create a directory that contains a directory named roles, and place the files and directories required for the role package under it.
   | The assets that are compressed into a zip as the role package are those under the parent directory of the roles directory. Note that even if you create a directory named roles directly under the root directory of the Git repository, it is not recognized as a roles directory to be linked to the "Ansible-LegacyRole/Role package list" menu.

   |
   | With the following file/directory structure, "sample/roles" is recognized as a roles directory, but "roles" is not recognized as a roles directory.

   | Root directory of the Git repository


   .. code-block:: text
     :caption: Root directory of the Git repository

     |-  roles          ......... Not recognized as a roles directory.
     |   |  ita_readme_test_role.yml
     |   |- test_role
     |      |-  defaults
     |      |     main.yml
     |      |-  tasks
     |            main.yml
     |
     |- sample
         | ita_readme_test_role.yml
         |- roles       ......... Recognized as a roles directory.
             |- test_role
                |- defaults
                |     main.yml
                |- tasks
                      main.yml



| "sample/roles" is displayed in the asset path of the ":ref:`cicd_for_iac_file_link`" menu. Select "sample/roles" as the asset path to link to the "Ansible-LegacyRole/Role package list" menu.

.. figure:: /images/ja/cicd_for_iac/sample_roles.png
   :width: 800px
   :alt: sample_role
