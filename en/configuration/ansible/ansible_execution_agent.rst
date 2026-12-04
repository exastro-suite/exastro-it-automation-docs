=======================
Ansible Execution Agent
=======================


Introduction
============

| This document describes the system configuration and system requirements for operating the Ansible integration function (hereinafter, Ansible driver) of Exastro IT Automation (hereinafter also referred to as ITA).
| This document explains the system configuration and system requirements when Ansible Execution Agent is used as the execution engine.

| Ansible Execution Agent is an agent function for executing jobs run in Exastro IT Automation, such as **"Ansible-Legacy", "Ansible-Pioneer", and "Ansible-LegacyRole"**, in a PULL manner.


System Configuration
====================

| Ansible driver is available as a standard function by installing Exastro IT Automation.
| For how to install Exastro IT Automation, see :doc:`../../installation/index`.
|
| If you want to run Ansible in a closed environment, this is possible with a configuration using Ansible Execution Agent.
|
| The configuration patterns and configuration image for Ansible Execution Agent are shown below.

Configuration Patterns
----------------------

.. list-table:: System configuration patterns
   :widths: 50 50 50
   :header-rows: 1
   :align: left

   * - | Configuration
     - | Description
     - | Ansible scale-out support
   * - | Ansible Execution Agent
     - | The Exastro IT Automation system and Ansible Execution Agent can be configured in separate environments (closed environments)
       | Dynamic generation of Ansible job execution environments using Ansible Builder and Ansible Runner (any environment and modules can be used)
     - | Yes (Kubernetes environments only)

System Configuration Image
--------------------------

.. figure:: /images/ja/configuration/ansible/ansible_overview_ansible_execution_agent_diagram.drawio.png
   :alt: Ansible Execution Agent system configuration image
   :align: center

.. _ansible_execution_agent_system_requirements:

System Requirements
===================

| Ansible driver conforms to the system requirements of the Exastro IT Automation system. See :doc:`System requirements of the Kubernetes cluster<../kubernetes/kubernetes>`.

| This section describes the system requirements for Ansible Execution Agent.
| To use Ansible Execution Agent, the following requirements must be met.

- :ref:`ansible_execution_agent_hardware_requirements`
- :ref:`ansible_execution_agent_os_requirements`
- :ref:`ansible_execution_agent_software_requirements`
- :ref:`ansible_execution_agent_communication_requirements`
- :ref:`ansible_execution_agent_other_requirements`

.. _ansible_execution_agent_hardware_requirements:

Hardware Requirements
---------------------

- Verified configurations

.. list-table:: Verified minimum configuration
   :header-rows: 1
   :align: left

   * - Resource type
     - Required resources
   * - CPU
     - 2 Cores (3.0 GHz, x86_64)
   * - Memory
     - 6GB
   * - Storage
     - 40GB

.. list-table:: Verified recommended configuration
   :header-rows: 1
   :align: left

   * - Resource type
     - Required resources
   * - CPU
     - 4 Cores (3.0 GHz, x86_64)
   * - Memory
     - 8GB
   * - Storage
     - 80GB

.. warning::
  | * Disk capacity depends on the number of agent services, the deletion settings for job execution results, and the size of the images to be built.
  | Perform sizing and maintenance (for Docker images, build cache, etc.) as necessary.

.. _ansible_execution_agent_os_requirements:

OS Requirements
---------------

| The verified operating systems are as follows.

.. list-table:: Verified operating systems
   :header-rows: 1
   :align: left

   * - OS type
     - Version
   * - RHEL9
     - Red Hat Enterprise Linux release 9.7 (Plow)
   * - RHEL10
     - Red Hat Enterprise Linux release 10.1 (Coughlan)
   * - Almalinux9
     - AlmaLinux release 9.7 (Moss Jungle Cat)

| Even on the verified operating systems, the following setting is required.

- | SELinux must be changed to Permissive.

.. code-block:: bash

    $ sudo vi /etc/selinux/config
    SELINUX=Permissive

.. code-block:: bash

    $ getenforce
    Permissive


.. _ansible_execution_agent_software_requirements:

Software Requirements
---------------------

The following conditions must be met.

- A verified version of Python must be installed
- The :command:`python3` and :command:`pip3` commands must be executable by the user performing the installation

.. note::
   | On Almalinux, the :command:`python3` and :command:`pip3` commands must be linked to Python 3.11.

| The following versions of Ansible-builder/Ansible-runner were used when verifying Ansible Execution Agent.

.. list-table:: Verified version information (RHEL9/Almalinux9)
   :widths: 30 40 40
   :header-rows: 1
   :align: left

   * - | Software
     - | Version (Community edition)
     - | Version (RHEL licensed edition with support)
   * - | OS type
     - | RHEL9/Almalinux9
     - | RHEL9
   * - | Python
     - | 3.11
     - | 3.11
   * - | ansible-builder
     - | 3.1.1
     - | 3.1.1-1.2.el9ap
   * - | ansible-runner
     - | 2.4.3
     - | 2.4.2-3.el9ap

.. list-table:: Verified version information (RHEL10)
   :widths: 30 40 40
   :header-rows: 1
   :align: left

   * - | Software
     - | Version (Community edition)
     - | Version (RHEL licensed edition with support)
   * - | OS type
     - | RHEL10
     - | RHEL10
   * - | Python
     - | 3.12
     - | 3.12
   * - | ansible-builder
     - | 3.1.1
     - | 3.1.1-2.el10ap
   * - | ansible-runner
     - | 2.4.3
     - | 2.4.2-2.el10ap

.. _ansible_execution_agent_rhel_support_requirements:

List of Packages to Install
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| The following is the list of packages required to introduce Ansible Execution Agent to Exastro IT Automation.
| For installation in an offline environment, each package must be installed.
| For details, see :doc:`Ansible Execution Agent - Offline<../../installation/offline/ansible_execution_agent/setup>`.


    - List of packages


    .. list-table:: Red Hat Enterprise Linux
       :widths: 14 79 7 7
       :header-rows: 1
       :align: left

       * - Package name
         - Description
         - RHEL 9
         - RHEL 10
       * - yum-utils
         - Package for running the dnf download / yumdownloader commands
         - Yes
         - Yes
       * - createrepo
         - Local repository (required for offline work)
         - Yes
         - Yes
       * - gcc
         - C compiler
         - Yes
         - Yes
       * - gcc-c++
         - C++ compiler
         - Yes
         - Yes
       * - make
         - Build control tool
         - Yes
         - Yes
       * - kernel-headers	
         - Kernel header files
         - Yes
         - Yes
       * - glibc	
         - glibc library itself
         - Yes
         - Yes
       * - glibc-common	
         - glibc common files 
         - Yes
         - Yes
       * - glibc-headers	
         - glibc headers
         - Yes
         - Yes
       * - glibc-devel	
         - glibc standard headers
         - Yes
         - Yes
       * - langpacks-en		
         - English locale
         - Yes
         - Yes
       * - python3.11
         - Python 3.11 runtime environment
         - Yes
         - 
       * - python3.11-pip
         - Python package management
         - Yes
         - 
       * - python3.11-devel	
         - Python development headers (for building)
         - Yes
         - 
       * - python3.12
         - Python 3.12 runtime environment
         - 
         - Yes
       * - python3.12-pip
         - Python package management
         - 
         - Yes
       * - python3.12-devel	
         - Python development headers (for building)
         - 
         - Yes
       * - keyrings.alt	
         - Python package for root
         - Yes
         - Yes
       * - pip
         - pip upgrade 
         - Yes
         - Yes
       * - requests	
         - REST API communication with Exastro ITA
         - Yes
         - Yes
       * - poetry (version1.6.0)
         - Python dependency management
         - Yes
         - Yes
       * - cryptography	
         - Encryption library 
         - Yes
         - Yes
       * - git	
         - Source code management and version control
         - Yes
         - Yes
       * - docker-compose	
         - Container orchestration (v2.20.3 recommended)
         - Yes
         - Yes
       * - ansible-builder
         - Container image build tool
         - Yes
         - Yes
       * - ansible-runner
         - Ansible execution environment
         - Yes
         - Yes

    .. list-table:: AlmaLinux
       :widths: 11 64 9
       :header-rows: 1
       :align: left

       * - Package name
         - Description
         - AlmaLinux 9
       * - yum-utils
         - Package for running the yumdownloader command
         - Yes
       * - createrepo
         - Local repository (required for offline work)
         - Yes
       * - gcc
         - C compiler
         - Yes
       * - gcc-c++
         - C++ compiler
         - Yes
       * - make
         - Build control tool
         - Yes
       * - kernel-headers	
         - Kernel header files
         - Yes
       * - glibc	
         - glibc library itself
         - Yes
       * - glibc-common	
         - glibc common files 
         - Yes
       * - glibc-headers	
         - glibc headers
         - Yes
       * - glibc-devel	
         - glibc standard headers
         - Yes
       * - langpacks-en		
         - English locale
         - Yes
       * - python3.11
         - Python 3.11 runtime environment
         - Yes
       * - python3.11-pip
         - Python package management
         - Yes
       * - python3.11-devel	
         - Python development headers (for building)
         - Yes
       * - python3.12
         - Python 3.12 runtime environment
         - 
       * - python3.12-pip
         - Python package management
         - 
       * - python3.12-devel	
         - Python development headers (for building)
         - 
       * - keyrings.alt	
         - Python package for root
         - Yes
       * - pip
         - pip upgrade 
         - Yes
       * - requests	
         - REST API communication with Exastro ITA
         - Yes
       * - poetry (version1.6.0)
         - Python dependency management
         - Yes
       * - cryptography	
         - Encryption library 
         - Yes
       * - git	
         - Source code management and version control
         - Yes
       * - docker-compose
         - Container orchestration (v2.20.3 recommended)
         - Yes
       * - ansible-builder
         - Container image build tool
         - Yes
       * - ansible-runner
         - Ansible execution environment
         - Yes

    **\* For the versions of ansible-builder/ansible-runner, see** :ref:`Verified version information (RHEL9/RHEL10/Almalinux9) <ansible_execution_agent_software_requirements>`.

When Using a RHEL License with Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| When using the paid versions of Ansible-builder and Ansible-runner, be sure to complete subscription registration and repository enablement before running the installer.

- Authentication to the Red Hat container registry

  .. code-block:: bash

      podman login registry.redhat.io

- Repositories to use

  For RHEL9:

  .. code-block:: bash

      rhel-9-for-x86_64-baseos-rpms
      rhel-9-for-x86_64-appstream-rpms
      ansible-automation-platform-2.5-for-rhel-9-x86_64-rpms

  For RHEL10:

  .. code-block:: bash

      rhel-10-for-x86_64-baseos-rpms
      rhel-10-for-x86_64-appstream-rpms
      ansible-automation-platform-2.6-for-rhel-10-x86_64-rpms

- Checking the enabled repositories and enabling repositories

  For RHEL9:

  .. code-block:: bash

      sudo subscription-manager repos --list-enabled
      sudo subscription-manager repos --enable=rhel-9-for-x86_64-baseos-rpms
      sudo subscription-manager repos --enable=rhel-9-for-x86_64-appstream-rpms
      sudo subscription-manager repos --enable=ansible-automation-platform-2.5-for-rhel-9-x86_64-rpms

  For RHEL10:

  .. code-block:: bash

      sudo subscription-manager repos --list-enabled
      sudo subscription-manager repos --enable=rhel-10-for-x86_64-baseos-rpms
      sudo subscription-manager repos --enable=rhel-10-for-x86_64-appstream-rpms
      sudo subscription-manager repos --enable=ansible-automation-platform-2.6-for-rhel-10-x86_64-rpms


.. _ansible_execution_agent_communication_requirements:

Communication Requirements
--------------------------

| The agent server must be able to communicate with external networks.

- The destination ITA
- Sources for various installations, modules, base images, etc. (including connection to the Internet)
- Target servers of jobs


.. figure:: /images/ja/configuration/ansible/ansible_execution_agent_communication_requirements.drawio.png
   :alt: Ansible Execution Agent communication requirements
   :align: center


.. _ansible_execution_agent_other_requirements:

Other Requirements
------------------


.. _ansible_execution_agent_base_images:

Verified Base Images Used by Ansible Builder
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
- Verified base images for builds

.. list-table:: Verified base images for builds
   :header-rows: 1
   :align: left

   * - Base image type
     - Image source
     - Remarks
   * - ubi9
     - registry.access.redhat.com/ubi9/ubi-init:latest
     -
   * - rhel9
     - registry.redhat.io/ansible-automation-platform-24/ee-supported-rhel9:latest
     - When using a license with support
