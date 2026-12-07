==========================================
Keeping Operation Settings Easy to Rebuild
==========================================

Overview
--------

For the operation settings, we decided what to keep where, so that they can be rebuilt. Values are kept in parameter sheets, and procedures are kept in Playbooks (no values are written in them). For Conductors, a guide on how to arrange them is kept.
This section introduces what is kept where, and how to proceed when adding new automation.

Prerequisites
-------------

-  Use the rules for creating Playbooks, parameter sheets, and Movements in small units (see ":doc:`/kb/ai_assistant/build/21_small_iteration`" in the :doc:`/kb/ai_assistant/build/index` part)

Procedure
---------

What is kept where is as follows.

.. list-table::
   :header-rows: 1

   * - What to keep
     - Where
     - Example
   * - Values that can be changed
     - Parameter sheet
     - Running flag, expected value for checks, expiry date, warning days
   * - Procedures
     - Playbook (no values are written; they are received as variables)
     - Reloading, checks
   * - Code for the status list
     - Template. When it is changed, the version is raised
     - The version was also raised when the running flag was added to the ID
   * - Conductor
     - Guide on how to arrange (JSON), and what was created on the screen
     - 8 Conductors
   * - OASE settings
     - Registered through MCP operations
     - 15 labelings, 8 filters, 4 actions, 8 rules
   * - Secret values
     - Confidential global variables
     - Access keys, passwords
   * - Work notes and procedure documents
     - Data sheets for handover
     - Work notes, procedure documents for starting and ending operation

..

When adding new automation, proceed in the following order. Steps marked (AI Assistant) are performed by the AI Assistant, and steps without a tag are performed by a person.

1. Tell the AI Assistant the automation you want to add
2. (AI Assistant) Draft the sheets, Playbooks, Conductors, and OASE settings according to the rules for what to keep where. First look for whether existing parts are sufficient
3. Check the draft and decide
4. (AI Assistant) Register the sheets and Playbooks
5. Look at the guide and create the Conductor on the screen
6. (AI Assistant) Register the OASE settings and the scheduled execution
7. (AI Assistant) Deliberately cause an anomaly and check (see ":doc:`/kb/ai_assistant/operation/09_failure_injection_test`")
8. (AI Assistant) Record it in the procedure documents and the handover documents

Points to Note
--------------

-  Create one sheet for each piece of work. Separate the rows by how it is run (plan and apply).
-  Align the beginning of names (VAR\_ for sheet values, GBL\_ for global variables, TPF\_ for templates).
-  Do not keep secret values in sheets.
-  In the description field, write the work number, the design document section, and the items kept, and in the remarks of each row, write where it was copied from.
-  Create a good number of read-only Movements.
-  Create a new operation for each execution. A record remains, and it can be reproduced just by copying rows with the same values.
-  For values with an expiry (the expiry of an access key), keep the date in the sheet. When the key is recreated, correct the date (see ":doc:`/kb/ai_assistant/operation/01_flow`").
-  When the ITA version changes, tool names and the file extensions that can be registered may change. After replacing the version, check again (see ":doc:`/kb/ai_assistant/build/04_runtime_agent`" in the :doc:`/kb/ai_assistant/build/index` part).

