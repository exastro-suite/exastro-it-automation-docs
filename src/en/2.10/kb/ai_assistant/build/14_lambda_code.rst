==================================
Deploying and Updating Lambda Code
==================================

Overview
--------

The stack for the receiving process was first created with temporary code. The temporary code was replaced with the implementation code used for testing. A Playbook zipped the implementation code inside the execution environment and placed it in S3, and the stack update applied it to Lambda. There are 6 Lambda functions, and each function has its own file (handler.py).
This section describes how to place the code, and how to proceed with updates and tests.

Prerequisites
-------------

-  The stack for the receiving process has been created with temporary code (see ":doc:`/kb/ai_assistant/build/06_cloudformation_plan_apply`")
-  The design document does not describe how to deploy Lambda code (it only has the procedure for distribution to EC2)

Procedure
---------

Proceed in the following order. Steps marked "(AI Assistant)" are done by the AI Assistant feature, and steps without a tag are done by a person.

1. Give instructions to replace the Lambda code with the implementation code used for testing
2. (AI Assistant) Draft the items to be decided. The Lambda DB user changes from the admin user to a business user. The password is passed as a NoEcho parameter. The timeout and memory are decided after trying first and measuring
3. Review the draft and decide
4. (AI Assistant) Create handler.py for each function. The first version is 0.1.0
5. (AI Assistant) Run plan with the Playbook that places the code (confirm that the new version will be placed). Place the zip in S3 with apply
6. (AI Assistant) Update the stack for the receiving process with plan and apply. If only the S3 version ID changes, the functions are not recreated (see ":doc:`/kb/ai_assistant/build/08_change_set`")
7. (AI Assistant) Run the test. Temporarily turn on the cron of 04, and send real data: products once, and stock every minute. Check the import log with a read-only Playbook. Always stop the cron before stopping RDS
8. (AI Assistant) Draft the memory and timeout from the results. This time, memory usage was 97 to 100 MB (out of 128 MB), so the memory was set to 256 MB and the timeout to 30 seconds
9. Review the draft and decide

This time, the 2 receiving functions (stock-import and product-import) were tested first. The log showed 1 product import, 6 stock imports, 290 stockout starts, and 0 errors. The remaining 4 functions were tested after the RDS schema change (see ":doc:`/kb/ai_assistant/build/17_end_to_end_test`").

Points to Note
--------------

-  NoEcho is a feature that hides values on the CloudFormation screens and in responses. It is not a feature that stores secret values safely or limits who can read them. This time, the password was not output to Outputs or Metadata. However, the password is stored as is in the Lambda environment variables, so anyone with permission to read the Lambda configuration can see the value (remaining risk). When reusing this, consider limiting the people who have this permission, or using a dedicated mechanism for storing secret values (such as Secrets Manager).
-  In the change set, the resources that call Lambda were shown as "Replacement: Conditional". This happened when the value of the receiving process password (a NoEcho parameter) was changed and the 6 functions became Modify. The 7 rules and 7 permissions (Permission) that refer to the function Arn were shown as Conditional.
-  In the Details of the change set, the cause was a reference to functions that are not recreated (ResourceReference or ResourceAttribute).
-  A change to environment variables alone does not always replace the Permission. "Conditional" means that replacement is possible. In the change set, check the logical ID, the changed properties, and the cause (ChangeSource and CausingEntity).
-  Stopping every "Conditional" would also stop correct updates. This time, the evaluation lets through the ones whose cause is 'only references to resources that are not recreated', and stops all other "Conditional" and "Replacement" items. The "Conditional" items that were let through, and their causes, are displayed.
-  The Playbook that places the code does not check Python syntax. Syntax errors are found in the code test.
-  The design document did not describe how to deploy Lambda code. This method was decided during the build. It will also be written back to the design document (see ":doc:`/kb/ai_assistant/design/14_pre_build_check`" in the :doc:`/kb/ai_assistant/design/index` part).
-  Stock files with an old generation time are not imported, and are moved to the processed location. Files that arrive in duplicate are not processed, and are recorded as anomalies.

