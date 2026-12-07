============================================
Implementing On-Premises Business Processing
============================================

Overview
--------

The on-premises business processing, 01 (business API) and 02 (batch), was built with the Python standard library and a PyMySQL that was brought in. A table for numbering shipping instruction numbers was added to the schema on 03, and DB users were created for each purpose.
This section introduces how to build the business processing and how to proceed with testing.

   Note: The API on 01 can be called by anyone on a device that can reach it over the network, with no authentication. Use it only in an isolated test environment. Do not reuse the settings as they are for production or a wide network.

Prerequisites
-------------

-  The schema (see ":doc:`/kb/ai_assistant/build/10_onprem_db_schema`") and the integration mechanism (see ":doc:`/kb/ai_assistant/build/12_aws_integration`")
-  01, 02, and 03 are RHEL 9.4 with Python 3.9

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are done by the AI Assistant feature, and steps without a tag are done by a person.

1. Instruct the AI Assistant to build the business processing of 01 and 02, and hand over the design document
2. (AI Assistant) Draft the items to be decided. Both 01 and 02 use Python 3.9 and the standard library, and PyMySQL is brought in as a zip (the OS's own is not touched). No web framework is used. 02 runs every minute from cron, in the order of cancellation, import, and allocation. Shipping instructions and shipping completions are issued by business users from the screen or the API of 01. The shipping instruction number is created with the numbering table on 03. 01 has no login for now, and only the place where authentication will be added is left
3. Check the draft and decide
4. Enter the passwords of the DB users for the API and for the batch into confidential global variables from the ITA screen
5. (AI Assistant) Add the numbering table to the schema on 03. Create the DB users separately for the API and for the batch
6. (AI Assistant) Deploy the application with the configuration Playbook and the four common Playbooks (check, zip, place, evaluate). The evaluation has 11 items. In the first deployment, the business API on 01 is started, and cron on 02 is left stopped
7. (AI Assistant) Test it. Turn on cron on 02, and confirm that full allocation of order lines and cancellation work. For 01, do not call the API directly from ITA. Test shipping instructions and shipping completions by calling 127.0.0.1 on 01 itself. The shipping completion notification was sent by 04, and it got as far as 'partially shipped' in AWS
8. (AI Assistant) After the test ends, stop cron. Just before stopping it, confirm that there are 0 unprocessed items

Points to Note
--------------

-  The API on 01 is used only in an isolated test environment. It is not used for production work or for exposure to a wide network. Do not use it in operation until authentication and a limit on the reachable range (a host firewall or a network-side firewall) are added.
-  The API on 01 has no login (no authentication) and listens on all addresses. Internal users use the external-facing address of 01. The source address and the operation are recorded in the log, but who performed the operation is not recorded.
-  The reachable range is not narrowed with a firewall. The design decided 'enforcement by a firewall is not performed and is limited to agreements in design and operation', and the host firewall of 01 is not used either. Therefore, anyone can call the API from a device that can reach 01 over the network.
-  The listening address is not fixed to a specific IP.
-  A confidential global variable was once overwritten with a new value by mistake, and Lambda had the new value while RDS had the old value. The administrator user was set to the new value by applying the data store, the application tier was created, and then the DB connection settings were applied to align them. The value of a confidential global variable looks empty on the screen and when read, but it is set. Do not overwrite it (see ":doc:`/kb/ai_assistant/build/20_secret_protection`").
-  On a new RDS, always run the schema change after creating the schema.
-  When recreating or initializing AWS, also initialize the on-premises core database. Do it after stopping the integration cron and the batch cron.
-  Expired test orders may remain in S3. They are recorded as an integration error the next time the integration starts. They are deleted after 7 days on the S3 side.

