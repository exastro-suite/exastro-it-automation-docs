======================
Deployment Preparation
======================

Preparing the Deployment Server
===============================

| Prepare a server (physical/virtual) on which to install ITA.
| Also prepare an environment in which this server can connect (http/https) to AWS.

| For the configuration guide, see the following.
| https://ita-docs.exastro.org/en/2.4/configuration/index.html [Configuration and Construction Guide]

| For the server operating requirements, see [Prerequisites] of each installation method in the following document.
| https://ita-docs.exastro.org/en/2.4/installation/index.html [Installation]


Installing ITA
==============

| Install ITA version 2.4.2.

| For the installation procedure, see the following document.
| https://ita-docs.exastro.org/en/2.4/installation/index.html [Installation]


Modifying the Dockerfile
========================

| Connect to the server on which ITA is installed via SSH or the like, add the code in the red frame to the following file, and restart the server.
| File path: ~/exastro-docker-compose/ita_by_ansible_execute/templates/work/Dockerfile

.. code-block:: bash

   ARG ANSIBLE_AGENT_IMAGE
   ARG ANSIBLE_AGENT_IMAGE_TAG

   FROM ${ANSIBLE_AGENT_IMAGE}:${ANSIBLE_AGENT_IMAGE_TAG}

   ## Add module command bellow, if you need to use extend ansible module.

   # Example:
   # RUN ansible-galaxy collection install amazon.aws \
   #  &&  pip3.9 install --upgrade boto3 botocore

   # RUN ansible-galaxy collection install servicenow.servicenow \
   #  &&  pip3.9 install --upgrade pysnow

   RUN ansible-galaxy collection install community.vmware \
    && pip3.9 install --upgrade pyvmomi

   # Code to add below
   USER 0

   RUN dnf -y install sudo

   RUN dnf -y install nmap-ncat

   RUN USERNAME=$(getent passwd 1000 | cut -d: -f1) && echo "$USERNAME       ALL=(ALL)       NOPASSWD: ALL" >> /etc/sudoers

   USER 1000


Preparing the AWS Environment
=============================

- Prepare an AWS account to be used by the "1st model administrator".
- Prepare an IAM user to be used as the "1st model administrator".
- Grant the CloudFormationFullAccess and IAMFullAccess permissions to the above IAM user.
- Create and keep the "access key ID" and "secret key" of the above IAM user (they will be registered in ITA later).

[Reference] Overview of the Procedure for Creating IAM User Credentials
=======================================================================
1. Perform this in the AWS Management Console.

2. Go to IAM > Users and click the user name prepared in "Preparing the IAM user".

3. Go to Security credentials and click Create access key.

4. Obtain the access key ID and the secret access key.

   .. figure:: /images/ja/templates/deploymentGuide/1st_model_setup_guide/setup_guide/IAMuser_create_guide.png
      :width: 4.72721in
      :height: 4.6604in
