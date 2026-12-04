=================
AWS Administrator
=================

Checking AWS Resources
======================

1. Log in to the AWS Management Console.
   
      | URL: https://xxxxxxxxxxxx.signin.aws.amazon.com/console
      | User name: 1st-model-admin
      | Password: P@ssw0rd

2. | Go to "Services > CloudFormation > Stacks".
   | Filter by "aws-1st-model-01" and confirm that the following stacks have not been created.

      | aws-1st-model-01-Create-User-aws-admin
      | aws-1st-model-01-Create-User-aws-admin-sub

3. | Go to "Services > IAM > Users".
   | Filter by "aws-admin" and confirm that the following users have not been created.

      | aws-admin
      | aws-admin-sub


Executing the Conductor
=======================

1. Log in to ITA as the "1st model administrator".

   .. tip::
      | Executor: 1st model administrator
      | User name: ita-1st-admin
      | Password: password

2. Click the "Conductor" icon in the main menu.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin/admin_conductor_01.png
      :width: 4.72721in
      :height: 4.6604in

3. | On the "Conductor class list" screen, click the "Details" button of the record whose "Conductor name" is "Create AWS administrator (IAM user, ITA user)".
   | Searching by "Conductor name" in the filter helps avoid mistakes.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin/admin_conductor_02.png
      :width: 4.72721in
      :height: 4.6604in

4. Click the "Execute work" button on the "Conductor class edit/execute" screen.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin/admin_conductor_03.png
      :width: 4.72721in
      :height: 4.6604in

5. Click the "Select operation" button on the "Work execution settings" popup screen.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin/admin_conductor_04.png
      :width: 4.72721in
      :height: 4.6604in

6. On the "Select operation" popup screen, select the "Common operation" record and click the "Confirm selection" button.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin/admin_conductor_05.png
      :width: 4.72721in
      :height: 4.6604in

7. Click the "Execute work" button on the "Work execution settings" popup screen.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin/admin_conductor_06.png
      :width: 4.72721in
      :height: 4.6604in

8. Confirm that "Completed normally" is displayed in the status.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin/admin_conductor_07.png
      :width: 4.72721in
      :height: 4.6604in


.. _aws_admin_aws_resource_check_after_conductor:

Checking AWS Resources (After Conductor Execution)
==================================================

1. Log in to the AWS Management Console.
   
      | URL: https://xxxxxxxxxxxx.signin.aws.amazon.com/console
      | User name: 1st-model-admin
      | Password: P@ssw0rd

2. | Go to "Services > CloudFormation > Stacks".
   | Filter by "aws-1st-model-01" and confirm that the following stacks have been created.

      | aws-1st-model-01-Create-User-aws-admin
      | aws-1st-model-01-Create-User-aws-admin-sub

3. | Go to "Services > IAM > Users".
   | Filter by "aws-admin" and confirm that the following users have been created.

      | aws-admin
      | aws-admin-sub

   | Select "aws-admin" and create an access key.

      | Make a note of the created access key and secret access key (\*1).


Configuring AWS Credential Management
=====================================

1. Log in to ITA as the "AWS administrator".
   
   .. tip::
      | Executor: AWS administrator
      | User name: aws-admin
      | Password: password

2. Click the "AWS credential management" icon in the main menu.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin/admin_authentication_infomation_settings_01.png
      :width: 4.72721in
      :height: 4.6604in

3. Go to "AWS administrator [Authentication]" and click the "Filter" button.

4. Check all records and click the "Edit" button.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin/admin_authentication_infomation_settings_02.png
      :width: 4.72721in
      :height: 4.6604in

5. For all records, enter the access key and secret access key noted in (\*1) of ":ref:`aws_admin_aws_resource_check_after_conductor`" into "Access key ID" and "Secret access key", and click the "Edit confirmation" button.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin/admin_authentication_infomation_settings_03.png
      :width: 4.72721in
      :height: 4.6604in

6. Click the "Apply edit" button in the "Edit confirmation" popup screen.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin/admin_authentication_infomation_settings_04.png
      :width: 4.72721in
      :height: 4.6604in


Obtaining the Webhook of the MS Teams Workflow
==============================================

.. note::
   | The Incoming Webhook of Teams has been retired.
   | To send notifications to Teams, set the Webhook URL issued by a Teams workflow.

| If you do not use the Teams notification function, this procedure is not required.
| The following steps are performed in the Teams application.
| As an example, the case where the "Send webhook alerts to a channel" template is selected is explained.

1. In the Teams side menu, select "... (More apps)" > "Workflows".

2. Select the template "Send webhook alerts to a channel", specify the destination team and channel, and click the "Save" button.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin/ms_teams_workflow_webhook_setting.png
      :width: 4.72721in

3. Click "Copy webhook link".

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin/ms_teams_workflow_webhook_link.png
      :width: 4.72721in

4. If the notification destination differs for each operation, obtain the MS Teams Webhook for each.



   | Reference URL (Send messages in Teams using incoming webhooks):
   | https://support.microsoft.com/ja-jp/workflows/send-messages-in-teams-using-incoming-webhooks


Updating the MS Teams Menu
==========================

If you do not use the Teams notification function, this procedure is not required.

1. Log in to ITA as the "AWS administrator".
   
   .. tip::
      | Executor: AWS administrator
      | User name: aws-admin
      | Password: password

2. Click the "Notification destination management" icon in the main menu.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin/ms_teams_menu_update_01.png
      :width: 4.72721in
      :height: 4.6604in

3. Go to "MS Teams" and click the "Filter" button.
4. Check the records of the "Operation name" for which Teams notifications are sent and click the "Edit" button.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin/ms_teams_menu_update_02.png
      :width: 4.72721in
      :height: 4.6604in

5. Enter the Webhook obtained in each Teams in "Webhook" of the record for each operation and click the "Edit confirmation" button.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin/ms_teams_menu_update_03.png
      :width: 4.72721in
      :height: 4.6604in

6. Click the "Apply edit" button in the "Edit confirmation" popup screen.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin/ms_teams_menu_update_04.png
      :width: 4.72721in
      :height: 4.6604in



