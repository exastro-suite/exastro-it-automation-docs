=================
Loading Test Data
=================

Overview
--------

Test data was loaded into RDS (orders, order lines, lost opportunities, stockouts, customers) and into the on-premises core database (categories, products, warehouses, inventory). The data does not need deep meaning. It was made in the simplest way that satisfies the rules of the design document, and all values were kept in the sheet.
This section introduces a way to load data so that the same data can be recreated any number of times.

Prerequisites
-------------

-  The schemas have been created (see ":doc:`/kb/ai_assistant/build/10_onprem_db_schema`" and ":doc:`/kb/ai_assistant/build/16_rds_schema`")
-  The product master and the inventory snapshot enter RDS through the integration (see ":doc:`/kb/ai_assistant/build/12_aws_integration`")

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are done by the AI Assistant feature, and steps without a tag are done by a person.

1. Instruct the AI Assistant to load the test data, and hand over the table definition document
2. (AI Assistant) Draft the volumes and states. This time: about 100,000 orders in one year (about 300 per day, varying by day of the week and season), 5 order lines on average, and 200 customer companies. Past orders are only in finished states, shipped or canceled. 10,000 products, 3 warehouses, 20 categories, and 30,000 inventory rows (products x warehouses). Products with zero inventory are mixed in at a ratio (3%) to reproduce stockouts
3. Check the draft and decide
4. (AI Assistant) Random numbers are generated as one stream from a seed string and used in a fixed order. The same seed gives the same data. This time, it was confirmed that the execution environment and the on-premises device produce the same data (even the number of zero-inventory products is the same)
5. (AI Assistant) The script that creates the data is Python with only the standard library. For RDS, a Playbook zips it and places it in S3, and it is run from EC2 through SSM. For on-premises, it is run on 03 through the root unix socket
6. (AI Assistant) Before loading, empty the target tables. The method differs between on-premises and RDS

   -  | On-premises (MariaDB): Empty the 6 tables with DELETE, and put them together with the INSERTs in one transaction. The tables are InnoDB, and it stops if the schema is not in its final form. Because DELETE and INSERT are done in one transaction, if it fails partway, everything can be restored with ROLLBACK
   -  | RDS (MySQL): DELETE from the child tables first and COMMIT. After that, INSERT month by month and COMMIT. Initialization and loading are separate transactions, so if it stops partway, it is not restored. If it stops, reload from initialization

7. (AI Assistant) With plan, output the current row counts and the expected counts after creating and counting. In the evaluation of apply, confirm that the loaded counts match the DB counts and that the number of rows that break the rules is 0 (7 items for on-premises, 15 items for RDS)

The on-premises master passed apply on the first try (day 17 from the start. Products 10,000, warehouses 3, inventory 30,000 rows, categories 20, zero-inventory products 290). Creating and running the SQL took less than 1 second.

Points to Note
--------------

-  A person hands over the input design documents (including the table definition document) to the AI Assistant each time.
-  Times are aligned to Japan time (+09:00 is specified for each connection).
-  Zero inventory is selected by ratio per product, not per row, and all rows of that product are set to 0. If it is set to 0 per row, products whose three warehouses are all 0 hardly appear.
-  Discontinued products were not created, because their handling had not been decided.
-  When recreating, running apply with the same sheet values returns the same data.
-  'It is restored even if it stops partway' holds only for tables that support transactions, such as InnoDB, and only when everything, including the operation that empties the tables, is done in one transaction. DDL such as TRUNCATE causes an implicit commit and cannot be rolled back. Even if an operation outside the transaction is included, restoration is not guaranteed. This time, TRUNCATE was not used, and DELETE was used.

