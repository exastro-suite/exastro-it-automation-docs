=========================================
Protecting Secret Values During Operation
=========================================

Overview
--------

In operations, OASE agent tokens and access keys are handled. A person enters the values, and they are not given to the AI Assistant. They are also not written in documents, records, or AI requests.
This section introduces how to protect secret values during operation, and what to do when a usable key appears in a log. For the rules during the build, see ":doc:`/kb/ai_assistant/build/20_secret_protection`" in the :doc:`/kb/ai_assistant/build/index` part.

Prerequisites
-------------

-  A person enters secret values on the ITA screens and on 04 (see ":doc:`/kb/ai_assistant/design/04_role_sharing`" in the :doc:`/kb/ai_assistant/design/index` part)

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are performed by the AI Assistant, and steps without a tag are performed by a person.

1. Tell the AI Assistant about the work that handles secret values. Do not give it the values
2. (AI Assistant) Guide the person to the places where the values are needed (confidential global variables, configuration files) and how to enter them. Add no_log to Playbooks that handle secrets, and display anything other than the values
3. Enter the values on the screens and on 04 (for a token, write it into the configuration file without showing it on the screen, and set the permissions to 600)
4. (AI Assistant) After execution, check that no values remain in the execution logs or records
5. Before handing logs or files to a person or another team, a person checks that they contain no values

If a usable key or value appears in a log or record, treat it as leaked. Proceed in the following order.

1.  (AI Assistant) If you notice that a secret value appears in an execution log or record, tell the person. Do not copy the value (if the person noticed first, start from step 2)
2.  Check whether it is usable, or a revoked one used for testing. If it is a revoked one used for testing, note that in the record and finish
3.  Treat a usable one as leaked, and check the impact on Movements, cron jobs, and integrations that use that key
4.  (AI Assistant) Draft a plan that covers where the key is used, the order of switching, and what will stop during the switch
5.  Check the plan and decide the date and time of the switch
6.  (Environment team) Create a new key
7.  Enter the new value on the ITA screen
8.  (AI Assistant) Run the placement and connectivity checks
9.  When the checks pass, ask the environment team to disable the old key
10. Logs cannot be deleted immediately, so limit who can view the logs and record the range in which they can be viewed

For the procedure to recreate an access key, see ":doc:`/kb/ai_assistant/build/12_aws_integration`" in the :doc:`/kb/ai_assistant/build/index` part.

Points to Note
--------------

-  Token and access key values are not written in conversations with the AI Assistant or in handover documents.
-  The command that checks the OASE agent settings outputs the token. Do not run it without narrowing the output.
-  The operation that checks the import log is built so that it does not output the contents of the details.
-  When saving logs after the evaluation process has stopped, do not collect the list of environment variables or container settings, because they contain passwords (see ":doc:`/kb/ai_assistant/operation/12_judgment_stopped`").
-  Execution logs cannot be deleted through MCP operations. They remain until they are deleted according to ITA's retention settings (operation deletion management). In this environment, the settings are 3,600 days for logical deletion and 7,200 days for physical deletion. Ask the ITA administrator whether they can be deleted earlier. When a usable key appears, treat it as a leak, fix the Playbook immediately, and have a person decide on and proceed with recreating the key and disabling the old key. For recreation, disable the old key after switching to the new key is complete (see ":doc:`/kb/ai_assistant/build/20_secret_protection`" in the :doc:`/kb/ai_assistant/build/index` part).
-  There was no dedicated account for the token, and it was issued with the same account as the AI Assistant. If this token is deleted, all tokens of the same user become invalid (see ":doc:`/kb/ai_assistant/operation/06_oase_agent`").

