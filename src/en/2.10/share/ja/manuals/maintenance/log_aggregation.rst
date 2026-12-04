===============
Log Aggregation
===============

| This document describes an example of a method for aggregating the logs of each Exastro IT Automation container (in a Kubernetes environment).

About Container Logs
====================

| In the Exastro system, each container outputs its logs to standard output (based on the philosophy of `The Twelve-Factor App <https://12factor.net/logs>`_).
| In a Kubernetes environment, logs written to standard output are deleted when a container is restarted, so to keep the output logs, their contents must be saved separately.
| Also, when running on multiple nodes in a Kubernetes environment, the information is stored on each node, which makes it very difficult to handle when monitoring with a monitoring application.

| Therefore, this document gives an example of a method that aggregates the logs output on each node and outputs them in :kbd:`JSON format` so that they are easy to use with monitoring applications and the like.

.. note::
   | For the logging architecture in Kubernetes, see
   | https://kubernetes.io/docs/concepts/cluster-administration/logging/ .

How to Aggregate Logs
=====================

| This document explains an example of aggregating logs using :kbd:`Fluent Bit` as the log aggregation method.

Installing Fluent Bit
---------------------

| Fluent Bit is installed using Helm charts, based on the official site.
| Official site: `Fluent Bit: Offcial Manual <https://docs.fluentbit.io/manual/installation/kubernetes>`_

Prerequisites
-------------

| The prerequisites for the environment used in this document are as follows.

- | The :kbd:`helm cli` to be used is installed in advance
- | The NFS server used as the output destination and the servers on which Kubernetes runs can connect to each other
- | The directory on the NFS server where logs are aggregated is :kbd:`/var/PersistentVolume/ha-conf-k8s/exastro-logs`, and its access permissions are set to full access

Preliminary Preparation
-----------------------

| To aggregate logs, this document uses a method with NFS and uses a Kubernetes PersistentVolume as the output destination.

Preparing the PersistentVolume
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| As preparation, create the manifest of the PersistentVolume (PV) as the output destination and the resource request (PVC).

.. code-block:: yaml
   :linenos:
   :caption: fluentbit-pv.yaml

   apiVersion: v1
   kind: PersistentVolumeClaim
   metadata:
     name: pvc-exastro-logs
   spec:
     accessModes:
       - "ReadWriteMany"
     resources:
       requests:
         storage: "10Gi"
     storageClassName: ""
     # volumeName: pv-exastro-logs
   ---
   apiVersion: v1
   kind: PersistentVolume
   metadata:
     name: pv-exastro-logs
   spec:
     capacity:
       storage: 20Gi
     accessModes:
       - ReadWriteMany
     persistentVolumeReclaimPolicy: Retain
     storageClassName: ""
     nfs:
       server: 192.168.172.1
       path: /var/PersistentVolume/ha-conf-k8s/exastro-logs
     claimRef:
       name: pvc-exastro-logs
       namespace: default

Fluent Bit: Preparing the helm chart values.yaml
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Extract the :kbd:`values.yaml` used when installing with helm charts using the following command, and edit it.

.. code-block:: shell
   :caption: Command

   helm show values fluent/fluent-bit > fluentbit-values.yaml

.. tip::
   | The Fluent Bit helm repository can be registered with the following commands. This is required only once before running :kbd:`helm show values`.

   .. code-block:: shell
      :caption: Command

      # Register the Fluent Bit Helm repository
      helm repo add fluent https://fluent.github.io/helm-charts
      # Update the repository information
      helm repo update

| Modify the output :kbd:`fluentbit-values.yaml` as follows.

.. literalinclude:: /share/ja/manuals/maintenance/literal_includes/fluentbit-values.yaml
   :diff: /share/ja/manuals/maintenance/literal_includes/fluentbit-values-org.yaml
   :language: yaml
   :linenos:
   :caption: fluentbit-values.yaml

.. note::

   | :kbd:`helm show values` output is used as is, so commented-out content is also included as is.

.. note::

   | Log files are configured to be output in :kbd:`json format`.
   | Log file names are configured to be output as date + container name (including the namespace name), taking log rotation into account.

.. danger::

   | In :kbd:`rewrite_tag`, if the rewrite destination inherits the same tag, an infinite loop occurs and the server becomes unstable, so set the rewritten tag to have different content.

Installation
------------

| Install with helm following the official procedure.

.. note::
   | The official procedure is followed as is, so no namespace is specified.

- | Apply the PV and PVC

  .. code-block:: shell
     :caption: Command

     kubectl apply -f fluentbit-pv.yaml


- | Fluent Bit: Install

  .. code-block:: shell
     :caption: Command

     helm upgrade --install fluent-bit fluent/fluent-bit -f fluentbit-values.yaml

- | Check the installed :kbd:`Fluent Bit`

  .. code-block:: shell
     :caption: Command

     kubectl get po

  .. code-block:: shell
     :caption: Execution result

     NAME               READY   STATUS              RESTARTS   AGE
     fluent-bit-gx2c5   1/1     Running             0          22s
     fluent-bit-tgbls   0/1     ContainerCreating   0          22s
     fluent-bit-xhm6w   0/1     ContainerCreating   0          22s

  .. code-block:: shell
     :caption: Command

     kubectl get daemonset

  .. code-block:: shell
     :caption: Execution result

     NAME         DESIRED   CURRENT   READY   UP-TO-DATE   AVAILABLE   NODE SELECTOR   AGE
     fluent-bit   3         3         3       3            3           <none>          88m

Checking the Output
-------------------

| Right after installation completes, log files are aggregated on the NFS server according to the configured settings.

- | List of aggregated log files (example)

  .. code-block:: shell
     :caption: Execution result

     -rw-r--r-- 1 root root   156434 Mar  5 14:53 exastro-suite.exastro.mongo.20240305.log
     -rw-r--r-- 1 root root   514599 Mar  5 14:53 exastro-suite.exastro.platform-api.20240305.log
     -rw-r--r-- 1 root root     6931 Mar  5 14:51 exastro-suite.exastro.platform-job.20240305.log

- | Contents of an aggregated log file (example)

  .. code-block:: text
     :caption: Contents of an aggregated log file

     {"stream":"stdout","logtag":"F","record_date":"20240301","log":"2024/03/01 16:40:09.098836 INFO (dumm) /app/controllers/internal_maintenance_mode_setting_controller.py(37) ### func:internal_get_maintenance_mode_setting"}
     {"stream":"stdout","logtag":"F","record_date":"20240301","log":"192.168.172.2 - - [01/Mar/2024:16:40:09 +0900] \"GET /internal-api/platform/maintenance-mode-setting HTTP/1.1\" 200 135 \"-\" \"python-requests/2.31.0\""}
     {"stream":"stdout","logtag":"F","record_date":"20240301","log":"192.168.172.2 - - [01/Mar/2024:16:40:09 +0900] \"GET /internal-api/platform/maintenance-mode-setting HTTP/1.1\" 200 135"}
     {"stream":"stdout","logtag":"F","record_date":"20240301","log":"2024/03/01 16:40:10.666816 INFO (dumm) /app/controllers/internal_maintenance_mode_setting_controller.py(37) ### func:internal_get_maintenance_mode_setting"}
     {"stream":"stdout","logtag":"F","record_date":"20240301","log":"192.168.172.2 - - [01/Mar/2024:16:40:10 +0900] \"GET /internal-api/platform/maintenance-mode-setting HTTP/1.1\" 200 135 \"-\" \"python-requests/2.31.0\""}
     {"stream":"stdout","logtag":"F","record_date":"20240301","log":"192.168.172.2 - - [01/Mar/2024:16:40:10 +0900] \"GET /internal-api/platform/maintenance-mode-setting HTTP/1.1\" 200 135"}
     {"stream":"stdout","logtag":"F","record_date":"20240301","log":"2024/03/01 16:40:12.326828 INFO (dumm) /app/controllers/internal_maintenance_mode_setting_controller.py(37) ### func:internal_get_maintenance_mode_setting"}
     {"stream":"stdout","logtag":"F","record_date":"20240301","log":"192.168.172.2 - - [01/Mar/2024:16:40:12 +0900] \"GET /internal-api/platform/maintenance-mode-setting HTTP/1.1\" 200 135 \"-\" \"python-requests/2.31.0\""}
     {"stream":"stdout","logtag":"F","record_date":"20240301","log":"192.168.172.2 - - [01/Mar/2024:16:40:12 +0900] \"GET /internal-api/platform/maintenance-mode-setting HTTP/1.1\" 200 135"}
     {"stream":"stdout","logtag":"F","record_date":"20240301","log":"2024/03/01 16:40:12.807144 INFO (dumm) /app/controllers/internal_maintenance_mode_setting_controller.py(37) ### func:internal_get_maintenance_mode_setting"}
     {"stream":"stdout","logtag":"F","record_date":"20240301","log":"192.168.172.2 - - [01/Mar/2024:16:40:12 +0900] \"GET /internal-api/platform/maintenance-mode-setting HTTP/1.1\" 200 135 \"-\" \"python-requests/2.31.0\""}
     {"stream":"stdout","logtag":"F","record_date":"20240301","log":"192.168.172.2 - - [01/Mar/2024:16:40:12 +0900] \"GET /internal-api/platform/maintenance-mode-setting HTTP/1.1\" 200 135"}
     {"stream":"stdout","logtag":"F","record_date":"20240301","log":"2024/03/01 16:40:12.836383 INFO (dumm) /app/controllers/internal_common_service_controller.py(153) ### func:internal_settings_system_config_list"}
     {"stream":"stdout","logtag":"F","record_date":"20240301","log":"192.168.172.2 - - [01/Mar/2024:16:40:12 +0900] \"GET /internal-api/platform/settings/common HTTP/1.1\" 200 223 \"-\" \"python-requests/2.31.0\""}
     {"stream":"stdout","logtag":"F","record_date":"20240301","log":"192.168.172.2 - - [01/Mar/2024:16:40:12 +0900] \"GET /internal-api/platform/settings/common HTTP/1.1\" 200 223"}
     {"stream":"stdout","logtag":"F","record_date":"20240301","log":"2024/03/01 16:40:12.858139 INFO (dumm) /app/controllers/internal_plan_service_controller.py(62) ### func:limits_get"}
     {"stream":"stdout","logtag":"F","record_date":"20240301","log":"192.168.172.2 - - [01/Mar/2024:16:40:12 +0900] \"GET /internal-api/platform/limits HTTP/1.1\" 200 239 \"-\" \"python-requests/2.31.0\""}
     {"stream":"stdout","logtag":"F","record_date":"20240301","log":"192.168.172.2 - - [01/Mar/2024:16:40:12 +0900] \"GET /internal-api/platform/limits HTTP/1.1\" 200 239"}
     {"stream":"stdout","logtag":"F","record_date":"20240301","log":"2024/03/01 16:40:15.921191 INFO (dumm) /app/controllers/internal_maintenance_mode_setting_controller.py(37) ### func:internal_get_maintenance_mode_setting"}

.. note::
   | This document does not explain deleting log files.
   | We recommend deleting log files according to the capacity (disk size) of the output destination.

