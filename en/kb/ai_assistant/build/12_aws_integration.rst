===========================================
Building the Integration Mechanism with AWS
===========================================

Overview
--------

A mechanism that sends inventory and product master files from on-premises 04 to AWS S3 was installed in the order of credentials, scripts, and cron. Communication is one-way, starting from on-premises.
This section introduces the order of installing the mechanism and the points where problems occurred.

Prerequisites
-------------

-  The ITA agent is installed on 04
-  03 has the on-premises data (see ":doc:`/kb/ai_assistant/build/11_test_data`")
-  The S3 bucket is in the data store stack

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are done by the AI Assistant feature, and steps without a tag are done by a person.

1.  Instruct the AI Assistant to install the integration mechanism (credentials, scripts, cron)
2.  (AI Assistant) Place the credentials. From the access key in the confidential global variable, place the credentials file in /etc/aws/ on 04 (folder 700, file 600, owner root). Use the format of the AWS shared credentials file, and do not write the region. Set no_log on all tasks that handle secrets. ITA's standard Playbooks (such as Copy file) do not have no_log, so they are not used. This file is not in the standard location of the AWS SDK (.aws/ in the home directory). The integration script puts the value of AWS_CREDENTIALS_FILE in the configuration file (permission 600, owner root) into the environment variable AWS_SHARED_CREDENTIALS_FILE, removes AWS_PROFILE (so that the default profile is used), and then creates the boto3 client. The region is written to the configuration file as AWS_REGION from the sheet value, and the script explicitly passes this value to the boto3 client as region_name. Because cron runs as root, it can read both the credentials file and the configuration file
3.  Enter the password of the DB user for the integration into the confidential global variable from the ITA screen
4.  (AI Assistant) Create the DB user for the integration on 03. At first, it has read (SELECT) permission only
5.  (AI Assistant) Place the integration script on 04. Make it a single Python file. In the execution environment, zip the script and the required libraries (boto3, PyMySQL, and so on), send it to 04, and extract it (the old PyMySQL on 04 is not used). Settings are written in a configuration file with permission 600. Multiple launches are prevented with flock. The log is one line of JSON per run, and the password is not output
6.  (AI Assistant) The script is divided into check (up to creating the client, and does not send to S3) and send (sends to S3). First, use check to confirm that inventory and the product master can each be read
7.  (AI Assistant) For receiving, add write permission on the core database. The receiver chooses files that have not been imported from the S3 list, and loads each file in one transaction. Before loading, it checks the form of each item (the form of numbers, quantity, unit price, and time), and if any item does not match, that file fails. Order lines are loaded one row at a time with INSERT IGNORE. When a row was not inserted, it looks at SHOW WARNINGS right after that INSERT, and skips it only when all warnings are duplicates (1062). If there are other warnings (such as foreign keys), it fails and ROLLBACKs the whole file
8.  (AI Assistant) The copy from 04 to 05 uses rsync over SSH (one-way). The key is created on 04 and is not taken out. The receiving side on 05 is restricted to writing only, and files older than 7 days are deleted by cron
9.  (AI Assistant) Place cron. Ansible places one file in /etc/cron.d as a whole. Start and stop are switched by whether # is put at the beginning of the lines in the same file (the file is not deleted). Do not edit crontab by hand. Standard output is discarded, and standard error is appended to a file
10. (AI Assistant) Place cron in the stopped state (off) first. Turn it on only after the AWS side (RDS, application tier, receiving process) has been started. If it is turned on now, the receiving side is stopped and it keeps failing

.. image:: /images/ja/knowledge/ai_assistant_build/12_aws_integration_1.svg
   :alt: Integration mechanism (sending direction, receiving direction, copy)

Points to Note
--------------

-  community.general is not installed in the execution environment (json_query and similar cannot be used). What can be used is ansible.builtin, amazon.aws, and community.aws.
-  When ITA passes variables, on, off, yes, and no in the sheet are converted to booleans (true, false). Use words in the Playbook that are not read as booleans, such as enabled and disabled, send and skip, and found and missing.
-  The result of a skipped task also contains changed: false. In the display, tell them apart by looking at skipped.
-  When a Playbook is registered, ITA checks the YAML format. When there is ': ' in a list condition, enclose it in double quotes.
-  The sshd on 05 also refuses key authentication for users whose password field is '!'. For key-only users, set it to '*'.
-  boto3 outputs a warning that support for Python 3.9 will end. With cron, it is output to standard error every time, so run it with the warning suppressed.
-  INSERT IGNORE may pass problems other than duplicates as warnings. In the structure this time, warnings when a row was inserted (such as truncation or conversion) are not checked. They are reduced by checking the form of the items before loading, but not every warning that occurs on the DB side can be prevented (remaining risk). When reusing it, it is safer to check warnings right after each INSERT and to ROLLBACK the whole file if there is any warning other than the expected duplicates.
-  The access key placed on 04 belongs to the same shared IAM user as ITA, and its permissions are equally broad. This is due to a constraint of this environment, where the shared IAM user has only one key pair.

   -  | Measures taken: File permissions (folder 700, file 600, owner root). no_log on the tasks that handle secrets. The inspection checks the key expiration.
   -  | Recreating the key: The key expiration is determined by the environment rule (180 days). The key was not recreated during the build period. The inspection warns 30 days before the expiration, and the person who proceeds with the build asks the environment team to recreate it. A person enters the new value into the confidential global variable, and the AI Assistant applies the credentials placement again (a procedure document is available).
   -  | What has not been done (remaining risk): A key with narrowed permissions for 04 has not been created. A person who can become root on 04 can operate AWS with the same permissions as ITA.

