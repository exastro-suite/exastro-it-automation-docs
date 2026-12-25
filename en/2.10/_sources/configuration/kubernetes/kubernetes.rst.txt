=====================
Kubernetes cluster
=====================

Introduction
============

| This document explains the system requirements for the Kubernetes cluster, which is the deployment destination of Exastro IT Automation, and how to build it.


System requirements
===================

Kubernetes cluster
------------------

| The minimum required resources and versions for the Kubernetes cluster environment are as follows.

..  include:: ../../include/kubernetes_hardware_requirement.rst

.. warning::
  | The required resources are values for the core functions of Exastro IT Automation. If external tools such as Keycloak or MariaDB are deployed on the same cluster, additional resources are required for them.
  | A separate storage area such as NFS that can be connected with ReadWriteMany must be prepared for persisting databases and files.
  | The storage size does not include the input/output data files used by Exastro IT Automation, so the capacity must be estimated according to usage.

Communication requirements
--------------------------

- | The client must be able to access the container environment of the deployment destination.
- | Two communication ports are used: one for Platform administrators and one for general users.
- | The container environment must be able to connect to Docker Hub to obtain container images.

External components
-------------------

- | MariaDB or MySQL server
- | A GitLab repository and the ability to issue accounts

..  include:: ../../include/kubernetes_tested_component_version.rst

.. warning::
  | If the GitLab environment is built on the same cluster, additional resources that meet the minimum requirements corresponding to the GitLab system requirements must be prepared.
  | If the Database environment is built on the same cluster, the minimum requirements corresponding to the system requirements of the Database to be used must be defined.


Building the Kubernetes cluster
===============================

| This section explains how to build the Kubernetes cluster, which is the deployment destination of the Exastro system, using Kubespray.
| This procedure is based on the steps on the official website. It may differ from the actual steps due to Kubernetes version upgrades, etc.
| Official site: https://kubernetes.io/ja/docs/setup/production-environment/tools/kubespray/

Prerequisites
-------------

- An Ansible execution environment that can use Kubespray.
- An environment where the Kubernetes cluster is to be built (this guide uses the following OS: :kbd:`Red Hat Enterprise Linux 8`).


Preparing the Ansible environment
---------------------------------

Install tools
~~~~~~~~~~~~~~~~~~~~

| Install the following tools to the Kubespray execution environment.

#. | Change to root user

   .. code-block:: bash
      :caption: Command

      sudo su -

#. | Install Python3.9

   .. code-block:: bash
      :caption: Command

      yum -y install python39

#. | Install pip3.9

   .. code-block:: bash
      :caption: Command

      pip3.9 install ruamel-yaml

#. | Install git

   .. code-block:: bash
      :caption: Command

      yum -y install git

.. note::
   | The steps can be skipped if the different softwares are already installed.

Configure HOST
~~~~~~~~~~~~~~

| Next, we will register the destination inforamtion to the HOSTS.
| ※In this guide, we will use 3 Kubernetes clusters.

.. code-block:: bash
   :caption: Command

   vi /etc/hosts

.. code-block:: text
   :name: /etc/hosts
   :caption: hosts

   # Add Kubernetes cluster information
   192.168.1.1 ha-conf-k8s-01.cluster.local ha-conf-k8s-01
   192.168.1.2 ha-conf-k8s-02.cluster.local ha-conf-k8s-02
   192.168.1.3 ha-conf-k8s-03.cluster.local ha-conf-k8s-03

.. note::
   | Chabnge the Cluster names and IP addresses accordingly.

Create SSH key
~~~~~~~~~~~~~~

.. code-block:: bash
   :caption: Command

   ssh-keygen -t rsa


| Deploy the SSH key ( :file:`/root/.ssh/id_rsa.pub` ) in the cluster.


Install Kubespray
~~~~~~~~~~~~~~~~~~~~~

| Install Kubespray using :kbd:`git clone`.

.. code-block:: bash
   :caption: Command

   git clone https://github.com/kubernetes-sigs/kubespray.git -b release-2.23

   cd kubespray/

   pip3.9 install -r requirements.txt

If it outputs :kbd:`Successfully installed`, :kbd:`Kubespray` has been installed successfully.


Kubernetes cluster preparation
----------------------------------

| Follow the following steps for all the Kubernetes cluster environments.

Activating IPv4 forwarding
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#. | Change to Root user

   .. code-block:: bash
      :caption: Command

      sudo su -

#. | Rewrite :file:`/etc/sysctl.conf`

   | Add the following line; net.ipv4.ip_forward=1

   .. code-block:: bash
      :caption: Command

      vi /etc/sysctl.conf

   .. code-block:: diff
      :name: /etc/sysctl.conf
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
      +net.ipv4.ip_forward=1

#. | Install/Deactivate firewall

   .. code-block:: bash
      :caption: Command

      dnf install firewalld

      disable firewalld

      stop firewalld

      status firewalld

#. | Deactivate SELinux

   | Confirm current status

   .. code-block:: bash
      :caption: Command

      getenforce

   | The next step can be skipped if it says "Disabled".

   | Configure the SELINUX=disabled option

   .. code-block:: bash
      :caption: Command

      vi /etc/selinux/config

   .. code-block:: diff
      :caption: sysctl.conf

      # This file controls the state of SELinux on the system.
      # SELINUX= can take one of these three values:
      #       enforcing - SELinux security policy is enforced.
      #       permissive - SELinux prints warnings instead of enforcing.
      #       disabled - No SELinux policy is loaded.
      +SELINUX=disabled
      # SELINUXTYPE= can take one of these two values:
      #       targeted - Targeted processes are protected,
      #       mls - Multi Level Security protection.
      SELINUXTYPE=targeted

   | Reboot the system after finishing configuring the settings.

   .. code-block:: bash
      :caption: Command

      reboot

   | Check that it says "Disabled".

   .. code-block:: bash
      :caption: Command

      getenforce

Install Kubernetes
----------------------

| In the Ansible execution environment, follow the following steps  to install Kubernetes to the Kubernetes cluster environments.

Create hosts.yml
~~~~~~~~~~~~~~~~

| The Kubernetes clusters are created based on the contents of the :file:`hosts.yml` file.
| First, follow the steps below to create the :file:`hosts.yml` file.

#. | Change to Root user

   .. code-block:: bash
      :caption: Command

      sudo su -

#. | Change the directory to the :kbd:`git cloned` Kubespray folder.

   .. code-block:: bash
      :caption: Command

      cd kubespray/

#. | Copy the sample inventory file.

   .. code-block:: bash
      :caption: Command

      cp -rfp inventory/sample inventory/k8s_cluster

#. | Configure the IP variable for the Kubernetes clusters

   .. code-block:: bash
      :caption: Command

      declare -a IPS=(192.168.1.1 192.168.1.2 192.168.1.3)

#. Create :file:`hosts.yml`

   .. code-block:: bash
      :caption: Command

      CONFIG_FILE=inventory/k8s_cluster/hosts.yml python3.9 contrib/inventory_builder/inventory.py ${IPS[@]}

#. Confirm :file:`hosts.yml`

   .. code-block:: bash
      :caption: Command

      cat inventory/k8s_cluster/hosts.yml

Edit the hosts.yml file
~~~~~~~~~~~~~~~~~~~~~~~
| Replace the contents of the :file:`hosts.yml` with the information that will create the Kubernetes clusters.
| In this guide, we will configure the Kubernetes clustesr to work as Controle planes and work nodes.

.. literalinclude:: literal_includes/hosts.yml
   :caption: hosts.yml
   :language: yaml
   :linenos:

Configure proxy
~~~~~~~~~~~~~~~
| If the user needs to use a proxy, they must edit the file below.

- :file:`inventory/k8s_cluster/group_vars/all/all.yml`

Installing Kubernetes
~~~~~~~~~~~~~~~~~~~~~

| Execute Kubesparay and install Kubernetes to the Kubernetes cluster environments.

.. code-block:: bash
   :caption: Command

   ansible-playbook -i inventory/k8s_cluster/hosts.yml --become --become-user=root cluster.yml --private-key=~/.ssh/id_rsa -e "download_retries=10" | tee ~/kubespray_$(date +%Y%m%d%H%M).log

| This step may take 20-30 minutes depending on the environment and the number of clusters.

Confirm Kubernetes environment
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
| After the previous step has finished, connect to the created Kubernetes cluster environment and run the following command to check the control planes and worker nodes.

.. code-block:: bash
   :caption: Command

   kubectl get nodes

| If the results displays something similar to the example below, you are finished.

.. code-block:: bash
   :caption: Results

   NAME             STATUS   ROLES           AGE     VERSION
   v2ha-k8s-node1   Ready    control-plane   8m48s   v1.27.7
   v2ha-k8s-node2   Ready    control-plane   7m28s   v1.27.7
   v2ha-k8s-node3   Ready    control-plane   7m17s   v1.27.7
