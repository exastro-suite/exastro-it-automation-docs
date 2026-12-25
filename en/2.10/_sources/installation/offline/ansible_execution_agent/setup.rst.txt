.. _ansible_execution_agent_offline:

=======================================
Ansible Execution Agent - Offline
=======================================

.. _ansible_execution_agent_purpose_offline:

Purpose
=======

| This document describes the procedure for installing the Ansible Execution Agent, which is required when running Ansible in PULL mode in Exastro IT Automation (hereinafter also referred to as ITA).


.. tip::
    | For work execution using the Ansible Execution Agent and its configuration, see the following in the manual.

    - :ref:`ansible_execution_environment_definition_template_list`
    - :ref:`ansible_execution_environment_list`
    - :ref:`ansible_agent_list`
    - :ref:`ansible_common_environment_definition_make`

.. _ansible_execution_agent_precondition_offline:

Prerequisites
=============

| This procedure has been verified with AlmaLinux 8.9 and the community versions of Ansible-builder and Ansible-runner.
|
| For the system requirements, see the :ref:`Configuration and Setup Guide <ansible_execution_agent_system_requirements>`.
| ※Make the OS versions of the online environment and the offline environment the same.
| For the software requirements of Ansible-builder and Ansible-runner, see :ref:`Software requirements <ansible_execution_agent_software_requirements>`.
| For registering a subscription and enabling repositories when using the paid versions of Ansible-builder and Ansible-runner, see the :ref:`Configuration and Setup Guide <ansible_execution_agent_rhel_support_requirements>`.

.. note::
   | If a package in a step is already installed, skip that step.


Overall Flow
============
| After completing the work in the online environment, perform the installation in the offline environment.

.. figure:: /images/ja/installation/docker_compose/flowimage_ae.png
   :width: 800px
   :alt: Flow image


Procedure in the Online Environment
-----------------------------------

| ① Download RPM packages
| ② Download Python packages
| ③ Download various packages
| ④ Download agent resources
| ⑤ Build the execution environment container image


Procedure in the Offline Environment
------------------------------------

| ⑥ Prepare the environment (disable SELinux, create users, etc.)
| ⑦ Install RPM packages
| ⑧ Install Python packages
| ⑨ Install various packages
| ⑩ Place agent resources
| ⑪ Load the container image
| ⑫ Configure and start the agent service


Work in the Online Environment (Environment with Internet Access)
=================================================================

| Collect the materials.

① Downloading RPM Packages
--------------------------

Creating a Working Directory
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Create a directory to hold the materials.

.. code-block:: bash
   :caption: Command

   mkdir offline_install_packages
   cd offline_install_packages

Downloading Python 3.11-Related RPMs
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Download Python 3.11 and its dependent packages.

.. code-block:: bash
   :caption: Command

   # Install yum-utils (required for the yumdownloader command)
   sudo yum install yum-utils -y

   # Create a directory for Python 3.11
   mkdir -p python311-rpms
   cd python311-rpms

   # Download Python 3.11 and its dependent packages
   yumdownloader --resolve python3.11 python3.11-pip python3.11-devel

   # Return to the original directory
   cd ..


Downloading gcc-Related RPMs
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Download gcc and the packages required for compilation.

.. code-block:: bash
   :caption: Command

   # Create a directory for gcc
   mkdir -p gcc-packages

   # Download gcc and its dependent packages
   dnf download --resolve --alldeps --releasever=8.9 --destdir=gcc-packages \
     gcc gcc-c++ make kernel-headers

   # Download glibc-related packages
   dnf download --destdir=gcc-packages --releasever=8.9 \
     glibc glibc-common glibc-devel glibc-headers


Downloading the Language Pack
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Download the English language pack.

.. code-block:: bash
   :caption: Command

   # Create a directory for the language pack
   mkdir -p langpacks-en-packages

   # Download the language pack
   dnf download --resolve --alldeps --destdir=langpacks-en-packages langpacks-en


Downloading createrepo
^^^^^^^^^^^^^^^^^^^^^^

| Download createrepo for creating a local repository.

.. code-block:: bash
   :caption: Command

   # Create a directory for createrepo
   mkdir -p createrepo
   cd createrepo

   # Download createrepo
   dnf download --resolve createrepo

   # Return to the original directory
   cd ..


Downloading podman-Related RPMs
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Download podman and its dependent packages.

.. note::
   | If podman is already installed in the offline environment, skip this step.

.. code-block:: bash
   :caption: Command

   # Create a directory for podman
   mkdir -p podman_rpms
   cd podman_rpms

   # Download podman and its dependent packages
   yumdownloader --resolve podman

   # Return to the original directory
   cd ..


② Downloading Python Packages
-----------------------------

Installing Python 3.11
^^^^^^^^^^^^^^^^^^^^^^

| Install Python 3.11 in the download environment.

.. code-block:: bash
   :caption: Command

   # Install Python 3.11
   sudo dnf install python3.11 python3.11-pip python3.11-devel -y

   # Verify the installation
   python3.11 --version
   python3.11 -m pip --version

   # Upgrade pip
   python3.11 -m pip install --upgrade pip


Downloading Python Packages for root
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Download the Python packages used with root privileges.

.. code-block:: bash
   :caption: Command

   # Create a package directory for root
   mkdir -p pip_packages_root

   # Download keyrings.alt
   python3.11 -m pip download keyrings.alt -d ./pip_packages_root


Downloading Python Packages for the Regular User
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Download the Python packages used by the regular user.

.. code-block:: bash
   :caption: Command

   # Create a package directory for the regular user
   mkdir -p pip_packages_user

   # Download pip
   python3.11 -m pip download pip -d ./pip_packages_user

   # Download requests (for AlmaLinux 8.9 x86_64)
   python3.11 -m pip download requests \
     --platform manylinux_2_28_x86_64 \
     --python-version 311 \
     --only-binary=:all: \
     -d ./pip_packages_user

   # Download poetry
   python3.11 -m pip download poetry==1.6.0 -d ./pip_packages_user

   # Download cryptography
   python3.11 -m pip download cryptography \
     --platform manylinux_2_28_x86_64 \
     --python-version 311 \
     --only-binary=:all: \
     -d ./pip_packages_user


③ Downloading Various Packages
------------------------------

| Download the docker-compose binary.

.. code-block:: bash
   :caption: Command

   # Download docker-compose
   sudo curl -L https://github.com/docker/compose/releases/download/v2.20.3/docker-compose-Linux-x86_64 \
     -o docker-compose

   # Grant execute permission
   chmod +x docker-compose

.. note::
   | When downloading in a proxy environment, add the ``-x ${https_proxy}`` option.


④ Downloading Agent Resources
-----------------------------

Checking the git Configuration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Check whether git is installed, and install it if it is not.

.. code-block:: bash
   :caption: Command

   # Check the git version
   git --version

   # Run only if not installed
   # sudo dnf install git -y

   # Check the git configuration
   git config --global --list

   # Set it if not configured
   # git config --global user.name "your_name"
   # git config --global user.email "your_email@example.com"

Cloning the Exastro Source Code
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Clone the source code of Exastro IT Automation.

.. code-block:: bash
   :caption: Command

   # Clone the repository
   git clone https://github.com/exastro-suite/exastro-it-automation.git

   # To check out a specific version
   # cd exastro-it-automation
   # git checkout <version tag or branch>
   # cd ..

.. note::
   | To use a specific version, check it out.
   | This source code is placed in the offline environment in step ⑩.


Creating requirements.txt
^^^^^^^^^^^^^^^^^^^^^^^^^

| Create requirements.txt, which defines the dependent packages of the agent.

.. code-block:: bash
   :caption: Command

   vi requirements.txt

.. code-block:: text
   :caption: Contents of requirements.txt

   ansible-builder
   ansible-runner
   attrs
   bindep
   certifi
   charset-normalizer
   click
   clickclick
   colorama ; platform_system == "Windows"
   connexion[swagger-ui,uvicorn]
   distro
   flask
   idna
   importlib-metadata ; python_version < "3.10"
   inflection
   itsdangerous
   jinja2
   jsonschema-specifications
   jsonschema
   lockfile
   markupsafe
   packaging
   parsley
   pbr
   pexpect
   pip
   ptyprocess
   pycryptodome
   python-daemon
   python-dotenv
   pytz
   pyyaml
   referencing
   requests-toolbelt
   requests
   rpds-py
   setuptools
   six
   swagger-ui-bundle
   urllib3
   werkzeug
   zipp ; python_version < "3.10"

.. note::
   | Adjust the above contents according to your environment.
   | This requirements.txt is also used in the container image build in step ⑤.


Downloading Python Packages for requirements.txt
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Download the dependent packages of the agent based on requirements.txt.

.. note::
   | The packages listed in requirements.txt, such as ansible-runner, and their dependent packages are downloaded automatically.

.. code-block:: bash
   :caption: Command

   # Create the packages directory
   mkdir -p packages

   # Download packages based on requirements.txt
   python3.11 -m pip download -r requirements.txt -d ./packages


⑤ Building the Execution Environment Container Image
----------------------------------------------------

Checking the Prerequisites
^^^^^^^^^^^^^^^^^^^^^^^^^^

| To build the container image in the online environment, confirm that podman or docker can be run.

.. code-block:: bash
   :caption: Command

   # Check that podman is installed
   podman --version

   # Or check that docker is installed
   # docker --version

.. note::
   | Run the following installation commands only if it is not installed in the online environment.

.. code-block:: bash
   :caption: Run only if not installed

   # For podman:
   sudo dnf install -y podman --allowerasing
   
   # For docker:
   sudo dnf install -y docker
   sudo systemctl start docker
   sudo systemctl enable docker

Downloading the Base Image
^^^^^^^^^^^^^^^^^^^^^^^^^^

| Download the container image that serves as the base of the execution environment.

.. code-block:: bash
   :caption: Command

   # Pull the ubi9/ubi-init image
   podman pull registry.access.redhat.com/ubi9/ubi-init

Creating Build Configuration Files
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Create the configuration files required for building with ansible-builder.

.. code-block:: bash
   :caption: Command

   # Create the build directory
   mkdir -p build
   cd build

   # Create the certificate directory
   mkdir -p files/certs

   # Copy the certificate
   cp /usr/share/pki/ca-trust-source/anchors/ZscalerRootCertificate.cer files/certs/ZscalerRootCertificate.cer

.. note::
   | If you use a proxy environment or a corporate CA certificate, place the certificate.

1. Create execution-environment.j2

.. code-block:: bash
   :caption: Command

   vi execution-environment.j2

.. code-block:: yaml
   :caption: Example contents of execution-environment.j2

   version: 3
   
   build_arg_defaults:
     ANSIBLE_GALAXY_CLI_COLLECTION_OPTS: '--ignore-certs'
   
   images:
     base_image:
       name: "registry.access.redhat.com/ubi9/ubi-init:latest"
   
   dependencies:
     ansible_core:
       package_pip: "ansible_core"
     ansible_runner:
       package_pip: "ansible_runner"
     system: "builder.txt"
     python: "requirements.txt"
     galaxy: "galaxy_collection_requirements.yml"
     python_interpreter:
       package_system: "python311"
       python_path: "/usr/bin/python3.11"
   
   # --- Offline artifacts ---
   # If additional tools such as AWS CLI are required, uncomment the following
   #additional_build_files:
   #  - src: awscli-exe-linux-x86_64.zip
   #    dest: files
   
   additional_build_steps:
     prepend_base: |
       RUN yum -y remove python3-requests || microdnf remove -y python3-requests || true
     append_base:
       - RUN /usr/bin/python3.11 -m pip install --upgrade pip
       - RUN /usr/bin/python3.11 -m pip install bindep pyyaml packaging
       - RUN $PYCMD -m pip install --no-cache-dir 'dumb-init==1.2.5'
       - RUN update-crypto-policies --set DEFAULT:SHA1
   
       # AWS CLI v2 (offline) - Uncomment only if required
       #- ADD _build/files/awscli-exe-linux-x86_64.zip /tmp/awscliv2.zip
       #- RUN dnf -y install unzip && dnf clean all
       #- RUN unzip /tmp/awscliv2.zip -d /tmp         && /tmp/aws/install         && rm -rf /tmp/aws /tmp/awscliv2.zip
       #- RUN aws --version
   
   options:
     package_manager_path: "/usr/bin/dnf"
     user: root

.. note::
   | If the AWS CLI is required, uncomment the commented sections above and download it with the following command.
   
   .. code-block:: bash
   
      # Download the AWS CLI
      curl -O https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip

2. Create builder.txt

.. code-block:: bash
   :caption: Command

   vi builder.txt

.. code-block:: text
   :caption: Example contents of builder.txt

   openssh-clients
   sshpass
   expect
   git


3. Copy the requirements.txt created in step ④ to the build directory

.. code-block:: bash
   :caption: Command

   cp ~/offline_install_packages/requirements.txt .

4. Create galaxy_collection_requirements.yml

.. code-block:: bash
   :caption: Command

   vi galaxy_collection_requirements.yml

.. code-block:: yaml
   :caption: Example contents of galaxy_collection_requirements.yml

   collections:
     - amazon.aws
     - community.aws
     - azure.azcollection
     - vmware.vmware
     - cisco.ios
     - f5networks.f5_bigip
     - community.general
     - oracle.oci
     - google.cloud

.. note::
   | Adjust the contents of the above file according to your environment.

Installing ansible-builder
^^^^^^^^^^^^^^^^^^^^^^^^^^

| Install ansible-builder.

.. code-block:: bash
   :caption: Command

   # Install ansible-builder
   python3.11 -m pip install ansible-builder==3.1.0

Building the Container Image
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Build the execution environment container image.

.. code-block:: bash
   :caption: Command

   # Build the image
   ansible-builder build -t <image name> -f execution-environment.j2

   # Confirm that the build is complete
   podman images | grep <image name>

.. note::
   | The image name specified with the ``-t`` option can be any name (for example, ``ansible_execution_agent``).
   | The built image is exported in the next step and loaded in the offline environment.
   | For the settings on the ITA side, see :ref:`here <ansible_execution_agent_offline_image_name>`.

Exporting the Container Image
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Export the built image in tar format.

.. code-block:: bash
   :caption: Command

   # Export the image to a tar.gz file
   podman save -o images.tar.gz localhost/<image name>:latest

   # Copy to the offline_install_packages directory
   cp -p images.tar.gz ../

   # Return to the original directory
   cd ~/offline_install_packages

Creating an Archive of the Materials
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Combine all the collected materials into a single archive file.

.. code-block:: bash
   :caption: Command

   # Move to the parent directory
   cd ~

   # Compress the materials into tar.gz
   tar cvfz offline_install_packages.tar.gz offline_install_packages

   # Check the size of the archive file
   ls -lh offline_install_packages.tar.gz


Transferring the Materials
==========================
| Transfer the offline_install_packages.tar.gz created in the online environment to the offline environment by FTP, SCP, SFTP, storage media, or the like.
| The recommended destination is the home directory of the working user in the offline environment (example: /home/almalinux/).

.. note::
   | The archive contains the following materials:
   
   - RPM packages such as Python 3.11 and gcc
   - Python packages for root and for the user
   - docker-compose binary
   - Exastro source code
   - Execution environment container image


Work in the Offline Environment (Environment without Internet Access)
=====================================================================

| After completing the work in the online environment, perform the following steps in the offline environment.


⑥ Preparing the Environment (Disabling SELinux, Creating Users, etc.)
---------------------------------------------------------------------

.. note::
   | The following steps are an example executed with the user name almalinux and the home directory /home/almalinux.
   | Read them as appropriate for your actual environment.
   | 
   | Unless otherwise specified, run the commands as the original user (such as almalinux).
   | Where "(run as exastro_user)" is stated, run the commands as the agent execution user (exastro_user) created in step ⑥.

Extracting the Materials
^^^^^^^^^^^^^^^^^^^^^^^^

| Extract the materials transferred from the online environment.

.. code-block:: bash
   :caption: Command

   # Extract the materials
   tar xvfz offline_install_packages.tar.gz
   
   cd offline_install_packages


Configuring the Firewall (Optional)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Configure the firewall as necessary. The following is an example of disabling it.

.. code-block:: bash
   :caption: Command

   # Check the firewall status
   systemctl status firewalld

   # Stop firewalld
   sudo systemctl stop firewalld

   # Disable firewalld (disable automatic startup)
   sudo systemctl disable firewalld



Disabling SELinux
^^^^^^^^^^^^^^^^^

| Disable SELinux.

.. code-block:: bash
   :caption: Command

   # Check the current status
   getenforce

   # If SELinux is Enforcing, temporarily change it to Permissive
   sudo setenforce 0

   # Check again (confirm that it is Permissive)
   getenforce

   # Disable permanently (edit the configuration file)
   sudo sed -i 's/SELINUX=enforcing/SELINUX=disabled/' /etc/selinux/config

   # Reboot to apply the settings
   sudo reboot

.. important::
   | After rebooting, log in again and continue the work.

Creating the Agent Execution User
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Create the group and user for running the agent.

.. code-block:: bash
   :caption: Command

   # Create the group (GID: 6000)
   sudo groupadd -g 6000 exastro_user

   # Create the user (UID: 6000)
   sudo useradd -g 6000 -u 6000 exastro_user


sudoers Configuration
^^^^^^^^^^^^^^^^^^^^^

| Grant sudo privileges to exastro_user.

.. code-block:: bash
   :caption: Command

   # Create the sudoers configuration file
   sudo bash -c 'echo "exastro_user ALL = (root) NOPASSWD: ALL" > /etc/sudoers.d/exastro_user'

   # Check the permissions
   sudo cat /etc/sudoers.d/exastro_user


⑦ Installing RPM Packages
-------------------------

Installing Python 3.11
^^^^^^^^^^^^^^^^^^^^^^

| Install Python 3.11 and its dependent packages.

.. code-block:: bash
   :caption: Command

   # Move to the python311-rpms directory
   cd ~/offline_install_packages/python311-rpms

   # Install the RPM packages
   sudo yum localinstall *.rpm -y

   # Verify the installation
   python3.11 --version
   python3.11 -m pip --version

   # Return to the original directory
   cd ~/offline_install_packages


Installing createrepo
^^^^^^^^^^^^^^^^^^^^^

| Install createrepo for creating a local repository.

.. code-block:: bash
   :caption: Command

   # Move to the createrepo directory
   cd ~/offline_install_packages/createrepo

   # Install drpm first
   sudo rpm -ivh drpm-0.4.1-3.el8.x86_64.rpm

   # Install createrepo
   sudo rpm -Uvh createrepo*.rpm

   # Return to the original directory
   cd ~/offline_install_packages


Installing gcc-Related Packages
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Install the gcc packages downloaded in step ①.

.. code-block:: bash
   :caption: Command

   # Create the local repository configuration file
   sudo tee /etc/yum.repos.d/local.repo > /dev/null <<EOF
   [local]
   name=Local RPMs
   baseurl=file:///home/almalinux/offline_install_packages/gcc-packages
   enabled=1
   gpgcheck=0
   EOF

   # Move to the gcc-packages directory
   cd ~/offline_install_packages/gcc-packages

   # Create the repository metadata
   sudo createrepo .

   # Clear and rebuild the yum cache
   sudo yum clean all
   sudo yum makecache

   # Install gcc and its dependent packages
   sudo dnf install -y gcc glibc-devel kernel-headers --disablerepo='*' --enablerepo=local

   # Delete the repository configuration file
   sudo rm -rf /etc/yum.repos.d/local.repo
   dnf clean all

   # Return to the original directory
   cd ~/offline_install_packages


Installing the Language Pack
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Install the English language pack.

.. code-block:: bash
   :caption: Command

   # Move to the langpacks-en-packages directory
   cd ~/offline_install_packages/langpacks-en-packages

   # Install the language pack
   sudo rpm -ivh *

   # Return to the original directory
   cd ~/offline_install_packages


Installing podman
^^^^^^^^^^^^^^^^^

| Install podman and its dependent packages.

.. note::
   | If it is already installed (the version is displayed with ``podman --version``), skip this step.

.. code-block:: bash
   :caption: Command

   # Check whether it is already installed
   podman --version

   # Run the following only if not installed
   # Move to the podman_rpms directory
   cd ~/offline_install_packages/podman_rpms

   # Install podman
   sudo yum localinstall *.rpm -y

   # Verify the installation
   podman --version

   # Return to the original directory
   cd ~/offline_install_packages


Starting the User Session
^^^^^^^^^^^^^^^^^^^^^^^^^

| Start the systemd user session of exastro_user.

.. code-block:: bash
   :caption: Command

   # Start the user session
   sudo systemctl start user@6000


⑧ Installing Python Packages
----------------------------

Installing Python Packages for root
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Install the Python packages used with root privileges.

.. code-block:: bash
   :caption: Command

   # Move to the pip_packages_root directory
   cd ~/offline_install_packages/pip_packages_root

   # Install keyrings.alt
   sudo python3.11 -m pip install *.whl

   # Verify the installation
   python3.11 -c "import keyrings.alt; print('OK')"

   # Return to the original directory
   cd ~/offline_install_packages


Setting the Password of exastro_user
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Set the password of exastro_user.

.. code-block:: bash
   :caption: Command

   # Set the password
   sudo passwd exastro_user

.. note::
   | Enter the password twice as prompted.

Copying the Materials and Switching to exastro_user
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Copy the required materials and switch to exastro_user.

.. code-block:: bash
   :caption: Command

   # Copy the materials from the original user
   sudo cp -rp ~/offline_install_packages/pip_packages_user /home/exastro_user/.
   sudo cp -rp ~/offline_install_packages/packages /home/exastro_user/.
   sudo chown -R exastro_user:exastro_user /home/exastro_user/pip_packages_user
   sudo chown -R exastro_user:exastro_user /home/exastro_user/packages

   # Grant execute permission to the home directory of the original user
   sudo chmod o+x /home/almalinux

   # Grant read permission to offline_install_packages
   sudo chmod -R o+rX /home/almalinux/offline_install_packages

   # Switch to exastro_user
   su - exastro_user


Installing Python Packages for the Regular User
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Install the Python packages as exastro_user.

.. code-block:: bash
   :caption: Command (run as exastro_user)

   # Move to the pip_packages_user directory
   cd ~/pip_packages_user

   # Upgrade pip
   pip3 install pip-*.whl --upgrade

   # Install the remaining packages
   python3.11 -m pip install *.whl --user --no-cache-dir


Installing and Configuring poetry
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Install and configure poetry.

.. code-block:: bash
   :caption: Command (run as exastro_user)

   # Install poetry and its dependent packages
   python3.11 -m pip install \
     poetry-1.6.0-py3-none-any.whl \
     poetry_core-1.7.0-py3-none-any.whl \
     poetry_plugin_export-1.6.0-py3-none-any.whl \
     --user --no-cache-dir

   # Configure poetry
   poetry config virtualenvs.in-project true
   poetry config virtualenvs.create true


⑨ Installing Various Packages
-----------------------------

| Place the docker-compose binary.

.. code-block:: bash
   :caption: Command (run after returning to the original user)

   # Exit from exastro_user
   exit

   # Place docker-compose
   sudo cp -p ~/offline_install_packages/docker-compose /usr/local/bin/
   sudo chown root:root /usr/local/bin/docker-compose
   sudo chmod a+x /usr/local/bin/docker-compose

   # Verify the installation
   docker-compose --version


⑩ Placing the Agent Resources
-----------------------------

Creating the Installation Directory
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Create the directory in which to install the agent.

.. code-block:: bash
   :caption: Command

   # Create the installation directory
   sudo mkdir -p /cmn/apl/exastro
   sudo chmod -R 0777 /cmn/apl


Placing the Exastro Source Code
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Copy the Exastro source code to the installation directory.

.. code-block:: bash
   :caption: Command

   # Copy the source code
   sudo cp -rp ~/offline_install_packages/exastro-it-automation /cmn/apl/exastro/.
   sudo chown -R exastro_user:exastro_user /cmn/apl/exastro/exastro-it-automation

   # Copy the container image
   sudo cp -rp ~/offline_install_packages/images.tar.gz /cmn/apl/exastro/.
   sudo chown -R exastro_user:exastro_user /cmn/apl/exastro/images.tar.gz


Building the Agent Directory
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Build the directory structure for the agent.

.. code-block:: bash
   :caption: Command

   # Move to the working directory
   cd /cmn/apl/exastro

   # Create the directories
   mkdir -p ita_ag_ansible_execution/common_libs

   # Copy the required files
   cp -rfa exastro-it-automation/ita_root/ita_ag_ansible_execution/* ita_ag_ansible_execution/
   cp -rfa exastro-it-automation/ita_root/messages ita_ag_ansible_execution/
   cp -rfa exastro-it-automation/ita_root/agent/ ita_ag_ansible_execution/
   cp -rfa exastro-it-automation/ita_root/common_libs/common ita_ag_ansible_execution/common_libs/
   cp -rfa exastro-it-automation/ita_root/common_libs/ag ita_ag_ansible_execution/common_libs/
   cp -rfa exastro-it-automation/ita_root/common_libs/ansible_driver ita_ag_ansible_execution/common_libs/
   cp -rfa exastro-it-automation/ita_root/common_libs/ansible_execution ita_ag_ansible_execution/common_libs/

   # Grant execute permission
   sudo chmod 0755 ita_ag_ansible_execution/agent/agent_init.py
   sudo chmod 0755 ita_ag_ansible_execution/agent/agent_child_init.py
   sudo chmod 0755 ita_ag_ansible_execution


Placing requirements.txt and packages
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Place the dependent package information.

.. code-block:: bash
   :caption: Command

   # Copy requirements.txt
   sudo cp -rp /home/almalinux/offline_install_packages/requirements.txt \
     /cmn/apl/exastro/ita_ag_ansible_execution/.

   # Copy pyproject.toml
   sudo cp -rp /home/almalinux/offline_install_packages/exastro-it-automation/ita_root/ita_ag_ansible_execution/pyproject.toml \
     /cmn/apl/exastro/ita_ag_ansible_execution/.

   # Copy poetry.lock
   sudo cp -rp /home/almalinux/offline_install_packages/exastro-it-automation/ita_root/ita_ag_ansible_execution/poetry.lock \
     /cmn/apl/exastro/ita_ag_ansible_execution/.

   # Change the owner
   sudo chown -R exastro_user:exastro_user /cmn/apl/exastro/ita_ag_ansible_execution/requirements.txt
   sudo chown -R exastro_user:exastro_user /cmn/apl/exastro/ita_ag_ansible_execution/pyproject.toml
   sudo chown -R exastro_user:exastro_user /cmn/apl/exastro/ita_ag_ansible_execution/poetry.lock

   # Copy packages
   sudo cp -rp /home/almalinux/offline_install_packages/packages /cmn/apl/exastro/ita_ag_ansible_execution/.
   sudo chown -R exastro_user:exastro_user /cmn/apl/exastro/ita_ag_ansible_execution/packages


⑪ Loading the Container Image
-----------------------------

Switching to exastro_user and Setting Environment Variables
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Switch to exastro_user and set the required environment variables.

.. code-block:: bash
   :caption: Command

   # Switch to exastro_user
   sudo su - exastro_user

   # Set XDG_RUNTIME_DIR
   export XDG_RUNTIME_DIR=/run/user/6000
   echo "export XDG_RUNTIME_DIR=${XDG_RUNTIME_DIR}" >> ${HOME}/.bashrc

   # Set BUILDAH_ISOLATION
   echo "export BUILDAH_ISOLATION=chroot" >> ${HOME}/.bashrc

Starting and Configuring podman.socket
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Start and configure the podman socket.

.. code-block:: bash
   :caption: Command (run as exastro_user)

   # Create the systemd user session directory
   mkdir -p ~/.config/systemd/user

   # Enable and start podman.socket
   systemctl --user enable --now podman.socket

   # Check the status
   systemctl --user status podman.socket --no-pager

   # Change the owner of the socket
   podman unshare chown 6000:6000 /run/user/6000/podman/podman.sock

   # Set DOCKER_HOST
   export DOCKER_HOST=unix:///run/user/6000/podman/podman.sock
   echo "export DOCKER_HOST=${DOCKER_HOST}" >> ${HOME}/.bashrc

   # Set the docker-compose alias
   echo "alias docker-compose='podman unshare docker-compose'" >> ${HOME}/.bashrc


Loading the Container Image
^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Load the built container image into podman.

.. code-block:: bash
   :caption: Command (run as exastro_user)

   # Load the image
   cd /cmn/apl/exastro
   podman load -i images.tar.gz

   # Check the image
   podman images

.. _ansible_execution_agent_offline_image_name:

.. note:: 
   **Setting the Image Name in ITA**

   Set the loaded image name in the "Image" column of the "Input > Execution Environment Parameter Definition" screen of ITA.

   **Example:**

   If the image name was set to ``ansible_execution_agent`` at build time, it is displayed as follows with the ``podman images`` command.

   .. code-block:: bash

      podman images
      REPOSITORY                         TAG         ...
      localhost/ansible_execution_agent  latest      ...

   Set it in ITA in the following format.

   ``localhost/ansible_execution_agent:latest``

Building the Poetry Virtual Environment
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Build a virtual environment with poetry and install the dependent packages.

.. code-block:: bash
   :caption: Command (run as exastro_user)

   # Move to the agent directory
   cd /cmn/apl/exastro/ita_ag_ansible_execution

   # Build the environment with poetry
   poetry install --no-root --no-interaction

   # Activate the virtual environment
   source .venv/bin/activate

   # Install from the offline packages
   pip install --no-index --find-links=./packages -r requirements.txt


⑫ Configuring and Starting the Agent Service
--------------------------------------------

Setting the Service Identifier and Creating the Storage Directory
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Set a unique identifier for the service and create the directory for storing agent data.

.. code-block:: bash
   :caption: Command (run as exastro_user)

   # Temporarily exit from exastro_user
   exit

   # Set the service identifier in an environment variable (any string)
   export SERVICE_ID=<organization name>_<workspace name>

   # Create the storage directory
   sudo mkdir -m 755 -p /cmn/apl/exastro/${SERVICE_ID}/storage

   # Change the owner
   sudo chown -R exastro_user:exastro_user /cmn/apl/exastro/${SERVICE_ID}

   # Switch to exastro_user again
   sudo su - exastro_user

   # Set the environment variable again
   export SERVICE_ID=<organization name>_<workspace name>


Creating the .env File
^^^^^^^^^^^^^^^^^^^^^^

| Create the agent configuration file (.env).

.. code-block:: bash
   :caption: Command (run as exastro_user)

   vi /cmn/apl/exastro/${SERVICE_ID}/.env

.. code-block:: bash
   :caption: Example contents of the .env file

   IS_NON_CONTAINER_LOG=1
   LOG_LEVEL=INFO
   #LOGGING_MAX_SIZE=10485760
   #LOGGING_MAX_FILE=30
   LANGUAGE=ja
   TZ=Asia/Tokyo
   PYTHON_CMD=/cmn/apl/exastro/ita_ag_ansible_execution/.venv/bin/python
   PYTHONPATH=/cmn/apl/exastro/ita_ag_ansible_execution/
   APP_PATH=/cmn/apl/exastro/ita_ag_ansible_execution
   STORAGEPATH=/cmn/apl/exastro/<service ID>/storage
   LOGPATH=/cmn/apl/exastro/<service ID>/log
   EXASTRO_ORGANIZATION_ID=<your_organization_id>
   EXASTRO_WORKSPACE_ID=<your_workspace_id>
   EXASTRO_URL=<your_exastro_url>
   EXASTRO_REFRESH_TOKEN=<your_refresh_token>
   EXECUTION_ENVIRONMENT_NAMES=
   AGENT_NAME=ita-ag-ansible-execution-<service ID>
   USER_ID=<service ID>
   ITERATION=10
   EXECUTE_INTERVAL=5
   EXECUTION_LIMIT=5
   MOVEMENT_LIMIT=1
   AGENT_SSL_VERIFY_ENABLED=FALSE

.. _ansible_execution_agent_parameter_list_offline:

.. include:: ../../../include/ansible_execution_agent_parameter_list.rst

| ※The statement "entered in the interactive prompt" in the Default value column applies to online installation. In this procedure, the .env file is edited directly.

.. note::
   | The refresh token can be obtained from the management screen of Exastro IT Automation.
   | For details, see the :doc:`service account user management function<../../../manuals/organization_management/service_account_users>`.


.. tip::
   | For details of the parameters, see :ref:`ansible_execution_user_recommendation_detail`.
   | For how to change and apply the parameters, see :ref:`ansible_execution_parameter_change`.
   | For the impact of MOVEMENT_LIMIT and EXECUTION_LIMIT, see :ref:`ansible_execution_limits_impact`.


Creating the systemd Service File
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Create the systemd service file.

.. code-block:: bash
   :caption: Command (run as exastro_user)

   vi /cmn/apl/exastro/${SERVICE_ID}/ita-ag-ansible-execution-${SERVICE_ID}.service

.. code-block:: ini
   :caption: Example contents of the service file

   [Unit]
   Description=Ansible Execution agent for Exastro IT Automation (<service ID>)

   [Service]
   WorkingDirectory=/cmn/apl/exastro/ita_ag_ansible_execution/
   ExecStart=/cmn/apl/exastro/ita_ag_ansible_execution/agent/entrypoint.sh /cmn/apl/exastro/<service ID>/.env /cmn/apl/exastro/ita_ag_ansible_execution/ /cmn/apl/exastro/<service ID>/storage "/home/exastro_user/.local/bin/poetry run python3"
   ExecReload=/bin/kill -HUP $MAINPID
   ExecStop=/bin/kill $MAINPID
   Restart=always

   [Install]
   WantedBy=default.target


Placing the Service File
^^^^^^^^^^^^^^^^^^^^^^^^

| Place the service file in the systemd user directory.

.. code-block:: bash
   :caption: Command (run as exastro_user)

   # Create the systemd user directory
   mkdir -p ~/.config/systemd/user

   # Copy the service file
   cp -p /cmn/apl/exastro/${SERVICE_ID}/ita-ag-ansible-execution-${SERVICE_ID}.service \
     ~/.config/systemd/user/


Registering and Starting the Service
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Register and start the agent service.

.. code-block:: bash
   :caption: Command (run as exastro_user)

   # Reload the systemd configuration
   systemctl --user daemon-reload

.. note::
   | If the ``Failed to connect to bus`` error is displayed, run the following:
   
   .. code-block:: bash
   
      # Run in another terminal
      sudo systemctl start user@6000

.. code-block:: bash
   :caption: Command (run as exastro_user)

   # Enable the service
   systemctl --user enable ita-ag-ansible-execution-${SERVICE_ID}

   # Start the service
   systemctl --user start ita-ag-ansible-execution-${SERVICE_ID}

   # Check the status
   systemctl --user status ita-ag-ansible-execution-${SERVICE_ID}


Configuring Service Persistence
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Configure the service to start automatically even after the system is rebooted.

.. code-block:: bash
   :caption: Command

   # Exit from exastro_user
   exit

   # Configure loginctl enable-linger
   sudo loginctl enable-linger exastro_user

   # Check the settings
   ls -l /var/lib/systemd/linger

.. tip::
   | For how to check the status of the service, see :ref:`ansible_execution_agent_service_cmd`.
   | For how to check the service logs, see :ref:`ansible_execution_agent_service_log`.

