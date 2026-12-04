=========
User List
=========

Overview
========

An example of the user configuration used in the 1st model is shown below.

.. figure:: /images/ja/templates/deploymentGuide/1st_model_overvoew/user/user_list.png

ITA Initial User List
=====================

| The list of ITA initial users of the 1st model is shown below.
| The "1st model administrator" has administrator privileges within the 1st model.
| User names and login IDs can be changed.
| The initial login password is "password".

.. table:: ITA initial user list
   :widths: 20 20 20 72
   :align: left

   +----------------------+----------------------+----------------------+--------------------------------------------------------------------------+
   | **ITA**                                                            | **Assumed work**                                                         |
   +----------------------+----------------------+----------------------+                                                                          |
   | **User name**        | **First name**       | **Last name**        |                                                                          |
   +======================+======================+======================+==========================================================================+
   | ita-1st-admin        | 1st model            | Administrator        | | - Initial setup of the 1st model                                       |
   |                      |                      |                      | | - Change settings related to the 1st model in general                  |
   |                      |                      |                      | | - Creation of AWS administrators                                       |
   +----------------------+----------------------+----------------------+--------------------------------------------------------------------------+
   | ita-1st-api          | 1st model            | API user             | API execution only                                                       |
   +----------------------+----------------------+----------------------+--------------------------------------------------------------------------+

AWS Initial User List
=====================

| The list of AWS initial users of the 1st model is shown below.
| The "1st model administrator" has administrator privileges within the 1st model.
| User names and login IDs can be changed.
| The initial login password is "password".

.. table:: AWS initial user list
   :widths: 20 20 20 72
   :align: left

   +----------------------+----------------------+----------------------+--------------------------------------------------------------------------+
   | **ITA**                                                            | **Assumed work**                                                         |
   +----------------------+----------------------+----------------------+                                                                          |
   | **User name**        | **First name**       | **Last name**        |                                                                          |
   +======================+======================+======================+==========================================================================+
   | 1st-model-admin      |                      |                      | | - Initial setup of the 1st model                                       |
   |                      |                      |                      | | - Change settings related to the 1st model in general                  |
   |                      |                      |                      | | - Creation of AWS administrators                                       |
   +----------------------+----------------------+----------------------+--------------------------------------------------------------------------+

Execution User List
===================

| Execution users refer to the "AWS administrator", "infra administrator", and "infra member".
| User names, login IDs, and IAM user names can be changed (change them in "User management").
| Initial login password of ITA users: "password"
| Initial login password of IAM users: "Password!1"

.. table:: Execution user list
   :widths: 20 20 22 20 72
   :align: left

   +----------------------+----------------------+------------------------+----------------------+--------------------------------------------------------------------------+
   | **ITA**                                                              | **AWS**              | **Assumed work**                                                         |
   +----------------------+----------------------+------------------------+----------------------+                                                                          |
   | **User name**        | **First name**       | **Last name**          | **IAM user name**    |                                                                          |
   +======================+======================+========================+======================+==========================================================================+
   | aws-admin            | AWS                  | Administrator          | aws-admin            | | - Management of the AWS environment                                    |
   |                      |                      |                        |                      | | - Management of infra users                                            |
   |                      |                      |                        |                      | | - Management of IAM roles                                              |
   +----------------------+----------------------+------------------------+----------------------+--------------------------------------------------------------------------+
   | aws-admin-sub        | AWS                  | Admin/Sub              | aws-admin-sub        | Same as above                                                            |
   +----------------------+----------------------+------------------------+----------------------+--------------------------------------------------------------------------+
   | infra-admin          | Infra                | Administrator          | infra-admin          | | - Building/managing the auto-scaling web system                        |
   |                      |                      |                        |                      | | - Building/managing the additional security functions                  |
   |                      |                      |                        |                      | | - Running Playbooks on web servers                                     |
   +----------------------+----------------------+------------------------+----------------------+--------------------------------------------------------------------------+
   | infra-admin-sub      | Infra                | Admin/Sub              | infra-admin-sub      | Same as above                                                            |
   +----------------------+----------------------+------------------------+----------------------+--------------------------------------------------------------------------+
   | infra-member         | Infra                | Member                 | infra-member         | - System monitoring                                                      |
   +----------------------+----------------------+------------------------+----------------------+--------------------------------------------------------------------------+
   | infra-member-sub     | Infra                | Member/Sub             | infra-member-sub     | Same as above                                                            |
   +----------------------+----------------------+------------------------+----------------------+--------------------------------------------------------------------------+

Registering Initial Users
=========================

For the initial users that need to be registered, see "I. 1st Model Overview / 3. User List".

1. Go to "User management" in the organization management screen and click the "Create" button.

   .. figure:: /images/ja/templates/deploymentGuide/1st_model_overvoew/user/initial_user_registration_01.png

2. Fill in the required items and click the "Register" button.

   .. figure:: /images/ja/templates/deploymentGuide/1st_model_overvoew/user/initial_user_registration_02.png
