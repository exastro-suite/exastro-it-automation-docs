==============================================
Confirming Constraints and Rules Before Design
==============================================

Overview
--------

During the design period, the design had to be changed each time environment constraints or rules became known. Confirming with the environment team before the design reduces the number of changes.
This section introduces the constraints and rules that affected this design as a list of items to confirm.

Procedure
---------

Before the design, the person who creates the design document confirms the following items with the environment team.

.. list-table::
   :header-rows: 1

   * - Item to confirm
     - Answer this time
     - Affected version
   * - Direction of communication
     - Integration traffic between sites is one-way only, originating from the on-premises side. Connections from AWS to the on-premises side are not accepted. Traffic within the system, such as access from users to the ALB, is designed separately
     - From ver1
   * - Usable build methods
     - Ansible Legacy mode only. Terraform cannot be selected
     - ver2
   * - Whether an agent can be placed inside AWS
     - It cannot. External exposure of the on-premises ITA would be required
     - ver3
   * - Configuration of the existing AWS environment
     - No NAT Gateway. Public IPs are attached to VMs through an Internet Gateway
     - ver6
   * - Usable keys and key rules
     - One key pair of a shared IAM user prepared by the environment side. Keys are recreated every 180 days. Request the environment team before the expiration
     - ver8
   * - Rules against exposure
     - Fixed in the template of this design: do not write 0.0.0.0/0 or ::/0 in the inbound rules of the RDS Security Group (the only allowed source is a Security Group reference). S3 Block Public Access. RDS public access disabled. Resources of the environment team are verified by inspection: the inbound rules of the Security Groups for the ALB, Web/AP, and Lambda must not allow 0.0.0.0/0, ::/0, or SSH (port 22), and VPC flow logs
     - ver8, build
   * - Automatic stop rules
     - The design had a Schedule tag attached to EC2 and RDS, with a stop at 20:30 on weekdays (the ver8 proposal). During the build, it became clear that RDS is not covered by the environment team's automatic stop and does not stop. The final method is as follows.

       EC2: Stops at 20:30 on weekdays by the Schedule tag (it also stopped during the build).

       RDS: Not covered by the environment team's automatic stop. After the operating flag is lowered, the automated operation checks every hour and stops it.

       RDS: If it starts automatically 7 days after being stopped, the same automated operation stops it
     - ver8 (proposal), build (final)
   * - SSH authentication method
     - Continue root password authentication for the time being (migration to key authentication is postponed). Migration to key authentication was written from ver1, and in ver5 whether to migrate to key authentication, and whether the migration targets are all devices or only 04, were listed as items to consider. In ver6, it was decided to continue for the time being
     - ver6
   * - Whether a dedicated VPC can be provided
     - At the end of the design (ver10), it became known that the environment team would prepare a dedicated VPC. At the start of the build, a VPC dedicated to this system had been prepared. This design does not create the VPC itself
     - ver10
   * - Whether a proxy is required for outbound communication
     - All traffic goes through the proxy. It is passed to the agent through the systemd settings
     - ver10
   * - Whether a dedicated workspace can be created
     - It can. Assets and execution engines are separated from the existing environment
     - ver10
   * - Who prepares the network and who creates it
     - Prepared by the environment team: VPC, subnets, Internet Gateway, route tables, flow logs, Security Groups (for ALB, Web/AP, and Lambda). Created with our own CloudFormation: the S3 VPC endpoint and the Security Group for RDS
     - Start of the build
   * - Who manages IAM and who creates it
     - Managed by the environment team: the shared IAM user. Created with our own CloudFormation: the IAM roles for Lambda and EC2 (with a permissions boundary attached)
     - Start of the build
   * - Permissions to create IAM roles and to pass roles (iam:PassRole)
     - The shared user's permissions covered only CloudFormation and EC2 in Tokyo. Permissions were added, and creating IAM roles was allowed with a permissions boundary attached
     - Start of the build

..

Things that can be found by examining the actual environment, such as device specifications and the OS, are investigated by the AI Assistant (see ":doc:`/kb/ai_assistant/design/07_environment_survey`").

Points to Note
--------------

-  Confirm rules and constraints at the start of the design. This time, in ver5 the design split the AWS access keys into three by purpose (for integration and monitoring, for deployment, and for building), but the environment-side rule (one key pair for the shared user) became known in ver8, and this was no longer possible.
-  Also confirm, before the design, the constraints that depend on the version of the AI Assistant feature. This time, it was after the first version (ver1) had been created that it became clear Terraform could not be selected.
-  For things managed by the environment team, such as a VPC, distinguish between 'usable' and 'can be created by us'. When the design document says 'create new', state who creates it. This time, ver10 said 'create a new dedicated one', but in practice the environment team prepared it.

