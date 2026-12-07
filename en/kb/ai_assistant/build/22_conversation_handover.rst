=======================================
Automatic Conversation Handover Feature
=======================================

Overview
--------

The build continues for a long time, so the conversation with the AI Assistant feature also becomes long. If a conversation becomes too long, no further progress can be made in it. With the automatic conversation handover feature, a selection screen appears when the conversation becomes long. When you select 'Summarize and continue in a new chat', a summary is created and a new chat starts.
This section introduces the screen shown when a handover occurs, what is carried over, and what must be supplemented.

Prerequisites
-------------

-  The AI Assistant feature of ITA is in use
-  The actual materials are placed in the handover data sheet created this time (not placed in the conversation). This data sheet is not a standard ITA feature

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are performed by the AI Assistant, and steps without a tag are performed by a person. Step 1 is not started by a person's instruction but begins when the conversation becomes long.

1. (AI Assistant) When the conversation becomes long and exceeds the upper limit of what the AI can read at one time, the 'The conversation has become long' screen is displayed. Select either 'Summarize and continue in a new chat' or 'End the conversation'

.. image:: /images/ja/knowledge/ai_assistant_build/22_conversation_handover_1.png
   :alt: Screen shown when the conversation becomes long

2. Select 'Summarize and continue in a new chat'. A request that could not be sent is also sent in the new chat
3. (AI Assistant) Create a summary and continue in a new chat. The banner at the top of the screen shows 'The previous conversation became long, so a new chat was started with the summary carried over. You can check the previous conversation in the conversation history.' A request that could not be sent is shown in the banner as 'Request to continue handling'. The summary can be viewed under 'Summary of the previous conversation' in the banner

.. image:: /images/ja/knowledge/ai_assistant_build/22_conversation_handover_2.png
   :alt: Banner shown at the top of the new chat

4. (AI Assistant) Read the summary and the handover data sheet, state what to do next, and wait for instructions. Do not repeat operations that were already executed. Re-read operations whose results are not visible from the actual environment
5. Pass again the files that are not included in the summary
6. Check what to do next and give instructions. If anything decided or any remaining work is missing, tell the AI Assistant

Points to Note
--------------

-  If you select 'End the conversation', no summary is created and nothing is carried over to a new chat. Whichever you select, that chat can be checked in the conversation history.
-  Some things are not carried over. They are the actual files, the execution results of tools, the details in the middle of the conversation, and the choices made by a person.
-  For an operation whose execution result is not visible, the summary states 'the result is not visible'. In that case, the AI Assistant re-reads it from the actual environment.
-  The full text of the previous conversation remains in the 'Conversation history' tab.
-  Place the actual materials in the handover data sheet. This data sheet is not a standard ITA feature. It was created this time to hold the materials (Markdown files) and descriptions. If the table-of-contents material states the reading order and the rules to follow, a new conversation does not lose track of where things are.
-  Materials were split so that each is at most 8 KB. This is not an ITA constraint but a rule used this time so that the conversation does not fill up quickly. The ITA constraints are 2 MB for a file and 4,000 bytes for the description field.
-  When you want to split a conversation yourself, use 'New chat'. In this build, the design document conversation and the build conversation were separated.
-  Even during the build, a conversation was cut off midway, and work was resumed the next day from the handover data sheet. Before a conversation grows large, split it and keep a record.

