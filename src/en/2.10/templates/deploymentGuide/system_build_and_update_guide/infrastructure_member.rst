============
Infra Member
============

Checking AWS Resources
======================

1. Log in to the AWS Management Console.

      | URL: https://xxxxxxxxxxxx.signin.aws.amazon.com/console
      | User name: 1st-model-admin
      | Password: P@ssw0rd

2. | Go to "Services > CloudFormation > Stacks".
   | Filter by "aws-1st-model-01" and confirm that the following stacks have not been created.

      | aws-1st-model-01-Create-User-infra-member
      | aws-1st-model-01-Create-User-infra-member-sub

3. | Go to "Services > IAM > Users".
   | Filter by "infra-member" and confirm that the following users have not been created.

      | infra-member
      | infra-member-sub


Executing the Conductor
=======================

1. Log in to ITA as the "AWS administrator".

   .. tip::
      | Executor: AWS administrator
      | User name: aws-admin
      | Password: password

2. Click the "Conductor" icon in the main menu.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/infrastructure_member/infrastructure_member_conductor_01.png
      :width: 4.72721in
      :height: 4.6604in

3. | On the "Conductor class list" screen, click the "Details" button of the record whose "Conductor name" is "Create infra member (ITA user, IAM user)".
   | Searching by "Conductor name" in the filter helps avoid mistakes.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/infrastructure_member/infrastructure_member_conductor_02.png
      :width: 4.72721in
      :height: 4.6604in

4. Click the "Execute work" button on the "Conductor class edit/execute" screen.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/infrastructure_member/infrastructure_member_conductor_03.png
      :width: 4.72721in
      :height: 4.6604in

5. Click the "Select operation" button on the "Work execution settings" popup screen.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/infrastructure_member/infrastructure_member_conductor_04.png
      :width: 4.72721in
      :height: 4.6604in

6. On the "Select operation" popup screen, select the "Common operation" record and click the "Confirm selection" button.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/infrastructure_member/infrastructure_member_conductor_05.png
      :width: 4.72721in
      :height: 4.6604in

7. Click the "Execute work" button on the "Work execution settings" popup screen.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/infrastructure_member/infrastructure_member_conductor_06.png
      :width: 4.72721in
      :height: 4.6604in

8. Confirm that "Completed normally" is displayed in the status.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/infrastructure_member/infrastructure_member_conductor_07.png
      :width: 4.72721in
      :height: 4.6604in


Checking AWS Resources (After Conductor Execution)
==================================================

1. Log in to the AWS Management Console.

      | URL: https://xxxxxxxxxxxx.signin.aws.amazon.com/console
      | User name: 1st-model-admin
      | Password: P@ssw0rd

2. | Go to "Services > CloudFormation > Stacks".
   | Filter by "aws-1st-model-01" and confirm that the following stacks have been created.

      | aws-1st-model-01-Create-User-infra-member
      | aws-1st-model-01-Create-User-infra-member-sub

3. | Go to "Services > IAM > Users".
   | Filter by "infra-member" and confirm that the following users have been created.

      | infra-member
      | infra-member-sub



