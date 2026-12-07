============================================
Creating Schemas in the On-Premises Database
============================================

Overview
--------

In the on-premises core database (03, MariaDB), the tables from the design document (6 tables, 10 indexes, 6 foreign keys) were created. No new password was created. The SQL was run from SSH as root, through the unix socket.
This section introduces how to create a schema without breaking the existing environment.

Prerequisites
-------------

-  The table definition document in the design document
-  03 already has one database that belongs to a different system from this one

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are done by the AI Assistant feature, and steps without a tag are done by a person.

1. Instruct the AI Assistant to create the schema on 03, and hand over the table definition document
2. (AI Assistant) Check the state of 03 in a read-only way. This time, the OS, the MariaDB version, the character set, and the existing databases were checked. The database for this system did not exist yet
3. (AI Assistant) Draft the items to be decided. The database name. The naming rule for physical names (quantity ends with \_qty, date and time with \_at, status with \_status, category with \_type, code with \_code, the same as on the RDS side). The character set and collation were set to utf8mb4 and utf8mb4_bin. The case-sensitive behavior was aligned with the RDS side (utf8mb4_ja_0900_as_cs). The sort order and comparison rules are not necessarily the same. Be careful about this difference when comparing or sorting the integrated data. The engine is explicitly InnoDB, and default values are set only for the three inventory quantities
4. Check the draft and decide
5. (AI Assistant) Create the Playbooks in three parts. A Playbook that reads the state, a Playbook that applies, and a Playbook that evaluates. The apply Playbook places the SQL and runs it only when the database is empty, and always deletes the temporary folder
6. (AI Assistant) Handle the state in three cases. If it is empty, create. If it is already complete, do nothing. If it is partway, stop. DROP and IF NOT EXISTS are not used
7. (AI Assistant) Check the state with plan, and create with apply. The evaluation has 6 items (6 tables, 10 indexes, 6 foreign keys, the collation, and that the database of the other system is unchanged, and so on)

This time, plan and apply each passed on the first try (day 16 from the start).

Points to Note
--------------

-  The existing database of the other system is not touched. The evaluation confirms that it is unchanged.
-  The newer ITA does not accept the .sql extension. The SQL was registered with .txt.
-  Right after the link is made, the variable for the substitution value cannot be selected yet. It could be selected after waiting about 2 minutes.
-  Business users are not created during schema creation. They are created in a separate task for each purpose (see ":doc:`/kb/ai_assistant/build/13_business_processing`").

