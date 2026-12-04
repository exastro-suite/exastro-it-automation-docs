.. monitoring:

==========
Monitoring
==========

Introduction
============

| This document describes how to monitor the Exastro system.


Monitoring Configuration with Zabbix (Kubernetes)
=================================================

| This section gives an example of configuring monitoring of the Exastro system on Kubernetes using Zabbix 6.
| This procedure performs the following.

- | Install the Zabbix agent on the Kubernetes cluster
- | Configure monitoring of the Kubernetes cluster
- | Configure email notification when a failure such as a POD failure occurs in the Exastro system
- | Install the Zabbix agent on the server where the Exastro system logs are aggregated
- | Configure log monitoring and email notification for the Exastro system

Prerequisites
-------------

| The prerequisites for the environment used in this explanation are as follows.

- | The Zabbix server has already been built
- | Log aggregation for the Exastro system has been completed. For how to aggregate logs, see :doc:`./log_aggregation`
- | The Kubernetes cluster on which the Exastro system runs is accessible with the :kbd:`kubectl` command


Kubernetes Monitoring Configuration
-----------------------------------

| Use the Zabbix "Kubernetes nodes by HTTP" template and "Kubernetes cluster state by HTTP" template to configure monitoring of the Kubernetes cluster on which the Exastro system runs.


Installing the Zabbix Agent on the Kubernetes Cluster
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| Install the Zabbix agent on the Kubernetes cluster using Helm charts.
| Official site: `Zabbix Tools / Kubernetes Helm <https://git.zabbix.com/projects/ZT/repos/kubernetes-helm/browse>`_

Zabbix agent: Preparing the helm charts values.yaml
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Extract the :kbd:`values.yaml` used when installing with helm charts using the following command, and edit it.

.. code-block:: shell
   :caption: Command

   helm show values zabbix-chart-6.4/zabbix-helm-chrt > ./zabbix_agent_values.yaml

.. tip::
   | You can register the Zabbix agent helm repository with the following command. This is required only once before running :kbd:`helm show values`.

   .. code-block:: shell
      :caption: Command

      # Register the Zabbix agent Helm repository
      helm repo add zabbix-chart-6.4  https://cdn.zabbix.com/zabbix/integrations/kubernetes-helm/6.4
      # Update the repository information
      helm repo update

| Modify the output :kbd:`zabbix_agent_values.yaml` as follows.

.. literalinclude:: /share/ja/manuals/maintenance/literal_includes/zabbix_agent_values.yaml
   :diff: /share/ja/manuals/maintenance/literal_includes/zabbix_agent_values.org.yaml
   :language: yaml
   :linenos:
   :caption: zabbix_agent_values.yaml

.. note::

   | Because the content output by :kbd:`helm show values` is used as is, commented-out content is also included as is.

Zabbix agent: Installation
^^^^^^^^^^^^^^^^^^^^^^^^^^

| Install using helm by following the official procedure.

.. note::
   | Because the official procedure is followed as is, monitoring is specified as the namespace.

- | Create the namespace

  .. code-block:: shell
     :caption: Command

     kubectl create namespace monitoring

- | Zabbix agent: Installation

  .. code-block:: shell
     :caption: Command

     helm install zabbix zabbix-chart-6.4/zabbix-helm-chrt --dependency-update -f ./zabbix_agent_values.yaml -n monitoring

- | Check the installed :kbd:`Zabbix agent`

  .. code-block:: shell
     :caption: Command

     kubectl get po -n monitoring

  .. code-block:: shell
     :caption: Execution result

     NAME                                               READY   STATUS    RESTARTS   AGE
     zabbix-agent-85cmm                                 1/1     Running   0          54s
     zabbix-agent-86r8k                                 1/1     Running   0          54s
     zabbix-agent-brrk7                                 1/1     Running   0          54s
     zabbix-agent-gbzsx                                 1/1     Running   0          54s
     zabbix-agent-kube-state-metrics-698cc89ff5-8mp29   1/1     Running   0          54s
     zabbix-proxy-d8cb67dfc-88ns9                       1/1     Running   0          54s

Monitoring Configuration with the Kubernetes nodes by HTTP Template
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Obtaining the zabbix-service-account Token
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Obtain the token required to configure the Zabbix Kubernetes nodes by HTTP template.

.. code-block:: shell
   :caption: Command

   kubectl get secret zabbix-service-account -n monitoring -o jsonpath={.data.token} | base64 -d

Adding a Host
^^^^^^^^^^^^^

| On the Zabbix web console screen, add a host.
| For details of the items that can be set with macros, see `Official site: Zabbix + Kubernetes (Kubernetes nodes by HTTP) <https://www.zabbix.com/integrations/kubernetes#kubernetes_nodes_http>`_.

.. list-table:: Host tab settings
 :widths: 20, 20, 20
 :header-rows: 1

 * - Item
   - Setting value
   - Notes
 * - Host name
   - Any value
   -
 * - Templates
   - Kubernetes nodes by HTTP
   - Select from Templates/Applications
 * - Groups
   - Templates/Applications
   -

.. list-table:: Macros tab settings
 :widths: 20, 20, 20
 :header-rows: 1

 * - Macro
   - Value
   - Notes
 * - {$KUBE.API.TOKEN}
   - Value of the obtained token
   -
 * - {$KUBE.API.URL}
   - URL of the Kubernetes API server
   - Required only when the ZABBIX server is outside the Kubernetes cluster

Monitoring Configuration with the Kubernetes cluster state by HTTP Template
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Obtaining the zabbix-service-account Token
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Obtain the token required to configure the Zabbix Kubernetes nodes by HTTP template.

.. code-block:: shell
   :caption: Command

   kubectl get secret zabbix-service-account -n monitoring -o jsonpath={.data.token} | base64 -d

Adding a Host
^^^^^^^^^^^^^

| On the Zabbix web console screen, add a host.
| For details of the items that can be set with macros, see `Official site: Zabbix + Kubernetes (Kubernetes cluster state by HTTP) <https://www.zabbix.com/integrations/kubernetes#kubernetes_state_http>`_.

.. list-table:: Host tab settings
 :widths: 20, 20, 20
 :header-rows: 1

 * - Item
   - Setting value
   - Notes
 * - Host name
   - Any value
   -
 * - Templates
   - Kubernetes cluster state by HTTP
   - Select from Templates/Applications
 * - Groups
   - Templates/Applications
   -

.. list-table:: Macros tab settings
 :widths: 20, 20, 20
 :header-rows: 1

 * - Macro
   - Value
   - Notes
 * - {$KUBE.API.TOKEN}
   - Value of the obtained token
   -
 * - {$KUBE.STATE.ENDPOINT.NAME}
   - zabbix-agent-kube-state-metrics
   -
 * - {$KUBE.API.URL}
   - URL of the Kubernetes API server
   - Required only when the ZABBIX server is outside the Kubernetes cluster


Notification Settings for Resource Failures in the Exastro System
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
| Configure email notification when a failure such as a POD failure occurs in the Exastro system.

Prerequisites
^^^^^^^^^^^^^

| The mail server and the email settings of the users to be notified have been configured

Adding a Trigger Action
^^^^^^^^^^^^^^^^^^^^^^^
| On the Zabbix web console screen, add a trigger action.

.. list-table:: Action tab settings
 :widths: 20, 20, 20
 :header-rows: 1

 * - Item
   - Setting value
   - Notes
 * - Name
   - Any value
   -
 * - Conditions Type
   - Tag value
   -
 * - Conditions Tag
   - namespace
   -
 * - Conditions Operator
   - equals
   -
 * - Conditions Value
   - exastro
   - Namespace where the Exastro system is installed

.. list-table:: Operations tab settings
 :widths: 20, 20, 20
 :header-rows: 1

 * - Item
   - Setting value
   - Notes
 * - Operations - Send to user groups
   - Any group
   - Select a user group to notify a user group
 * - Operations - Send to users
   - Any user
   - Select a user to notify a user
 * - Operations - Send only to
   - Email
   - Select the media used for notification


Log Monitoring Configuration
----------------------------

Installing the Zabbix Agent on the Log Collection Server
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
| Install the Zabbix agent on the log collection server by following the official procedure.
| Official site: `Download and install Zabbix <https://www.zabbix.com/jp/download?zabbix=6.4&components=agent>`_

.. list-table::
 :widths: 20, 20, 20
 :header-rows: 1

 * - Item
   - Selected value
   - Notes
 * - ZABBIX version
   - 6.4
   -
 * - OS distribution
   - Select the one that applies to the log collection server
   -
 * - OS version
   - Select the one that applies to the log collection server
   -
 * - ZABBIX COMPONENT
   - Agent
   -


Configuring the Zabbix Agent
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| Configure the Zabbix agent by referring to the official reference.
| Official site: `Zabbix agent <https://www.zabbix.com/documentation/current/jp/manual/appendix/config/zabbix_agentd>`_

.. note::
   | The following parameter settings are required to perform active checks.
   | Hostname: Specify the host name of the log collection server
   | ServerActive: Connection destination of the Zabbix server

Adding a Host
^^^^^^^^^^^^^

| On the Zabbix web console screen, add a host.

.. list-table::
 :widths: 20, 20, 20
 :header-rows: 1

 * - Item
   - Setting value
   - Notes
 * - Host name
   - Specify the host name of the log collection server
   -
 * - Templates
   - Linux by Zabbix agent active
   - Select from Templates/Operating systems
 * - Groups
   - Linux servers
   -

Adding Items
^^^^^^^^^^^^

| On the Zabbix web console screen, add items for the log files to the added host.
| Items must be set for each log file (excluding the date part used for log rotation).
| For the log list, see :doc:`./log_list`.
| The log file to monitor (regular expression) is :kbd:`^exastro-suite\\.exastro\\.{service in the log list}\\..*\\.log$`.

.. tip::
   | You can obtain the list of log files to monitor (regular expressions) with the following command.

   .. code-block:: shell
      :caption: Command

      (\
        kubectl get deploy -n exastro -o jsonpath='{range .items[*]}{@.metadata.name}{"\n"}'; \
        kubectl get sts  -n exastro -o jsonpath='{range .items[*]}{@.metadata.name}{"\n"}'; \
        kubectl get ds  -n exastro -o jsonpath='{range .items[*]}{@.metadata.name}{"\n"}'; \
        kubectl get cj  -n exastro -o jsonpath='{range .items[*]}{@.metadata.name}{"\n"}'; \
      ) | sed -e '/^$/d' \
          -e '/^ita-web-server/d' \
          -e '/^platform-web/d' \
          -e 's|^|^exastro-suite\\.exastro\\.|' \
          -e 's|$|\\..*\\.log$|'

   .. code-block:: shell
      :caption: Execution result (excerpt)

      ^exastro-suite\.exastro\.ita-api-admin\..*\.log$
      ^exastro-suite\.exastro\.ita-api-oase-receiver\..*\.log$
      ^exastro-suite\.exastro\.ita-api-organization\..*\.log$
      ^exastro-suite\.exastro\.ita-by-ansible-execute\..*\.log$

.. list-table::
 :widths: 20, 20, 20
 :header-rows: 1

 * - Item
   - Setting value
   - Notes
 * - Name
   - Name of the log file
   - Example) exastro-suite.exastro.ita-api-admin.log
 * - Type
   - Zabbix agent (active)
   -
 * - Key
   - logrt
   - Example of the setting value after specifying the logrt parameters: logrt[/var/PersistentVolume/ha-conf-k8s/exastro-logs/^exastro-suite\.exastro\.ita-api-admin\..*\.log$,"[ []ERROR[ \]]","UTF-8",,skip]
 * - logrt file_regexp parameter
   - {log aggregation directory}/{log file to monitor (regular expression)}
   - Example) /var/PersistentVolume/ha-conf-k8s/exastro-logs/^exastro-suite\.exastro\.ita-api-admin\..*\.log$
 * - logrt <regexp> parameter
   - See the table for log extraction conditions for each log file
   - | Example 1) "[ []ERROR[ \\]]"
       Example 2) "[ [](FATAL|ERROR)[ \\]]"
 * - logrt <encoding> parameter
   - "UTF-8"
   -
 * - logrt <maxproclines> parameter
   - Not specified
   -
 * - logrt <mode> parameter
   - skip
   -
 * - logrt <maxdelay> parameter
   - Not specified
   -
 * - logrt <options> parameter
   - Not specified
   -
 * - logrt <persistent_dir> parameter
   - Not specified
   -
 * - Type of information
   - Log
   -
 * - Update interval
   - Any time
   - Use the default value of 1m if there is no problem
 * - History storage period
   - Any period
   - Use the default value of 90d if there is no problem

- | Log extraction conditions for each log file

  .. list-table::
   :widths: 20, 20, 20
   :header-rows: 1

   * - Log file to monitor
     - logrt <regexp> parameter
     - Notes
   * - exastro-suite.exastro.ita-*
     - "[ []ERROR[ \\]]"
     -
   * - exastro-suite.exastro.platform-*
     - "[ []ERROR[ \\]]"
     -
   * - exastro-suite.exastro.keycloak
     - "[ [](FATAL|ERROR)[ \\]]"
     -
   * - exastro-suite.exastro.mariadb
     - "[ []ERROR[ \\]]"
     -
   * - exastro-suite.exastro.mongodb
     - "\\"s\\": \\"(E|F)\\""
     -
   * - exastro-suite.exastro.gitlab
     - "[ [](FATAL|ERROR)[ \\]]"
     -


Adding Triggers
^^^^^^^^^^^^^^^

| On the Zabbix web console screen, add triggers for the log files to the added host.
| Triggers must be set for each item.

.. list-table::
 :widths: 20, 20, 20
 :header-rows: 1

 * - Item
   - Setting value
   - Notes
 * - Name
   - Name of the log file
   - Example) exastro-suite.exastro.ita-api-admin.log
 * - Severity
   - Warning
   - Set the severity according to your operations
 * - Expression - Item
   - Select the created item
   - Example) exastro-suite.exastro.ita-api-admin.log
 * - Expression - Function
   - Select find()
   -
 * - Expression - Last of (T)
   - Not specified
   -
 * - Expression - Time shift
   - Not specified
   -
 * - Expression - O
   - regexp
   -
 * - Expression - V
   - .*
   -
 * - Expression - Result
   - = 1
   -
 * - OK event generation
   - None
   -
 * - PROBLEM event generation mode
   - Multiple
   -
 * - Allow manual close
   - Checked
   -

Notification Settings for Error Log Detection in the Exastro System
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
| Configure email notification when an error is detected in the Exastro system logs.

Prerequisites
^^^^^^^^^^^^^

| The mail server and the email settings of the users to be notified have been configured

Adding a Trigger Action
^^^^^^^^^^^^^^^^^^^^^^^
| On the Zabbix web console screen, add a trigger action.
| All created triggers must be added to the trigger action.

.. list-table:: Action tab settings
 :widths: 20, 20, 20
 :header-rows: 1

 * - Item
   - Setting value
   - Notes
 * - Name
   - Any value
   -
 * - Type of calculation
   - Or
   - Displayed after the second condition is entered
 * - Conditions - Type
   - Trigger
   - Add all created triggers as conditions
 * - Conditions - Operator
   - equals
   -
 * - Conditions - Trigger
   - Select the created trigger
   - Example) exastro-suite.exastro.ita-api-admin.log


.. list-table:: Operations tab settings
 :widths: 20, 20, 20
 :header-rows: 1

 * - Item
   - Setting value
   - Notes
 * - Operations - Send to user groups
   - Any group
   - Select a user group to notify a user group
 * - Operations - Send to users
   - Any user
   - Select a user to notify a user
 * - Operations - Send only to
   - Email
   - Select the media used for notification
