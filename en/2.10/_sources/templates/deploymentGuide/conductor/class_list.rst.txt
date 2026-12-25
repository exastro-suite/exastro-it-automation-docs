==========
Class List
==========

List of Conductor Classes for Build/Update
==========================================

[Legend] "Menu group name" > "Menu name"

.. table:: List of Conductor classes for build/update
   :widths: 55 20 26 72
   :align: left

   +---------------------------------------------------------+----------------------+----------------------------+--------------------------------------------------------------------------+
   | **Conductor name**                                      | **Execution order**  | **Execution user name**    | **Reference menus**                                                      |
   +=========================================================+======================+============================+==========================================================================+
   | AWS admin infrastructure / Build/Update                 | 1                    | 1st model administrator    | | - "Infrastructure/Scenarios" > "AWS admin infrastructure scenario"     |
   |                                                         |                      |                            | | - "Infrastructure management" > "AWS admin/infrastructure"             |
   |                                                         |                      |                            | | - "Infrastructure management" > "Common parameters"                    |
   |                                                         |                      |                            | | - "Notification destination management" > "MS Teams"                   |
   |                                                         |                      |                            | | - "AWS credential management" > "1st model administrator"              |
   +---------------------------------------------------------+----------------------+----------------------------+--------------------------------------------------------------------------+
   | AWS administrator (ITA user, IAM user) / Build          | 2                    | 1st model administrator    | | - "Users/Scenarios" > "AWS administrator scenario"                     |
   |                                                         |                      |                            | | - "User list management" > "AWS administrator list"                    |
   |                                                         |                      |                            | | - "AWS credential management" > "1st administrator"                    |
   +---------------------------------------------------------+----------------------+----------------------------+--------------------------------------------------------------------------+
   | Infra user infrastructure / Build/Update                | 3                    | AWS administrator          | | - "Infrastructure/Scenarios" > "Infra user infrastructure scenario"    |
   |                                                         |                      |                            | | - "Infrastructure management" > "Infra user/infrastructure"            |
   |                                                         |                      |                            | | - "Infrastructure management" > "Common parameters"                    |
   |                                                         |                      |                            | | - "Notification destination management" > "MS Teams"                   |
   |                                                         |                      |                            | | - "AWS credential management" > "AWS administrator"                    |
   +---------------------------------------------------------+----------------------+----------------------------+--------------------------------------------------------------------------+
   | Infra administrator (ITA user, IAM user) / Build        | 4                    | AWS administrator          | | - "Users/Scenarios" > "Infra administrator scenario"                   |
   |                                                         |                      |                            | | - "User list management" > "Infra administrator list"                  |
   |                                                         |                      |                            | | - "AWS credential management" > "AWS administrator"                    |
   +---------------------------------------------------------+----------------------+----------------------------+--------------------------------------------------------------------------+
   | Infra member (ITA user, IAM user) / Build               | 5                    | AWS administrator          | | - "Users/Scenarios" > "Infra member scenario"                          |
   |                                                         |                      |                            | | - "User list management" > "Infra member list"                         |
   |                                                         |                      |                            | | - "AWS credential management" > "AWS administrator"                    |
   +---------------------------------------------------------+----------------------+----------------------------+--------------------------------------------------------------------------+
   | CloudFormation role / Build/Update                      | 6                    | AWS administrator          | | - "Infrastructure management" > "Common parameters"                    |
   |                                                         |                      |                            | | - "System/Scenarios" > "CloudFormation role"                           |
   |                                                         |                      |                            | | - "Notification destination management" > "MS Teams"                   |
   |                                                         |                      |                            | | - "AWS credential management" > "AWS administrator"                    |
   +---------------------------------------------------------+----------------------+----------------------------+--------------------------------------------------------------------------+
   | Auto-scaling web system / Build/Update                  | 7                    | Infra administrator        | | - "Infrastructure management" > "Common parameters"                    |
   |                                                         |                      |                            | | - "System/Scenarios" > "Auto-scaling web system"                       |
   |                                                         |                      |                            | | - "System management" > "AutoScale parameters"                         |
   |                                                         |                      |                            | | - "System management" > "S3 parameters"                                |
   |                                                         |                      |                            | | - "System management" > "SNS parameters"                               |
   |                                                         |                      |                            | | - "System management" > "CloudTrail parameters"                        |
   |                                                         |                      |                            | | - "System management" > "Network parameters"                           |
   |                                                         |                      |                            | | - "System management" > "SecurityGroup parameters"                     |
   |                                                         |                      |                            | | - "System management" > "Bastion parameters"                           |
   |                                                         |                      |                            | | - "System management" > "VPCflorlogs parameters"                       |
   |                                                         |                      |                            | | - "System management" > "TrustedAdvisor parameters"                    |
   |                                                         |                      |                            | | - "System management" > "CloudWatch parameters"                        |
   |                                                         |                      |                            | | - "System management" > "WAF parameters"                               |
   |                                                         |                      |                            | | - "Notification destination management" > "Email address"              |
   |                                                         |                      |                            | | - "Notification destination management" > "MS Teams"                   |
   |                                                         |                      |                            | | - "AWS credential management" > "Infra administrator"                  |
   +---------------------------------------------------------+----------------------+----------------------------+--------------------------------------------------------------------------+
   | Additional security functions / Build/Update            | 8                    | Infra administrator        | | - "Infrastructure management" > "Common parameters"                    |
   |                                                         |                      |                            | | - "System/Scenarios" > "Additional security functions"                 |
   |                                                         |                      |                            | | - "System management" > "SecurityHub parameters"                       |
   |                                                         |                      |                            | | - "System management" > "Config parameters"                            |
   |                                                         |                      |                            | | - "System management" > "GuardDuty parameters"                         |
   |                                                         |                      |                            | | - "Notification destination management" > "Email address"              |
   |                                                         |                      |                            | | - "Notification destination management" > "MS Teams"                   |
   |                                                         |                      |                            | | - "AWS credential management" > "Infra administrator"                  |
   +---------------------------------------------------------+----------------------+----------------------------+--------------------------------------------------------------------------+
   | Run Playbook on web servers                             | 9                    | Infra administrator        | | - "Infrastructure management" > "Common parameters"                    |
   |                                                         |                      |                            | | - "System management" > "AutoScale parameters"                         |
   |                                                         |                      |                            | | - "System management" > "Bastion parameters"                           |
   |                                                         |                      |                            | | - "Substitution value list" > "Web server" (auto-registered)           |
   +---------------------------------------------------------+----------------------+----------------------------+--------------------------------------------------------------------------+


List of Conductor Classes for Deletion
======================================

[Legend] "Menu group name" > "Menu name"

.. table:: List of Conductor classes for deletion
   :widths: 55 20 26 72
   :align: left

   +---------------------------------------------------------+----------------------+----------------------------+--------------------------------------------------------------------------+
   | **Conductor name**                                      | **Execution order**  | **Execution user name**    | **Reference menus**                                                      |
   +=========================================================+======================+============================+==========================================================================+
   | AWS admin infrastructure / Delete                       | 8                    | 1st model administrator    | | - "Infrastructure/Scenarios" > "AWS admin infrastructure scenario"     |
   |                                                         |                      |                            | | - "Infrastructure management" > "Common parameters"                    |
   |                                                         |                      |                            | | - "Notification destination management" > "MS Teams"                   |
   |                                                         |                      |                            | | - "AWS credential management" > "1st model administrator"              |
   +---------------------------------------------------------+----------------------+----------------------------+--------------------------------------------------------------------------+
   | AWS administrator (ITA user, IAM user) / Delete         | 7                    | 1st model administrator    | | - "Users/Scenarios" > "AWS administrator scenario"                     |
   |                                                         |                      |                            | | - "User list management" > "AWS administrator list"                    |
   |                                                         |                      |                            | | - "AWS credential management" > "1st administrator"                    |
   +---------------------------------------------------------+----------------------+----------------------------+--------------------------------------------------------------------------+
   | Infra user infrastructure / Delete                      | 6                    | AWS administrator          | | - "Infrastructure/Scenarios" > "Infra user infrastructure scenario"    |
   |                                                         |                      |                            | | - "Infrastructure management" > "Common parameters"                    |
   |                                                         |                      |                            | | - "Notification destination management" > "MS Teams"                   |
   |                                                         |                      |                            | | - "AWS credential management" > "AWS administrator"                    |
   +---------------------------------------------------------+----------------------+----------------------------+--------------------------------------------------------------------------+
   | Infra administrator (ITA user, IAM user) / Delete       | 5                    | AWS administrator          | | - "Users/Scenarios" > "Infra administrator scenario"                   |
   |                                                         |                      |                            | | - "User list management" > "Infra administrator list"                  |
   |                                                         |                      |                            | | - "AWS credential management" > "AWS administrator"                    |
   +---------------------------------------------------------+----------------------+----------------------------+--------------------------------------------------------------------------+
   | Infra member (ITA user, IAM user) / Delete              | 4                    | AWS administrator          | | - "Users/Scenarios" > "Infra member scenario"                          |
   |                                                         |                      |                            | | - "User list management" > "Infra member list"                         |
   |                                                         |                      |                            | | - "AWS credential management" > "AWS administrator"                    |
   +---------------------------------------------------------+----------------------+----------------------------+--------------------------------------------------------------------------+
   | CloudFormation role / Delete                            | 3                    | AWS administrator          | | - "Infrastructure management" > "Common parameters"                    |
   |                                                         |                      |                            | | - "System/Scenarios" > "CloudFormation role"                           |
   |                                                         |                      |                            | | - "Notification destination management" > "MS Teams"                   |
   |                                                         |                      |                            | | - "AWS credential management" > "AWS administrator"                    |
   +---------------------------------------------------------+----------------------+----------------------------+--------------------------------------------------------------------------+
   | Auto-scaling web system / Delete                        | 2                    | Infra administrator        | | - "Infrastructure management" > "Common parameters"                    |
   |                                                         |                      |                            | | - "System/Scenarios" > "Auto-scaling web system"                       |
   |                                                         |                      |                            | | - "Notification destination management" > "MS Teams"                   |
   |                                                         |                      |                            | | - "AWS credential management" > "Infra administrator"                  |
   +---------------------------------------------------------+----------------------+----------------------------+--------------------------------------------------------------------------+
   | Additional security functions / Delete                  | 1                    | Infra administrator        | | - "Infrastructure management" > "Common parameters"                    |
   |                                                         |                      |                            | | - "System/Scenarios" > "Additional security functions"                 |
   |                                                         |                      |                            | | - "Notification destination management" > "MS Teams"                   |
   |                                                         |                      |                            | | - "AWS credential management" > "Infra administrator"                  |
   +---------------------------------------------------------+----------------------+----------------------------+--------------------------------------------------------------------------+
