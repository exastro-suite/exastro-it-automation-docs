==================================================================
Creating and Testing Playbooks and Parameter Sheets in Small Units
==================================================================

Overview
--------

ITA Playbooks and parameter sheets were created in small units, checked with plan, and then run with apply. This led to fewer failures and made causes easier to find. This time, there were 49 parameter sheets and 61 Movements.
This section introduces the rules for creating Playbooks and parameter sheets in small units.

Prerequisites
-------------

-  Basic usage of ITA Playbooks, parameter sheets, and Movements

Procedure
---------

Instruct the AI Assistant to create them under the following rules.

1. Create one sheet for one task. Name it 'system name, task, host'. The host is the target on which Ansible runs (localhost operates AWS from the execution environment. On-premises devices are accessed by SSH)
2. Separate by how it is run (plan and apply). Use different operations for plan rows and apply rows. Create a new operation for each execution
3. Arrange Playbooks in small parts. Use the order of input check, read, distribute, run through SSM, cleanup, and evaluation. Limit one registration to about 100 lines (an attempt to write about 150 lines at once timed out)
4. Decide the item names. Sheet values start with VAR\_, global variables start with GBL\_, and templates start with TPF\_. In Playbooks, write spaces before and after a variable
5. Follow the ITA rules. Empty items are not passed as variables, so write default values in the Playbook. on, off, yes, and no are passed as boolean values, so convert them back to words in the Playbook. Place files in file items. For sheets that already contain data, change them only by adding items
6. In the description field, write the task number, the design document section, the items held, and the items added later. In the row remarks, write the source that was copied
7. Create many read-only Movements. Make inspections and checks read-only
8. For verification Movements, reuse rows of existing sheets

Points to Note
--------------

-  With Ansible in the execution environment this time (ansible-core 2.15), an assembled expression cannot be passed to the that parameter of assert. Split assert by condition.
-  When updating a Playbook, if you forget to specify the file, only the description field changes and the body stays as before (no error occurs). After updating, check the body.
-  To prevent the conversation from filling up quickly, this time registrations and updates were limited to 3 per turn. This is not an ITA constraint. Before updating, re-read the last updated date and time.
-  When registering a Playbook, ITA checks the YAML structure. Long expressions pass if they are split into lists.
-  If a new operation is created for each execution, a record remains, and the execution can be reproduced just by copying rows with the same values.

