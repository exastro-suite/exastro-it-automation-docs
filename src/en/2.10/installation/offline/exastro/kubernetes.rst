.. raw:: html

   <script>
   $(window).on('load', function () {
      setTimeout(function(){
        for (var i = 0; i < $("table.filter-table").length; i++) {
          $("[id^='ft-data-" + i + "-2-r']").removeAttr("checked");
          $("[id^='select-all-" + i + "-2']").removeAttr("checked");
          $("[id^='ft-data-" + i + "-2-r'][value^='可']").prop('checked', true);
          $("[id^='ft-data-" + i + "-2-r'][value*='必須']").prop('checked', true);
          tFilterGo(i);
        }
      },200);
   });
   </script>

===============================
Exastro on Kubernetes - Offline
===============================



Introduction
============

| This document aims to explain how to install Exastro Platform and/or Exastro IT Automation on Kubernetes.

Features
========

| This is the method for installing Exastro IT Automation when high availability and service levels are required.
| If you want to get started easily, such as for evaluation or temporary use, we recommend using the :doc:`Docker Compose version<docker_compose>`.

Pre-requisites
==============

| The OS of the environment where the materials are collected must match the OS of the environment where Exastro is installed.
| The server used to collect the materials must be able to run the :command:`curl` command.
| Firewalld must be installed on the servers used as the offline environment.

.. warning::
  | In order to apply the offline configuration files for Kubernetes, make sure that the server on which Exastro is installed cannot communicate with external networks.

- Client requirements

  | The versions of client applications confirmed to work are as follows.

  ..  include::  ../../../include/kubernetes_tested_version.rst

- Confirmed compatible operating systems

  The following are the confirmed compatible versions.

  .. list-table:: Operating systems
   :widths: 20, 20
   :header-rows: 1

   * - Type
     - Version
   * - Red Hat Enterprise Linux
     - Version	9.6

- Deployment environment

  | The minimum required resources and versions of the confirmed compatible container environments are as follows.

  ..  include:: ../../../include/kubernetes_hardware_requirement.rst

  .. warning::
    | The required resources are values for the core functions of Exastro IT Automation. If external tools such as Keycloak or MariaDB are deployed on the same cluster, additional resources will be required for them.
    | A separate storage area must be prepared in order to persist databases and files.
    | The storage size does not include the input/output data files used by Exastro IT Automation, so estimate the capacity according to your usage.

- Communication requirements

  - | Clients must be able to access the container environment where Exastro is deployed.
  - | Two communication ports are used: one for Platform administrators and one for general users.
  - | The container environment must be able to connect to Docker Hub in order to obtain container images.

- External components

  - | MariaDB or MySQL server
  - | A GitLab repository, and the ability to issue accounts

  .. warning::
    | If the GitLab environment is built on the same cluster, the minimum requirements corresponding to the GitLab system requirements must be additionally prepared.
    | If the database environment is built on the same cluster, the minimum requirements corresponding to the system requirements of the database being used must be defined.


Overall Flow
============
| After completing the work in the online environment, perform the installation in the offline environment.
| * In this description, a total of three servers are used: one materials collection server, one Ansible execution server, and one Exastro installation server.

.. figure:: /images/ja/installation/kubernetes/k8s_flow.png
   :width: 900px
   :alt: Flow image


Procedure in the Online Environment
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| (1) Preparation
| (2) Obtain the Helm repository and configuration file
| (3) Obtain kubespray and the Kubernetes container images
| (4) Obtain package files
| (5) Obtain the Exastro container images
| (6) Create shell scripts and other files to be used in the offline environment


Procedure in the Offline Environment
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| (7) Receive the materials
| (8) Preparation on the Ansible execution server
| (9) Preparation on the Exastro installation server
| (10) Configure the Kubernetes container images
| (11) Configure the self-signed certificate and Nginx
| (12) Install packages
| (13) Install kubespray
| (14) Install Exastro
| (15) Configuration after installing Exastro





Work in the Online Environment (Environment with Internet Access)
=================================================================

| Collect the materials.


(1) Preparation
^^^^^^^^^^^^^^^
| The :command:`docker` command is used to obtain the container images.
| If docker is not installed, install it using the following steps.

.. code-block:: shell
   :caption: Command

   dnf config-manager --add-repo=https://download.docker.com/linux/centos/docker-ce.repo
   dnf remove -y runc
   dnf install -y docker-ce docker-ce-cli containerd.io container-selinux
   systemctl enable --now docker
   cat /etc/group | grep docker


| If the user has not been added to the group, run the following.

.. code-block:: shell
   :caption: Command

   usermod -aG docker ${USER}
   cat /etc/group | grep docker
   reboot


| When obtaining container images, depending on the docker version, errors related to Docker Image Format v1 and the Docker image manifest may occur.
| Add an environment variable in advance to handle this.

.. code-block:: shell
   :caption: Command

   cd  /etc/systemd/system/docker.service.d

   #If the docker.service.d directory does not exist, create it
   cd  /etc/systemd/system/
   mkdir docker.service.d && cd docker.service.d

| If http-proxy.conf does not exist, create it and write the following two lines.

.. code-block:: shell
   :caption: Command

   vi http-proxy.conf

   [Service]
   Environment="DOCKER_ENABLE_DEPRECATED_PULL_SCHEMA_1_IMAGE=1"

.. note::
    | If the file already exists, append Environment="DOCKER_ENABLE_DEPRECATED_PULL_SCHEMA_1_IMAGE=1" to it.

| Restart docker and check the added environment variable.

.. code-block:: shell
   :caption: Command

   systemctl daemon-reload
   systemctl restart docker
   systemctl show --property=Environment docker


| Install the other required packages.

.. code-block:: shell
   :caption: Command

   dnf install -y git python3 python3-pip createrepo
   pip3.9 install ruamel-yaml
   pip3.9 install ansible


(2) Edit the Helm repository and configuration file
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| Create a working directory.

.. code-block:: shell
   :caption: Command

   mkdir /tmp/work && cd /tmp/work

|  If the :command:`helm` command is not installed, install it using the following steps.
|  For details, see the `Helm official documentation <https://helm.sh/docs/intro/install/>`_.

.. code-block:: shell
   :caption: Command

   curl -fsSL -o get_helm.sh https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3
   chmod 700 get_helm.sh
   ./get_helm.sh
   helm version
   rm -f get_helm.sh

| Register the Exastro system Helm repository and then obtain the repository.

.. code-block:: shell
   :caption: Command

   helm repo add exastro https://exastro-suite.github.io/exastro-helm/ --namespace exastro
   helm repo update
   helm pull exastro/exastro


| Obtain the configuration file and set the parameters in the following steps.

.. code-block:: shell
   :caption: Command

   helm show values exastro/exastro > exastro.yaml


.. raw:: html

   <details>
     <summary>exastro.yaml</summary>

.. literalinclude:: ../../literal_includes/exastro.yaml
   :caption: exastro.yaml
   :language: yaml
   :linenos:

.. raw:: html

   </details>


Service publish settings
------------------------

| Edit :file:`exastro.yaml` and set the parameters required to publish the service.
| This example uses NodePort.
| For EXTERNAL_URL and EXTERNAL_URL_MNG, specify the IP address of the server on which Exastro is installed.


.. code-block:: shell
   :caption: Command

   EXTERNAL_URL: "http://xx.xx.xx.xx:30080"
   EXTERNAL_URL_MNG: "http://xx.xx.xx.xx:30081"


.. literalinclude:: ../../literal_includes/exastro_nodeport_setting.yaml
   :diff: ../../literal_includes/exastro.yaml
   :caption: exastro.yaml
   :language: yaml


Database link
----------------

| In order to use the Exastro service, the user will need a database for managing CMDB and Organizations.
| Create a password for the database container's root and configure the root account password to the database so it can be accessed from other containers.
| Then specify the using storage so the data can be persisted.
| This example uses a database container and hostPath.

.. warning::
  | The DB management user specified with :command:`DB_ADMIN_USER` and :command:`MONGO_ADMIN_USER` must have permission to create databases and users.

.. warning::
  | Authorization information can be all plaintext(Base64 encoding not required).

.. _configuration_database_container:

1. | Configure the Database container

   | Configure the root password of the database container.
   | Then specify the using storage so the data can be persisted.

   .. include:: ../../../include/helm_option_databaseDefinition.rst


   .. literalinclude:: ../../literal_includes/exastro_database_hostpath.yaml
      :diff: ../../literal_includes/exastro.yaml
      :caption: exastro.yaml
      :language: yaml

2.  | Configure the database for Exastro IT Automation

    | Configure the root acount password created in the :ref:`DATABASE_SETUP` section in order to make the database accessible from the Exastro IT Automation container.

    .. include:: ../../../include/helm_option_itaDatabaseDefinition.rst

    .. literalinclude:: ../../literal_includes/exastro_database_ita_setting.yaml
       :diff: ../../literal_includes/exastro.yaml
       :caption: exastro.yaml
       :language: yaml

3.  | Configure the database for Exastro Platform

    | Configure the root account password created in "1. Configure Database container" in order to make the database accessible from the Exastro Platform container.

    .. include:: ../../../include/helm_option_pfDatabaseDefinition.rst

    .. literalinclude:: ../../literal_includes/exastro_database_pf_setting.yaml
       :diff: ../../literal_includes/exastro.yaml
       :caption: exastro.yaml
       :language: yaml

4.  Configure the database for OASE

    | Configure connection information to the OASE database.

    .. warning::
       | If using MongoDB user and databases through "Automatic payout, make sure to specify :command:`MONGO_HOST`.
       | The :command:`MONGO_ADMIN_USER` must have permission to create and delete users and databases (root or role with same permissions).
       | If the user doesnt have said permissions, the user must soecify "Python connection string".
       | If the user is not using Automatic payout, :command:`MONGO_HOST` does not need to be specified.

    .. include:: ../../../include/helm_option_mongoDefinition.rst

    .. literalinclude:: ../../literal_includes/exastro_database_mongo_setting.yaml
       :diff: ../../literal_includes/exastro.yaml
       :caption: exastro.yaml
       :language: yaml

5.  Configure the MongoDB container

    | Specify storage for persisting database data.

    .. warning::
       | If the user is not using MongoDB container, make sure to set :command:`exastro-platform.mongo.enabled` to false.

    .. include:: ../../../include/helm_option_mongo.rst

    .. literalinclude:: ../../literal_includes/exastro_mongodb_hostpath.yaml
       :diff: ../../literal_includes/exastro.yaml
       :caption: exastro.yaml
       :language: yaml


Application DB User Settings
----------------------------------

| Configure the DB users that Exastro creates for the applications.



Setting example
^^^^^^^^^^^^^^^

| Configure the DB users used and created by each of the following applications.

- Exastro IT Automation
- Exastro Platform
- Keycloak

.. warning::
  | Authorization information can be all plaintext(Base64 encoding not required).

1. | Configure the database for Exastro IT Automation

   | Configure DB user that will be used and created by applications.

   .. include:: ../../../include/helm_option_itaDatabaseDefinition.rst

   .. literalinclude:: ../../literal_includes/exastro_db_user_ita.yaml
      :diff: ../../literal_includes/exastro.yaml
      :caption: exastro.yaml
      :language: yaml

2. | Configure the database for Keycloak

   | Configure DB user that will be used and created by applications.

   .. include:: ../../../include/helm_option_keycloakDefinition.rst

   .. literalinclude:: ../../literal_includes/exastro_db_user_keycloak.yaml
      :diff: ../../literal_includes/exastro.yaml
      :caption: exastro.yaml
      :language: yaml

3. | Configure the database for Exastro Platform

   | Configure DB user that will be used and created by applications.

   .. include:: ../../../include/helm_option_pfDatabaseDefinition.rst

   .. literalinclude:: ../../literal_includes/exastro_db_user_pf.yaml
      :diff: ../../literal_includes/exastro.yaml
      :caption: exastro.yaml
      :language: yaml


GitLab link settings
--------------------

| Configure connection information in order to link with GitLab.

.. warning::
     | If GitLab link is not used, configure as follows.
     | GITLAB_HOST: ""

.. include:: ../../../include/helm_option_gitlabDefinition.rst

.. warning::
  | GITLAB_ROOT_TOKEN requires a token that has the following permission scopes assigned.
  | ・api
  | ・write_repository
  | ・sudo

| The following is an example of GitLab link configurations.

.. literalinclude:: ../../literal_includes/exastro_gitlab_setting.yaml
   :diff: ../../literal_includes/exastro.yaml
   :caption: exastro.yaml
   :language: yaml



Create Exastro system admin
---------------------------

| Configure the infomation that will be used to create the Exastro system admin when setting up Keycloak.

.. include:: ../../../include/helm_option_keycloakDefinition.rst

.. literalinclude:: ../../literal_includes/exastro_usercreate_system_manager.yaml
   :diff: ../../literal_includes/exastro.yaml
   :caption: exastro.yaml
   :language: yaml


Configure Persistent volume
---------------------------

| Create the persistent volume configuration files.
| In order to persist databases( for container within clusters) and files, the user will have to configure a persistent volume.
| For more information regarding persistent volumes, see `Persistent Volumes - Kubernetes <https://kubernetes.io/docs/concepts/storage/persistent-volumes/>`_.
| This example uses storage on the Kubernetes node.

.. note::
    | If outputting monitoring logs to a persistent volume, a persistent volume must be configured.

.. tip::
    | The user must have permission to access the directory specified with hostpath must.
    | Example) chmod 777 [corresponding directory]
.. danger::
    | While persisting data is possible, data might be deleted if compute nodes are changed. We strongly recommend against using this method to persist data in production.
    | Note that if AKS clusters created with Azure are stopped, the AKS cluster's node will be released. This means that all saved information will be deleted.



| The example below uses hostPath.

.. code-block:: shell
   :caption: Command

   vi pv-database.yaml

.. literalinclude:: ../../literal_includes/pv-database.yaml
   :caption: pv-database.yaml (Database volume)
   :linenos:

.. code-block:: shell
   :caption: Command

   vi pv-ita-common.yaml

.. literalinclude:: ../../literal_includes/pv-ita-common.yaml
   :caption: pv-ita-common.yaml (File volume)
   :linenos:

.. code-block:: shell
   :caption: Command

   vi pv-mongo.yaml

.. literalinclude:: ../../literal_includes/pv-mongo.yaml
   :caption: pv-mongo.yaml (OASE volume) ※Not required if not using OASE
   :linenos:

.. code-block:: shell
   :caption: Command

   vi pv-gitlab.yaml

.. literalinclude:: ../../literal_includes/pv-gitlab.yaml
   :caption: pv-gitlab.yaml (GitLab volume) ※Not required if using external GitLab
   :linenos:

| * When outputting audit logs to a persistent volume, the following settings are required in exastro.yaml.

.. code-block:: diff
   :caption: exastro.yaml

     pfAuditLogDefinition:
       name: pf-auditlog
       persistence:
   -      enabled: false
   +      enabled: true
         reinstall: false
         accessMode: ReadWriteMany
         size: 10Gi
         volumeType: hostPath # e.g.) hostPath or AKS
         storageClass: "-" # e.g.) azurefile or - (None)

.. code-block:: shell
   :caption: Command

   vi pv-pf-auditlog.yaml

.. literalinclude:: ../../literal_includes/pv-pf-auditlog.yaml
   :caption: pv-pf-auditlog.yaml (Volume for monitoring log file)
   :linenos:


(3) Obtain kubespray and the Kubernetes container images
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Obtain kubespray using :kbd:`git clone`.

.. code-block:: shell
   :caption: Command

   cd /tmp
   git clone https://github.com/kubernetes-sigs/kubespray.git -b release-2.23


| Obtain the list of Kubernetes container images.

.. code-block:: shell
   :caption: Command

   cd /tmp/kubespray/contrib/offline
   ./generate_list.sh
   cp -ip /tmp/kubespray/contrib/offline/temp/images.list /tmp/work/k8s-images.list

| Create a shell script that obtains the Kubernetes container images.

.. code-block:: shell
   :caption: Command

   cd /tmp/work
   vi k8s-images-save.sh


.. code-block:: shell
   :caption: Copy and paste the following code

   #!/bin/bash

   mkdir k8s-images

   readarray -t image_list < "./k8s-images.list"
   for image in ${image_list[@]}
   do
     image_fullname=$(echo ${image})
     image_name=$(basename ${image_fullname} | sed -e "s/:/-/" -e "s/docker.io//" -e "s/registry.k8s.io//" -e "s/quay.io//" -e "s/ghcr.io//")
     if [ ! -e k8s-images/${image_name}.tar.gz ]; then
       echo $image_fullname $image_name
       docker pull ${image_fullname}
       if [ $? -eq 0 ]; then
         docker save ${image_fullname} | gzip -c > k8s-images/${image_name}.tar.gz
       fi
     fi
   done

| Run the created shell script to obtain the Kubernetes container images.

.. code-block:: shell
   :caption: Command

   chmod a+x k8s-images-save.sh
   ./k8s-images-save.sh

(4) Obtain package files
^^^^^^^^^^^^^^^^^^^^^^^^^^
| Download the package files to be installed on the Ansible execution server.
| For --releasever=x, specify the OS version of the server that runs Ansible.
| The destination directories are /tmp/pkg-repo and /tmp/pip_whl.

.. code-block:: shell
   :caption: Command

   # Download RPM packages
   dnf install -y --downloadonly --downloaddir=/tmp/pkg-repo --installroot=/tmp/pkg-installroot --releasever=x \
               docker-ce python3 python3-pip nginx gcc httpd systemd-devel keepalived
   createrepo /tmp/pkg-repo
   # Download Python packages
   pip3.9 download -d /tmp/pip_whl -r /tmp/kubespray/requirements.txt

| Download the package files to be installed within Kubernetes.
| For --releasever=x, specify the OS version of the server on which Exastro is installed.
| The destination directory is /tmp/k8s-repo.

.. code-block:: shell
   :caption: Command

   # Download RPM packages
   dnf install -y --downloadonly --downloaddir=/tmp/k8s-repo --installroot=/tmp/k8s-installroot --releasever=x \
               conntrack-tools libnetfilter_cttimeout libnetfilter_cthelper libnetfilter_queue bash-completion \
               e2fsprogs device-mapper-libs ipset libseccomp ipvsadm nss openssl python3-libselinux rsync socat \
               unzip xfsprogs gssproxy libverto-libev keyutils nfs-utils libev rpcbind container-selinux iproute
   createrepo /tmp/k8s-repo

| In manage-offline-files.sh, delete "NGINX_PORT=8080" and everything from "sudo "${runtime}" container inspect nginx >/dev/null 2>&1" at the bottom of the file onward.

.. code-block:: shell
   :caption: Command

   cd /tmp/kubespray/contrib/offline
   cp manage-offline-files.sh manage-offline-files.sh.bk
   vi manage-offline-files.sh


.. code-block:: diff
   :caption: manage-offline-files.sh

     #!/bin/bash

     CURRENT_DIR=$( dirname "$(readlink -f "$0")" )
     OFFLINE_FILES_DIR_NAME="offline-files"
     OFFLINE_FILES_DIR="${CURRENT_DIR}/${OFFLINE_FILES_DIR_NAME}"
     OFFLINE_FILES_ARCHIVE="${CURRENT_DIR}/offline-files.tar.gz"
     FILES_LIST=${FILES_LIST:-"${CURRENT_DIR}/temp/files.list"}
   - NGINX_PORT=8080

   - sudo "${runtime}" container inspect nginx >/dev/null 2>&1
   - if [ $? -ne 0 ]; then
   -     sudo "${runtime}" run \
   -         --restart=always -d -p ${NGINX_PORT}:80 \
   -         --volume "${OFFLINE_FILES_DIR}:/usr/share/nginx/html/download" \
   -         --volume "${CURRENT_DIR}"/nginx.conf:/etc/nginx/nginx.conf \
   -         --name nginx nginx:alpine
   - fi

| Run manage-offline-files.sh.

.. code-block:: shell
   :caption: Command

   ./manage-offline-files.sh
   mv offline-files.tar.gz /tmp/work

.. note::
    | The obtained files are compressed as offline-files.tar.gz.
    | If offline-files.tar.gz does not exist, the following message is displayed, but this is not a problem.
    | rm: cannot remove '/tmp/kubespray/contrib/offline/offline-files.tar.gz': No such file or directory


(5) Obtain the Exastro container images
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| Create the shell script that downloads the container images and the container image list in an area with at least 30GB of free space.
| These two must be created in the same directory.
| The container image list is created from the Helm template.

.. code-block:: shell
   :caption: Command

   {
     helm template exastro/exastro | grep 'image:' | sed -e 's/^\s*image:\s"\?\([^"]\+\)"\?\r\?/\1/g' | grep -v '{{';
     # GitLab does not exist in the Helm Chart, so obtain it separately
     echo "docker.io/gitlab/gitlab-ce:15.11.13-ce.0";
   } | sort -u > exastro-images.list


| Create a shell script that obtains the container images.

.. code-block:: shell
   :caption: Command

   vi exastro-images-save.sh

.. code-block:: shell
   :caption: Copy and paste the following code

   #!/bin/bash

   ITA_VERSION=$1
   if [ ! -d $1 ]; then
     mkdir $ITA_VERSION
   fi

   readarray -t image_list < "./exastro-images.list"
   for image in ${image_list[@]}
   do
     image_fullname=$(echo ${image})
     image_name=$(basename ${image} | sed -e "s/:/-/")
     if [ ! -e exastro-images/${image_name}.tar.gz ]; then
       echo $image_fullname $image_name
       docker pull ${image_fullname}
       if [ $? -eq 0 ]; then
         docker save ${image_fullname} | gzip -c > ${ITA_VERSION}/${image_name}.tar.gz
       fi
     fi
   done


| Run the shell script to obtain the container images. For x.x.x, specify the ITA version.
| It takes several tens of minutes to complete. (This varies depending on the network environment and server specifications.)

.. code-block:: shell
   :caption: Command

   chmod a+x exastro-images-save.sh
   ./exastro-images-save.sh x.x.x

(6) Create shell scripts and other files for the offline environment
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| Create the shell script.
| For ITA_VERSION, enter the Exastro IT Automation App Version.

.. code-block:: shell
   :caption: Command

   vi /tmp/work/exastro-images-load.sh

.. code-block:: shell
   :caption: Copy and paste the following code and specify the version for x.x.x

   #!/bin/bash
   ITA_VERSION=x.x.x
   cd /tmp/work/${ITA_VERSION}

   for file in *.tar.gz; do
     /usr/local/bin/nerdctl load -i ${file}
   done

| For IPaddress, specify the IP address of the server used as the Ansible execution server.

.. code-block:: shell
   :caption: Command

   vi /tmp/work/k8s-images-push.sh

.. code-block:: shell
   :caption: Copy and paste the following code

   #!/bin/bash

   IPaddress=xx.xx.xx.xx:6000
   image_list=$(docker images --format "{{.Repository}}:{{.Tag}}" | grep ${IPaddress})
   IFS=$'\n'

   for image in ${image_list}; do
     new_image=$(echo "${image}" | sed -e "s|docker.io/||" -e "s|registry.k8s.io/||" -e "s|quay.io/||" -e "s|ghcr.io/||")
     docker tag "${image}" "${new_image}"
     docker push "${new_image}"
   done

| For IPaddress, specify the IP address of the server used as the Ansible execution server.

.. code-block:: shell
   :caption: Command

   vi /tmp/work/k8s-images-load.sh

.. code-block:: shell
   :caption: Copy and paste the following code

   #!/bin/bash

   IPaddress=xx.xx.xx.xx:6000

   readarray -t image_list < k8s-images.list
   for image in ${image_list[@]}
   do
     image_fullname=$(echo ${image} )
     image_name=$(basename ${image_fullname} | sed -e "s/:/-/")
     if [ -e k8s-images/${image_name}.tar.gz ]; then
       docker load < k8s-images/${image_name}.tar.gz &&
       docker tag ${image_fullname} ${IPaddress}/${image_fullname} &&
       docker rmi ${image_fullname} &
     fi
   done

   wait


| Specify the servers on which Ansible will be run.

.. code-block:: shell
   :caption: Command

   vi inventory.yaml

.. code-block:: shell
   :caption: Copy and paste the following code and rewrite the host names

   [ControlMachine]
   Host name of the Ansible execution server

   [k8s-node1]
   Host name of the Exastro installation server

   [K8S:children]
   k8s-node1

| Create the yaml file that installs the package files.

.. code-block:: shell
   :caption: Command

   vi preparation.yaml

| Copy and paste the following content.

.. raw:: html

   <details>
     <summary>preparation.yaml</summary>

.. literalinclude:: ../../literal_includes/preparation.yaml
   :caption: preparation.yaml
   :language: yaml
   :linenos:

.. raw:: html

   </details>

| Rewrite the version of exastro-x.x.xx.tgz on lines 28 and 89 with the version obtained in step (2).
| Also, delete the persistent volume configuration files as appropriate for your usage.

.. code-block:: shell
   :caption: Command

   vi install-exastro.yaml

.. raw:: html

   <details>
     <summary>install-exastro.yaml</summary>

.. literalinclude:: ../../literal_includes/install-exastro.yaml
   :caption: install-exastro.yaml
   :language: yaml
   :linenos:

.. raw:: html

   </details>

| This is a shell script that creates the persistent volumes.
| Delete the persistent volume configuration files as appropriate for your usage.

.. code-block:: shell
   :caption: Command

   vi apply-pv.sh

.. code-block:: shell
   :caption: Copy and paste the following code

   #!/bin/bash
   /usr/local/bin/kubectl apply -f /tmp/work/pv-database.yaml
   /usr/local/bin/kubectl apply -f /tmp/work/pv-ita-common.yaml
   /usr/local/bin/kubectl apply -f /tmp/work/pv-mongo.yaml
   /usr/local/bin/kubectl apply -f /tmp/work/pv-gitlab.yaml
   /usr/local/bin/kubectl apply -f /tmp/work/pv-pf-auditlog.yaml

| Create a shell script that installs the package files.

.. code-block:: shell
   :caption: Command

   vi k8s-pkg-install.sh


.. code-block:: shell
   :caption: Copy and paste the following code

   #!/bin/bash

   #Install ebtables
   rpm -ivh --force iptables*.rpm iptables-ebtables*.rpm iptables-libs*.rpm
   # Install conntrack-tools
   rpm -ivh --force conntrack-tools*.rpm libnetfilter_cttimeout*.rpm libnetfilter_cthelper*.rpm libnetfilter_queue*.rpm
   # Install bash-completion
   rpm -ivh --force bash-completion*.rpm libssh*.rpm libssh-config*.rpm openssl*.rpm  openssl-libs*.rpm
   # Install curl
   rpm -ivh --force curl*.rpm libcurl*.rpm
   # Install e2fsprogs
   rpm -ivh --force e2fsprogs*.rpm e2fsprogs-libs*.rpm libcom_err*.rpm libss*.rpm
   # Install device-mapper-libs
   rpm -ivh --force device-mapper*.rpm device-mapper-event*.rpm device-mapper-event-libs*.rpm device-mapper-libs*.rpm lvm2*.rpm lvm2-libs*.rpm ipset-libs*.rpm
   # Install ipset
   rpm -ivh --force ipset*.rpm
   # Install libseccomp
   rpm -ivh --force libseccomp*.rpm
   # Install ipvsadm
   rpm -ivh --force ipvsadm*.rpm
   # Install nss
   rpm -ivh  --force nspr*.rpm nss*.rpm nss-softokn*.rpm nss-softokn-freebl*.rpm nss-sysinit*.rpm nss-tools*.rpm nss-util*.rpm
   # Install openssl
   rpm -ivh --force openssl*.rpm
   # Install python3-libselinux
   rpm -ivh --force libselinux*.rpm python3-libselinux*.rpm libselinux-utils*.rpm
   # Install rsync
   rpm -ivh --force rsync*.rpm
   # Install socat
   rpm -ivh --force socat*.rpm
   # Install unzip
   rpm -ivh --force unzip*.rpm
   # Install xfsprogs
   rpm -ivh --force xfsprogs*.rpm
   # Install container-selinux
   rpm -ivh --force container-selinux*.rpm selinux-policy*.rpm selinux-policy-targeted*.rpm
   # Install nfs-utils
   rpm -ivh --force  nfs-utils*.rpm
   #Install iproute
   rpm -ivh --force  iproute*.rpm



Transfer the Materials
^^^^^^^^^^^^^^^^^^^^^^
| Compress the obtained materials.
| The directory name of the Exastro container images is the version specified in ITA_VERSION, so specify the version for x.x.x.

.. code-block:: shell
   :caption: Command

   cd /tmp/work
   tar -zcvf exastro-images.tar.gz x.x.x
   tar -zcvf k8s-images.tar.gz k8s-images


| Compress the shell scripts and yaml files.
| For the persistent volume configuration files, specify only the files you created.

.. code-block:: shell
   :caption: Command

   tar -zcvf resource.tar.gz k8s-images-push.sh k8s-images-load.sh k8s-images.list exastro.yaml inventory.yaml install-exastro.yaml preparation.yaml apply-pv.sh exastro-images-load.sh k8s-pkg-install.sh pv-database.yaml pv-ita-common.yaml pv-gitlab.yaml pv-mongo.yaml pv-pf-auditlog.yaml


.. code-block:: shell
   :caption: Command

   cd /tmp
   tar -zcvf k8s-repo.tar.gz k8s-repo
   tar -zcvf pkg-repo.tar.gz pkg-repo
   tar -zcvf pip-whl.tar.gz pip_whl
   tar -zcvf kubespray.tar.gz kubespray


| Transfer the collected materials to the offline environment (Ansible execution server) using FTP, SCP, SFTP, storage media, etc.
| Create the /tmp/work directory and place the following materials in it.

- exastro-images.tar.gz
- k8s-images.tar.gz
- resource.tar.gz
- exastro-x.x.x.tgz
- offline-files.tar.gz
- k8s-repo.tar.gz

| Place the following materials in the /tmp directory.

- pkg-repo.tar.gz
- pip-whl.tar.gz
- kubespray.tar.gz


Work in the Offline Environment (Environment without Internet Access)
=====================================================================

| After completing the work in the online environment, perform the following steps in the offline environment.
| The following is an example configured with one Ansible execution server and one Exastro installation server.


(7) Receive the materials
^^^^^^^^^^^^^^^^^^^^^^^^^
| On the Ansible execution server, extract the obtained materials.

.. code-block:: shell
   :caption: Command

   tar xzvf /tmp/kubespray.tar.gz -C /tmp
   tar xzvf /tmp/pip-whl.tar.gz -C /tmp
   tar xzvf /tmp/pkg-repo.tar.gz -C /tmp
   tar xzvf /tmp/work/offline-files.tar.gz -C /tmp/work
   tar xzvf /tmp/work/k8s-images.tar.gz -C /tmp/work
   tar xzvf /tmp/work/resource.tar.gz -C /tmp/work



(8) Preparation on the Ansible execution server
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: shell
   :caption: Command

   cd /tmp
   vi pkg-install.sh



.. code-block:: shell
   :caption: Copy and paste the following code

   #!/bin/bash

   #Create a local repository
   tee /etc/yum.repos.d/pkg-repo.repo <<EOF
   [pkg-repo]
   name=RedHat-\$releaserver - pkg
   baseurl=file:///tmp/pkg-repo
   enabled=1
   gpgcheck=0
   gpgkey=file:///etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-release
   EOF

   dnf remove -y runc
   #Install docker-ce
   cd /tmp/pkg-repo
   docker_ce=$(ls | grep -E "docker-ce|docker-ce-cli|docker-ce-rootless-extras|docker-compose-plugin|fuse3|fuse3-libs|fuse-common|fuse-overlayfs|libcgroup|libslirp|slirp4netns|container-selinux|perl-IO-Socket-SSL|perl-Mozilla-CA|perl-Net-SSLeay")
   dnf install -y --disablerepo=\* --enablerepo=pkg-repo ${docker_ce}
   #Install python
   python=$(ls | grep "python3")
   dnf install -y --disablerepo=\* --enablerepo=pkg-repo ${python}
   #Install Nginx
   nginx=$(ls | grep "nginx")
   dnf install -y --disablerepo=\* --enablerepo=pkg-repo ${nginx}
   #Install Ansible-related packages
   cd /tmp/pip_whl
   pip3.9 install --no-index --find-links=./ ansible cryptography jinja2 jmespath MarkupSafe netaddr pbr ruamel.yaml ruamel.yaml.clib


| Install the package files.

.. code-block:: shell
   :caption: Command

   chmod a+x pkg-install.sh
   ./pkg-install.sh


| If an error message is displayed, search for the displayed modules and install all of them.


.. code-block:: shell
   :caption: Message example

   No available modular metadata for modular package 'perl-Mozilla-CA-20160104-7.module_el8.5.0+2812+ed912d05.noarch', it cannot be installed on the system
   No available modular metadata for modular package 'perl-Net-SSLeay-1.88-2.module_el8.6.0+2811+fe6c84b0.x86_64', it cannot be installed on the system
   Error: No available modular metadata for modular package


.. code-block:: shell
   :caption: Check the displayed modules and install them all at once

   #If the targets are perl-Mozilla-CA and perl-Net-SSLeay
   cd /tmp/pkg-repo
   ls -l | grep -E "perl-Mozilla-CA|perl-Net-SSLeay"
   dnf -y --disablerepo=\* --enablerepo=pkg-repo perl-Mozilla-CA-20160104-7.module_el8.5.0+2812+ed912d05.noarch.rmp perl-Net-SSLeay-1.88-2.module_el8.6.0+2811+fe6c84b0.x86_64.rpm


| Add the user to the docker group.

.. code-block:: shell
   :caption: Command

   systemctl enable --now docker
   cat /etc/group | grep docker
   usermod -aG docker ${USER}
   cat /etc/group | grep docker
   reboot

| Register the IP address and host name of the server on which Exastro is installed in HOSTS.
| * This description is an example of building a single-node Kubernetes cluster.


.. code-block:: shell
   :caption: Command

   vi /etc/hosts


.. code-block:: shell
   :caption: hosts

   xx.xx.xx.xx xxx.cluster.local xxx

   #Server IP address: xx.xx.xx.xx
   #Server host name: xxx.cluster.local xxx

| Create an SSH key.
| If id_rsa.pub already exists in the .ssh directory, there is no need to create it again.

.. code-block:: shell
   :caption: Command

   cd ~ && ls -al
   #If the .ssh directory exists, it does not need to be created
   mkdir -p .ssh
   cd .ssh
   #If nothing is specified, press Enter for all prompts
   ssh-keygen -t rsa

| Perform key exchange for the server you are working on and the servers registered in HOSTS.
| After running it, confirm that an SSH connection can be made.

.. code-block:: shell
   :caption: Command

   ssh-copy-id -i ~/.ssh/id_rsa.pub root@<host name of the server registered in HOSTS>
   ssh-copy-id -i ~/.ssh/id_rsa.pub root@<host name of the server you are working on>
   ssh root@<host name of the server registered in HOSTS> exit

(9) Preparation on the Exastro installation server
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Perform the following steps on all servers on which Exastro is installed.


.. code-block:: shell
   :caption: Command

   vi /etc/sysctl.conf

| Add the following line to /etc/sysctl.conf.

.. code-block:: shell
   :caption: Line to add

   net.ipv4.ip_forward=1


.. code-block:: diff
   :caption: sysctl.conf

     # sysctl settings are defined through files in
     # /usr/lib/sysctl.d/, /run/sysctl.d/, and /etc/sysctl.d/.
     #
     # Vendors settings live in /usr/lib/sysctl.d/.
     # To override a whole file, create a new file with the same in
     # /etc/sysctl.d/ and put new settings there. To override
     # only specific settings, add a file with a lexically later
     # name in /etc/sysctl.d/ and put new settings there.
     #
     # For more information, see sysctl.conf(5) and sysctl.d(5).
   + net.ipv4.ip_forward=1


| Disable the firewall.

.. code-block:: shell
   :caption: Command

   systemctl disable firewalld
   systemctl stop firewalld
   systemctl status firewalld


| Disable SELinux. This is not required if it is already Disabled.

.. code-block:: shell
   :caption: Command

   getenforce

.. code-block:: bash
   :caption: Command

   vi /etc/selinux/config

.. code-block:: diff
   :caption: config

     # This file controls the state of SELinux on the system.
     # SELINUX= can take one of these three values:
     #       enforcing - SELinux security policy is enforced.
     #       permissive - SELinux prints warnings instead of enforcing.
     #       disabled - No SELinux policy is loaded.
   + SELINUX=disabled
     # SELINUXTYPE= can take one of these two values:
     #       targeted - Targeted processes are protected,
     #       mls - Multi Level Security protection.
     SELINUXTYPE=targeted

| After updating /etc/selinux/config, reboot the system.

.. code-block:: bash
   :caption: Command

   reboot

| Confirm that it is Disabled.

.. code-block:: bash
   :caption: Command

   getenforce

(10) Configure the Kubernetes container images
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| On the server used as the Ansible execution server, define an insecure registry for docker.
| If daemon.json does not exist in the /etc/docker directory, create it.

.. code-block:: shell
   :caption: Command

   vi  /etc/docker/daemon.json


| Add the following line. For xx.xx.xx.xx, specify the IP address of the server you are currently working on (the Ansible execution server).

.. code-block:: shell
   :caption: daemon.json

   { "insecure-registries":[ "xx.xx.xx.xx:6000" ] }

| Reload the configuration file and restart docker.

.. code-block:: shell
   :caption: Command

   systemctl daemon-reload
   systemctl start docker


| Run the shell script to load the Kubernetes container images.
| It takes several tens of minutes to complete. (This varies depending on the network environment and server specifications.)

.. code-block:: shell
   :caption: Command

   cd /tmp/work
   ls k8s-images-load.sh
   chmod a+x k8s-images-load.sh
   ./k8s-images-load.sh

| Start the docker registry.
| For xx.xx.xx.xx, specify the IP address of the server you are currently working on (the Ansible execution server).

.. code-block:: shell
   :caption: Command

   docker images | grep docker.io/library/registry
   #Specify the REPOSITORY and TAG obtained above
   docker run -d -p 6000:5000 --restart=always --name registry REPOSITORY:TAG
   #The following is an example
   docker run -d -p 6000:5000 --restart=always --name registry xx.xx.xx.xx:6000/docker.io/library/registry:2.8.1
   #Confirm that the docker registry is running
   docker ps

| Push the Kubernetes images to the docker registry.

.. code-block:: shell
   :caption: Command

   ls k8s-images-push.sh
   chmod a+x k8s-images-push.sh
   ./k8s-images-push.sh

.. note::
    | If "http: server gave HTTP response to HTTPS client" is displayed and the push fails, run systemctl daemon-reload.



(11) Configure the self-signed certificate and Nginx
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| Create a directory for the self-signed certificate.
| Perform the following steps on the Ansible execution server.

.. code-block:: shell
   :caption: Command

   mkdir /etc/nginx/ssl


| Create an encryption key.

.. code-block:: shell
   :caption: Command

   openssl genrsa -out /etc/nginx/ssl/server.key 2048


| Create a self-signed certificate request.
| Enter JP for Country Name and Tokyo for State or Province Name, and press the Enter key for all other items.

.. code-block:: shell
   :caption: Command

   openssl req -new -key /etc/nginx/ssl/server.key -out /etc/nginx/ssl/server.csr


| Create the self-signed certificate.

.. code-block:: shell
   :caption: Command

   openssl x509 -days 3650 -req -signkey /etc/nginx/ssl/server.key -in /etc/nginx/ssl/server.csr -out /etc/nginx/ssl/server.crt

| Confirm that the self-signed certificate files (server.key server.csr server.crt) have been created.

.. code-block:: shell
   :caption: Command

   ls /etc/nginx/ssl


| Configure Nginx.

.. code-block:: shell
   :caption: Command

   cp /etc/nginx/nginx.conf /etc/nginx/nginx.conf.bk
   vi /etc/nginx/nginx.conf

| After taking a backup, add the following block to nginx.conf.
| For xx.xx.xx.xx, specify the IP address of the server you are currently working on (the Ansible execution server).

.. code-block:: shell
   :caption: nginx.conf

   server {
       listen       81 ssl ;
       ssl_certificate "/etc/nginx/ssl/server.crt";
       ssl_certificate_key "/etc/nginx/ssl/server.key";
       charset UTF-8;
       proxy_set_header X-Forwarded-Proto $http_x_forwarded_proto;
       proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
       location /{
       client_max_body_size 256M;
       proxy_set_header Host $host;
       proxy_pass http://xx.xx.xx.xx:6000/;
       proxy_redirect off;
       }
   }

.. code-block:: shell
   :caption: Command

   systemctl stop firewalld
   systemctl start nginx


| Confirm in a browser that the container images are displayed (the IP address and tags are not displayed in the image names).
| For xx.xx.xx.xx, specify the IP address of the server you are currently working on (the Ansible execution server).
| Because a message such as "Your connection is not private" is displayed, click Advanced and proceed.

.. code-block:: shell
   :caption: Command

   https://xx.xx.xx.xx:81/v2/_catalog

.. note::
    | To check the images registered in the registry container, you must disable the firewall and start the Nginx service.

| Send the self-signed certificate to the server on which Exastro is installed.
| For xx.xx.xx.xx, specify the IP address of the server on which Exastro is installed.

.. code-block:: shell
   :caption: Command

   scp /etc/nginx/ssl/server.crt root@xx.xx.xx.xx:/usr/share/pki/ca-trust-source/anchors

(12) Install packages
^^^^^^^^^^^^^^^^^^^^^^^^^^

| In order to run Ansible and install the package files, create hosts.yml using the following steps.
| Perform the following steps on the Ansible execution server.

.. code-block:: shell
   :caption: Command

   cd /tmp/kubespray

| Copy the sample inventory file.


.. code-block:: shell
   :caption: Command

   cp -rfp inventory/sample inventory/k8s_cluster


| Set the IP variable for the Kubernetes cluster environment.
| For xx.xx.xx.xx, specify the IP address of the server on which Exastro is installed.


.. code-block:: shell
   :caption: Command

   declare -a IPS=(xx.xx.xx.xx)

| Create hosts.yml.

.. code-block:: shell
   :caption: Command

   CONFIG_FILE=inventory/k8s_cluster/hosts.yml python3.9 contrib/inventory_builder/inventory.py ${IPS[@]}

| Rewrite node1 in the created :file:`hosts.yml` with the host name of the Kubernetes cluster you want to configure.
| The following example is a Kubernetes cluster configured with a single server.
| In this description, each Kubernetes cluster node is configured to serve as both the control plane and a worker node, so specify the same host name for all node1 entries.

.. code-block:: shell
   :caption: Command

   cd /tmp/kubespray/inventory/k8s_cluster
   vi hosts.yml

.. code-block:: shell
   :caption: hosts.yml

   all:
     hosts:
       node1:
         ansible_host: xx.xx.xx.xx
         ip: xx.xx.xx.xx
         access_ip: xx.xx.xx.xx
     children:
       kube_control_plane:
         hosts:
           node1:
       kube_node:
         hosts:
           node1:
       etcd:
         hosts:
           node1:
       k8s_cluster:
         children:
           kube_control_plane:
           kube_node:
       calico_rr:
         hosts: {}

| Install the package files on the server on which Exastro is installed.

.. code-block:: shell
   :caption: Command

   cd /tmp/work
   ls inventory.yaml
   ls preparation.yaml
   ansible-playbook -i inventory.yaml preparation.yaml -become --become-user=root  --private-key=~/.ssh/id_rsa

(13) Install kubespray
^^^^^^^^^^^^^^^^^^^^^^^^^
| The files used to build the Kubernetes cluster are provided through the Nginx container.
| Mount the offline-files extracted to /tmp/work and /usr/share/nginx/html/download of the nginx container.
| Perform the following steps on the Ansible execution server.

.. code-block:: shell
   :caption: Command

   systemctl restart docker
   docker images | grep docker.io/library/nginx
   #Specify the REPOSITORY and TAG obtained above
   docker run --name exastro-nginx -d -p 8080:80 -v /tmp/work/offline-files:/usr/share/nginx/html/download REPOSITORY:TAG
   #The following is an example
   docker run --name exastro-nginx -d -p 8080:80 -v /tmp/work/offline-files:/usr/share/nginx/html/download xx.xx.xx.xx:6000/docker.io/library/nginx:1.25.2-alpine
   #Confirm that the Nginx container is running
   docker ps

| Edit the configuration files for installing Kubernetes on the server on which Exastro is installed.
| Rewrite all.yml and offline.yml as follows.

.. code-block:: shell
   :caption: Command

   cd /tmp/kubespray/inventory/k8s_cluster/group_vars/all
   cp all.yml all.yml.bk
   vi all.yml

.. code-block:: diff
   :caption: all.yml

     ## Set these proxy values in order to update package manager and docker daemon to use proxies and custom CA for https_proxy if needed
     # http_proxy: ""
     # https_proxy: ""

   - # https_proxy_cert_file: ""
   + https_proxy_cert_file: "/usr/share/pki/ca-trust-source/anchors/server.crt"

| For xx.xx.xx.xx, specify the IP address of the server you are currently working on (the Ansible execution server).

.. code-block:: shell
   :caption: Command

   cp offline.yml offline.yml.bk
   vi offline.yml


.. code-block:: shell
   :caption: Lines to add

   containerd_registries_mirrors:
     - prefix: "{{ registry_host }}"
       mirrors:
         - host: "{{ registry_host }}"
           capabilities: ["pull", "resolve"]
           skip_verify: true

.. raw:: html

   <details>
     <summary>offline.yml</summary>

.. literalinclude:: ../../literal_includes/offline.yaml
   :caption: offline.yml
   :language: yaml
   :linenos:

.. raw:: html

   </details>


| Run Kubespray to install Kubernetes on the server on which Exastro is installed.
| It takes several tens of minutes to complete. (This varies depending on the network environment and server specifications.)

.. code-block:: shell
   :caption: Command

   cd /tmp/kubespray
   ansible-playbook -i inventory/k8s_cluster/hosts.yml --become --become-user=root cluster.yml --private-key=~/.ssh/id_rsa -e "download_retries=10" | tee ~/kubespray_$(date +%Y%m%d%H%M).log


| Connect to the server on which Exastro is installed and confirm that the node has been created.

.. code-block:: shell
   :caption: Command

   kubectl get nodes


.. code-block:: shell
   :caption: Sample result

   NAME                                    STATUS   ROLES           AGE     VERSION
   <Host name of the server on which ITA is installed>   Ready    control-plane   5m10s   v1.27.10



(14) Install Exastro
^^^^^^^^^^^^^^^^^^^^^^^
| Transfer the Exastro container images to the server on which Exastro is installed.
| For xx.xx.xx.xx, specify the IP address of the server on which Exastro is installed (the Kubernetes cluster environment).
| It takes several tens of minutes to complete. (This varies depending on the network environment and server specifications.)
| Perform the following steps on the Ansible execution server.

.. code-block:: shell
   :caption: Command

   cd /tmp/work
   ls exastro-images.tar.gz
   scp /tmp/work/exastro-images.tar.gz root@xx.xx.xx.xx:/tmp/work


| Run the Exastro installation.

.. code-block:: shell
   :caption: Command

   ls inventory.yaml
   ls install-exastro.yaml
   ansible-playbook -i inventory.yaml install-exastro.yaml -become --become-user=root  --private-key=~/.ssh/id_rsa


| Connect to the server on which Exastro is installed and confirm that the persistent volumes and pods have been created.

.. code-block:: shell
   :caption: Command

   kubectl get pv

.. code-block:: shell
   :caption: Sample result

   NAME            CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS      CLAIM                                  STORAGECLASS   REASON   AGE
   pv-auditlog     10Gi       RWX            Retain           Bound       exastro/pvc-pf-auditlog                                        8m10s
   pv-database     20Gi       RWO            Retain           Bound       exastro/pvc-mariadb                                            8m10s
   pv-gitlab       20Gi       RWX            Retain           Available   exastro/pvc-gitlab                                             8m10s
   pv-ita-common   10Gi       RWX            Retain           Bound       exastro/pvc-ita-global                                         8m10s
   pv-mongo        20Gi       RWO            Retain           Bound       exastro/volume-mongo-storage-mongo-0                           8m10s


.. include:: ../../../include/check_installation_status.rst


(15) Configuration after installing Exastro
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| On the server on which Exastro was installed, back up the encryption key.

.. include:: ../../../include/backup_encrypt_key_k8s.rst


| Run the following five commands in order.

.. code-block:: bash
   :caption: Command

   export NODE_SVC_PORT=$(kubectl get services platform-auth --namespace exastro -o jsonpath="{.spec.ports[0].nodePort}")
   export NODE_MGT_PORT=$(kubectl get services platform-auth --namespace exastro -o jsonpath="{.spec.ports[1].nodePort}")
   export NODE_IP=$(kubectl get nodes --namespace exastro -o jsonpath="{.items[0].status.addresses[0].address}")
   # *************************
   # * Administrator Console *
   # *************************
   echo http://$NODE_IP:$NODE_MGT_PORT/auth/

   # *************************
   # * Service Console       *
   # *************************
   echo http://$NODE_IP:$NODE_SVC_PORT

| Follow the output results and access the :menuselection:`Administrator Console` URL.
| The following is an example. Please change the following with the data from the commands results.

.. code-block:: bash
   :caption: Output results(Example)

   *************************
   * Administrator Console *
   *************************
   http://172.16.20.xxx:30081/auth/

   *************************
   * Service Console       *
   *************************
   http://172.16.20.xxx:30080


.. list-table:: Connection check URL
   :widths: 20 40
   :header-rows: 0
   :align: left

   * - Managment console
     - http://172.16.20.xxx:30081/auth/

Log in to Managment console
---------------------------

| If the page belows is displayed, select :menuselection:`Administration Console` and log in.

.. figure:: /images/ja/manuals/platform/keycloak/administrator-console.png
  :alt: administrator-console
  :width: 600px
  :name: Management console

| The Login ID and password are the :kbd:`KEYCLOAK_USER` and :kbd:`KEYCLOAK_PASSWORD` registered in :ref:`create_system_manager`.

.. figure:: /images/ja/manuals/platform/login/exastro-login.png
  :alt: login
  :width: 300px
  :name: Login page

| Open the Keycloak managment page.

.. figure:: /images/ja/manuals/platform/keycloak/keycloak-home.png
  :alt: login
  :width: 600px
  :name: Keycloak management page


Create Organization
==========================

| Rewrite the IP address below, access the creation page, and create an Organization.
| http://xx.xx.xx.xx:30081/platform/organizations
| For details, see :doc:`../../../manuals/platform_management/organization`.



Create Workspace
====================

| Rewrite the IP address below, access the creation page, and create a Workspace.
| http://xx.xx.xx.xx:30080/<Organization ID>/platform/workspaces
| For details on creating a Workspace, see :doc:`../../../manuals/organization_management/workspace`.




Handling Errors During the Installation of kubespray and Exastro
================================================================

| Ansible is run to install Exastro. If an error occurs during this procedure, uninstall once, delete the persistent volumes and Kubernetes, and then reinstall.
| Perform the following steps on the server on which Exastro is installed (the Kubernetes cluster environment).

.. code-block:: shell
   :caption: Command

   #It may take a few minutes for the deletion to complete
   helm uninstall exastro --namespace exastro
   #The following is an example where five persistent volumes have been created
   kubectl delete pv pv-auditlog pv-gitlab  pv-mongo  pv-database pv-ita-common
   #Confirm that the pods have been deleted
   kubectl get pods -n exastro
   #Confirm that the persistent volumes have been deleted
   kubectl get pv


| Delete Kubernetes. If an error occurred during the installation of kubespray, perform only the following steps.
| It takes several tens of minutes to complete. (This varies depending on the network environment and server specifications.)
| The reset.yml to be used is included in the kubespray obtained with git clone, so there is no need to create it.
| After completion, start over from the step that runs Kubespray to install Kubernetes in the Kubernetes cluster environment.

.. code-block:: shell
   :caption: Command

   cd /tmp/kubespray
   ls reset.yml
   ansible-playbook -i inventory/k8s_cluster/hosts.yml reset.yml -b -v
   #The following message is displayed, so type yes manually
   Are you sure you want to reset cluster state? Type 'yes' to reset your cluster.:
