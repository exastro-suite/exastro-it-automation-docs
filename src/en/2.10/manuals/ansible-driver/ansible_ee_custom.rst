=============================================
Customizing the Ansible Execution Environment
=============================================

Introduction
============
| This document explains how to customize the Ansible execution environment used by ITA.

Overview of Ansible Execution Environment Customization
=======================================================
| With Ansible-Core, you can customize the Ansible execution environment by inserting a customization step into the build performed during Ansible work (docker-compose version only), or by using a customized image during Ansible work.
| With Ansible Execution Agent and Ansible Automation Platform, you can customize the Ansible execution environment by using ansible-builder.

| This document mainly describes the following patterns.

- | Customization examples with Ansible-Core

  - | Example of adding a customization step to the build performed during Ansible work (docker-compose version only)

    - | Example using a collection
    - | Example using a self-made module

  - | Example of using a customized image during Ansible work

- | Customization examples with Ansible Execution Agent and Ansible Automation Platform

  - | Example using a collection (free base image)
  - | Example using a collection (paid base image)
  - | Example using a self-made module



Customization Examples with Ansible-Core
========================================

Example of Adding a Customization Step to the Build Performed During Ansible Work
---------------------------------------------------------------------------------

| Because this procedure adds a customization step to the build performed during Ansible work, it applies to the "docker-compose version only".


Check the existing environment variables
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Check the existing environment variables.
| Check the values of "``ANSIBLE_AGENT_IMAGE``", "``ANSIBLE_AGENT_IMAGE_TAG``", "``ANSIBLE_AGENT_BASE_IMAGE``" and "``ANSIBLE_AGENT_BASE_IMAGE_TAG``" in ":file:`~/exastro-docker-compose/.env`".

.. code-block:: console
   :caption: Command (check environment variables)

   [user01@ita-sv ~]$ cat ~/exastro-docker-compose/.env | grep ANSIBLE
   ANSIBLE_AGENT_IMAGE=exastro-ansible-agent-custom
   ANSIBLE_AGENT_IMAGE_TAG=devel
   # ANSIBLE_AGENT_BASE_IMAGE=exastro/exastro-it-automation-by-ansible-agent
   # ANSIBLE_AGENT_BASE_IMAGE_TAG=

| If an item is commented out, the following default values are used.

.. code-block:: console

 ANSIBLE_AGENT_IMAGE=my-exastro-ansible-agent
 ANSIBLE_AGENT_IMAGE_TAG=[[ ITA version ]]
 ANSIBLE_AGENT_BASE_IMAGE=exastro/exastro-it-automation-by-ansible-agent
 ANSIBLE_AGENT_BASE_IMAGE_TAG=[[ ITA version ]]




Delete the existing image
^^^^^^^^^^^^^^^^^^^^^^^^^

| If you have already performed Ansible work with Ansible-Core at least once, an image has already been created, so delete it beforehand with ":command:`docker rmi`".


.. code-block:: console
   :caption: Command (delete the existing image)

   [user01@ita-sv ~]$ docker images | grep [[Enter ANSIBLE_AGENT_IMAGE here]]
   [[ANSIBLE_AGENT_IMAGE]]                      [[ANSIBLE_AGENT_IMAGE_TAG]]    18493d96333g   12 hours ago   953MB

   [user01@ita-sv ~]$ docker rmi -f 18493d96333g


Edit the build files
^^^^^^^^^^^^^^^^^^^^

| Ansible-Core normally builds the Ansible execution environment using ":file:`./docker-compose.yml`" and ":file:`./work/Dockerfile`" in ":file:`~/exastro-docker-compose/ita_by_ansible_execute/templates/`".
| Therefore, write the customization steps you want to perform in these two files.


.. warning::
  | Since ITA 2.6.0, the Python installed in the default base image "exastro/exastro-it-automation-by-ansible-agent" has been changed from Python 3.9 to **Python 3.11**.
  | Likewise, pip has been changed from pip3.9 to **pip3.11**.

Example using a collection
~~~~~~~~~~~~~~~~~~~~~~~~~~

| Version 2.6.0 of "exastro/exastro-it-automation-by-ansible-agent" includes the following collections as standard.
| The following procedure is for adding collections other than these, and for installing the libraries required by a collection.

.. code-block:: console
   :caption:  Collections confirmed with :command:`ansible-galaxy collection list`

   # /usr/local/lib/python3.11/site-packages/ansible_collections
   Collection                               Version
   ---------------------------------------- -------
   amazon.aws                               9.5.0  , ansible.netcommon                        7.2.0  , ansible.posix                            1.6.2  , ansible.utils                            5.1.2  , ansible.windows                          2.8.0  , arista.eos                               10.1.1 , awx.awx                                  24.6.1 ,
   azure.azcollection                       3.3.1  , check_point.mgmt                         6.4.0  , chocolatey.chocolatey                    1.5.3  , cisco.aci                                2.11.0 , cisco.asa                                6.1.0  , cisco.dnac                               6.31.3 , cisco.intersight                         2.1.0  ,
   cisco.ios                                9.2.0  , cisco.iosxr                              10.3.1 , cisco.ise                                2.10.0 , cisco.meraki                             2.21.1 , cisco.mso                                2.10.0 , cisco.nxos                               9.4.0  , cisco.ucs                                1.16.0 ,
   cloud.common                             4.1.0  , cloudscale_ch.cloud                      2.4.1  , community.aws                            9.3.0  , community.ciscosmb                       1.0.10 , community.crypto                         2.26.1 , community.digitalocean                   1.27.0 , community.dns                            3.2.4  ,
   community.docker                         4.6.0  , community.general                        10.7.0 , community.grafana                        2.2.0  , community.hashi_vault                    6.2.0  , community.hrobot                         2.3.0  , community.library_inventory_filtering_v1 1.1.1  , community.libvirt                        1.3.1  ,
   community.mongodb                        1.7.9  , community.mysql                          3.13.0 , community.network                        5.1.0  , community.okd                            4.0.1  , community.postgresql                     3.14.1 , community.proxysql                       1.6.0  , community.rabbitmq                       1.4.0  ,
   community.routeros                       3.6.0  , community.sap_libs                       1.4.2  , community.sops                           2.0.5  , community.vmware                         5.6.0  , community.windows                        2.4.0  , community.zabbix                         3.3.0  , containers.podman                        1.16.3 ,
   cyberark.conjur                          1.3.3  , cyberark.pas                             1.0.35 , dellemc.enterprise_sonic                 2.5.1  , dellemc.openmanage                       9.12.0 , dellemc.powerflex                        2.6.0  , dellemc.unity                            2.0.0  , f5networks.f5_modules                    1.35.0 ,
   fortinet.fortimanager                    2.9.1  , fortinet.fortios                         2.4.0  , google.cloud                             1.5.3  , grafana.grafana                          5.7.0  , hetzner.hcloud                           4.3.0  , hitachivantara.vspone_block              3.4.1  , ibm.qradar                               4.0.0  ,
   ibm.spectrum_virtualize                  2.0.0  , ibm.storage_virtualize                   2.7.3  , ieisystem.inmanage                       3.0.0  , infinidat.infinibox                      1.4.5  , infoblox.nios_modules                    1.8.0  , inspur.ispim                             2.2.3  , junipernetworks.junos                    9.1.0  ,
   kaytus.ksmanage                          2.0.0  , kubernetes.core                          5.3.0  , kubevirt.core                            2.2.2  , lowlydba.sqlserver                       2.6.1  , microsoft.ad                             1.9.0  , microsoft.iis                            1.0.2  , netapp.cloudmanager                      21.24.0,
   netapp.ontap                             22.14.0, netapp.storagegrid                       21.14.0, netapp_eseries.santricity                1.4.1  , netbox.netbox                            3.21.0 , ngine_io.cloudstack                      2.5.0  , openstack.cloud                          2.4.1  , ovirt.ovirt                              3.2.0  ,
   purestorage.flasharray                   1.34.1 , purestorage.flashblade                   1.20.0 , sensu.sensu_go                           1.14.0 , splunk.es                                4.0.0  , telekom_mms.icinga_director              2.2.2  , theforeman.foreman                       4.2.0  , vmware.vmware                            1.11.0 ,
   vmware.vmware_rest                       4.7.0  , vultr.cloud                              1.13.0 , vyos.vyos                                5.0.0  , wti.remote                               1.0.10

| Edit ":file:`~/exastro-docker-compose/ita_by_ansible_execute/templates/work/Dockerfile`" as follows.
| For :command:`pip3.11 install`, which is run immediately after :command:`ansible-galaxy collection install`, specify the libraries required by the collection.
| (The libraries required by a collection are often described in the documentation for each collection on `Ansible Galaxy - Collections <https://galaxy.ansible.com/ui/collections/>`_.)

.. code-block:: diff
   :caption: ~/exastro-docker-compose/ita_by_ansible_execute/templates/work/Dockerfile

   ARG ANSIBLE_AGENT_BASE_IMAGE
   ARG ANSIBLE_AGENT_BASE_IMAGE_TAG

   FROM ${ANSIBLE_AGENT_BASE_IMAGE}:${ANSIBLE_AGENT_BASE_IMAGE_TAG}

   + RUN ansible-galaxy collection install [[Enter the name of the collection to install here]] \
   + && pip3.11 install [[Enter the libraries required by the collection here]]

   ## Add module command bellow, if you need to use extend ansible module.

   # Example:
   # RUN ansible-galaxy collection install amazon.aws \
   #  &&  pip3.11 install --upgrade boto3 botocore

| If SSL/TLS inspection is performed by a transparent proxy or similar, a certificate error occurs when running :command:`ansible-galaxy`, so you must add ":command:`--ignore-certs`" to its arguments.
| * Alternatively, you can install a custom CA certificate to perform proper certificate verification.

.. code-block:: diff
   :caption: ~/exastro-docker-compose/ita_by_ansible_execute/templates/work/Dockerfile

   ARG ANSIBLE_AGENT_BASE_IMAGE
   ARG ANSIBLE_AGENT_BASE_IMAGE_TAG

   FROM ${ANSIBLE_AGENT_BASE_IMAGE}:${ANSIBLE_AGENT_BASE_IMAGE_TAG}

   + RUN ansible-galaxy collection install --ignore-certs [[Enter the name of the collection to install here]] \
   + && pip3.11 install [[Enter the libraries required by the collection here]]

   ## Add module command bellow, if you need to use extend ansible module.

   # Example:
   # RUN ansible-galaxy collection install amazon.aws \
   #  &&  pip3.11 install --upgrade boto3 botocore

| After editing the Dockerfile, run Ansible work with Ansible-Core.

| If an error such as the following occurs when running Ansible work, the build has failed.

.. code-block:: text

   Service ita_ansible_agent  Building\nThe command \'/bin/sh -c ansible-galaxy collection install [[Name of the collection to install]]\' returned a non-zero code: 1\n'


Example using a self-made module
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| Place the self-made module you want to use at ":file:`~/exastro-docker-compose/ita_by_ansible_execute/templates/work/my_module.py`".
| Also grant read permission so that the user running Ansible-Core can access it.

.. code-block:: console
   :caption: Command example (grant read permission)

   [user01@ita-sv ~]$ chmod a+r ~/exastro-docker-compose/ita_by_ansible_execute/templates/work/my_module.py
   [user01@ita-sv ~]$ ls -al ~/exastro-docker-compose/ita_by_ansible_execute/templates/work/my_module.py
   -rw-r--r--. 1 user01 user01 1024 Jan 1 00:00 ~/exastro-docker-compose/ita_by_ansible_execute/templates/work/my_module.py


| Edit ":file:`~/exastro-docker-compose/ita_by_ansible_execute/templates/work/Dockerfile`" as follows.

.. code-block:: diff
   :caption: ~/exastro-docker-compose/ita_by_ansible_execute/templates/work/Dockerfile

   ARG ANSIBLE_AGENT_BASE_IMAGE
   ARG ANSIBLE_AGENT_BASE_IMAGE_TAG

   FROM ${ANSIBLE_AGENT_BASE_IMAGE}:${ANSIBLE_AGENT_BASE_IMAGE_TAG}

   + RUN mkdir -p /home/app_user/.ansible/plugins/modules
   + COPY my_module.py /home/app_user/.ansible/plugins/modules/

   ## Add module command bellow, if you need to use extend ansible module.

   # Example:
   # RUN ansible-galaxy collection install amazon.aws \
   #  &&  pip3.11 install --upgrade boto3 botocore

| After editing the Dockerfile, run Ansible work with Ansible-Core.


Example of Using a Customized Image During Ansible Work
-------------------------------------------------------

Export the customized image
^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Export the image on the server where the customized image exists.

| First, check the target image.
| As an example, "exastro-ansible-agent-custom:devel" is used as the target image.

.. code-block:: console
   :caption: Command example (check the target image)

   [user01@ita-sv ~]$ docker images | grep exastro-ansible-agent-custom
   exastro-ansible-agent-custom                      devel    18493d96333g   12 hours ago   953MB

| Note that Kubernetes does not use local images when the tag name is "latest" or "none",
| so if you use the image with Kubernetes, it is recommended to set a tag name other than "latest" and "none" at this point.
| (Reference: https://kubernetes.io/docs/concepts/containers/images/#imagepullpolicy-defaulting)

.. code-block:: console
   :caption: Command example (change the tag name)

   [user01@ita-sv ~]$ docker images | grep exastro-ansible-agent-custom
   exastro-ansible-agent-custom                     <none>    18493d96333g   12 hours ago   953MB

   [user01@ita-sv ~]$ docker tag 18493d96333g exastro-ansible-agent-custom:devel

   [user01@ita-sv ~]$ docker images | grep exastro-ansible-agent-custom
   exastro-ansible-agent-custom                      devel    18493d96333g   12 hours ago   953MB


| Run the following command to export the image.
| In the command, use the image name and tag name, such as "exastro-ansible-agent-custom:devel", instead of an image ID such as "18493d96333g".

.. code-block:: console
   :caption: Command example (export the image)

   [user01@ita-sv ~]$ docker save exastro-ansible-agent-custom:devel | gzip -c > /tmp/custom-docker-image.tar.gz



Import the customized image
^^^^^^^^^^^^^^^^^^^^^^^^^^^

docker-compose version
~~~~~~~~~~~~~~~~~~~~~~

| Transfer :file:`/tmp/custom-docker-image.tar.gz` in advance to the server into which you want to import the image.

| Run the following command to import the image.

.. code-block:: console
   :caption: Command example (import the image)

   [user01@ita-sv-02 ~]$ docker load < /tmp/custom-docker-image.tar.gz


| Then, confirm that the image has been imported correctly.

.. code-block:: console
   :caption: Command example (check the image)

   [user01@ita-sv-02 ~]$ docker images | grep exastro-ansible-agent-custom
   exastro-ansible-agent-custom                      devel    18493d96333g   12 hours ago   953MB


| After confirming the image, set the environment variables so that the target image is used during Ansible work with Ansible-Core.
| Edit the values of "``ANSIBLE_AGENT_IMAGE``" and "``ANSIBLE_AGENT_IMAGE_TAG``" in ":file:`~/exastro-docker-compose/.env`".

.. code-block:: diff
   :caption: /exastro-docker-compose/.env

   ...
   #### Local Repository for the Ansible Agent container
   - # ANSIBLE_AGENT_IMAGE=my-exastro-ansible-agent
   + ANSIBLE_AGENT_IMAGE=exastro-ansible-agent-custom
   #### Tag for the Ansible Agent container local image
   - # ANSIBLE_AGENT_IMAGE_TAG=
   + ANSIBLE_AGENT_IMAGE_TAG=devel
   ...


| After editing the environment variables, run ":file:`~/exastro-docker-compose/setup.sh`" to apply the changes.

.. code-block:: console
   :caption: Command (apply the changes)

   [user01@ita-sv-02 ~]$ cd ~/exastro-docker-compose
   [user01@ita-sv-02 ~]$ sh setup.sh install

   ...
   Regenerate .env file? (y/n) [default: n]: n
   ...
   Deploy Exastro containers now? (y/n) [default: n]: y
   ...



Kubernetes version
~~~~~~~~~~~~~~~~~~

| Transfer :file:`/tmp/custom-docker-image.tar.gz` in advance to all nodes in the cluster.

| Run the following command on all nodes in the cluster to import the image.

.. code-block:: console
   :caption: Command example (import the image)

   [user01@ita-node01 ~]$ ctr images -n k8s.io import /tmp/custom-docker-image.tar.gz


| After importing the image, set the environment variables so that the target image is used during Ansible work with Ansible-Core.
| Edit the values of "``exastro-it-automation.ita-by-ansible-execute.extraEnv.ANSIBLE_AGENT_IMAGE``" and "``exastro-it-automation.ita-by-ansible-execute.extraEnv.ANSIBLE_AGENT_IMAGE_TAG``" in values.yaml.

.. code-block:: diff
   :caption: values.yaml

   exastro-it-automation:
   ...
     ita-by-ansible-execute:
       extraEnv:
         ...
   -     ANSIBLE_AGENT_IMAGE: "docker.io/exastro/exastro-it-automation-by-ansible-agent"
   +     ANSIBLE_AGENT_IMAGE: "exastro-ansible-agent-custom"
   -     ANSIBLE_AGENT_IMAGE_TAG: ""
   +     ANSIBLE_AGENT_IMAGE_TAG: "devel"
   ...

| After editing values.yaml, run ":command:`helm upgrade`" and ":command:`kubectl rollout`" to apply the changes.

.. code-block:: console
   :caption: Command (apply the changes)

   $ helm upgrade exastro exastro/exastro --install --namespace exastro --create-namespace --values values.yaml

   $ kubectl rollout restart deploy/ita-by-ansible-execute -n exastro


Customization Examples with Ansible Execution Agent
===================================================

Example Using a Collection (Free Base Image)
--------------------------------------------


- | In this case, the following customization is applied.

  - | Use "registry.access.redhat.com/ubi9/ubi-init:latest" as the base image
  - | Use "Azure.AzCollection" as the collection


Register the execution environment definition in ITA
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


| Register the execution environment definition template file in :menuselection:`Ansible Common --> Execution environment definition template list`.

.. table::  List of parameters to set in :menuselection:`Ansible Common --> Execution environment definition template list`
   :widths: 150 160 150
   :align: left

   +---------------------------------------------+----------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
   | Item name                                   | Setting value                                                                          | Remarks                                                                                  |
   +=============================================+========================================================================================+==========================================================================================+
   | Template name                               | azure_ee_template                                                                      | This explanation uses "azure_ee_template"; if you change it, \                           |
   |                                             |                                                                                        | read it accordingly.                                                                     |
   +---------------------------------------------+----------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
   | Template file                               | Register the following content.                                                        | The required `ansible_core` version may change in the future.                            |
   |                                             |                                                                                        |                                                                                          |
   |                                             | .. code-block:: yaml+jinja                                                             | As a result, the required `Python` version may change, \                                 |
   |                                             |                                                                                        | and the value of `python_interpreter` may change as well.                                |
   |                                             |                                                                                        |                                                                                          |
   |                                             |   version: 3                                                                           |                                                                                          |
   |                                             |                                                                                        |                                                                                          |
   |                                             |   build_arg_defaults:                                                                  |                                                                                          |
   |                                             |     ANSIBLE_GALAXY_CLI_COLLECTION_OPTS: '--ignore-certs'                               |                                                                                          |
   |                                             |                                                                                        |                                                                                          |
   |                                             |   images:                                                                              |                                                                                          |
   |                                             |     base_image:                                                                        |                                                                                          |
   |                                             |       name: {{ image }}                                                                |                                                                                          |
   |                                             |                                                                                        |                                                                                          |
   |                                             |   dependencies:                                                                        |                                                                                          |
   |                                             |     ansible_core:                                                                      |                                                                                          |
   |                                             |       package_pip: {{ ansible_core }}                                                  |                                                                                          |
   |                                             |     ansible_runner:                                                                    |                                                                                          |
   |                                             |       package_pip: {{ ansible_runner }}                                                |                                                                                          |
   |                                             |     system: {{ bindep_file }}                                                          |                                                                                          |
   |                                             |     python: {{ python_requirements_file }}                                             |                                                                                          |
   |                                             |   {% if galaxy_requirements_file == "" %}                                              |                                                                                          |
   |                                             |   {% else %}                                                                           |                                                                                          |
   |                                             |     galaxy: {{ galaxy_requirements_file }}                                             |                                                                                          |
   |                                             |   {% endif %}                                                                          |                                                                                          |
   |                                             |     python_interpreter:                                                                |                                                                                          |
   |                                             |       package_system: "python3.11"                                                     |                                                                                          |
   |                                             |       python_path: "/usr/bin/python3.11"                                               |                                                                                          |
   |                                             |                                                                                        |                                                                                          |
   |                                             |   additional_build_steps:                                                              |                                                                                          |
   |                                             |     append_base:                                                                       |                                                                                          |
   |                                             |       - RUN /usr/bin/python3.11 -m pip install --upgrade pip                           |                                                                                          |
   |                                             |                                                                                        |                                                                                          |
   |                                             |   options:                                                                             |                                                                                          |
   |                                             |     package_manager_path: {{ package_manager_path }}                                   |                                                                                          |
   |                                             |     user: root                                                                         |                                                                                          |
   |                                             |                                                                                        |                                                                                          |
   +---------------------------------------------+----------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+


| In :menuselection:`Ansible Common --> Execution environment list`, register the association between the execution environment definition template file and the setting values to be substituted into the template file.

.. table::  List of parameters to set in :menuselection:`Ansible Common --> Execution environment list`
   :widths: 150 160 150
   :align: left

   +-----------------------------+-----------------------------------------+-----------------------------------------------------------------------------------------------------------------+
   | Item name                   | Setting value                           | Remarks                                                                                                         |
   +=============================+=========================================+=================================================================================================================+
   | Execution environment name  | azure_ee_ubi9                           | \-                                                                                                              |
   |                             |                                         |                                                                                                                 |
   +-----------------------------+-----------------------------------------+-----------------------------------------------------------------------------------------------------------------+
   | Build method                | ITA                                     | \-                                                                                                              |
   |                             |                                         |                                                                                                                 |
   +-----------------------------+-----------------------------------------+-----------------------------------------------------------------------------------------------------------------+
   | Tag name                    | azure_ee_image_ubi9                     | \-                                                                                                              |
   |                             |                                         |                                                                                                                 |
   +-----------------------------+-----------------------------------------+-----------------------------------------------------------------------------------------------------------------+
   | Execution environment       | Execution Environment Parameter         | Use the one provided as initial data.                                                                           |
   | definition name             | Definition/~[Exastro standard]          |                                                                                                                 |
   |                             | default (galaxy collection is azure     |                                                                                                                 |
   |                             | only)                                   |                                                                                                                 |
   +-----------------------------+-----------------------------------------+-----------------------------------------------------------------------------------------------------------------+
   | Template name               | azure_ee_template                       | Template name in :menuselection:`Ansible Common --> Execution environment definition template list`             |
   |                             |                                         |                                                                                                                 |
   +-----------------------------+-----------------------------------------+-----------------------------------------------------------------------------------------------------------------+


| Register the execution environment settings in :menuselection:`Ansible[Legacy/Pioneer/Legacy-Role] --> Movement List` (the Movement of the Ansible work you intend to run).
| Parameters unrelated to the execution environment settings are omitted.

.. table::  List of parameters to set in :menuselection:`Ansible[Legacy/Pioneer/Legacy-Role] --> Movement List`
   :widths: 50 50 50 160 150
   :align: left

   +-------------------------------------+-----------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
   | Item name                           | Setting value                                                               | Remarks                                                                                             |
   +=====================================+=============================================================================+=====================================================================================================+
   | MovementID                          | (Omitted)                                                                   | \-                                                                                                  |
   |                                     |                                                                             |                                                                                                     |
   +-------------------------------------+-----------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
   | Movement name                       | (Omitted)                                                                   | \-                                                                                                  |
   |                                     |                                                                             |                                                                                                     |
   +-------------------------------------+-----------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
   | Delay timer                         | (Omitted)                                                                   | \-                                                                                                  |
   |                                     |                                                                             |                                                                                                     |
   +-----------+-------------------------+-----------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
   | Ansible   | Host specific format    | (Omitted)                                                                   | \-                                                                                                  |
   | info      |                         |                                                                             |                                                                                                     |
   |           +-------------------------+-----------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
   |           | WinRM connection        | (Omitted)                                                                   | \-                                                                                                  |
   |           |                         |                                                                             |                                                                                                     |
   |           +-------------------------+-----------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
   |           | Header section          | (Omitted)                                                                   | \-                                                                                                  |
   |           |                         |                                                                             |                                                                                                     |
   |           +-------------------------+-----------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
   |           | Option parameters       | (Omitted)                                                                   | \-                                                                                                  |
   |           |                         |                                                                             |                                                                                                     |
   |           +-------------------------+-----------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
   |           | ansible.cfg             | (Omitted)                                                                   | \-                                                                                                  |
   |           |                         |                                                                             |                                                                                                     |
   |           +-------------+-----------+-----------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
   |           | Ansible \   | Exec env  | azure_ee_ubi9                                                               | Execution environment name in :menuselection:`Ansible Common --> Execution environment list`        |
   |           | Execution \ |           |                                                                             |                                                                                                     |
   |           | Agent \     |           |                                                                             |                                                                                                     |
   |           | usage info  |           |                                                                             |                                                                                                     |
   |           |             |           |                                                                             |                                                                                                     |
   |           +             +-----------+-----------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
   |           |             | ansible-\ | When building an execution environment with \                               | Normally no setting is required.                                                                    |
   |           |             | builder\  | ansible-builder, enter ansible-builder parameters if needed.                |                                                                                                     |
   |           |             |           |                                                                             | (e.g. specify ``-v 3`` for build debugging)                                                         |
   |           |             | Param\    | See              `ansible-builder <https://ansible.readthedocs.io/proj      |                                                                                                     |
   |           |             | eters     | ects/builder/en/latest/usage/>`_ manual for details.                        |                                                                                                     |
   |           |             |           |                                                                             |                                                                                                     |
   |           |             |           |                                                                             |                                                                                                     |
   |           +-------------+-----------+-----------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
   |           | Ansible \   | Exec env  | (Omitted; not used)                                                         | \-                                                                                                  |
   |           | Automation \|           |                                                                             |                                                                                                     |
   |           | Controll\   |           |                                                                             |                                                                                                     |
   |           | er info     |           |                                                                             |                                                                                                     |
   |           |             |           |                                                                             |                                                                                                     |
   +-----------+-------------+-----------+-----------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+


Example of Customization Using Collections (Paid Base Image)
------------------------------------------------------------


- | In this case, the customization is performed under the following conditions.

  - | Use "registry.redhat.io/ansible-automation-platform-24/ee-minimal-rhel9:latest" as the base image
  - | Use "Azure.AzCollection" as the collection


Preparation on Ansible Execution Agent
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Run ":command:`podman login`" in advance so that the base image can be pulled.

.. code-block:: console
   :caption: Command (authentication to registry.redhat.io)

   [userA@aea ~]$ podman login registry.redhat.io

    Username: [[Red Hat account user name]]
    Password: [[Red Hat account password]]
    Login Succeeded!


Registering the Execution Environment Definition in ITA
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Register the setting values to be substituted into the template file of the execution environment definition in :menuselection:`Input --> Execution Environment Parameter Definition`.

.. table::  List of parameters to set in :menuselection:`Input --> Execution Environment Parameter Definition`
   :widths: 150 160 150
   :align: left

   +------------------------------+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
   | Item name                    | Setting value                                                                  | Remarks                                                                                    |
   +==============================+================================================================================+============================================================================================+
   | execution_environment_name   | azure_ee                                                                       | This explanation uses "azure_ee". If you change it, read it accordingly as needed.         |
   +------------------------------+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
   | image                        | registry.redhat.io/ansible-automation-platform-24/ee-minimal-rhel9:latest      | \-                                                                                         |
   +------------------------------+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
   | ansible_core                 | ansible_core==2.16.0                                                           | The required version of `ansible_core` may change in the future.                           |
   +------------------------------+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
   | ansible_runner               | ansible_runner                                                                 | \-                                                                                         |
   +------------------------------+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
   | bindep_file                  | Register the following content.                                                | \-                                                                                         |
   |                              |                                                                                |                                                                                            |
   |                              | .. code-block:: text                                                           |                                                                                            |
   |                              |                                                                                |                                                                                            |
   |                              |   systemd-devel                                                                |                                                                                            |
   |                              |   gcc                                                                          |                                                                                            |
   |                              |   python3.11-devel                                                             |                                                                                            |
   +------------------------------+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
   | python_requirements_file     | Register the following content.                                                | \-                                                                                         |
   |                              |                                                                                |                                                                                            |
   |                              | .. code-block:: text                                                           |                                                                                            |
   |                              |                                                                                |                                                                                            |
   |                              |   pywinrm                                                                      |                                                                                            |
   |                              |   setuptools                                                                   |                                                                                            |
   |                              |   pexpect                                                                      |                                                                                            |
   |                              |   boto3                                                                        |                                                                                            |
   |                              |   paramiko                                                                     |                                                                                            |
   |                              |   boto                                                                         |                                                                                            |
   |                              |   certifi                                                                      |                                                                                            |
   +------------------------------+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
   | galaxy_requirements_file     | Register the following content.                                                | \-                                                                                         |
   |                              |                                                                                |                                                                                            |
   |                              | .. code-block:: yaml                                                           |                                                                                            |
   |                              |                                                                                |                                                                                            |
   |                              |   collections:                                                                 |                                                                                            |
   |                              |    - azure.azcollection                                                        |                                                                                            |
   +------------------------------+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
   | package_manager_path         | /usr/bin/microdnf                                                              | \-                                                                                         |
   +------------------------------+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+


| Register the template file of the execution environment definition in :menuselection:`Ansible Common --> Execution environment definition template list`.

.. table::  List of parameters to set in :menuselection:`Ansible Common --> Execution environment definition template list`
   :widths: 150 160 150
   :align: left

   +----------------------+--------------------------------------------------------------------------------+------------------------------------------------------------------+
   | Item name            | Setting value                                                                  | Remarks                                                          |
   +======================+================================================================================+==================================================================+
   | Template name        | azure_ee_template                                                              | This explanation uses "azure_ee_template".                       |
   |                      |                                                                                | If you change it, read it accordingly as needed.                 |
   +----------------------+--------------------------------------------------------------------------------+------------------------------------------------------------------+
   | Template file        | Register the following content.                                                | The required version of `ansible_core` may change in the future. |
   |                      |                                                                                | As a result, the required version of `Python` may change,        |
   |                      | .. code-block:: yaml+jinja                                                     | and the value of `python_interpreter` may also change.           |
   |                      |                                                                                |                                                                  |
   |                      |   version: 3                                                                   |                                                                  |
   |                      |                                                                                |                                                                  |
   |                      |   build_arg_defaults:                                                          |                                                                  |
   |                      |     ANSIBLE_GALAXY_CLI_COLLECTION_OPTS: '--ignore-certs'                       |                                                                  |
   |                      |                                                                                |                                                                  |
   |                      |   images:                                                                      |                                                                  |
   |                      |     base_image:                                                                |                                                                  |
   |                      |       name: {{ image }}                                                        |                                                                  |
   |                      |                                                                                |                                                                  |
   |                      |   dependencies:                                                                |                                                                  |
   |                      |     ansible_core:                                                              |                                                                  |
   |                      |       package_pip: {{ ansible_core }}                                          |                                                                  |
   |                      |     ansible_runner:                                                            |                                                                  |
   |                      |       package_pip: {{ ansible_runner }}                                        |                                                                  |
   |                      |     system: {{ bindep_file }}                                                  |                                                                  |
   |                      |     python: {{ python_requirements_file }}                                     |                                                                  |
   |                      |   {% if galaxy_requirements_file == "" %}                                      |                                                                  |
   |                      |   {% else %}                                                                   |                                                                  |
   |                      |     galaxy: {{ galaxy_requirements_file }}                                     |                                                                  |
   |                      |   {% endif %}                                                                  |                                                                  |
   |                      |     python_interpreter:                                                        |                                                                  |
   |                      |       package_system: "python3.11"                                             |                                                                  |
   |                      |       python_path: "/usr/bin/python3.11"                                       |                                                                  |
   |                      |                                                                                |                                                                  |
   |                      |   additional_build_steps:                                                      |                                                                  |
   |                      |     append_base:                                                               |                                                                  |
   |                      |       - RUN /usr/bin/python3.11 -m pip install --upgrade pip                   |                                                                  |
   |                      |                                                                                |                                                                  |
   |                      |   options:                                                                     |                                                                  |
   |                      |     package_manager_path: {{ package_manager_path }}                           |                                                                  |
   |                      |     user: root                                                                 |                                                                  |
   |                      |                                                                                |                                                                  |
   +----------------------+--------------------------------------------------------------------------------+------------------------------------------------------------------+


| Register the association between the template file of the execution environment definition and the setting values to be substituted into the template file in :menuselection:`Ansible Common --> Execution environment list`.

.. table::  List of parameters to set in :menuselection:`Ansible Common --> Execution environment list`
   :widths: 150 160 150
   :align: left

   +--------------------------------------+----------------------------------------------------+--------------------------------------------------------------------------------------------------------------+
   | Item name                            | Setting value                                      | Remarks                                                                                                      |
   +======================================+====================================================+==============================================================================================================+
   | Execution environment name           | azure_ee                                           | \-                                                                                                           |
   +--------------------------------------+----------------------------------------------------+--------------------------------------------------------------------------------------------------------------+
   | Execution environment build method   | ITA                                                | \-                                                                                                           |
   +--------------------------------------+----------------------------------------------------+--------------------------------------------------------------------------------------------------------------+
   | Tag name                             | azure_ee_image                                     | \-                                                                                                           |
   +--------------------------------------+----------------------------------------------------+--------------------------------------------------------------------------------------------------------------+
   | Execution environment definition name| Execution Environment Parameter Definition/azure_ee| execution_environment_name in :menuselection:`Input --> Execution Environment Parameter Definition`          |
   +--------------------------------------+----------------------------------------------------+--------------------------------------------------------------------------------------------------------------+
   | Template name                        | azure_ee_template                                  | Template name in :menuselection:`Ansible Common --> Execution environment definition template list`          |
   +--------------------------------------+----------------------------------------------------+--------------------------------------------------------------------------------------------------------------+


| Register the execution environment settings in :menuselection:`Ansible [Legacy/Pioneer/Legacy-Role] --> Movement List` (the Movement of the Ansible job you intend to run).
| Parameters unrelated to the execution environment settings are omitted.

.. table::  List of parameters to set in :menuselection:`Ansible [Legacy/Pioneer/Legacy-Role] --> Movement List`
   :widths: 50 50 50 160 150
   :align: left

   +----------------------------------------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
   | Item name                                    | Setting value                                                                              | Remarks                                                                |
   +==============================================+============================================================================================+========================================================================+
   | MovementID                                   | (Omitted)                                                                                  | \-                                                                     |
   |                                              |                                                                                            |                                                                        |
   +----------------------------------------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
   | Movement name                                | (Omitted)                                                                                  | \-                                                                     |
   |                                              |                                                                                            |                                                                        |
   +----------------------------------------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
   | Delay timer                                  | (Omitted)                                                                                  | \-                                                                     |
   |                                              |                                                                                            |                                                                        |
   +-------------+--------------------------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
   | Ansible     | Host specific format           | (Omitted)                                                                                  | \-                                                                     |
   |             |                                |                                                                                            |                                                                        |
   +             +--------------------------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
   | Usage Info  | WinRM connection               | (Omitted)                                                                                  | \-                                                                     |
   |             |                                |                                                                                            |                                                                        |
   +             +--------------------------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
   |             | Header section                 | (Omitted)                                                                                  | \-                                                                     |
   |             |                                |                                                                                            |                                                                        |
   +             +--------------------------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
   |             | Option parameters              | (Omitted)                                                                                  | \-                                                                     |
   |             |                                |                                                                                            |                                                                        |
   +             +--------------------------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
   |             | ansible.cfg                    | (Omitted)                                                                                  | \-                                                                     |
   |             |                                |                                                                                            |                                                                        |
   +             +--------------+-----------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
   |             | Ansible      | Execution       | azure_ee                                                                                   | Execution environment name in                                          |
   |             | Execution    | environment     |                                                                                            | :menuselection:`Ansible Common --> Execution environment list`         |
   |             | Agent        |                 |                                                                                            |                                                                        |
   |             | Usage Info   |                 |                                                                                            |                                                                        |
   +             +              +-----------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
   |             |              | ansible-builder | When building the execution environment with ansible-builder,                              | Normally no setting is required.                                       |
   |             |              | parameters      | enter ansible-builder parameters here if needed.                                           | (Used, for example, to specify ``-v 3`` for                            |
   |             |              |                 | For details, see the manual of                                                             | for debugging during the build.)                                       |
   |             |              |                 | `ansible-builder <https://ansible.readthedocs.io/projects/builder/en/latest/usage/>`_.     |                                                                        |
   |             |              |                 |                                                                                            |                                                                        |
   +             +--------------+-----------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
   |             | Ansible      | Execution       | (Omitted; not used)                                                                        | \-                                                                     |
   |             | Automation   | environment     |                                                                                            |                                                                        |
   |             | Controller   |                 |                                                                                            |                                                                        |
   |             | Usage Info   |                 |                                                                                            |                                                                        |
   +-------------+--------------+-----------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+


Example of Customization Using a Self-made Module
--------------------------------------------------

- | In this case, the customization is performed under the following conditions.

  - | Use "registry.access.redhat.com/ubi9/ubi-init:latest" as the base image
  - | Use ":file:`/tmp/ansible_module/my_module.py`" as the self-made module

Placing the Self-made Module
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Place the self-made module you want to use at ":file:`/tmp/ansible_module/my_module.py`" on the Ansible Execution Agent.
| Also grant read permission so that the user running the Ansible Execution Agent can access it.

.. code-block:: console
   :caption: Command example (granting read permission)

   [userA@aea ~]$ chmod a+r /tmp/ansible_module/my_module.py
   [userA@aea ~]$ ls -al /tmp/ansible_module/my_module.py
   -rw-r--r--. 1 userA userA 1024 Jan 1 00:00 /tmp/ansible_module/my_module.py


Registering the Execution Environment Definition in ITA
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Register the template file of the execution environment definition in :menuselection:`Ansible Common --> Execution environment definition template list`.

.. table::  List of parameters to set in :menuselection:`Ansible Common --> Execution environment definition template list`
   :widths: 150 160 150
   :align: left

   +----------------------+------------------------------------------------------------------------------------------+------------------------------------------------------------------+
   | Item name            | Setting value                                                                            | Remarks                                                          |
   +======================+==========================================================================================+==================================================================+
   | Template name        | my_module_ubi9_template                                                                  | This explanation uses "my_module_ubi9_template".                 |
   |                      |                                                                                          | If you change it, read it accordingly as needed.                 |
   +----------------------+------------------------------------------------------------------------------------------+------------------------------------------------------------------+
   | Template file        | Register the following content.                                                          | If the file path of the self-made module is different,           |
   |                      |                                                                                          | change the values of                                             |
   |                      | .. code-block:: yaml+jinja                                                               | :menuselection:`additional_build_files --> src` and              |
   |                      |   :emphasize-lines: 25-27,31                                                             | :menuselection:`additional_build_steps --> append_base --> COPY`.|
   |                      |                                                                                          |                                                                  |
   |                      |   version: 3                                                                             |                                                                  |
   |                      |                                                                                          |                                                                  |
   |                      |   build_arg_defaults:                                                                    |                                                                  |
   |                      |     ANSIBLE_GALAXY_CLI_COLLECTION_OPTS: '--ignore-certs'                                 |                                                                  |
   |                      |                                                                                          |                                                                  |
   |                      |   images:                                                                                |                                                                  |
   |                      |     base_image:                                                                          |                                                                  |
   |                      |       name: {{ image }}                                                                  |                                                                  |
   |                      |                                                                                          |                                                                  |
   |                      |   dependencies:                                                                          |                                                                  |
   |                      |     ansible_core:                                                                        |                                                                  |
   |                      |       package_pip: {{ ansible_core }}                                                    |                                                                  |
   |                      |     ansible_runner:                                                                      |                                                                  |
   |                      |       package_pip: {{ ansible_runner }}                                                  |                                                                  |
   |                      |     system: {{ bindep_file }}                                                            |                                                                  |
   |                      |     python: {{ python_requirements_file }}                                               |                                                                  |
   |                      |   {% if galaxy_requirements_file == "" %}                                                |                                                                  |
   |                      |   {% else %}                                                                             |                                                                  |
   |                      |     galaxy: {{ galaxy_requirements_file }}                                               |                                                                  |
   |                      |   {% endif %}                                                                            |                                                                  |
   |                      |     python_interpreter:                                                                  |                                                                  |
   |                      |       package_system: "python39"                                                         |                                                                  |
   |                      |       python_path: "/usr/bin/python3.9"                                                  |                                                                  |
   |                      |                                                                                          |                                                                  |
   |                      |   additional_build_files:                                                                |                                                                  |
   |                      |     - src: /tmp/ansible_module/my_module.py                                              |                                                                  |
   |                      |       dest: configs                                                                      |                                                                  |
   |                      |                                                                                          |                                                                  |
   |                      |   additional_build_steps:                                                                |                                                                  |
   |                      |     append_base:                                                                         |                                                                  |
   |                      |       - COPY _build/configs/my_module.py /usr/share/ansible/plugins/modules/             |                                                                  |
   |                      |       - RUN /usr/bin/python3.9 -m pip install --upgrade pip                              |                                                                  |
   |                      |                                                                                          |                                                                  |
   |                      |   options:                                                                               |                                                                  |
   |                      |     package_manager_path: {{ package_manager_path }}                                     |                                                                  |
   |                      |     user: root                                                                           |                                                                  |
   |                      |                                                                                          |                                                                  |
   +----------------------+------------------------------------------------------------------------------------------+------------------------------------------------------------------+


| Register the association between the template file of the execution environment definition and the setting values to be substituted into the template file in :menuselection:`Ansible Common --> Execution environment list`.

.. table::  List of parameters to set in :menuselection:`Ansible Common --> Execution environment list`
   :widths: 150 160 150
   :align: left

   +--------------------------------------+--------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------+
   | Item name                            | Setting value                                                                                          | Remarks                                                                                                      |
   +======================================+========================================================================================================+==============================================================================================================+
   | Execution environment name           | my_module_ubi9                                                                                         | \-                                                                                                           |
   +--------------------------------------+--------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------+
   | Execution environment build method   | ITA                                                                                                    | \-                                                                                                           |
   +--------------------------------------+--------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------+
   | Tag name                             | my_module_ubi9_image                                                                                   | \-                                                                                                           |
   +--------------------------------------+--------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------+
   | Execution environment definition name| Execution Environment Parameter Definition/~[Exastro standard] default (no galaxy collection)          | Use the one provided as initial data.                                                                        |
   +--------------------------------------+--------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------+
   | Template name                        | my_module_ubi9_template                                                                                | Template name in :menuselection:`Ansible Common --> Execution environment definition template list`          |
   +--------------------------------------+--------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------+



| Register the execution environment settings in :menuselection:`Ansible [Legacy/Pioneer/Legacy-Role] --> Movement List` (the Movement of the Ansible job you intend to run).
| Parameters unrelated to the execution environment settings are omitted.

.. table::  List of parameters to set in :menuselection:`Ansible [Legacy/Pioneer/Legacy-Role] --> Movement List`
   :widths: 50 50 50 160 150
   :align: left

   +----------------------------------------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
   | Item name                                    | Setting value                                                                              | Remarks                                                                |
   +==============================================+============================================================================================+========================================================================+
   | MovementID                                   | (Omitted)                                                                                  | \-                                                                     |
   |                                              |                                                                                            |                                                                        |
   +----------------------------------------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
   | Movement name                                | (Omitted)                                                                                  | \-                                                                     |
   |                                              |                                                                                            |                                                                        |
   +----------------------------------------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
   | Delay timer                                  | (Omitted)                                                                                  | \-                                                                     |
   |                                              |                                                                                            |                                                                        |
   +-------------+--------------------------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
   | Ansible     | Host specific format           | (Omitted)                                                                                  | \-                                                                     |
   |             |                                |                                                                                            |                                                                        |
   +             +--------------------------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
   | Usage Info  | WinRM connection               | (Omitted)                                                                                  | \-                                                                     |
   |             |                                |                                                                                            |                                                                        |
   +             +--------------------------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
   |             | Header section                 | (Omitted)                                                                                  | \-                                                                     |
   |             |                                |                                                                                            |                                                                        |
   +             +--------------------------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
   |             | Option parameters              | (Omitted)                                                                                  | \-                                                                     |
   |             |                                |                                                                                            |                                                                        |
   +             +--------------------------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
   |             | ansible.cfg                    | (Omitted)                                                                                  | \-                                                                     |
   |             |                                |                                                                                            |                                                                        |
   +             +--------------+-----------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
   |             | Ansible      | Execution       | my_module_ubi9                                                                             | Execution environment name in                                          |
   |             | Execution    | environment     |                                                                                            | :menuselection:`Ansible Common --> Execution environment list`         |
   |             | Agent        |                 |                                                                                            |                                                                        |
   |             | Usage Info   |                 |                                                                                            |                                                                        |
   +             +              +-----------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
   |             |              | ansible-builder | When building the execution environment with ansible-builder,                              | Normally no setting is required.                                       |
   |             |              | parameters      | enter ansible-builder parameters here if needed.                                           | (Used, for example, to specify ``-v 3`` for                            |
   |             |              |                 | For details, see the manual of                                                             | for debugging during the build.)                                       |
   |             |              |                 | `ansible-builder <https://ansible.readthedocs.io/projects/builder/en/latest/usage/>`_.     |                                                                        |
   |             |              |                 |                                                                                            |                                                                        |
   +             +--------------+-----------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
   |             | Ansible      | Execution       | (Omitted; not used)                                                                        | \-                                                                     |
   |             | Automation   | environment     |                                                                                            |                                                                        |
   |             | Controller   |                 |                                                                                            |                                                                        |
   |             | Usage Info   |                 |                                                                                            |                                                                        |
   +-------------+--------------+-----------------+--------------------------------------------------------------------------------------------+------------------------------------------------------------------------+



Customization Example with Ansible Automation Platform
======================================================

.. note::
   | This procedure can also be used when "Ansible Automation Platform (Cloud)" is selected as the execution engine, in the same way as when "Ansible Automation Controller" is selected.
   | With Ansible Automation Platform (Cloud), placing files in the ITA work directory is not required.
   | The execution engine (the difference in the resource linkage method) does not affect how the execution environment is specified.

Example using a collection (free base image)
--------------------------------------------


- | In this case, customization is performed under the following conditions.

  - | Use "registry.access.redhat.com/ubi9/ubi-init:latest" as the base image
  - | Use "Azure.AzCollection" as the collection


Install ansible-builder
^^^^^^^^^^^^^^^^^^^^^^^

| Install ansible-builder.

.. code-block:: console
   :caption: Command (run on the ControlNode)

   [root@control-node ~]# dnf install --enablerepo=ansible-automation-platform-2.4-for-rhel-8-x86_64-rpms ansible-builder


Prepare the required files
^^^^^^^^^^^^^^^^^^^^^^^^^^

| Create the files required to build the image with ansible-builder.
| This time, the following files are created.
| (It is recommended to store the following 4 files in the same directory.)

- | execution-environment.yml

  - Definition file for ansible-builder

.. code-block:: yaml
   :caption: execution-environment.yml

   version: 3

   build_arg_defaults:
     ANSIBLE_GALAXY_CLI_COLLECTION_OPTS: '--ignore-certs'

   images:
     base_image:
       name: registry.access.redhat.com/ubi9/ubi-init:latest

   dependencies:
     ansible_core:
       package_pip: ansible_core
     ansible_runner:
       package_pip: ansible_runner
     system: bindep.txt
     python: python-requirements.txt
     galaxy: galaxy-requirements.yml
     python_interpreter:
       package_system: "python3.11"
       python_path: "/usr/bin/python3.11"

   additional_build_steps:
     append_base:
       - RUN /usr/bin/python3.11 -m pip install --upgrade pip

   options:
     package_manager_path: /usr/bin/dnf
     user: root


- | galaxy-requirements.yml

  - File that lists the ansible-galaxy collections to be installed

.. code-block:: yaml
   :caption: galaxy-requirements.yml

   collections:
     - azure.azcollection


- | python-requirements.txt

  - File that lists the Python requirements to resolve Python dependencies

.. code-block:: text
   :caption: python-requirements.txt

   pywinrm
   setuptools
   pexpect
   boto3
   paramiko
   boto
   certifi


- | bindep.txt

  - File that lists the package requirements to resolve system-level dependencies

.. code-block:: text
   :caption: bindep.txt

   openssh-clients
   sshpass
   expect

Run ansible-builder
^^^^^^^^^^^^^^^^^^^

| Based on the above files, create the image with the ansible-builder command.
| Make a note of the tag name specified here, as it will be used later.

.. code-block:: console
   :caption: Command (run on the ControlNode)

   [root@control-node ~]# ansible-builder build -t [[tag name]]



| If the following message is displayed after about 10 minutes, the build has completed successfully.

.. code-block:: console

   Complete! The build context can be found at: /[[pwd]]/context


| To be sure, check the custom image with "podman images".

.. code-block:: console
   :caption: Command (run on the ControlNode)

   [root@control-node ~]# podman images

   --Example output--
   REPOSITORY                                                          TAG         IMAGE ID      CREATED             SIZE
   localhost/[[tag name]]                                              latest      fb7a51d88886  About a minute ago  1.99 GB
   <none>                                                              <none>      cc220af5af51  5 minutes ago       2 GB
   <none>                                                              <none>      a1bf761c249f  9 minutes ago       464 MB
   registry.access.redhat.com/ubi9/ubi-init                             latest      b3be55cf7793  3 weeks ago         311 MB


Copy the custom image for the awx user on the ControlNode
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| Make the created custom image available to the awx user on the ControlNode.

.. code-block:: console
   :caption: Command (run on the ControlNode)

    [root@control-node ~]# podman save -o /tmp/azure_ee.tar localhost/[[tag name]]
    ...
    Writing manifest to image destination
    [root@control-node ~]# chown awx:awx /tmp/azure_ee.tar
    [root@control-node ~]# su awx -
    [awx@control-node ~]$ podman load -i /tmp/azure_ee.tar
    ...
    Writing manifest to image destination
    [awx@control-node ~]$ podman images

    --Example output--
    REPOSITORY                                                          TAG         IMAGE ID      CREATED             SIZE
    localhost/[[tag name]]                                              latest      fb7a51d88886  About a minute ago  1.99 GB
    registry.access.redhat.com/ubi9/ubi-init                             latest      b3be55cf7793  3 weeks ago         311 MB


Copy the custom image for the awx user on the ExecutionNode
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| Make the created custom image available to the awx user on the ExecutionNode.
| Transfer the "/tmp/azure_ee.tar" file from the ControlNode in advance.

.. code-block:: console
   :caption: Command (run on the ExecutionNode)

    [awx@execution-node ~]$ podman load -i /tmp/azure_ee.tar
    ...
    Writing manifest to image destination
    [awx@execution-node ~]$ podman images

    --Example output--
    REPOSITORY                                                          TAG         IMAGE ID      CREATED             SIZE
    localhost/[[tag name]]                                              latest      fb7a51d88886  About a minute ago  1.99 GB
    registry.access.redhat.com/ubi9/ubi-init                             latest      b3be55cf7793  3 weeks ago         311 MB


Register the execution environment in AAP
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| Register the execution environment setting that uses the copied custom image in Ansible Automation Platform.

.. figure:: /images/ja/ansible-ee/aap-env-3.png
   :width: 800px
   :alt: Execution Environments / Create new execution environment

   Execution Environments / Create new execution environment


Register the execution environment in ITA
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| Register the execution environment setting in ITA.
| The environment name to register is the name registered in AAP (azure_ee_ubi9 in the above example).


| Register the execution environment setting in :menuselection:`Ansible[Legacy/Pioneer/Legacy-Role] --> Movement List` (the Movement of the Ansible job to be run).
| Parameters not related to the execution environment setting are omitted.

.. table::  List of parameters to set in :menuselection:`Ansible[Legacy/Pioneer/Legacy-Role] --> Movement List`
   :widths: 50 50 50 160 150
   :align: left

   +-------------------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   | Item name                           | Setting value                                                               | Remarks                                                     |
   +=====================================+=============================================================================+=============================================================+
   | Movement ID                         | (omitted)                                                                   | \-                                                          |
   |                                     |                                                                             |                                                             |
   +-------------------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   | Movement name                       | (omitted)                                                                   | \-                                                          |
   |                                     |                                                                             |                                                             |
   +-------------------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   | Delay timer                         | (omitted)                                                                   | \-                                                          |
   |                                     |                                                                             |                                                             |
   +-----------+-------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   | Ansible   | Host specific format    | (omitted)                                                                   | \-                                                          |
   | usage info| format                  |                                                                             |                                                             |
   |           +-------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   |           | WinRM connection        | (omitted)                                                                   | \-                                                          |
   |           |                         |                                                                             |                                                             |
   |           +-------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   |           | Header section          | (omitted)                                                                   | \-                                                          |
   |           |                         |                                                                             |                                                             |
   |           +-------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   |           | Option parameters       | (omitted)                                                                   | \-                                                          |
   |           |                         |                                                                             |                                                             |
   |           +-------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   |           | ansible.cfg             | (omitted)                                                                   | \-                                                          |
   |           |                         |                                                                             |                                                             |
   |           +-------------+-----------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   |           | Ansible     | Execution | (omitted; not used)                                                         | \-                                                          |
   |           | Execution   | environ\  |                                                                             |                                                             |
   |           | Agent usage | ment      |                                                                             |                                                             |
   |           | info        |           |                                                                             |                                                             |
   |           |             |           |                                                                             |                                                             |
   |           +             +-----------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   |           |             | ansible-\ | (omitted; not used)                                                         | \-                                                          |
   |           |             | builder\  |                                                                             |                                                             |
   |           |             | paramet\  |                                                                             |                                                             |
   |           |             | ers       |                                                                             |                                                             |
   |           |             |           |                                                                             |                                                             |
   |           |             |           |                                                                             |                                                             |
   |           +-------------+-----------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   |           | Ansible     | Execution | e.g.) azure_ee_ubi9                                                         | Execution environment name registered in                    |
   |           | Automation  | environ\  |                                                                             | :menuselection:`Register the execution environment in AAP`  |
   |           | Controll\   | ment      |                                                                             |                                                             |
   |           | er usage    |           |                                                                             |                                                             |
   |           | info        |           |                                                                             |                                                             |
   +-----------+-------------+-----------+-----------------------------------------------------------------------------+-------------------------------------------------------------+




Example using a collection (paid base image)
--------------------------------------------


- | In this case, customization is performed under the following conditions.

  - | Use "registry.redhat.io/ansible-automation-platform-24/ee-minimal-rhel9:latest" as the base image
  - | Use "Azure.AzCollection" as the collection


Install ansible-builder
^^^^^^^^^^^^^^^^^^^^^^^

| Install ansible-builder.

.. code-block:: console
   :caption: Command (run on the ControlNode)

   [root@control-node ~]# dnf install --enablerepo=ansible-automation-platform-2.4-for-rhel-8-x86_64-rpms ansible-builder


Prepare the required files
^^^^^^^^^^^^^^^^^^^^^^^^^^

| Create the files required to build the image with ansible-builder.
| This time, the following files are created.
| (It is recommended to store the following 4 files in the same directory.)

- | execution-environment.yml

  - Definition file for ansible-builder

.. code-block:: yaml
   :caption: execution-environment.yml

   version: 3

   build_arg_defaults:
     ANSIBLE_GALAXY_CLI_COLLECTION_OPTS: '--ignore-certs'

   images:
     base_image:
       name: registry.redhat.io/ansible-automation-platform-24/ee-minimal-rhel9:latest

   dependencies:
     ansible_core:
       package_pip: ansible_core==2.16.0
     ansible_runner:
       package_pip: ansible_runner
     system: bindep.txt
     python: python-requirements.txt
     galaxy: galaxy-requirements.yml
     python_interpreter:
       package_system: "python3.11"
       python_path: "/usr/bin/python3.11"

   additional_build_steps:
     append_base:
       - RUN /usr/bin/python3.11 -m pip install --upgrade pip

   options:
     package_manager_path: /usr/bin/microdnf
     user: root


- | galaxy-requirements.yml

  - File that lists the ansible-galaxy collections to be installed

.. code-block:: yaml
   :caption: galaxy-requirements.yml

   collections:
     - azure.azcollection


- | python-requirements.txt

  - File that lists the Python requirements to resolve Python dependencies

.. code-block:: text
   :caption: python-requirements.txt

   pywinrm
   setuptools
   pexpect
   boto3
   paramiko
   boto
   certifi


- | bindep.txt

  - File that lists the package requirements to resolve system-level dependencies

.. code-block:: text
   :caption: bindep.txt

   systemd-devel
   gcc
   python3.11-devel

Run ansible-builder
^^^^^^^^^^^^^^^^^^^
| Before running ansible-builder, run ":command:`podman login`" so that the base image can be pulled.

.. code-block:: console
   :caption: Command (run on the ControlNode)

   [root@control-node ~]# podman login registry.redhat.io

    Username: [[Red Hat account user name]]
    Password: [[Red Hat account password]]
    Login Succeeded!


| After authentication, create the image with the ansible-builder command based on the above files.
| Make a note of the tag name specified here, as it will be used later.

.. code-block:: console
   :caption: Command (run on the ControlNode)

   [root@control-node ~]# ansible-builder build -t [[tag name]]



| If the following message is displayed after about 10 minutes, the build has completed successfully.

.. code-block:: console

   Complete! The build context can be found at: /[[pwd]]/context


| To be sure, check the custom image with "podman images".

.. code-block:: console
   :caption: Command (run on the ControlNode)

   [root@control-node ~]# podman images

   --Example output--
   REPOSITORY                                                          TAG         IMAGE ID      CREATED             SIZE
   localhost/[[tag name]]                                              latest      fb7a51d88886  About a minute ago  1.99 GB
   <none>                                                              <none>      cc220af5af51  5 minutes ago       2 GB
   <none>                                                              <none>      a1bf761c249f  9 minutes ago       464 MB
   registry.redhat.io/ansible-automation-platform-24/ee-minimal-rhel9  latest      b3be55cf7793  3 weeks ago         311 MB


Copy the custom image for the awx user on the ControlNode
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| Make the created custom image available to the awx user on the ControlNode.

.. code-block:: console
   :caption: Command (run on the ControlNode)

    [root@control-node ~]# podman save -o /tmp/azure_ee.tar localhost/[[tag name]]
    ...
    Writing manifest to image destination
    [root@control-node ~]# chown awx:awx /tmp/azure_ee.tar
    [root@control-node ~]# su awx -
    [awx@control-node ~]$ podman load -i /tmp/azure_ee.tar
    ...
    Writing manifest to image destination
    [awx@control-node ~]$ podman images

    --Example output--
    REPOSITORY                                                          TAG         IMAGE ID      CREATED             SIZE
    localhost/[[tag name]]                                              latest      fb7a51d88886  About a minute ago  1.99 GB
    registry.redhat.io/ansible-automation-platform-24/ee-minimal-rhel9  latest      b3be55cf7793  3 weeks ago         311 MB


Copy the custom image for the awx user on the ExecutionNode
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| Make the created custom image available to the awx user on the ExecutionNode.
| Transfer the "/tmp/azure_ee.tar" file from the ControlNode in advance.

.. code-block:: console
   :caption: Command (run on the ExecutionNode)

    [awx@execution-node ~]$ podman load -i /tmp/azure_ee.tar
    ...
    Writing manifest to image destination
    [awx@execution-node ~]$ podman images

    --Example output--
    REPOSITORY                                                          TAG         IMAGE ID      CREATED             SIZE
    localhost/[[tag name]]                                              latest      fb7a51d88886  About a minute ago  1.99 GB
    registry.redhat.io/ansible-automation-platform-24/ee-minimal-rhel9  latest      b3be55cf7793  3 weeks ago         311 MB


Register the execution environment in AAP
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| Register the execution environment setting that uses the copied custom image in Ansible Automation Platform.

.. figure:: /images/ja/ansible-ee/aap-env.png
   :width: 800px
   :alt: Execution Environments / Create new execution environment

   Execution Environments / Create new execution environment


Register the execution environment in ITA
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| Register the execution environment setting in ITA.
| The environment name to register is the name registered in AAP (azure_ee in the above example).


| Register the execution environment setting in :menuselection:`Ansible[Legacy/Pioneer/Legacy-Role] --> Movement List` (the Movement of the Ansible job to be run).
| Parameters not related to the execution environment setting are omitted.

.. table::  List of parameters to set in :menuselection:`Ansible[Legacy/Pioneer/Legacy-Role] --> Movement List`
   :widths: 50 50 50 160 150
   :align: left

   +-------------------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   | Item name                           | Setting value                                                               | Remarks                                                     |
   +=====================================+=============================================================================+=============================================================+
   | Movement ID                         | (omitted)                                                                   | \-                                                          |
   |                                     |                                                                             |                                                             |
   +-------------------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   | Movement name                       | (omitted)                                                                   | \-                                                          |
   |                                     |                                                                             |                                                             |
   +-------------------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   | Delay timer                         | (omitted)                                                                   | \-                                                          |
   |                                     |                                                                             |                                                             |
   +-----------+-------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   | Ansible   | Host specific format    | (omitted)                                                                   | \-                                                          |
   | usage info| format                  |                                                                             |                                                             |
   |           +-------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   |           | WinRM connection        | (omitted)                                                                   | \-                                                          |
   |           |                         |                                                                             |                                                             |
   |           +-------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   |           | Header section          | (omitted)                                                                   | \-                                                          |
   |           |                         |                                                                             |                                                             |
   |           +-------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   |           | Option parameters       | (omitted)                                                                   | \-                                                          |
   |           |                         |                                                                             |                                                             |
   |           +-------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   |           | ansible.cfg             | (omitted)                                                                   | \-                                                          |
   |           |                         |                                                                             |                                                             |
   |           +-------------+-----------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   |           | Ansible     | Execution | (omitted; not used)                                                         | \-                                                          |
   |           | Execution   | environ\  |                                                                             |                                                             |
   |           | Agent usage | ment      |                                                                             |                                                             |
   |           | info        |           |                                                                             |                                                             |
   |           |             |           |                                                                             |                                                             |
   |           +             +-----------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   |           |             | ansible-\ | (omitted; not used)                                                         | \-                                                          |
   |           |             | builder\  |                                                                             |                                                             |
   |           |             | paramet\  |                                                                             |                                                             |
   |           |             | ers       |                                                                             |                                                             |
   |           |             |           |                                                                             |                                                             |
   |           |             |           |                                                                             |                                                             |
   |           +-------------+-----------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   |           | Ansible     | Execution | e.g.) azure_ee                                                              | Execution environment name registered in                    |
   |           | Automation  | environ\  |                                                                             | :menuselection:`Register the execution environment in AAP`  |
   |           | Controll\   | ment      |                                                                             |                                                             |
   |           | er usage    |           |                                                                             |                                                             |
   |           | info        |           |                                                                             |                                                             |
   +-----------+-------------+-----------+-----------------------------------------------------------------------------+-------------------------------------------------------------+




Example using a self-made module
--------------------------------

- | In this case, customization is performed under the following conditions.

  - | Use "registry.access.redhat.com/ubi9/ubi-init:latest" as the base image
  - | Use " :file:`/tmp/ansible_module/my_module.py` " as the self-made module

Place the self-made module
^^^^^^^^^^^^^^^^^^^^^^^^^^

| Place the self-made module you want to use at " :file:`/tmp/ansible_module/my_module.py` " on the ControlNode of Ansible Automation Platform.
| Also, grant read permission so that the user running ansible-builder can access it.

.. code-block:: console
   :caption: Command (run on the ControlNode)

   [root@control-node ~]# chmod a+r /tmp/ansible_module/my_module.py
   [root@control-node ~]# ls -al /tmp/ansible_module/my_module.py
   -rw-r--r--. 1 root root 1024 Jan 1 00:00 /tmp/ansible_module/my_module.py


Install ansible-builder
^^^^^^^^^^^^^^^^^^^^^^^
| Install ansible-builder.

.. code-block:: console
   :caption: Command (run on the ControlNode)

   [root@control-node ~]# dnf install --enablerepo=ansible-automation-platform-2.4-for-rhel-8-x86_64-rpms ansible-builder


Prepare the required files
^^^^^^^^^^^^^^^^^^^^^^^^^^
| Create the files required to build the image with ansible-builder.
| This time, create the following files.
| (It is recommended to store the following three files in the same directory.)

| To use the self-made module, lines 21 to 23 and line 27 have been added to :file:`execution-environment.yml`.
| You can apply the same additions to the :file:`execution-environment.yml` created in :menuselection:`Example using a collection`.

- | execution-environment.yml

  - Definition file for ansible-builder

.. code-block:: yaml
   :emphasize-lines: 21-23,27
   :caption: execution-environment.yml

   version: 3

   build_arg_defaults:
     ANSIBLE_GALAXY_CLI_COLLECTION_OPTS: '--ignore-certs'

   images:
     base_image:
       name: registry.access.redhat.com/ubi9/ubi-init:latest

   dependencies:
     ansible_core:
       package_pip: ansible_core
     ansible_runner:
       package_pip: ansible_runner
     system: bindep.txt
     python: python-requirements.txt
     python_interpreter:
       package_system: "python39"
       python_path: "/usr/bin/python3.9"

   additional_build_files:
     - src: /tmp/ansible_module/my_module.py
       dest: configs

   additional_build_steps:
     append_base:
       - COPY _build/configs/my_module.py /usr/share/ansible/plugins/modules/
       - RUN /usr/bin/python3.11 -m pip install --upgrade pip

   options:
     package_manager_path: /usr/bin/microdnf
     user: root


- | python-requirements.txt

  - File that lists the Python requirements to resolve Python dependencies

.. code-block:: text
   :caption: python-requirements.txt

   pywinrm
   setuptools
   pexpect
   boto3
   paramiko
   boto
   certifi


- | bindep.txt

  - File that lists the package requirements to resolve system-level dependencies

.. code-block:: text
   :caption: bindep.txt

   openssh-clients
   sshpass
   expect



Run ansible-builder
^^^^^^^^^^^^^^^^^^^
| Based on the above files, create the image with the ansible-builder command.
| Make a note of the tag name specified here, as it will be used later.

.. code-block:: console
   :caption: Command (run on the ControlNode)

   [root@control-node ~]# ansible-builder build -t [[tag name]]



| If the following message is displayed after about 10 minutes, the build has completed successfully.

.. code-block:: console

   Complete! The build context can be found at: /[[pwd]]/context


| To be sure, check the custom image with "podman images".

.. code-block:: console
   :caption: Command (run on the ControlNode)

   [root@control-node ~]# podman images

   --Example output--
   REPOSITORY                                                          TAG         IMAGE ID      CREATED             SIZE
   localhost/[[tag name]]                                              latest      fb7a51d88886  About a minute ago  1.99 GB
   <none>                                                              <none>      cc220af5af51  5 minutes ago       2 GB
   <none>                                                              <none>      a1bf761c249f  9 minutes ago       464 MB
   registry.access.redhat.com/ubi9/ubi-init                            latest      b3be55cf7793  3 weeks ago         311 MB




Copy the custom image for the awx user on the ControlNode
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| Make the created custom image available to the awx user on the ControlNode.

.. code-block:: console
   :caption: Command (run on the ControlNode)

    [root@control-node ~]# podman save -o /tmp/my_module_ubi9.tar localhost/[[tag name]]
    ...
    Writing manifest to image destination
    [root@control-node ~]# chown awx:awx /tmp/my_module_ubi9.tar
    [root@control-node ~]# su awx -
    [awx@control-node ~]$ podman load -i /tmp/my_module_ubi9.tar
    ...
    Writing manifest to image destination
    [awx@control-node ~]$ podman images

    --Example output--
    REPOSITORY                                                          TAG         IMAGE ID      CREATED             SIZE
    localhost/[[tag name]]                                              latest      fb7a51d88886  About a minute ago  1.99 GB
    registry.access.redhat.com/ubi9/ubi-init                            latest      b3be55cf7793  3 weeks ago         311 MB


Copy the custom image for the awx user on the ExecutionNode
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| Make the created custom image available to the awx user on the ExecutionNode.
| Transfer the "/tmp/my_module_ubi9.tar" file from the ControlNode in advance.

.. code-block:: console
   :caption: Command (run on the ExecutionNode)

    [awx@execution-node ~]$ podman load -i /tmp/my_module_ubi9.tar
    ...
    Writing manifest to image destination
    [awx@execution-node ~]$ podman images

    --Example output--
    REPOSITORY                                                          TAG         IMAGE ID      CREATED             SIZE
    localhost/[[tag name]]                                              latest      fb7a51d88886  About a minute ago  1.99 GB
    registry.access.redhat.com/ubi9/ubi-init                            latest      b3be55cf7793  3 weeks ago         311 MB


Register the execution environment in AAP
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| Register the execution environment settings that use the copied custom image in Ansible Automation Platform.

.. figure:: /images/ja/ansible-ee/aap-env-2.png
   :width: 800px
   :alt: Execution environments / Create new execution environment

   Execution environments / Create new execution environment


Register the execution environment in ITA
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
| Register the execution environment settings in ITA.
| The environment name to register is the name registered in AAP (my_module_ubi9_image above).


| Register the execution environment settings in :menuselection:`Ansible[Legacy/Pioneer/Legacy-Role] --> Movement List` (the Movement of the Ansible job you intend to run).
| Parameters unrelated to the execution environment settings are omitted.

.. table::  List of parameters to set in :menuselection:`Ansible[Legacy/Pioneer/Legacy-Role] --> Movement List`
   :widths: 50 50 50 160 150
   :align: left

   +-------------------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   | Item name                           | Setting value                                                               | Notes                                                       |
   +=====================================+=============================================================================+=============================================================+
   | MovementID                          | (Omitted)                                                                   | \-                                                          |
   |                                     |                                                                             |                                                             |
   +-------------------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   | Movement name                       | (Omitted)                                                                   | \-                                                          |
   |                                     |                                                                             |                                                             |
   +-------------------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   | Delay timer                         | (Omitted)                                                                   | \-                                                          |
   |                                     |                                                                             |                                                             |
   +-----------+-------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   | Ansible   | Host specific format    | (Omitted)                                                                   | \-                                                          |
   | usage info|                         |                                                                             |                                                             |
   |           +-------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   |           | WinRM connection        | (Omitted)                                                                   | \-                                                          |
   |           |                         |                                                                             |                                                             |
   |           +-------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   |           | Header section          | (Omitted)                                                                   | \-                                                          |
   |           |                         |                                                                             |                                                             |
   |           +-------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   |           | Option parameters       | (Omitted)                                                                   | \-                                                          |
   |           |                         |                                                                             |                                                             |
   |           +-------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   |           | ansible.cfg             | (Omitted)                                                                   | \-                                                          |
   |           |                         |                                                                             |                                                             |
   |           +-------------+-----------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   |           | Ansible \   | Exec. env.| (Omitted; not used)                                                         | \-                                                          |
   |           | Execution \ |           |                                                                             |                                                             |
   |           | Agent \     |           |                                                                             |                                                             |
   |           | usage info  |           |                                                                             |                                                             |
   |           |             |           |                                                                             |                                                             |
   |           +             +-----------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   |           |             | ansible-\ | (Omitted; not used)                                                         | \-                                                          |
   |           |             | builder\  |                                                                             |                                                             |
   |           |             |           |                                                                             |                                                             |
   |           |             | param \   |                                                                             |                                                             |
   |           |             | eters     |                                                                             |                                                             |
   |           |             |           |                                                                             |                                                             |
   |           +-------------+-----------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
   |           | Ansible \   | Exec. env.| e.g.) my_module_ubi9_image                                                  | Execution environment name registered in                    |
   |           | Automation \|           |                                                                             | :menuselection:`Register the execution environment in AAP`  |
   |           | Controll\   |           |                                                                             |                                                             |
   |           | er usage    |           |                                                                             |                                                             |
   |           | info        |           |                                                                             |                                                             |
   +-----------+-------------+-----------+-----------------------------------------------------------------------------+-------------------------------------------------------------+
