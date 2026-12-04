============================================
GitLab Authentication Token Update Procedure
============================================

Purpose
=======

| Starting with GitLab version 16, the expiration date of access tokens (including those that previously had no expiration date) is within one year.
| (Reference: https://docs.gitlab.com/update/deprecations/#non-expiring-access-tokens )

| Exastro uses the GitLab root token to generate a GitLab personal access token when an Organization is created.
| When the root token expires, a GitLab personal access token can no longer be generated when a new Organization is created.
| In addition, when the GitLab personal access token generated at Organization creation expires, Ansible work cannot be executed using Ansible Automation Platform.
| As an operational workaround until a feature that resolves the above problem is provided, this page describes the procedure for updating tokens manually.


Prerequisites
=============

| The GitLab token update procedure described on this page requires the following prerequisites to be met.

Conditions
----------

- | You can perform record operations on the DB used by ITA

- | One of the following conditions is met

  - GitLab can be displayed in a browser and you can log in as the root user

  - You can run :command:`gitlab-rails` on the host (or in the container) running GitLab


Overview
========

| The general flow of the procedure is as follows.

#. Handling root token expiration

   #. Issue a new root token on the GitLab side
   #. Apply the newly issued root token to ITA
  
#. Handling personal access token expiration for each Organization

   #. Issue a new personal access token on the GitLab side
   #. Apply the newly issued personal access token to ITA

.. danger::
  | This procedure may cause a temporary service outage.


Handling Root Token Expiration
==============================

| The command examples and execution results described on this page are written under the following conditions.

- | GitLab root user name: root


Issuing a New Root Token on the GitLab Side
-------------------------------------------

| Perform Method 1 or Method 2 depending on the prerequisites.

Method 1: Execute in a browser
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Sign in as the root user.

   .. figure:: /images/ja/gitlab_token/gitlab_token_01.png
     :width: 800px
     :alt: Root user sign-in screen
     
     Root user sign-in screen


#. Click the icon at the upper left, and then click "Edit profile" to display the profile edit screen.

   .. figure:: /images/ja/gitlab_token/gitlab_token_02.png
      :width: 800px
      :alt: Click the icon at the upper left
      
      Click the icon at the upper left

   .. figure:: /images/ja/gitlab_token/gitlab_token_03.png
      :width: 800px
      :alt: Click "Edit profile"
      
      Click "Edit profile"


#. Click "Access tokens" to display the token management screen.

   .. figure:: /images/ja/gitlab_token/gitlab_token_04.png
      :width: 800px
      :alt: Click "Access tokens"
      
      Click "Access tokens"

#. Click "Add new token" to display the new token issuance screen.

   .. figure:: /images/ja/gitlab_token/gitlab_token_05.png
      :width: 800px
      :alt: Click "Add new token"
      
      Click "Add new token"

#. Enter the following information.

   - | "Token name" can be any value, but it is recommended to use a different name so that it can be distinguished for management purposes.
   - | For "Expiration date", select a date one year from now.
   - | For "Select scopes", select "api", "write_repository", and "sudo".

   .. figure:: /images/ja/gitlab_token/gitlab_token_06.png
      :width: 800px
      :alt: Token issuance screen
      
      Token issuance screen

#. Click "Create personal access token" to create a new root token.

   .. figure:: /images/ja/gitlab_token/gitlab_token_07.png
      :width: 800px
      :alt: Click "Create personal access token"
      
      Click "Create personal access token"


#. Click "Click to reveal" to display and copy the root token.

   .. figure:: /images/ja/gitlab_token/gitlab_token_08.png
      :width: 800px
      :alt: Click "Click to reveal"
      
      Click "Click to reveal"


Method 2: Execute with a command
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Connect to the server (or container) running GitLab and run the following command.
| Because it takes several minutes to start Ruby, there is no response for several minutes (depending on machine specifications) even when it is working normally.

- | Substitute the name to give to the root token to be created into " ``name: '<<Enter the root token name here>>'`` ".

  - | It can be any value, but it is recommended to use a name different from existing ones so that it can be distinguished for management purposes.


.. code-block:: console

  root@gitlab:/# 
   gitlab-rails runner "token = User.find_by_username('root').personal_access_tokens.create(scopes: ['api','sudo','write_repository'], name: '<<Enter the root token name here>>', expires_at: 365.days.from_now); token_str = SecureRandom.hex(10); p token_str; token.set_token(token_str); token.save!"


| If only a 20-character string is output, the command succeeded.
| Note: If it succeeded, the displayed 20-character string is the root token.

.. code-block:: console

   "81453fa40820de8a4ad6"

   
| The command was created with reference to the following documents.

- | `About GitLab Rails Runner <https://docs.gitlab.com/17.11/administration/operations/rails_console/#using-the-rails-runner>`_
- | `Creating a token using GitLab Rails Runner <https://docs.gitlab.com/17.11/user/profile/personal_access_tokens/#create-a-personal-access-token-programmatically>`_




Applying the Newly Issued Root Token to ITA
-------------------------------------------

| Perform Method 1 or Method 2 depending on the environment in which ITA is installed.

Method 1: docker-compose version
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Modifying .env
~~~~~~~~~~~~~~
| Modify the value of " ``GITLAB_ROOT_TOKEN`` " in " :file:`~/exastro-docker-compose/.env` ".

.. code-block:: diff

 ### Parameters when using GitLab container
 ...
 - GITLAB_ROOT_TOKEN=glpat-oldoldoldoldoldoldol
 + GITLAB_ROOT_TOKEN=glpat-RRRRRRRRRRRRRRRRRRRR
 ...


Applying the Modified .env
~~~~~~~~~~~~~~~~~~~~~~~~~~
| Run ":file:`~/exastro-docker-compose/setup.sh` " to apply the modification.

.. code-block:: console
 
 cd ~/exastro-docker-compose
 sh setup.sh install
 
 ...
 Regenerate .env file? (y/n) [default: n]: n
 ...
 Deploy Exastro containers now? (y/n) [default: n]: y
 ...

.. danger::
  | Because various containers are restarted during execution, the service is temporarily stopped.
  

Method 2: Kubernetes version
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Modifying values.yaml
~~~~~~~~~~~~~~~~~~~~~
| Modify the value of " ``global.gitlabDefinition.secret.GITLAB_ROOT_TOKEN`` ".

.. code-block:: diff

 global:
 ...
   gitlabDefinition:
     config:
       ...
     secret:
       ...
 -      GITLAB_ROOT_TOKEN: "glpat-oldoldoldoldoldoldol"
 +      GITLAB_ROOT_TOKEN: "glpat-RRRRRRRRRRRRRRRRRRRR"
 ...


Applying the Modified values.yaml
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
| After running " :command:`helm upgrade` ", run " :command:`kubectl rollout` " to apply the modification.

.. code-block:: console
 
 helm upgrade exastro exastro/exastro --install --namespace exastro --create-namespace --values values.yaml

 kubectl rollout restart deploy/ita-api-admin -n exastro


Handling Personal Access Token Expiration for Each Organization
===============================================================

| The command examples and execution results described on this page are written under the following conditions.

- | GitLab root user name: root

- | Target organization ID: test-org-01


Issuing a New Personal Access Token on the GitLab Side
------------------------------------------------------

| Perform Method 1 or Method 2 depending on the prerequisites.


Common to Methods 1 and 2: Connect to the DB and execute
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Checking the User and Token Currently in Use
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| Check the values of GITLAB_USER and GITLAB_TOKEN of the record with the target ORGANIZATION_ID.

.. code-block:: console

 [none]> use ita_db;
 [ita_db]> select PRIMARY_KEY,ORGANIZATION_ID,GITLAB_USER,GITLAB_TOKEN,DISUSE_FLAG,LAST_UPDATE_TIMESTAMP from `t_comn_organization_db_info` where DISUSE_FLAG = "0";

 +--------------------------------------+-----------------+----------------------------------------------+----------------------------+-------------+----------------------------+
 | PRIMARY_KEY                          | ORGANIZATION_ID | GITLAB_USER                                  | GITLAB_TOKEN               | DISUSE_FLAG | LAST_UPDATE_TIMESTAMP      |
 +--------------------------------------+-----------------+----------------------------------------------+----------------------------+-------------+----------------------------+
 | 4897f2a4-6167-4efd-bcf9-8919c7174691 | test-org-01     | ITA_ORG_AA1B2F4F-DB58-4ACB-B957-2827DD4E2624 | glpat-XXXXXXXXXXXXXXXXXXXX | 0           | 2025-07-16 08:10:42.684294 |
 | f15d6f77-440f-456e-a350-ac6adcc429df | test-org-02     | ITA_ORG_9DF4997D-6AA6-493B-9EAC-EFF9A33012AF | glpat-AAAAAAAAAAAAAAAAAAAA | 0           | 2025-07-16 16:48:57.401197 |
 | 28e3f7a1-93bd-40f9-9818-d8e146113709 | test-org-03     | ITA_ORG_66F72495-2CE3-4234-A890-6A6710F2A9BF | glpat-BBBBBBBBBBBBBBBBBBBB | 0           | 2025-07-16 16:49:30.051664 |
 | 75b24423-dc4e-4f6d-b334-100305dda867 | test-org-04     | ITA_ORG_C80E920F-8279-4DFA-97EC-A68E4017D6D2 | glpat-CCCCCCCCCCCCCCCCCCCC | 0           | 2025-07-16 16:52:38.068131 |
 | 955927c2-49fb-4ea8-9853-eab8c957b390 | test-org-05     | ITA_ORG_A96A7A66-45BD-4AFE-B7EF-FF554956A1BA | glpat-DDDDDDDDDDDDDDDDDDDD | 0           | 2025-07-16 16:50:41.399886 |
 +--------------------------------------+-----------------+----------------------------------------------+----------------------------+-------------+----------------------------+
 6 rows in set (0.001 sec)



Method 1: Execute in a browser
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Sign in as the root user.

   .. figure:: /images/ja/gitlab_token/gitlab_token_01.png
      :width: 800px
      :alt: Root user sign-in screen
      
      Root user sign-in screen

#. Click "Admin" to display the Admin area.

   .. figure:: /images/ja/gitlab_token/gitlab_token_09.png
      :width: 800px
      :alt: Click "Admin"
      
      Click "Admin"

#. Click "Users" to display Admin area / Users.

   .. figure:: /images/ja/gitlab_token/gitlab_token_10.png
      :width: 800px
      :alt: Click "Users"
      
      Click "Users"


#. Click the user name displayed as "GITLAB_USER" above to display the user details screen.

   .. figure:: /images/ja/gitlab_token/gitlab_token_11.png
      :width: 800px
      :alt: Click the user name
      
      Click the user name

#. Click "Impersonate" to log in as that user.

   .. figure:: /images/ja/gitlab_token/gitlab_token_12.png
      :width: 800px
      :alt: Click "Impersonate"
      
      Click "Impersonate"

#. Click the icon at the upper left, and then click "Edit profile" to display the profile edit screen.

   .. figure:: /images/ja/gitlab_token/gitlab_token_13.png
      :width: 800px
      :alt: Click the icon at the upper left
      
      Click the icon at the upper left

   .. figure:: /images/ja/gitlab_token/gitlab_token_14.png
      :width: 800px
      :alt: Click "Edit profile"
      
      Click "Edit profile"

#. Click "Access tokens" to display the personal access token management screen.

   .. figure:: /images/ja/gitlab_token/gitlab_token_15.png
      :width: 800px
      :alt: Click "Access tokens"
      
      Click "Access tokens"

#. Click "Add new token" to display the new personal access token issuance screen.

   .. figure:: /images/ja/gitlab_token/gitlab_token_16.png
      :width: 800px
      :alt: Click "Add new token"
      
      Click "Add new token"

#. Enter the following information.

   - | "Token name" can be any value (by default, the same value as GITLAB_USER), but it is recommended to use a different name so that it can be distinguished for management purposes.
   - | For "Expiration date", select a date one year from now.
   - | For "Select scopes", select only "api".

   .. figure:: /images/ja/gitlab_token/gitlab_token_17.png
      :width: 800px
      :alt: Token issuance screen
      
      Token issuance screen

#. Click "Create personal access token" to create a new personal access token.

   .. figure:: /images/ja/gitlab_token/gitlab_token_18.png
      :width: 800px
      :alt: Click "Create personal access token"
      
      Click "Create personal access token"

#. Click "Click to reveal" to display and copy the personal access token.

   .. figure:: /images/ja/gitlab_token/gitlab_token_19.png
      :width: 800px
      :alt: Click "Click to reveal"
      
      Click "Click to reveal"


Method 2: Execute with a command
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Connect to the server (or container) running GitLab and run the following command.
| Because it takes several minutes to start Ruby, there is no response for several minutes (depending on machine specifications) even when it is working normally.

- | Substitute the name to give to the personal access token to be created into " ``name: '<<Enter the personal access token name here>>'`` ".

  - | It can be any value (by default, the same value as GITLAB_USER), but it is recommended to use a different name so that it can be distinguished for management purposes.

- | Substitute the GITLAB_USER value checked in :menuselection:`■ Checking the User and Token Currently in Use` into " ``User.find_by_username('<<Enter GITLAB_USER here>>')`` ".

.. code-block:: console

 root@gitlab:/# 
  gitlab-rails runner "token = User.find_by_username('<<Enter GITLAB_USER here>>').personal_access_tokens.create(scopes: ['api'], name: '<<Enter the personal access token name here>>', expires_at: 365.days.from_now); token_str = SecureRandom.hex(10); p token_str; token.set_token(token_str); token.save!"


| If only a 20-character string is output, the command succeeded.
| Note: If it succeeded, the displayed 20-character string is the personal access token.

.. code-block:: console

  "81453fa40820de8a4ad6"

   
| The command was created with reference to the following documents.

- | `About GitLab Rails Runner <https://docs.gitlab.com/17.11/administration/operations/rails_console/#using-the-rails-runner>`_
- | `Creating a token using GitLab Rails Runner <https://docs.gitlab.com/17.11/user/profile/personal_access_tokens/#create-a-personal-access-token-programmatically>`_


Applying the Newly Issued Personal Access Token to ITA
------------------------------------------------------

Connect to the DB and Execute
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Checking the Target Record
~~~~~~~~~~~~~~~~~~~~~~~~~~

| Check the GITLAB_USER value of the record with the target ORGANIZATION_ID.

.. code-block:: console

 [none]> use ita_db;
 [ita_db]> select PRIMARY_KEY,ORGANIZATION_ID,GITLAB_USER,GITLAB_TOKEN,DISUSE_FLAG,LAST_UPDATE_TIMESTAMP from `t_comn_organization_db_info` where DISUSE_FLAG = "0";

 +--------------------------------------+-----------------+----------------------------------------------+----------------------------+-------------+----------------------------+
 | PRIMARY_KEY                          | ORGANIZATION_ID | GITLAB_USER                                  | GITLAB_TOKEN               | DISUSE_FLAG | LAST_UPDATE_TIMESTAMP      |
 +--------------------------------------+-----------------+----------------------------------------------+----------------------------+-------------+----------------------------+
 | 4897f2a4-6167-4efd-bcf9-8919c7174691 | test-org-01     | ITA_ORG_AA1B2F4F-DB58-4ACB-B957-2827DD4E2624 | glpat-XXXXXXXXXXXXXXXXXXXX | 0           | 2025-07-16 08:10:42.684294 |
 | f15d6f77-440f-456e-a350-ac6adcc429df | test-org-02     | ITA_ORG_9DF4997D-6AA6-493B-9EAC-EFF9A33012AF | glpat-AAAAAAAAAAAAAAAAAAAA | 0           | 2025-07-16 16:48:57.401197 |
 | 28e3f7a1-93bd-40f9-9818-d8e146113709 | test-org-03     | ITA_ORG_66F72495-2CE3-4234-A890-6A6710F2A9BF | glpat-BBBBBBBBBBBBBBBBBBBB | 0           | 2025-07-16 16:49:30.051664 |
 | 75b24423-dc4e-4f6d-b334-100305dda867 | test-org-04     | ITA_ORG_C80E920F-8279-4DFA-97EC-A68E4017D6D2 | glpat-CCCCCCCCCCCCCCCCCCCC | 0           | 2025-07-16 16:52:38.068131 |
 | 955927c2-49fb-4ea8-9853-eab8c957b390 | test-org-05     | ITA_ORG_A96A7A66-45BD-4AFE-B7EF-FF554956A1BA | glpat-DDDDDDDDDDDDDDDDDDDD | 0           | 2025-07-16 16:50:41.399886 |
 +--------------------------------------+-----------------+----------------------------------------------+----------------------------+-------------+----------------------------+
 6 rows in set (0.001 sec)




Updating the Target Record
~~~~~~~~~~~~~~~~~~~~~~~~~~

- | Substitute the personal access token issued in :menuselection:`10.5.1. Issuing a New Personal Access Token on the GitLab Side` into " ``GITLAB_TOKEN = "<<Enter the personal access token here>>"`` ".
- | Substitute the ORGANIZATION_ID value checked in :menuselection:`■ Checking the Target Record` into " ``ORGANIZATION_ID = "<<Enter ORGANIZATION_ID here>>"`` ".
- | Substitute the GITLAB_USER value checked in :menuselection:`■ Checking the Target Record` into " ``GITLAB_USER = "<<Enter GITLAB_USER here>>"`` ".

.. code-block:: console

 [ita_db]> update `t_comn_organization_db_info` set GITLAB_TOKEN = "<<Enter the personal access token here>>" where ORGANIZATION_ID = "<<Enter ORGANIZATION_ID here>>" and GITLAB_USER = "<<Enter GITLAB_USER here>>" and DISUSE_FLAG = "0";

 Query OK, 1 row affected (0.006 sec)
 Rows matched: 1  Changed: 1  Warnings: 0


| Confirm that " ``Query OK, 1 row affected`` " is displayed.


Confirming the Update of the Target Record
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| Confirm that only the GITLAB_TOKEN value of the record with the target ORGANIZATION_ID has been changed.

.. code-block:: console

 [ita_db]> select PRIMARY_KEY,ORGANIZATION_ID,GITLAB_USER,GITLAB_TOKEN,DISUSE_FLAG,LAST_UPDATE_TIMESTAMP from `t_comn_organization_db_info` where DISUSE_FLAG = "0";

 +--------------------------------------+-----------------+----------------------------------------------+----------------------------+-------------+----------------------------+
 | PRIMARY_KEY                          | ORGANIZATION_ID | GITLAB_USER                                  | GITLAB_TOKEN               | DISUSE_FLAG | LAST_UPDATE_TIMESTAMP      |
 +--------------------------------------+-----------------+----------------------------------------------+----------------------------+-------------+----------------------------+
 | 4897f2a4-6167-4efd-bcf9-8919c7174691 | test-org-01     | ITA_ORG_AA1B2F4F-DB58-4ACB-B957-2827DD4E2624 | glpat-YYYYYYYYYYYYYYYYYYYY | 0           | 2025-07-16 08:10:42.684294 |
 | f15d6f77-440f-456e-a350-ac6adcc429df | test-org-02     | ITA_ORG_9DF4997D-6AA6-493B-9EAC-EFF9A33012AF | glpat-AAAAAAAAAAAAAAAAAAAA | 0           | 2025-07-16 16:48:57.401197 |
 | 28e3f7a1-93bd-40f9-9818-d8e146113709 | test-org-03     | ITA_ORG_66F72495-2CE3-4234-A890-6A6710F2A9BF | glpat-BBBBBBBBBBBBBBBBBBBB | 0           | 2025-07-16 16:49:30.051664 |
 | 75b24423-dc4e-4f6d-b334-100305dda867 | test-org-04     | ITA_ORG_C80E920F-8279-4DFA-97EC-A68E4017D6D2 | glpat-CCCCCCCCCCCCCCCCCCCC | 0           | 2025-07-16 16:52:38.068131 |
 | 955927c2-49fb-4ea8-9853-eab8c957b390 | test-org-05     | ITA_ORG_A96A7A66-45BD-4AFE-B7EF-FF554956A1BA | glpat-DDDDDDDDDDDDDDDDDDDD | 0           | 2025-07-16 16:50:41.399886 |
 +--------------------------------------+-----------------+----------------------------------------------+----------------------------+-------------+----------------------------+
 6 rows in set (0.001 sec)
