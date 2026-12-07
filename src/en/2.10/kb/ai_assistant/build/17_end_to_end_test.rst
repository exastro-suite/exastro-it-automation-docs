=======================================================
End-to-End Check of the AWS and On-Premises Integration
=======================================================

Overview
--------

RDS and the application layer were started, and the integration between AWS and on-premises was run end to end, from order receipt to shipment. With this, all 6 Lambda functions and the on-premises processes 01, 02, and 04 ran on the real system (day 22 from the start).
This section describes the order of the end-to-end test and how to proceed up to the cleanup.

Prerequisites
-------------

-  The RDS schema, the on-premises business processing, and the integration mechanism are ready (see ":doc:`/kb/ai_assistant/build/16_rds_schema`", ":doc:`/kb/ai_assistant/build/12_aws_integration`", and ":doc:`/kb/ai_assistant/build/13_business_processing`")
-  The test Playbooks (read-only ones and writing ones) have been created in advance

Procedure
---------

Proceed in the following order. Steps marked "(AI Assistant)" are done by the AI Assistant feature, and steps without a tag are done by a person.

1.  Give instructions to run the end-to-end test, and tell the scope to be tested
2.  (AI Assistant) Start RDS
3.  (AI Assistant) Update the data store stack, and create the application layer stack
4.  (AI Assistant) Apply the DB connection settings (16 evaluation items. Resolve the password mismatch)
5.  (AI Assistant) Apply the schema change (13 tables, 17 indexes, 7 foreign keys. 18 evaluation items)
6.  (AI Assistant) Deploy nginx and the web application (the evaluation has 6 items for nginx and 12 items for the web application)
7.  (AI Assistant) Load the test data into RDS (20 customers, 1 month of data. 17 evaluation items)
8.  (AI Assistant) Test the screens (17 steps: identify oneself, order, adjustment of excess, cancellation, inquiry, notices, proxy entry, action-required list, analysis, permission check)
9.  (AI Assistant) Start the integration. Enable the receiving process, and turn on the cron of 04 and 02. Orders proceed up to allocation completed
10. (AI Assistant) Test shipment. Issue a shipment instruction and a shipment completion through the API of 01. In AWS, the status becomes "partially shipped"
11. (AI Assistant) Test cancellation after export. In about 8 minutes, the status becomes "canceled"
12. (AI Assistant) Test expiration. Temporarily set the expiry to 3 minutes, and place orders while keeping the cron stopped. Both are "expired", and the orders become "canceled"
13. (AI Assistant) Clean up. Return the receiving process to disabled, and return the expiry to 30 minutes. Delete the application layer, and stop RDS

.. image:: /images/ja/knowledge/ai_assistant_build/17_end_to_end_test_1.svg
   :alt: Flow of the end-to-end test

Points to Note
--------------

-  Column names in the code were written without checking them against the table definitions in the design document, and the screen returned 500. When writing code, check it against the table definitions.
-  If you change how the tables on the screen are written, always run the screen test (because the read expressions stop).
-  Values changed for the test (the expiry, enabling the schedule) must always be returned during the cleanup.
-  Test orders remain in RDS. Decide in advance whether they may remain.
-  Create read-only Playbooks and writing Playbooks separately (read-only Playbooks need only light confirmation).

