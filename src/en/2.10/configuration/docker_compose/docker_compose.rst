==============
Docker Compose
==============

Introduction
============

| This document describes the system requirements of the container platform on which Exastro IT Automation is deployed.

System Requirements
===================

Server Requirements
-------------------

| The minimum required resources and versions of the container environment that have been verified are as follows.

.. list-table:: Hardware requirements (minimum configuration)
 :widths: 20, 20
 :header-rows: 1

 * - Resource type
   - Required resources
 * - CPU
   - 2 Cores (3.0 GHz, x86_64)
 * - Memory
   - 4GB
 * - Storage (Container image size)
   - 35GB *

.. list-table:: Hardware requirements (recommended configuration)
 :widths: 20, 20
 :header-rows: 1

 * - Resource type
   - Required resources
 * - CPU
   - 4 Cores (3.0 GHz, x86_64)
 * - Memory
   - 16GB
 * - Storage (Container image size)
   - 120GB

| \* Disk capacity is required per partition.
| ▼RHEL
| - Container images
| /home/<username>/.local  25GB
| - Exastro data
| /home/<username>/exastro-docker-compose 10GB (a guideline; varies greatly depending on usage)
|
| ▼Other than RHEL
| - Container images
| /var/lib/ 25GB
| - Exastro data
| /home/<username>/exastro-docker-compose 10GB (a guideline; varies greatly depending on usage)
|

.. warning::
  | The required resources for the minimum configuration are the values when n is selected for the deployment of the GitLab container and the OASE container. If you deploy the GitLab container and the OASE container, the corresponding resources are required separately.
  | A separate storage area must be prepared for persisting the database and files.
  | The storage size is only a guideline because it depends on how the user uses the system. Secure capacity as necessary.

Communication Requirements
--------------------------

.. list-table:: Communication requirements
 :widths: 15, 20, 10, 10, 5
 :header-rows: 1

 * - Purpose
   - Description
   - Source
   - Destination
   - Default
 * - For Exastro service
   - Used for connecting to the Exastro service
   - Client
   - Exastro system
   - 30080/tcp
 * - For Exastro system management
   - Used for the Exastro system management function
   - Client
   - Exastro system
   - 30081/tcp
 * - For GitLab service (optional)
   - Used for connecting to the GitLab service when integrating with AAP
   - Ansible Automation Platform
   - Exastro system
   - 40080/tcp
 * - For GitLab service (optional)
   - Used for monitoring the GitLab service
   - Exastro system
   - Exastro system
   - 40080/tcp
 * - Material acquisition
   - GitHub, container images, installation packages, etc.
   - Exastro system
   - Internet
   - 443/tcp

List of RPM Packages
--------------------

| The following is the list of RPM packages required when installing Exastro IT Automation in a Docker or Podman environment.
| For installation in an offline environment, each package must be installed.
| For details, see :doc:`Exastro on Docker Compose - Offline<../../installation/offline/exastro/docker_compose>`.

.. tabs::


   .. group-tab:: podman

      .. list-table:: Red Hat Enterprise Linux
         :widths: 11 79 7 7 7
         :header-rows: 1

         * - Package name
           - Description
           - RHEL8
           - RHEL9
           - RHEL10
         * - podman
           - podman engine
           - Yes
           - Yes
           - Yes
         * - podman-docker
           - Docker-compatible command package
           - Yes
           - Yes
           - Yes
         * - git
           - Source code management and version control
           - Yes
           - Yes
           - Yes
         * - container-selinux
           - SELinux policy for container execution
           - Yes
           - Yes
           - Yes
         * - createrepo
           - Local repository (required for offline work)
           - Yes
           - Yes
           - Yes


      .. list-table:: AlmaLinux
         :widths: 10 75 8 8
         :header-rows: 1
         
         * - Package name
           - Description
           - AlmaLinux 8
           - AlmaLinux 9
         * - podman
           - podman engine
           - Yes
           - Yes
         * - podman-docker
           - Docker-compatible command package
           - Yes
           - Yes
         * - git
           - Source code management and version control
           - Yes
           - Yes
         * - container-selinux
           - SELinux policy for container execution
           - Yes
           - Yes
         * - createrepo
           - Local repository (required for offline work)
           - Yes
           - Yes


   .. group-tab:: docker

      .. list-table:: AlmaLinux
         :widths: 10 75 8 8
         :header-rows: 1
         :align: left

         * - Package name
           - Description
           - AlmaLinux 8
           - AlmaLinux 9
         * - docker-ce
           - Docker engine
           - Yes
           - Yes
         * - docker-ce-cli
           - Docker command line interface
           - Yes
           - Yes
         * - containerd.io
           - Docker container runtime
           - Yes
           - Yes
         * - git
           - Source code management and version control
           - Yes
           - Yes
         * - container-selinux
           - SELinux policy for container execution
           - Yes
           - Yes
         * - createrepo
           - Local repository (required for offline work)
           - Yes
           - Yes



OS/Software Requirements
------------------------

| The following are the operating system and container platform versions that have been verified.

..  include:: ../../include/docker_compose_tested_version.rst

.. note::
   | On RHEL, when Podman is installed by the installer script, the latest version of Podman (or the version already installed on the system, if any) is used.
   | Because a version newer than the verified version may be used, issues caused by differences in Podman versions may occur.

.. tip::
   | In RHEL 8.2 or early versions of podman 4.x, name resolution has been reported not to work properly in rootless mode. Please use RHEL 8.3 or later.
   |
   | https://github.com/containers/podman/issues/10672
   | https://github.com/containers/podman/issues/12565

.. tip::
   | In podman 5.x and later, because the default network driver in rootless mode was changed, it has been reported that rootless containers cannot communicate with the host itself.
   | If communication with the host itself is required, for example in Ansible job execution, consider the following measures as necessary.
  
   | ▼Changing the network settings
   | Change the value of **default_rootless_network_cmd** in :file:`~/.config/containers/containers.conf` as follows

   .. code-block:: shell
   
    # Change default_rootless_network_cmd from "pasta" to "slirp4netns"
    default_rootless_network_cmd = "slirp4netns"
   
   | ▼Downgrading podman

   .. code-block:: shell

    sudo dnf downgrade podman-4.9.4-rhel

External Components
-------------------

| The following are the versions of the verified external components (MariaDB, MySQL, GitLab, Mongo).

..  include:: ../../include/docker_compose_tested_component_version.rst
