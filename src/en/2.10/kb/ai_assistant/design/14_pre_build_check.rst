=========================================
What to Confirm Before Starting the Build
=========================================

Overview
--------

Some of what was written in the design document changes once the build starts. This time, 6 designs changed in the build. For matters that can only be known from the real thing, have 'confirm in the build' written in the design document and confirm them in the first work of the build to reduce rework.
This section introduces the 6 designs that changed in the build as confirmation items.

Procedure
---------

The person who writes the design document proceeds in the following order.

1. Look for items in the design document that can only be known from the real thing. Versions of the execution environment, permissions, support deadlines, the place where work is executed, and the presence of manual work are easy items to find
2. Have the AI Assistant feature write 'confirm in the build' against those items
3. The person doing the build has the AI Assistant investigate and confirms them in the first work of the build

The designs that changed in the build this time are as follows.

.. list-table::
   :header-rows: 1

   * - Design
     - What Was Learned in the Build
     - Design That Does Not Work Well
   * - Create the Lambda zip (including PyMySQL) outside ITA and place it in a file item of a parameter sheet (ver9)
     - Manual work remained. To 'leave no manual work', only the .py is placed, and an ITA Playbook creates the zip inside the execution environment and places it in S3. Updates are done by updating the stack (S3ObjectVersion)
     - A design that assumes manual work in a process that is meant to be automated
   * - Create a self-signed certificate on the host OS of 04 (using delegate_to; ver10)
     - We understood that ITA passes only the connection information of the target host, and did not confirm whether delegate_to could connect to 04. Because openssl was available in the execution environment container, it was created inside the container and imported into ACM
     - A design that decides where work is executed before confirming what the execution environment can do
   * - Prefer amazon.aws modules for AWS operations (ver5)
     - The execution environment is fixed at Python 3.9 (ansible-core 2.15), and the usable versions go only up to amazon.aws 9.5.2 / community.aws 9.3.0. There are no modules for SSM Run Command, CloudFormation drift detection, or CloudWatch metrics, so they were covered with boto3 scripts
     - A design that decides modules are usable without confirming the correspondence between module versions and the execution environment
   * - RDS is MySQL 8.0 series (ver5 onward)
     - Standard support for Amazon RDS for MySQL 8.0 ended on 2026/7/31, and the migration target was set to 8.4.11. Compatibility with the 8.4 authentication method (caching_sha2_password) must also be confirmed
     - A design that decides the database version without confirming the support deadline
   * - Use one set of keys of the shared IAM user for the operations needed to build on AWS (ver8)
     - Unlike the environment-side documents, the user was not in any group, and only CloudFormation and EC2 in Tokyo were usable. We had permissions for S3, RDS, load balancers, IAM, and so on added, and for IAM changed to a form where a permissions boundary (Permissions boundary) is attached to roles
     - A design that decides the required permissions before confirming them against the real thing
   * - Attach a Schedule tag to EC2 and RDS and stop them automatically at 20:30 on weekdays (ver8)
     - EC2 stopped, but RDS did not stop even with the Schedule tag attached. The final method is as follows. EC2: stops at 20:30 on weekdays by the Schedule tag. RDS: outside the scope of the environment team's automatic stop. After the in-operation flag is lowered, automated operation checks every hour and stops it. RDS: when it starts automatically 7 days after being stopped, the same automated operation stops it. In addition, at the end of operation, the application-layer stack is deleted every time. That RDS starts automatically 7 days after being stopped was written in the ver8 design document, but whether it is covered by the Schedule tag remained unconfirmed even in ver10
     - A design that decides on a stopping mechanism without confirming that it works on the target resources

..

Points to Note
--------------

-  Treat matters that can only be confirmed with the real thing as provisional until they are confirmed. Have the AI Assistant write the confirmed results back into the design document.
-  The 'Design That Does Not Work Well' column becomes a checklist for when writing a design document.

