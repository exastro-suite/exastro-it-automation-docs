=========
Job Flow
=========

| In this scenario, using the task of rebuilding the database server built in the :doc:`previous scenario <scenario2>` as a web server, you will learn how to execute multiple jobs as a single flow.
| Specifically, you will perform the following:

1. Change the hostname from db01 to web01 using the hostname change work created in :doc:`scenario1`
2. Using the package installation created in :doc:`scenario2`, uninstall the DB packages and then install the packages for the web server

| to be carried out.

.. tip:: Before starting this scenario, you must complete :doc:`scenario1` and :doc:`scenario2`.


Parameter Design
================

| In this scenario, parameters are entered using the parameter sheets (data sheet) created in :doc:`scenario1` and :doc:`scenario2`, so there is no need to create a new parameter sheet.


Registering Work Procedures
===========================

| In this scenario, the following Movements created in :doc:`scenario1` and :doc:`scenario2` are used, so there is no need to create new Movements.

- Hostname Settings
- Package Management

| Until now, however, each Movement was executed on its own. How can we execute them sequentially?


Creating a Job Flow
-------------------

| Conductor is a mechanism for executing multiple Movements as a single series of work.
| By using Conductor, you can not only execute multiple Movements together, but also incorporate complex logic, such as branching subsequent processing depending on the execution result of a Movement or pausing for user confirmation.

| From :menuselection:`Conductor --> Conductor class edit/execute`, define the job flow.

.. figure:: ../../../../images/learn/quickstart/scenario3/ジョブフローの作成.gif
   :width: 1200px
   :alt: Creating a job flow

| 1. In the upper right pane, under :menuselection:`Conductor information --> Name`, enter :kbd:`Server Build`.
| 2. In the lower right pane, there are the two Movements created in :doc:`scenario1` and :doc:`scenario2`: :kbd:`Hostname Settings` and :kbd:`Package Management`. Drag and drop them to the center of the screen.
| 3. Connect the nodes as follows.

.. list-table:: Connections between nodes
   :widths: 10 10
   :header-rows: 1

   * - OUT
     - IN
   * - :kbd:`Start`
     - :kbd:`Hostname Settings`
   * - :kbd:`Hostname Settings`
     - :kbd:`Package Management`
   * - :kbd:`Package Management`
     - :kbd:`End`

| 4. Click :guilabel:`Register` at the top of the screen.

Registering Work Targets
========================

| Update the registration information of the target device on which the work is performed.

Updating Device Information
---------------------------

| The work target server is db01, which was registered in the :doc:`previous scenario <scenario2>`. This time, however, the DB server is rebuilt as a web server, so update the hostname beforehand.
| Change the hostname of the work target server db01 to web01.

| From :menuselection:`Ansible Common --> Device List`, update the hostname of the work target db01 to web01.

.. figure:: ../../../../images/learn/quickstart/scenario3/機器情報更新.gif
   :width: 1200px
   :alt: Updating device information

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
     - :kbd:`web01`
     - :kbd:`192.168.0.1 * Set an appropriate IP address`
     - :kbd:`Connection user name`
     - :kbd:`(Private key file)`
     - :kbd:`Key authentication (no passphrase)`


Performing the Server Rebuild Work
==================================

Creating a Work Overview
------------------------

| As in the :doc:`previous scenario <scenario2>`, start by drawing up a work plan.

.. list-table:: Work policy
   :widths: 15 10
   :header-rows: 0

   * - Work execution date and time
     - 2023/04/03 12:00:00
   * - Work target
     - db01 (RHEL8)
   * - Work content
     - Rebuild as a web server

Registering the Work Overview
-----------------------------

| From :menuselection:`Basic Console --> Operation List`, register the work execution date and time and the work name.

.. figure:: ../../../../images/learn/quickstart/scenario3/オペレーション登録.png
   :width: 1200px
   :alt: Operation registration

.. list-table:: Operation registration details
   :widths: 15 10
   :header-rows: 1

   * - Operation name
     - Scheduled date for execution
   * - :kbd:`Rebuild as Web Server`
     - :kbd:`2023/04/03 12:00:00`

Setting Parameters
------------------

| In this scenario, the package :kbd:`httpd` is installed on the host db01, but the package :kbd:`mariadb-server` is already installed from the previous scenario.
| To rebuild the host db01 as a web server named web01, you need to change the hostname and the installed packages.

.. list-table:: Changes made by the server rebuild work
   :widths: 10 15 15
   :header-rows: 1

   * - Item
     - Before change
     - After change
   * - Hostname
     - :kbd:`db01`
     - :kbd:`web01`
   * - :kbd:`mariadb-server` package
     - Installed
     - Uninstalled
   * - :kbd:`httpd` package
     - Not installed
     - Installed


| From :menuselection:`Input --> Server Basic Information`, register the parameters for the hostname.

.. figure:: ../../../../images/learn/quickstart/scenario3/サーバ基本情報登録設定.png
   :width: 1200px
   :alt: Server basic information registration

.. list-table:: Setting values for the Server Basic Information parameter
  :widths: 5 20 10
  :header-rows: 2

  * - Hostname
    - Operation
    - Parameter
  * -
    - Operation name
    - Hostname
  * - :kbd:`web01`
    - :kbd:`2023/04/03 12:00:00_Rebuild as Web Server`
    - :kbd:`"{{ __inventory_hostname__ }}"`

| From :menuselection:`Input --> Installed Packages`, register the parameters for the packages.

.. figure:: ../../../../images/learn/quickstart/scenario3/導入パッケージ登録.gif
   :width: 1200px
   :alt: Installed packages registration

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
  * - web01
    - :kbd:`2023/04/03 12:00:00_Rebuild as Web Server`
    - :kbd:`1`
    - :kbd:`mariadb-server`
    - :kbd:`absent`
  * - web01
    - :kbd:`2023/04/03 12:00:00_Rebuild as Web Server`
    - :kbd:`2`
    - :kbd:`httpd`
    - :kbd:`present`

Executing the Work
------------------

1. Preliminary check

   | Check the current state of the server.

   | Check the hostname.

   .. code-block:: bash
      :caption: Command

      # Get the hostname
      hostnamectl status --static

   .. code-block:: bash
      :caption: Execution result

      db01

   | Log in to the server via SSH and check the installation status of the packages.

   .. code-block:: bash
      :caption: Command

      rpm -q mariadb-server

   .. code-block:: bash
      :caption: Execution result

      # The version differs depending on the environment
      mariadb-server-10.3.35-1.module+el8.6.0+15949+4ba4ec26.x86_64

   .. code-block:: bash
      :caption: Command

      rpm -q httpd

   .. code-block:: bash
      :caption: Execution result

      package httpd is not installed

2. Execute the work

   | From :menuselection:`Conductor --> Conductor class edit/execute`, click :guilabel:`Select`.
   | Select the :kbd:`Server Build` Conductor and click :guilabel:`Confirm Selection`.
   | Next, in :guilabel:`Execute` at the top of the screen, select :kbd:`Rebuild as Web Server` for the operation and click :guilabel:`Execute`.

   | The :menuselection:`Conductor confirmation` screen opens. After the execution completes, confirm that the status of all Movements is "Done".

   .. figure:: ../../../../images/learn/quickstart/scenario3/Conductor作業実行.gif
      :width: 1200px
      :alt: Conductor execution

3. Post-execution check

   | Log in to the server via SSH again and confirm that it has been rebuilt as a web server.

   | Check the hostname.

   .. code-block:: bash
      :caption: Command

      # Get the hostname
      hostnamectl status --static

   .. code-block:: bash
      :caption: Execution result

      web01

   | Log in to the server via SSH and check the installation status of the packages.

   .. code-block:: bash
      :caption: Command

      rpm -q mariadb-server

   .. code-block:: bash
      :caption: Execution result

      # The version differs depending on the environment
      is not installed

   .. code-block:: bash
      :caption: Command

      rpm -q httpd

   .. code-block:: bash
      :caption: Execution result

      httpd-2.4.37-51.module+el8.7.0+18026+7b169787.1.x86_64


Summary
=======

| In this scenario, we introduced how to operate Conductor, the job flow of Exastro IT Automation, through a scenario of rebuilding a DB server as a web server.

- By using Conductor, you can execute multiple Movements together.
- Conductor has various control functions.

| In the :doc:`next scenario <practice1>`, you will review the functions covered so far.
