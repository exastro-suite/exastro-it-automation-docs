===========================================
Scope of Automation and Work Done by People
===========================================

Overview
--------

In operations automation, the AI Assistant feature registered many settings and read records through MCP operations. However, there were things the MCP operations available in this environment could not do, and a person did them on the ITA screens or on the servers.
This section sorts out what could be done, what could not be done, and what people do. What cannot be done is limited to the scope of the MCP operations available in this environment. It may change depending on the ITA version, permissions, and the tools used.

Prerequisites
-------------

-  The AI Assistant uses ITA's MCP operations with the user's permissions
-  A person can access the ITA screens, device 04, and the ITA server

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are performed by the AI Assistant, and steps without a tag are performed by a person.

1. Tell the AI Assistant what you want to automate, and if there is anything to be created on the screens, instruct it to create a list
2. (AI Assistant) Create a list of what is to be created on the screens, and a guide. For a Conductor, create a guide (JSON) on how to arrange it
3. Look at the guide and create the items on the screens
4. (AI Assistant) Read what was created through MCP operations, and check that it matches the guide
5. (AI Assistant) Register the other settings through MCP operations

The following shows what could and could not be done with the MCP operations available in this environment.

.. list-table::
   :header-rows: 1

   * - Category
     - Description
   * - Could do
     - Register OASE labels, labeling, filters, actions, and rules
   * - Could do
     - Register and update scheduled execution
   * - Could do
     - Register parameter sheets, Playbooks, Movements, and operations. Execute a Movement
   * - Could do
     - Read evaluation results (records of rule matches), Conductor execution history, Conductor definitions, and the AI request sheet
   * - Could not do
     - Create a Conductor (it was created on the screen by importing JSON)
   * - Could not do
     - Register OASE event collection (it was registered on the screen)
   * - Could not do
     - Read the event history (it was viewed on the screen)

..

The work done by people is as follows.

.. list-table::
   :header-rows: 1

   * - Work
     - Description
   * - Screen work
     - Create Conductors. Register event collection. Issue tokens. Mark items in the action-required list as handled. Check the web screens
   * - Server work
     - Start the agent and enter the token on 04. Check the containers on the ITA server and restart the evaluation process (see ":doc:`/kb/ai_assistant/operation/12_judgment_stopped`")
   * - Requests
     - Requests to the environment team to add permissions or configure the agent
   * - Decisions
     - Costs, policies, permissions, and whether to adopt proposed responses
   * - Entering secret values
     - Access keys, passwords, and tokens (see ":doc:`/kb/ai_assistant/operation/11_secret_protection`")

..

Points to Note
--------------

-  The AI Assistant does not act without instructions from a person. It also starts investigating only when a person instructs it.
-  The AI Assistant operates through ITA's functions. It cannot access the server on which ITA runs.
-  For items created on the screens, keep a guide. When rebuilding, the same items can be created on the screens (see ":doc:`/kb/ai_assistant/operation/13_rebuildable_config`").
-  The event history cannot be read through MCP operations, so a person views it on the screen and tells the AI Assistant (see ":doc:`/kb/ai_assistant/operation/07_event_not_matched`").

