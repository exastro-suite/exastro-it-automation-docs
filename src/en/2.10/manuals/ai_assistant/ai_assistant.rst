.. _ai_assistant_screen:

============
AI Assistant
============

Introduction
============

| This document describes the functions and operating methods of the ITA AI Assistant.

| The AI Assistant can be launched either from the :menuselection:`AI Assistant --> AI Assistant` menu, or from the :guilabel:`` icon on the ITA code editor screen.
| When launched from the menu, it performs various tasks using Exastro's functions.
| When launched from the code editor screen, it assists with code creation while referring to the information already registered in Exastro.

.. tip::
   | If the "Enter your request." text box is not displayed on the AI Assistant screen, you need to configure the AI service settings.
   | For details, see ":ref:`ai_service_settings`".

List of Supported Code Editors
------------------------------

| The screens supported by the ITA code editor are as follows.

.. list-table:: List of supported code editors
   :widths: 1 5 10
   :header-rows: 1
   :align: left

   * - No
     - Item name
     - Description
   * - 1
     - | Ansible-Legacy - Playbook files
     - | Provides a chat function for Playbooks.
   * - 2
     - | Ansible-Pioneer - Dialog files
     - | Provides a chat function for dialogue files.
   * - 3
     - | Ansible Common - Execution environment definition template list
       | OASE Management - Notification template (common)
       | OASE - Rule - Rule
     - | Provides a chat function for the Jinja2 format.
   * - 4
     - | Other code editor screens
     - | Functions as a normal chat.

Function and Screen Description
===============================

AI Assistant Screen
-------------------

| On this screen, you give instructions to the AI service and check the responses from the AI service.

Chat Screen
^^^^^^^^^^^

.. figure:: /images/ja/ai_assistant/ai_assistant/ai-assistant-ui-1.png
   :width: 1000px
   :alt: AI Assistant screen 1

.. figure:: /images/ja/ai_assistant/ai_assistant/ai-assistant-ui-2.png
   :width: 1000px
   :alt: AI Assistant screen 2

.. list-table:: AI Assistant screen item description
   :widths: 1 5 10
   :header-rows: 1
   :align: left

   * - No
     - Item name
     - Description
   * - 1
     - | Instruction input field
     - | Enter instructions for the AI.
   * - 2
     - | Add attachment () button
     - | Click to add a file to attach to the instructions for the AI.
   * - 3
     - | Send instruction () button
     - | Sends the instructions to the AI.
   * - 4
     - | Attachment
     - | The file name and file size of the attachment are displayed.
   * - 5
     - | AI analysis of attachment
     - | Specify whether to have the AI analyze the contents of the attachment (ON) or not (OFF).
       | Turn this ON if the AI needs to analyze the contents of the file to carry out the instructions.
       | The default is not to have the AI analyze it (OFF).
       | For details, see ":ref:`ai_assistant_attachment_file`".
   * - 6
     - | Attachment preview ()
     - | You can check the contents of the attachment.
   * - 7
     - | Remove attachment ()
     - | Removes the file from the attachments.
   * - 8
     - | AI service
     - | The AI service in use is displayed. It cannot be changed in the middle of a conversation.
       | To change it, change it in the AI service settings before starting the conversation.
   * - 9
     - | Model
     - | Select the AI model. It can be changed even in the middle of a conversation.
       | By switching to an appropriate AI model depending on what the AI is doing, you can control the reasoning level and the usage fees of the AI service.
   * - 10
     - |  New chat button
     - | Starts a new chat.
   * - 11
     - |  End chat button
     - | Ends the chat.
       | When clicked, ":ref:`ai_assistant_chat_end`" is displayed.
   * - 12
     - | Conversation history tab
     - | You can view the history of chat conversations. You can also resume a chat from the conversation history.
       | For details, see ":ref:`ai_assistant_history`".
   * - 13
     - | Lessons learned tab
     - | You can view the lessons learned. The lessons learned registered here are additionally sent to the AI as part of the system prompt.
       | For details, see ":ref:`ai_assistant_lesson`".
   * - 14
     - | Answer option candidates
     - | Candidate answers to questions for confirmation from the AI may be displayed.
       | You can answer by selecting a displayed candidate or by entering any content in the instruction input field below.
   * - 15
     - | Answer selection display
     - | Click "Select from N options" to check the displayed answer options and the answer you selected.
   * - 16
     - | Setting check
     - | Click :guilabel:` Parameter sheet name` to check the record of the parameter sheet in which settings were made.
   * - 17
     - | Rewind conversation ()
     - | You can rewind the conversation to the position of the button and resume the conversation from there.
       | However, settings made in Exastro and work already executed are not rolled back.

.. warning::
   | For the AI analysis of attachment setting, specify not to analyze (OFF) for files containing confidential information, such as key files.
   | If you set it to analyze (ON), the file is analyzed by the AI, and depending on the AI service in use, the contents of the file may be used for training.

.. tip::
   | For the AI analysis of attachment setting, note that having the AI analyze the following kinds of files may cause the analysis to fail or consume a large number of tokens.
   | - Binary files
   | - Files encoded with Base64 or similar
   | - Files larger than several MB

Code Block
**********

| When a code block is displayed during a conversation on the code editor screen, you can apply the displayed code with the following operations.

.. figure:: /images/ja/ai_assistant/ai_assistant/ai-assistant-chat-codeblock.png
   :width: 600px
   :alt: AI Assistant chat code block

.. list-table:: Description of code block icons
   :widths: 1 5 10
   :header-rows: 1
   :align: left

   * - No
     - Item name
     - Description
   * - 1
     - | Copy to clipboard () button
     - | Click to copy the corresponding code block to the clipboard.
       | * The icon is not displayed in HTTP (non-SSL) environments.
   * - 2
     - | Set in input field () button
     - | Click to set the contents of the code block in the instruction input field for the AI.
   * - 3
     - | Apply to file being edited () button
     - | Click to apply the contents of the code block to the file being edited.
       | After clicking, ":ref:`ai_assistant_codeblock_diff_view`" is displayed.

.. _ai_assistant_codeblock_diff_view:

Difference Confirmation Screen with the Code Block
**************************************************

| This is displayed when you click the Apply to file being edited () button.

.. figure:: /images/ja/ai_assistant/ai_assistant/ai-assistant-chat-diff-view.png
   :width: 800px
   :alt: AI Assistant difference confirmation with code block

.. list-table:: Difference confirmation item description
   :widths: 1 5 10
   :header-rows: 1
   :align: left

   * - No
     - Item name
     - Description
   * - 1
     - | Difference content
     - | The differences from the contents of the file being edited are displayed.
       | The left side shows the contents of the file being edited, and the right side shows the contents displayed in the code block.
   * - 2
     - | Apply button
     - | Click to replace the contents of the file being edited with the displayed differences.
   * - 3
     - | Cancel button
     - | Click to close without replacing.

Movement Execution Display Screen
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| When a Movement is executed, the following is displayed.

.. figure:: /images/ja/ai_assistant/ai_assistant/movement-execute-1.png
   :width: 1061px
   :alt: Movement execution display

.. list-table:: Movement execution display
   :widths: 1 5 10
   :header-rows: 1
   :align: left

   * - No
     - Item name
     - Description
   * - | 1
     - | :guilabel:` Check operation status`
     - | A screen showing the work status of the Movement is displayed.
       | For details, see ":ref:`ansible_legacy_check_operation_status`".
   * - | 2
     - | :guilabel:` Result data`
     - | Downloads the results executed with Ansible.
       | For details, see ":ref:`ansible_legacy_the_linkage_between_the_output_data_used_during_ansible_execution_and_ita_menu`".
   * - | 3
     - | :guilabel:` Emergency stop`
     - | Performs an emergency stop of the running Movement.

Conductor Display Screen
^^^^^^^^^^^^^^^^^^^^^^^^

| When a Conductor is registered, the following is displayed, and you can check the registered Conductor.

.. figure:: /images/ja/ai_assistant/ai_assistant/conductor-display-1.png
   :width: 1200px
   :alt: Conductor display

.. list-table:: Conductor display
   :widths: 1 5 10
   :header-rows: 1
   :align: left

   * - No
     - Item name
     - Description
   * - | 1
     - | :guilabel:` Check Conductor`
     - | Displays the Conductor.
       | For details, see ":ref:`conductor_editandexcute`".
   * - | 2
     - | Fix display position
     - | When unchecked, you can scroll and zoom the Conductor display with the mouse.
   * - | 3
     - | :guilabel:` Show all`
     - | Adjusts the display so that the whole Conductor is visible.

Conductor Execution Display Screen
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| When a Conductor is executed, the following is displayed, and you can check the executed Conductor.

.. figure:: /images/ja/ai_assistant/ai_assistant/conductor-execute-1.png
   :width: 1193px
   :alt: Conductor execution display

.. list-table:: Conductor execution display
   :widths: 1 5 10
   :header-rows: 1
   :align: left

   * - No
     - Item name
     - Description
   * - | 1
     - | :guilabel:` Check operation status`
     - | Displays the execution status of the Conductor.
       | For details, see ":ref:`conductor_check_conductor_job`".
   * - | 2
     - | :guilabel:` Result data`
     - | You can download the execution logs, error logs, and so on of all the Movements under the executed Conductor together.
   * - | 3
     - | Fix display position
     - | When unchecked, you can scroll and zoom the Conductor display with the mouse.
   * - | 4
     - | :guilabel:` Emergency stop`
     - | Performs an emergency stop of the running Conductor.
   * - | 5
     - | :guilabel:` Show all`
     - | Adjusts the display so that the whole Conductor is visible.


.. _ai_assistant_chat_end:

End Chat
^^^^^^^^

| This is displayed when you click the End chat button.

.. figure:: /images/ja/ai_assistant/ai_assistant/ai-assistant-chat-end.png
   :width: 500px
   :alt: AI Assistant end chat screen

.. list-table:: AI Assistant end chat screen item description
   :widths: 1 5 10
   :header-rows: 1
   :align: left

   * - No
     - Item name
     - Description
   * - 1
     - | Create a summary of the conversation
     - | Check this if you want to create a summary of the conversation.
   * - 2
     - | - Do not create a report
       | - Create a work report
       | - Create a graphical report
     - | Check the applicable item for whether to create a report.
   * - 3
     - | Register lessons learned
     - | Check this if you want the AI to extract, from this conversation, lessons learned that can be used in the next chat.
       | If you end the chat with this checked, ":ref:`ai_assistant_lesson_confirm`" is displayed.
   * - 4
     - | Have the AI give this chat a title
     - | Check this to have the AI automatically give the title to be kept in the conversation history.

.. _ai_assistant_lesson_confirm:

Lessons Learned Registration Confirmation Screen
************************************************

| This is displayed when "Register lessons learned" is selected at the end of the chat.

.. figure:: /images/ja/ai_assistant/ai_assistant/ai-assistant-lesson-confirm.png
   :width: 600px
   :alt: AI Assistant lessons learned registration confirmation screen

.. list-table:: AI Assistant lessons learned registration confirmation screen item description
   :widths: 1 5 10
   :header-rows: 1
   :align: left

   * - No
     - Item name
     - Description
   * - 1
     - | Register
     - | Check this if you want to register the item as a lesson learned.
       | Checking "Select all" checks all the lessons learned in the list at once.
   * - 2
     - | Category
     - | You can enter a category for the lesson learned.
   * - 3
     - | Importance
     - | You can set the importance (priority) with a number from 1 to 10.
       | 10 is the highest and 1 is the lowest.
   * - 4
     - | Content
     - | This is the content added to the prompt when making inquiries in chat.

.. _ai_assistant_attachment_file:

Attachment Function
^^^^^^^^^^^^^^^^^^^

| Attachments are managed per individual. Attachments uploaded by other users cannot be viewed.
| Attachments that are 1 day (default) or more past the upload are deleted by a daily batch process.

Data Flow with AI Analysis OFF
******************************

| This is an image of the data flow of the attachment when AI analysis of attachment is OFF (default).

.. figure:: /images/ja/ai_assistant/ai_assistant/attach-file-flow-ai-off.png
   :width: 992px
   :alt: Data flow with AI analysis OFF

Data Flow with AI Analysis ON
*****************************

| This is an image of the data flow of the attachment when AI analysis of attachment is ON.

.. figure:: /images/ja/ai_assistant/ai_assistant/attach-file-flow-ai-on.png
   :width: 992px
   :alt: Data flow with AI analysis ON

.. _ai_assistant_history:

Conversation History Screen
---------------------------

| Conversations on the AI Assistant screen are automatically saved in this conversation history.
| You can check the list of past conversations and resume a conversation.
| Conversation history is saved per individual, so you cannot view other people's conversations. To share the contents of a conversation with others, use the conversation export and import.

.. figure:: /images/ja/ai_assistant/ai_assistant/ai-service-history-1.png
   :width: 1920px
   :alt: Conversation history screen

.. list-table:: Conversation history screen
   :widths: 1 5 10
   :header-rows: 1
   :align: left

   * - No 
     - Item name
     - Description
   * - | 1
     - | :guilabel:` Reload` button
     - | Redisplays the list of conversation history.
   * - | 2
     - | :guilabel:` Delete` button
     - | Deletes the selected conversation.
   * - | 3
     - | :guilabel:` Import` button
     - | Imports a conversation export file (json).
   * - | 4
     - | :guilabel:` Export` button
     - | Exports the selected conversation.
   * - | 5
     - | :guilabel:`` (Resume) button
     - | Resumes the conversation.
   * - | 6
     - | :guilabel:`` (View) button
     - | Checks the contents of the conversation.
   * - | 7
     - | :guilabel:`` (Edit) button
     - | Changes the title of the conversation.
   * - | 8
     - | Title
     - | Displays the title of the conversation. By default, the title of a conversation is the first message of the chat.
   * - | 9
     - | Number of messages
     - | The number of messages in the conversation is displayed.
   * - | 10
     - | Number of tokens
     - | The number of tokens in the conversation is displayed.

.. _ai_assistant_lesson:

Lessons Learned Screen
----------------------

| The lessons learned registered with "Register lessons learned" at the end of a chat and the lessons learned newly registered on this screen are displayed in a list.

.. figure:: /images/ja/ai_assistant/ai_assistant/ai-assistant-lesson-list.png
   :width: 992px
   :alt: Lessons learned screen

.. list-table:: AI Assistant lessons learned screen item description
   :widths: 1 5 10
   :header-rows: 1
   :align: left

   * - No
     - Item name
     - Description
   * - 1
     - | Reload button
     - | Click to refresh the list on the screen.
   * - 2
     - | Register button
     - | Click to register a new lesson learned.
   * - 3
     - | Disable button
     - | Click to disable the lessons learned selected in the list.
       | Disabled lessons learned are no longer included in the prompt.
   * - 4
     - | Enable button
     - | Click to enable the lessons learned selected in the list.
   * - 5
     - | Delete button
     - | Click to delete (physically delete) the lessons learned selected in the list.
       | Deleted lessons learned cannot be restored.
   * - 6
     - | List
     - | The registered lessons learned are displayed in a list.
       | Checking them allows you to operate on them with the buttons above.
   * - 7
     - | Edit () button in the list
     - | Click to edit the selected lesson learned.
       | When clicked, ":ref:`ai_assistant_lesson_registration`" is displayed. (The contents of the selected lesson learned are displayed initially.)

.. _ai_assistant_lesson_registration:

Lessons Learned Registration/Edit Screen
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| This is displayed when registering or editing a lesson learned.

.. figure:: /images/ja/ai_assistant/ai_assistant/ai-assistant-lesson-registration.png
   :width: 800px
   :alt: Lessons learned registration/edit screen

.. list-table:: AI Assistant lessons learned registration/edit screen item description
   :widths: 1 5 10
   :header-rows: 1
   :align: left

   * - No
     - Item name
     - Description
   * - 1
     - | Category
     - | You can enter a category for the lesson learned.
   * - 2
     - | Importance
     - | You can set the importance (priority) with a number from 1 to 10.
       | 10 is the highest and 1 is the lowest.
   * - 3
     - | Content
     - | This is the content added to the prompt when making inquiries in chat.
   * - 4
     - | Register button
     - | Click to register.
   * - 5
     - | Cancel button
     - | Click to close the screen without registering.
