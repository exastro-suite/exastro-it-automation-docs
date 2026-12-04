=========
Role List
=========

Role List
=========

| This shows the list of roles initially registered in the 1st model.
| Role names and linked user names can be changed.

.. table:: Role list
   :widths: 24 36 20 72

   +--------------------------+--------------------------------------+----------------------+--------------------------------------------------------------------------+
   | **Role name**            | **Description**                      | **Linked user name** | **Permission overview**                                                  |
   +==========================+======================================+======================+==========================================================================+
   | ita-1st-admin            | 1st model administrator role         | ita-1st-admin        | | - Permission to change settings for the entire 1st model               |
   |                          |                                      |                      | | - Operation permissions required to create AWS administrators          |
   |                          |                                      |                      | | - Creation of AWS administrators                                       |
   +--------------------------+--------------------------------------+----------------------+--------------------------------------------------------------------------+
   | ita-1st-api              | 1st model API role                   | ita-1st-api          | | Operation permissions for the following menus                          |
   |                          |                                      |                      | | "Device list"                                                          |
   |                          |                                      |                      | | "HostGroup management"                                                 |
   |                          |                                      |                      | | "Host link list"                                                       |
   |                          |                                      |                      | | "Web server"                                                           |
   +--------------------------+--------------------------------------+----------------------+--------------------------------------------------------------------------+
   | aws-admin                | AWS administrator role               | | aws-admin          | | - Operation permissions for the menus required to create infra users   |
   |                          |                                      | | aws-admin-sub      | | - Conductor execution                                                  |
   +--------------------------+--------------------------------------+----------------------+--------------------------------------------------------------------------+
   | infra-privilege-admin    | Infra administrator privileged role  | infra-admin          | | - Playbook editing                                                     |
   |                          |                                      |                      | | - Template file editing                                                |
   |                          |                                      |                      | | - Menu creation                                                        |
   +--------------------------+--------------------------------------+----------------------+--------------------------------------------------------------------------+
   | infra-admin              | Infra administrator role             | | infra-admin        | | - Parameter management                                                 |
   |                          |                                      | | infra-admin-sub    | | - Conductor execution                                                  |
   +--------------------------+--------------------------------------+----------------------+--------------------------------------------------------------------------+
   | infra-member             | Infra member role                    | | infra-member       | | - View permission for each menu                                        |
   |                          |                                      | | infra-member-sub   |                                                                          |
   +--------------------------+--------------------------------------+----------------------+--------------------------------------------------------------------------+

Registering Initial Roles
=========================

For the initial roles that need to be registered, see "I. 1st Model Overview / 4. Role List".

1. Go to "Role management" in the organization management screen and click the "Create" button.

   .. figure:: /images/ja/templates/deploymentGuide/1st_model_overvoew/role/initial_role_registration_01.png

2. Fill in the required items and click the "Register" button.

   .. figure:: /images/ja/templates/deploymentGuide/1st_model_overvoew/role/initial_role_registration_02.png


Linking Roles and Users
=======================

For linking roles and users, see "I. 1st Model Overview / 4. Role List".

1. Go to "Role management" in the organization management screen and click the "User" button of the target role.
   The following is the case of the "1st model administrator role".

   .. figure:: /images/ja/templates/deploymentGuide/1st_model_overvoew/role/role_user_mapping_01.png

2. Click the "Assign" button.

   .. figure:: /images/ja/templates/deploymentGuide/1st_model_overvoew/role/role_user_mapping_02.png

3. In the "Assign role" popup screen, check the users to whom the role is to be assigned and click the "Assign" button.

   .. figure:: /images/ja/templates/deploymentGuide/1st_model_overvoew/role/role_user_mapping_03.png


How to Unlink Roles and Users
=============================

1. Go to "Role management" in the organization management screen and click the "User" button of the target role.
   The following is the case of the "1st model administrator role".

   .. figure:: /images/ja/templates/deploymentGuide/1st_model_overvoew/role/role_user_unmapping_01.png

2. Check "Remove" for the user whose role link is to be removed and click the "Remove" button.

   .. figure:: /images/ja/templates/deploymentGuide/1st_model_overvoew/role/role_user_unmapping_02.png
