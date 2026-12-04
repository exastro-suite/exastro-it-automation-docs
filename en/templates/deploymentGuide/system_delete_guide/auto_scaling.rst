=========================
Auto-scaling Web System
=========================

Checking AWS Resources
======================

1. Log in to the AWS Management Console.

      | URL: https://xxxxxxxxxxxx.signin.aws.amazon.com/console
      | User name: 1st-model-admin
      | Password: P@ssw0rd

2. | Go to "Services > CloudFormation > Stacks".
   | Filter by "aws-1st-model-01" and confirm that the following stacks have been created.

      | aws-1st-model-01-1-KMS
      | aws-1st-model-01-2-S3
      | aws-1st-model-01-3-SNS
      | aws-1st-model-01-4-CloudTrail
      | aws-1st-model-01-5-Network
      | aws-1st-model-01-6-SecurityGroup
      | aws-1st-model-01-7-Bastion
      | aws-1st-model-01-8-AutoScale
      | aws-1st-model-01-9-VPCflowlogs
      | aws-1st-model-01-11-CloudWatchAlarm
      | aws-1st-model-01-12-WAF
      | aws-1st-model-01-13-Metricsfilter

3. | Go to "Services > EC2 > Instances".
   | Filter by "aws-1st-model-01" and confirm that the following EC2 instances have been created.

      | ec2-aws-1st-model-01-bas-001
      | ec2-aws-1st-model-01-web (4 instances)

4. Also check the following resources as needed.

   - VPC

      | vpc-aws-1st-model-01-001

   - Subnets

      | sub-aws-1st-model-01-public-001
      | sub-aws-1st-model-01-private-001
      | sub-aws-1st-model-01-private-002

   - Security groups

      | sgp-aws-1st-model-01-elb-001
      | sgp-aws-1st-model-01-scl-001
      | sgp-aws-1st-model-01-bas-001
      | aws-1st-model-01-Dev-BastionSecurityGroup
      | aws-1st-model-01-Dev-ELBSecurityGroup
      | aws-1st-model-01-Dev-ScaleoutSecurityGroup


Executing the Conductor
=======================

1. Log in to ITA as the "Infra administrator".

   .. tip::
      | Executor: Infra administrator
      | User name: infra-admin
      | Password: password

2. Click the "Conductor" icon in the main menu.

   .. figure:: /images/ja/templates/deploymentGuide/system_delete_guide/auto_scaling/auto_scaling_conductor_01.png
      :width: 4.72721in
      :height: 4.6604in

3. | On the "Conductor class list" screen, click the "Details" button of the record whose "Conductor name" is "Auto-scaling Web system / Delete".
   | Searching by "Conductor name" in the filter helps avoid mistakes.

   .. figure:: /images/ja/templates/deploymentGuide/system_delete_guide/auto_scaling/auto_scaling_conductor_02.png
      :width: 4.72721in
      :height: 4.6604in

4. Click the "Execute work" button on the "Conductor class edit/execute" screen.

   .. figure:: /images/ja/templates/deploymentGuide/system_delete_guide/auto_scaling/auto_scaling_conductor_03.png
      :width: 4.72721in
      :height: 4.6604in

5. Click the "Select operation" button on the "Work execution settings" popup screen.

   .. figure:: /images/ja/templates/deploymentGuide/system_delete_guide/auto_scaling/auto_scaling_conductor_04.png
      :width: 4.72721in
      :height: 4.6604in

6. On the "Select operation" popup screen, select the "Environment A (1st model)" record and click the "Confirm selection" button.

   .. figure:: /images/ja/templates/deploymentGuide/system_delete_guide/auto_scaling/auto_scaling_conductor_05.png
      :width: 4.72721in
      :height: 4.6604in

7. Click the "Execute work" button on the "Work execution settings" popup screen.

   .. figure:: /images/ja/templates/deploymentGuide/system_delete_guide/auto_scaling/auto_scaling_conductor_06.png
      :width: 4.72721in
      :height: 4.6604in

8. Confirm that "Completed normally" is displayed in the status.

   .. figure:: /images/ja/templates/deploymentGuide/system_delete_guide/auto_scaling/auto_scaling_conductor_07.png
      :width: 4.72721in
      :height: 4.6604in


Checking AWS Resources (After Executing the Conductor)
======================================================

1. Log in to the AWS Management Console.

      | URL: https://xxxxxxxxxxxx.signin.aws.amazon.com/console
      | User name: 1st-model-admin
      | Password: P@ssw0rd

2. | Go to "Services > CloudFormation > Stacks".
   | Filter by "aws-1st-model-01" and confirm that the following stacks have been deleted.

      | aws-1st-model-01-1-KMS
      | aws-1st-model-01-2-S3
      | aws-1st-model-01-3-SNS
      | aws-1st-model-01-4-CloudTrail
      | aws-1st-model-01-5-Network
      | aws-1st-model-01-6-SecurityGroup
      | aws-1st-model-01-7-Bastion
      | aws-1st-model-01-8-AutoScale
      | aws-1st-model-01-9-VPCflowlogs
      | aws-1st-model-01-11-CloudWatchAlarm
      | aws-1st-model-01-12-WAF
      | aws-1st-model-01-13-Metricsfilter

3. | Go to "Services > EC2 > Instances".
   | Filter by "aws-1st-model-01" and confirm that the following EC2 instances have been terminated.

      | ec2-aws-1st-model-01-bas-001
      | ec2-aws-1st-model-01-web (4 instances)

4. Also confirm, as needed, that the following resources have been deleted.

   - VPC

      | vpc-aws-1st-model-01-001

   - Subnets

      | sub-aws-1st-model-01-public-001
      | sub-aws-1st-model-01-private-001
      | sub-aws-1st-model-01-private-002

   - Security groups

      | sgp-aws-1st-model-01-elb-001
      | sgp-aws-1st-model-01-scl-001
      | sgp-aws-1st-model-01-bas-001
      | aws-1st-model-01-Dev-BastionSecurityGroup
      | aws-1st-model-01-Dev-ELBSecurityGroup
      | aws-1st-model-01-Dev-ScaleoutSecurityGroup
