========================
Data Backup and Restore
========================

Purpose
=======

| This document describes the procedures for backing up and restoring the persistent data used by the Exastro system.
| If a data backup mechanism is available through a public cloud service, you may use it instead.


Prerequisites
=============

| The backup and restore procedures described on this page require the following prerequisites to be met.

Conditions
----------

- | The following commands are available

  - :command:`tar`
  - :command:`kubectl`

- | The server in the working environment has sufficient free disk space

.. _backup_encrypt_key:

Backing Up the Encryption Key
-----------------------------

.. include:: ../../include/backup_encrypt_key_k8s.rst

Overview
========

| The data to be backed up and restored is the following three items.

- | Backup/restore targets

  - Exastro Platform database
  - Exastro IT Automation database
  - Exastro IT Automation shared files
  - Exastro IT Automation OASE MongoDB

| These data are backed up and restored using the :command:`kubectl` command.

| The work flow is as follows. First, stop the reverse proxy to restrict data writes from users.
| Next, stop the backyard processing and back up the data.
| Finally, return the number of Pods to the number before the work.

| The restore work follows the same flow.

.. danger::
  | This procedure causes a service outage.

Backup
======

Stopping the Service
--------------------

.. include:: ../../include/stop_service_k8s_backup.rst

Backup
------

| The procedure differs depending on whether Exastro Platform and Exastro IT Automation share a database or use separate databases in the Exastro system.


#. Create a maintenance container

   | Create a container for backing up the database and files.

   .. code-block:: bash
      :caption: Command
      :linenos:

      cat <<_EOF_ | kubectl apply -f - --namespace exastro
      apiVersion: v1
      kind: Pod
      metadata:
        name: exastro-maintenance
        namespace: exastro
      spec:
        containers:
        - command:
          - sh
          - -c
          args:
          - |
            #!/bin/bash
            sleep 3600
          env:
          - name: PF_DB_DATABASE
            valueFrom:
              configMapKeyRef:
                key: DB_DATABASE
                name: platform-params-pf-database
          - name: PF_DB_HOST
            valueFrom:
              configMapKeyRef:
                key: DB_HOST
                name: platform-params-pf-database
          - name: PF_DB_PORT
            valueFrom:
              configMapKeyRef:
                key: DB_PORT
                name: platform-params-pf-database
          - name: PF_DB_ADMIN_PASSWORD
            valueFrom:
              secretKeyRef:
                key: DB_ADMIN_PASSWORD
                name: platform-secret-pf-database
          - name: PF_DB_ADMIN_USER
            valueFrom:
              secretKeyRef:
                key: DB_ADMIN_USER
                name: platform-secret-pf-database
          - name: ITA_DB_DATABASE
            valueFrom:
              configMapKeyRef:
                key: DB_DATABASE
                name: ita-params-ita-database
          - name: ITA_DB_HOST
            valueFrom:
              configMapKeyRef:
                key: DB_HOST
                name: ita-params-ita-database
          - name: ITA_DB_PORT
            valueFrom:
              configMapKeyRef:
                key: DB_PORT
                name: ita-params-ita-database
          - name: ITA_STORAGEPATH
            valueFrom:
              configMapKeyRef:
                key: STORAGEPATH
                name: ita-params-ita-global
          - name: ITA_DB_ADMIN_PASSWORD
            valueFrom:
              secretKeyRef:
                key: DB_ADMIN_PASSWORD
                name: ita-secret-ita-database
          - name: ITA_DB_ADMIN_USER
            valueFrom:
              secretKeyRef:
                key: DB_ADMIN_USER
                name: ita-secret-ita-database
          image: mariadb:10.9
          imagePullPolicy: IfNotPresent
          name: exastro-maintenance
          resources: {}
          securityContext:
            allowPrivilegeEscalation: false
            readOnlyRootFilesystem: false
            runAsGroup: 1000
            runAsNonRoot: true
            runAsUser: 1000
          volumeMounts:
          - mountPath: /storage
            name: volume-ita-backup-storage
        volumes:
        - name: volume-ita-backup-storage
          persistentVolumeClaim:
            claimName: pvc-ita-global
        restartPolicy: Always
        securityContext: {}
        serviceAccount: default
        serviceAccountName: default
      _EOF_

   | If you use the MongoDB configured at installation, create a container for backing up MongoDB.

   .. code-block:: bash
      :caption: Command
      :linenos:

      cat <<_EOF_ | kubectl apply -f - --namespace exastro
      apiVersion: v1
      kind: Pod
      metadata:
        name: exastro-oase-maintenance
        namespace: exastro
      spec:
        containers:
        - command:
          - sh
          - -c
          args:
          - |
            #!/bin/bash
            sleep 3600
          env:
          - name: ITA_MONGO_HOST
            valueFrom:
              configMapKeyRef:
                key: MONGO_HOST
                name: ita-params-mongo
          - name: ITA_MONGO_PORT
            valueFrom:
              configMapKeyRef:
                key: MONGO_PORT
                name: ita-params-mongo
          - name: ITA_MONGO_ADMIN_USER
            valueFrom:
              secretKeyRef:
                key: MONGO_ADMIN_USER
                name: ita-secret-mongo
          - name: ITA_MONGO_ADMIN_PASSWORD
            valueFrom:
              secretKeyRef:
                key: MONGO_ADMIN_PASSWORD
                name: ita-secret-mongo
          image: mongo:6.0
          imagePullPolicy: IfNotPresent
          name: exastro-oase-maintenance
          resources: {}
          securityContext:
            allowPrivilegeEscalation: false
            readOnlyRootFilesystem: false
          volumeMounts:
          - mountPath: /storage
            name: volume-ita-backup-storage
        volumes:
        - name: volume-ita-backup-storage
          persistentVolumeClaim:
            claimName: pvc-ita-global
        restartPolicy: Always
        securityContext: {}
        serviceAccount: default
        serviceAccountName: default
      _EOF_

#. Back up the database

   | Take a :command:`mysqldump` backup of the database.
   | The procedure differs depending on whether Exastro Platform and Exastro IT Automation share a database server or use separate database servers.

   .. tabs::

      .. group-tab:: Shared database server

          .. code-block:: bash
             :caption: Application database backup command

             kubectl exec -it exastro-maintenance --namespace exastro -- sh -c 'mysqldump -h ${PF_DB_HOST} -P ${PF_DB_PORT} -u ${PF_DB_ADMIN_USER} -p${PF_DB_ADMIN_PASSWORD} --all-databases --ignore-table=mysql.global_priv --add-drop-table' | gzip > exastro_mysqldump_platform_db_`date +"%Y%m%d-%H%M%S"`.sql.gz

          .. code-block:: bash
             :caption: User database backup command

             kubectl exec -it exastro-maintenance --namespace exastro -- sh -c 'mysqldump -h ${PF_DB_HOST} -P ${PF_DB_PORT} -u ${PF_DB_ADMIN_USER} -p${PF_DB_ADMIN_PASSWORD} --allow-keywords --no-create-info mysql global_priv --where="user NOT IN (\"mariadb.sys\", \"root\", \"keycloak\", \"admin\", \"healthcheck\", \"pf-user\", \"ITA_USER\")"' | gzip > exastro_mysqldump_platform_user_`date +"%Y%m%d-%H%M%S"`.sql.gz

      .. group-tab:: Separate database servers

          .. code-block:: bash
             :caption: Exastro Platform application database backup command

             kubectl exec -it exastro-maintenance --namespace exastro -- sh -c 'mysqldump -h ${PF_DB_HOST} -P ${PF_DB_PORT} -u ${PF_DB_ADMIN_USER} -p${PF_DB_ADMIN_PASSWORD} --all-databases --ignore-table=mysql.global_priv --add-drop-table' | gzip > exastro_mysqldump_platform_db_`date +"%Y%m%d-%H%M%S"`.sql.gz

          .. code-block:: bash
             :caption: Exastro Platform user database backup command

             kubectl exec -it exastro-maintenance --namespace exastro -- sh -c 'mysqldump -h ${PF_DB_HOST} -P ${PF_DB_PORT} -u ${PF_DB_ADMIN_USER} -p${PF_DB_ADMIN_PASSWORD} --allow-keywords --no-create-info mysql global_priv --where="user NOT IN (\"mariadb.sys\", \"root\", \"keycloak\", \"admin\", \"healthcheck\", \"pf-user\", \"ITA_USER\")"' | gzip > exastro_mysqldump_platform_user_`date +"%Y%m%d-%H%M%S"`.sql.gz

          .. code-block:: bash
             :caption: Exastro IT Automation application database backup command

             kubectl exec -it exastro-maintenance --namespace exastro -- sh -c 'mysqldump -h ${ITA_DB_HOST} -P ${ITA_DB_PORT} -u ${ITA_DB_ADMIN_USER} -p${ITA_DB_ADMIN_PASSWORD} --all-databases --add-drop-table' | gzip > exastro_mysqldump_ita_db_`date +"%Y%m%d-%H%M%S"`.sql.gz

          .. code-block:: bash
             :caption: Exastro IT Automation user database backup command

             kubectl exec -it exastro-maintenance --namespace exastro -- sh -c 'mysqldump -h ${ITA_DB_HOST} -P ${ITA_DB_PORT} -u ${ITA_DB_ADMIN_USER} -p${ITA_DB_ADMIN_PASSWORD} --allow-keywords --no-create-info mysql global_priv --where="user NOT IN (\"mariadb.sys\", \"root\", \"keycloak\", \"admin\", \"healthcheck\", \"pf-user\", \"ITA_USER\")"' | gzip > exastro_mysqldump_ita_user_`date +"%Y%m%d-%H%M%S"`.sql.gz

#. Back up the files

   | Take a backup of the Exastro IT Automation files.

   .. code-block:: bash
      :caption: Command

      kubectl exec -i exastro-maintenance --namespace exastro -- sh -c 'tar zcvf - ${ITA_STORAGEPATH}' > exastro_storage_backup_ita_`date +"%Y%m%d-%H%M%S"`.tar.gz

#. Back up MongoDB

   | If you use the MongoDB configured at installation for OASE, take a :command:`mongodump` backup of MongoDB.

   .. code-block:: bash
      :caption: Command

      kubectl exec -it exastro-oase-maintenance --namespace exastro -- sh -c 'mongodump --host=${ITA_MONGO_HOST} --port=${ITA_MONGO_PORT} --username=${ITA_MONGO_ADMIN_USER} --password=${ITA_MONGO_ADMIN_PASSWORD} --out=/storage/exastro_mongodump'

   .. code-block:: bash

      sudo tar cvfz ~/exastro_mongodump_`date +"%Y%m%d-%H%M%S"`.tar.gz --directory=/var/data/exastro-suite/exastro-it-automation/ita-common exastro_mongodump --remove-files

#. Delete the maintenance container

   | Delete the backup work container.

   .. code-block:: bash
      :caption: Command

      kubectl delete pod exastro-maintenance --namespace exastro

   | Note: If you use MongoDB

   .. code-block:: bash

      kubectl delete pod exastro-oase-maintenance --namespace exastro

Restarting the Service
----------------------

.. include:: ../../include/start_service_k8s_backup.rst


Restore
=======

.. _check_replica_count_restore:

Stopping the Service
--------------------

.. include:: ../../include/stop_service_k8s_backup.rst

Restore
-------

| The procedure differs depending on whether Exastro Platform and Exastro IT Automation share a database or use separate databases in the Exastro system.

#. Create a maintenance container

   | Create a container for restoring the database and files.

   .. code-block:: bash
      :caption: Command
      :linenos:

      cat <<_EOF_ | kubectl apply -f - --namespace exastro
      apiVersion: v1
      kind: Pod
      metadata:
        name: exastro-maintenance
        namespace: exastro
      spec:
        containers:
        - command:
          - sh
          - -c
          args:
          - |
            #!/bin/bash
            sleep 3600
          env:
          - name: PF_DB_DATABASE
            valueFrom:
              configMapKeyRef:
                key: DB_DATABASE
                name: platform-params-pf-database
          - name: PF_DB_HOST
            valueFrom:
              configMapKeyRef:
                key: DB_HOST
                name: platform-params-pf-database
          - name: PF_DB_PORT
            valueFrom:
              configMapKeyRef:
                key: DB_PORT
                name: platform-params-pf-database
          - name: PF_DB_ADMIN_PASSWORD
            valueFrom:
              secretKeyRef:
                key: DB_ADMIN_PASSWORD
                name: platform-secret-pf-database
          - name: PF_DB_ADMIN_USER
            valueFrom:
              secretKeyRef:
                key: DB_ADMIN_USER
                name: platform-secret-pf-database
          - name: ITA_DB_DATABASE
            valueFrom:
              configMapKeyRef:
                key: DB_DATABASE
                name: ita-params-ita-database
          - name: ITA_DB_HOST
            valueFrom:
              configMapKeyRef:
                key: DB_HOST
                name: ita-params-ita-database
          - name: ITA_DB_PORT
            valueFrom:
              configMapKeyRef:
                key: DB_PORT
                name: ita-params-ita-database
          - name: ITA_STORAGEPATH
            valueFrom:
              configMapKeyRef:
                key: STORAGEPATH
                name: ita-params-ita-global
          - name: ITA_DB_ADMIN_PASSWORD
            valueFrom:
              secretKeyRef:
                key: DB_ADMIN_PASSWORD
                name: ita-secret-ita-database
          - name: ITA_DB_ADMIN_USER
            valueFrom:
              secretKeyRef:
                key: DB_ADMIN_USER
                name: ita-secret-ita-database
          image: mariadb:10.9
          imagePullPolicy: IfNotPresent
          name: exastro-maintenance
          resources: {}
          securityContext:
            allowPrivilegeEscalation: false
            readOnlyRootFilesystem: false
            runAsGroup: 1000
            runAsNonRoot: true
            runAsUser: 1000
          volumeMounts:
          - mountPath: /storage
            name: volume-ita-backup-storage
        volumes:
        - name: volume-ita-backup-storage
          persistentVolumeClaim:
            claimName: pvc-ita-global
        restartPolicy: Always
        securityContext: {}
        serviceAccount: default
        serviceAccountName: default
      _EOF_

   | If you use the MongoDB configured at installation, create a container for restoring MongoDB.

   .. code-block:: bash
      :caption: Command
      :linenos:

      cat <<_EOF_ | kubectl apply -f - --namespace exastro
      apiVersion: v1
      kind: Pod
      metadata:
        name: exastro-oase-maintenance
        namespace: exastro
      spec:
        containers:
        - command:
          - sh
          - -c
          args:
          - |
            #!/bin/bash
            sleep 3600
          env:
          - name: ITA_MONGO_HOST
            valueFrom:
              configMapKeyRef:
                key: MONGO_HOST
                name: ita-params-mongo
          - name: ITA_MONGO_PORT
            valueFrom:
              configMapKeyRef:
                key: MONGO_PORT
                name: ita-params-mongo
          - name: ITA_MONGO_ADMIN_USER
            valueFrom:
              secretKeyRef:
                key: MONGO_ADMIN_USER
                name: ita-secret-mongo
          - name: ITA_MONGO_ADMIN_PASSWORD
            valueFrom:
              secretKeyRef:
                key: MONGO_ADMIN_PASSWORD
                name: ita-secret-mongo
          image: mongo:6.0
          imagePullPolicy: IfNotPresent
          name: exastro-oase-maintenance
          resources: {}
          securityContext:
            allowPrivilegeEscalation: false
            readOnlyRootFilesystem: false
          volumeMounts:
          - mountPath: /storage
            name: volume-ita-backup-storage
        volumes:
        - name: volume-ita-backup-storage
          persistentVolumeClaim:
            claimName: pvc-ita-global
        restartPolicy: Always
        securityContext: {}
        serviceAccount: default
        serviceAccountName: default
      _EOF_

#. Restore the database

   | Perform a :command:`mysqldump` restore of the database.
   | The procedure differs depending on whether Exastro Platform and Exastro IT Automation share a database server or use separate database servers.

   .. tabs::

      .. group-tab:: Shared database server

          .. code-block:: bash
             :caption: User database restore command

             gzip -dc exastro_mysqldump_platform_user_YYYYMMDD-HHmmss.sql.gz | kubectl exec -i exastro-maintenance --namespace exastro -- sh -c 'mysql -h ${PF_DB_HOST} -P ${PF_DB_PORT} -u ${PF_DB_ADMIN_USER} -p${PF_DB_ADMIN_PASSWORD} mysql'

          .. code-block:: bash
             :caption: Application database restore command

             gzip -dc exastro_mysqldump_platform_db_YYYYMMDD-HHmmss.sql.gz | sed -e 's/DEFINER[ ]*=[ ]*[^*]*\*/\*/'| kubectl exec -i exastro-maintenance --namespace exastro -- sh -c 'mysql -h ${PF_DB_HOST} -P ${PF_DB_PORT} -u ${PF_DB_ADMIN_USER} -p${PF_DB_ADMIN_PASSWORD}'

          .. code-block:: bash
             :caption: Database privilege update command

             kubectl exec -it <MariaDB Pod name> --bash -c "mysql -u root -ppassword -e 'FLUSH PRIVILEGES;'"

      .. group-tab:: Separate database servers

          .. code-block:: bash
             :caption: Exastro Platform user database restore command

             gzip -dc exastro_mysqldump_platform_user_YYYYMMDD-HHmmss.sql.gz | kubectl exec -i exastro-maintenance --namespace exastro -- sh -c 'mysql -h ${PF_DB_HOST} -P ${PF_DB_PORT} -u ${PF_DB_ADMIN_USER} -p${PF_DB_ADMIN_PASSWORD} mysql'

          .. code-block:: bash
             :caption: Exastro Platform application database restore command

             gzip -dc exastro_mysqldump_platform_db_YYYYMMDD-HHmmss.sql.gz | sed -e 's/DEFINER[ ]*=[ ]*[^*]*\*/\*/'| kubectl exec -i exastro-maintenance --namespace exastro -- sh -c 'mysql -h ${PF_DB_HOST} -P ${PF_DB_PORT} -u ${PF_DB_ADMIN_USER} -p${PF_DB_ADMIN_PASSWORD}'

          .. code-block:: bash
             :caption: Exastro Platform database privilege update command

             kubectl exec -it <MariaDB Pod name> --bash -c "mysql -u root -ppassword -e 'FLUSH PRIVILEGES;'"

          .. code-block:: bash
             :caption: Exastro IT Automation user database restore command

             gzip -dc exastro_mysqldump_ita_user_YYYYMMDD-HHmmss.sql.gz | kubectl exec -i exastro-maintenance --namespace exastro -- sh -c 'mysql -h ${ITA_DB_HOST} -P ${ITA_DB_PORT} -u ${ITA_DB_ADMIN_USER} -p${ITA_DB_ADMIN_PASSWORD} mysql'

          .. code-block:: bash
             :caption: Exastro IT Automation application database restore command

             gzip -dc exastro_mysqldump_ita_db_YYYYMMDD-HHmmss.sql.gz | sed -e 's/DEFINER[ ]*=[ ]*[^*]*\*/\*/'| kubectl exec -i exastro-maintenance --namespace exastro -- sh -c 'mysql -h ${ITA_DB_HOST} -P ${ITA_DB_PORT} -u ${ITA_DB_ADMIN_USER} -p${ITA_DB_ADMIN_PASSWORD}'

          .. code-block:: bash
             :caption: Exastro IT Automation database privilege update command

             kubectl exec -it <MariaDB Pod name> --bash -c "mysql -u root -ppassword -e 'FLUSH PRIVILEGES;'"

#. Restore the files

   | Restore the Exastro IT Automation files.

   .. code-block:: bash
      :caption: Command

      kubectl exec -i exastro-maintenance --namespace exastro -- sh -c 'tar zxvf - -C /' < exastro_storage_backup_ita_YYYYMMDD-HHmmss.tar.gz

#. Restore MongoDB

   | If you use the MongoDB configured at installation for OASE, restore MongoDB.

   .. code-block:: bash
      :caption: Command

      tar -zxvf exastro_mongodump_YYYYMMDD-HHmmss.tar.gz -C /var/data/exastro-suite/exastro-it-automation/ita-common

   .. code-block:: bash

      kubectl exec -it exastro-oase-maintenance --namespace exastro -- sh -c 'mongorestore --host=${ITA_MONGO_HOST} --port=${ITA_MONGO_PORT} --username=${ITA_MONGO_ADMIN_USER} --password=${ITA_MONGO_ADMIN_PASSWORD} /storage/exastro_mongodump'

   .. code-block:: bash

      sudo rm -rf /var/data/exastro-suite/exastro-it-automation/ita-common/exastro_mongodump/

#. Delete the maintenance container

   | Delete the backup work container.

   .. code-block:: bash
      :caption: Command

      kubectl delete pod exastro-maintenance --namespace exastro

   | Note: If you use MongoDB

   .. code-block:: bash

      kubectl delete pod exastro-oase-maintenance --namespace exastro

Restarting the Service
----------------------

.. include:: ../../include/start_service_k8s_backup.rst

