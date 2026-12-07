========================
Protecting Secret Values
========================

Overview
--------

Confidential values such as AWS access keys and passwords were entered by a person into confidential global variables from the ITA screen. They were not exposed in the conversation with the AI, and they were not held in sheets. Even so, secret values may still appear in execution logs.
This section introduces how to protect secret values and the incidents that can occur.

Prerequisites
-------------

-  Confidential values are entered by a person from the ITA screen (see ":doc:`/kb/ai_assistant/design/04_role_sharing`")

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are performed by the AI Assistant, and steps without a tag are performed by a person.

1. Enter the confidential values into confidential global variables from the ITA screen
2. (AI Assistant) Handle only things other than the values (variable names and purposes)
3. (AI Assistant) Add no_log to tasks that handle secrets. Do not use ITA standard Playbooks that do not have no_log
4. (AI Assistant) Do not hold confidential values in sheets. Do not put confidential values or account IDs in data sheets either
5. (AI Assistant) When passing a password to EC2, place two temporary files under deploy/tmp/ in S3 (one for administration and one for the application). Pass the value through standard input, and do not put it in command arguments. EC2 imports them. After use, delete all versions and delete markers by specifying each version, retrieve the list again, and confirm that none remain (0 items). Also delete the temporary files placed on EC2
6. (AI Assistant) After execution, check that no secret values remain (for example, that the SSM history contains 0 passwords)

Points to Note
--------------

-  The value of a confidential global variable looks empty on the screen and when read. It is actually stored. Even if it looks empty, do not overwrite it. If it is overwritten by mistake, the old value cannot be restored. This time, on day 21 from the start, a password was overwritten by mistake, and the values in Lambda and RDS became inconsistent.
-  Whether a value matches the real one cannot be checked unless a mechanism is built to compare values without showing them.
-  ITA passes a variable's value only when the variable is written in a Playbook task. When it was written only inside an expression, the value was not passed (the first plan of the DB connection settings).
-  If you forget to add no_log, values such as access keys and secrets appear in the execution log. Account IDs (12-digit numbers) may also appear in the execution log. Include processing that masks the output in the Playbook.
-  Execution logs cannot be deleted by operations of the AI Assistant. They remain until they are deleted according to the ITA retention settings (operation deletion management). The settings of this environment are 3,600 days for logical deletion and 7,200 days for physical deletion. Ask the ITA administrator whether they can be deleted sooner.
-  If a key that can actually be used appears in an execution log, treat it as leaked. A person checks the impact, and the old key is disabled after switching to a new key is complete. Limit the people who can view the logs. If it was an expired key for testing, record that fact. For the procedure, see ":doc:`/kb/ai_assistant/operation/11_secret_protection`".
-  Rules are not followed just by writing them down. Turn them into specific check items and confirm them at the start of the build (see ":doc:`/kb/ai_assistant/design/13_design_rules`").

Protecting Temporary Files in S3
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

-  Protections implemented

   -  | The bucket is configured with Block Public Access (4 items), ACLs disabled, SSE-S3 encryption, versioning, and denial of non-TLS access.
   -  The EC2 role can read only GetObject on deploy/.
   -  | In the cleanup, old versions and delete markers are also deleted, and it is evaluated that none remain (0 items).
   -  | After execution, it was confirmed that the SSM history (commands and output) contains 0 passwords (2 hours' worth).

-  Remaining risks (what was not implemented)

   -  | While a temporary file exists (from placement to deletion), it is visible to principals that can read deploy/. A permission narrowed to deploy/tmp/ only has not been set.
   -  | Encryption uses the bucket default SSE-S3, and a KMS key is not used.

