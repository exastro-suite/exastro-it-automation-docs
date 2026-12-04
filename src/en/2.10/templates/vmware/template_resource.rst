==================
Template Resources
==================

| This document describes how to obtain the resources required to use the VMware template and how to prepare the operating environment.

Obtaining the Template Resources
================================
Distribution Site
-----------------
| The template can be obtained from the following URL.
| https://github.com/exastro-suite/templates/tree/main/VMWare/createVM/package

File to Use
-----------
| The template file name to use is as follows.
| For how to import it, refer to ":ref:`menu_import`".

| **template-createVM-1.0.0-ita-2.6.1.kym**


Procedure for Adding Modules
============================
| The `community.vmware` module must be installed for the VMware template to work.
| An example procedure for adding the module is shown below.

#. | **Connect to the ITA installation environment**
   | Connect to the environment where ITA is installed.

#. | **Edit the Dockerfile**
   | Run the following command to open the Dockerfile.

   .. code-block:: console
    :caption: Command (edit the Dockerfile)

    cd ~/exastro-docker-compose
    vim ita_by_ansible_execute/templates/work/Dockerfile

   | Append the following to the end of the Dockerfile.

   .. code-block:: docker
    :caption: Content to append to the Dockerfile

    ENV http_proxy=http://<your-proxy-host>:<port>/
    ENV HTTP_PROXY=http://<your-proxy-host>:<port>/
    ENV https_proxy=http://<your-proxy-host>:<port>/
    ENV HTTPS_PROXY=http://<your-proxy-host>:<port>/

    RUN pip3.11 install pyvmomi==8.0.3.0.1 \
           && pip3.11 install pyVim \
           && ansible-galaxy collection install community.vmware

#. | **Build the Docker image**
   | Build a new image from the edited Dockerfile with the following command.

   .. code-block:: console
    :caption: Command (build the Docker image)

    docker build -f ita_by_ansible_execute/templates/work/Dockerfile -t my-exastro-ansible-agent:2.6.1 . --build-arg ANSIBLE_AGENT_BASE_IMAGE=exastro/exastro-it-automation-by-ansible-agent --build-arg ANSIBLE_AGENT_BASE_IMAGE_TAG=2.6.1

#. | **Update the .env file**
   | Open the `.env` file with the following command and update the image name and tag.

   .. code-block:: console
    :caption: Command (edit the `.env` file)

    cd ~/exastro-docker-compose
    vim .env

   .. code-block:: ini
    :emphasize-lines: 2,4

    #### Local Repository for the Ansible Agent container
    ANSIBLE_AGENT_IMAGE=my-exastro-ansible-agent
    #### Tag for the Ansible Agent container local image
    ANSIBLE_AGENT_IMAGE_TAG=2.6.1


#. | **Rebuild the environment**
   | After editing the `.env` file, run the following command to rebuild the environment.

   .. code-block:: console
    :caption: Command (apply the changes)

    cd ~/exastro-docker-compose
    sh setup.sh install

   | The following prompts are displayed during execution.

   .. code-block:: ini
    :emphasize-lines: 2,4
    :caption: Prompts during execution

    ...
    Regenerate .env file? (y/n) [default: n]: n
    ...
    Deploy Exastro containers now? (y/n) [default: n]: y
    ...
