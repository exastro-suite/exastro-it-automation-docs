========================
AWS Admin Infrastructure
========================

Updating Common Parameters
==========================

1. Log in to ITA as the "1st model administrator".

   .. tip::
      | Executor: 1st model administrator
      | User name: ita-1st-admin
      | Password: password

2. Click the "Infrastructure management" icon in the main menu.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin_base/parameter_update_01.png
      :width: 4.72721in
      :height: 4.6604in

3. Go to "Common parameters" and click the "Filter" button.
4. Check all records and click the "Edit" button.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin_base/parameter_update_02.png
      :width: 4.72721in
      :height: 4.6604in

5. Enter values for all items and click the "Edit confirmation" button.

   .. tip::
      - Changes required
         - "System name": enter any value using alphanumeric characters and hyphens
         - "Account ID": enter 12 digits
      - Optional changes
         - "Stack creation region"
         - "System environment" to "Cost center"

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin_base/parameter_update_03.png
      :width: 4.72721in
      :height: 4.6604in

6. Click the "Apply edit" button in the "Edit confirmation" popup screen.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin_base/parameter_update_04.png
      :width: 4.72721in
      :height: 4.6604in


Configuring AWS Credential Management
=====================================

1. Log in to ITA as the "1st model administrator".

   .. tip::
      | Executor: 1st model administrator
      | User name: ita-1st-admin
      | Password: password

2. Click the "AWS credential management" icon in the main menu.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin_base/authentication_information_settings_01.png
      :width: 4.72721in
      :height: 4.6604in

3. Go to "AWS administrator [Authentication]" and click the "Filter" button.

4. Check all records and click the "Edit" button.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin_base/authentication_information_settings_02.png
      :width: 4.72721in
      :height: 4.6604in

5. For all records, enter the access key and secret access key obtained in "II. 1st Model Deployment Procedure / 1. Deployment Preparation (3/3)" into "Access key ID" and "Secret access key", and click the "Edit confirmation" button.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin_base/authentication_information_settings_03.png
      :width: 4.72721in
      :height: 4.6604in

6. Click the "Apply edit" button in the "Edit confirmation" popup screen.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin_base/authentication_information_settings_04.png
      :width: 4.72721in
      :height: 4.6604in


Checking AWS Resources
======================

1. Log in to the AWS Management Console.

      | URL: https://xxxxxxxxxxxx.signin.aws.amazon.com/console
      | User name: 1st-model-admin
      | Password: P@ssw0rd

2. | Go to "Services > CloudFormation > Stacks".
   | Filter by "aws-1st-model-01" and confirm that the following stacks have not been created.
   
      aws-1st-model-01-AwsAdmin-Group

3. | Go to "Services > IAM > User groups".
   | Filter by "CS-1st-" and confirm that the following user groups have not been created.
   
      CS-1st-AWS-Admin-Group


Executing the Conductor
=======================

1. Log in to ITA as the "1st model administrator".
   
   .. tip::
      | Executor: 1st model administrator
      | User name: ita-1st-admin
      | Password: password

2. Click the "Conductor" icon in the main menu.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin_base/admin_base_conductor_01.png
      :width: 4.72721in
      :height: 4.6604in

3. | On the "Conductor class list" screen, click the "Details" button of the record whose "Conductor name" is "AWS admin infrastructure / Build/Update".
   | Searching by "Conductor name" in the filter helps avoid mistakes.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin_base/admin_base_conductor_02.png
      :width: 4.72721in
      :height: 4.6604in

4. Click the "Execute work" button on the "Conductor class edit/execute" screen.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin_base/admin_base_conductor_03.png
      :width: 4.72721in
      :height: 4.6604in

5. Click the "Select operation" button on the "Work execution settings" popup screen.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin_base/admin_base_conductor_04.png
      :width: 4.72721in
      :height: 4.6604in

6. On the "Select operation" popup screen, select the "Common operation" record and click the "Confirm selection" button.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin_base/admin_base_conductor_05.png
      :width: 4.72721in
      :height: 4.6604in

7. Click the "Execute work" button on the "Work execution settings" popup screen.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin_base/admin_base_conductor_06.png
      :width: 4.72721in
      :height: 4.6604in

8. Confirm that "Completed normally" is displayed in the status.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/AWS_admin_base/admin_base_conductor_07.png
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
   
      aws-1st-model-01-AwsAdmin-Group

3. | Go to "Services > IAM > User groups".
   | Filter by "CS-1st-" and confirm that the following user groups have been created.
   
      CS-1st-AWS-Admin-Group

