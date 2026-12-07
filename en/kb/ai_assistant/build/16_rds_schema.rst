================================================
Creating RDS Schemas and Checking the Connection
================================================

Overview
--------

The tables (10) of the design document were created in RDS (MySQL 8.4.11). RDS cannot be reached from on-premises, so the SQL was run from EC2 through SSM. It was built to give the same result however many times it runs, so that nothing breaks if it stops midway.
This section describes how to proceed with creating the schema in RDS.

Prerequisites
-------------

-  RDS and the application layer have been created as stacks (the application layer incurs charges each time it is created)
-  The table definition document in the design document

Procedure
---------

Proceed in the following order. Steps marked "(AI Assistant)" are done by the AI Assistant feature, and steps without a tag are done by a person.

1. Give instructions to create the schema in RDS, and hand over the table definition document
2. (AI Assistant) Create the SQL. The decisions are as follows

   -  | There are 10 tables. The common settings are InnoDB, utf8mb4, and the collation utf8mb4_ja_0900_as_cs. For the collation, first check whether it is available, and stop if it is not
   -  | Default values are set only for those in the definition document. No current-time default is set on items such as the creation date and time (because past dates are entered in the test data). No CHECK constraints are added. ON DELETE and ON UPDATE are not specified
   -  | Foreign keys are added where the DB should stop inconsistencies in the data created in AWS. They are not added to product codes (because products that are no longer handled may disappear from the copy). They are also not added to the table that records anomalies (because it records the anomalies themselves)

3. Review the draft and decide
4. (AI Assistant) Make it give the same result however many times it runs. Plan displays the list. Apply creates the tables if there are 0. If all are present, it succeeds without doing anything. If only some are present, it stops. No DROP is included
5. (AI Assistant) Manage the SQL with a template. The mechanism for running it with the admin user has the same form as on-premises (place a temporary file, and put the cleanup before the evaluation). Run it from 1 device only
6. (AI Assistant) In plan, the user that reads the DB is the business user (do not increase the number of times the admin password is passed)
7. (AI Assistant) The order is: application layer, RDS start, DB connection settings, schema plan, apply, plan again, RDS stop, application layer deletion

This time, all 15 evaluation items of apply passed (10 tables, 15 indexes, 7 foreign keys). The application layer ran for about 40 minutes, and RDS ran for about 30 minutes. Later, a mechanism for changing the schema was added, and it became 13 tables, 17 indexes, and 7 foreign keys.

Points to Note
--------------

-  Separate the SQL with ";" and run it one statement at a time. Do not put ";" in SQL comments.
-  Check the latest AMI of the application layer before recreating it.
-  Past dates are entered in the test data, so do not set a current-time default on the creation date and time.
-  Check the rerun after completion (ending with success and doing nothing) on the same occasion.

