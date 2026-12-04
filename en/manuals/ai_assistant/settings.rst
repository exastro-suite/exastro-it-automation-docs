.. _ai_service_settings:

=======================
AI Service Settings
=======================

Introduction
============

| This document describes the AI service settings required to use the AI Assistant feature.
| The AI service settings must be configured for each user.
| The credentials of the AI service are required for the AI service settings. Prepare the AI service you will use in advance.

AI Service Settings
===================

Launching the AI Service Settings Screen
----------------------------------------

#. | From the AI Assistant menu, launch the AI Assistant screen.
   | Alternatively, from an editor screen such as Ansible Playbook, click the :guilabel:`` button to launch the AI Assistant screen.

   .. note::
      | If the AI Assistant menu is not displayed, or the :guilabel:`` button is not displayed on the editor screen, the AI Assistant feature is disabled.
      | To enable it, the system administrator must change the organization settings.

   .. note::
      | If the "Enter your request." text box is displayed on the AI Assistant screen, the AI Assistant settings are already complete.


#. | Click the :guilabel:` AI Service Settings` button.

   .. figure:: /images/ja/ai_assistant/settings/ai-assistant-header-1.png
      :width: 931px
      :alt: AI Assistant header 1

#. | Click the :guilabel:` Add AI Service` button.

   .. figure:: /images/ja/ai_assistant/settings/ai-service-setting-1.png
      :width: 810px
      :alt: AI service settings 1

.. tip::
   | If a screen like the one below is displayed, the credentials may have expired. Click the :guilabel:` AI Service Settings` button and update the AI service.

   .. figure:: /images/ja/ai_assistant/settings/ai-service-setting-expired.png
      :width: 931px
      :alt: AI service authentication failed
      

Adding and Updating an AI Service
---------------------------------

| The setting items differ for each AI service you have prepared. Configure the credentials of the AI service you have prepared.

.. tip::
   | When using Amazon Bedrock
   | If you can create an access key with your AWS account, select "Amazon Bedrock" as the AI service.
   | If you cannot create an access key, select "Amazon Bedrock (Login Cache)". (This requires that you can log in with the aws login command.)

Amazon Bedrock
^^^^^^^^^^^^^^
| Use this if you use "Amazon Bedrock" as the AI service and can create an access key.
| Set the following items and click the :guilabel:`Register` button.

.. figure:: /images/ja/ai_assistant/settings/ai-service-setting-bedrock.png
   :width: 729px
   :alt: AI service settings (Bedrock)

.. list-table:: AI service settings (Amazon Bedrock)
   :widths: 2 4
   :header-rows: 1
   :align: left

   * - Item
     - Description
   * - AI service
     - | Amazon Bedrock
   * - Credential name
     - | Any name
   * - AWS Access Key ID
     - | The access key issued by AWS
   * - AWS Region
     - | The AWS region
   * - AWS Secret Access Key
     - | The secret access key issued by AWS

.. note::
   | Depending on the Amazon Bedrock model (such as Anthropic Claude Fable), if "data retention" is not enabled on the AWS side, an API error like the following occurs when using the AI Assistant.
   | Have the AWS account administrator check and enable the data retention setting in advance. For details of the setting, see the AWS documentation.

   .. code-block:: text
      :caption: Example of an API error

      AI service API error (ValidationException): data retention mode 'default' is not available for this model


Amazon Bedrock (Login Cache)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| If you use "Amazon Bedrock" as the AI service and cannot create an access key, select "Amazon Bedrock (Login Cache)".
| * This requires that you can log in with the aws login command.
| Set the following items and click the :guilabel:`Register` button.

.. figure:: /images/ja/ai_assistant/settings/ai-service-setting-bedrock-login-cache.png
   :width: 735px
   :alt: AI service settings (Bedrock Login Cache)

.. list-table:: AI service settings (Amazon Bedrock)
   :widths: 2 4
   :header-rows: 1
   :align: left

   * - Item
     - Description
   * - AI service
     - | Amazon Bedrock (Login Cache)
   * - Credential name
     - | Any name
   * - Credentials (Login Cache)
     - | The json file created after running aws login (location: ~/.aws/login/cache)
       | Copy the contents of the file, or upload the file with the :guilabel:`` button.

.. tip::
   | How to obtain the credentials (Login Cache)
   | Launch a terminal where the aws command can be run (PowerShell on Windows, or a terminal connected via ssh on Linux).

   .. code-block:: shell
      :caption: aws login command

      aws login --remote
   
   | Log in by following the instructions on the screen.

   .. code-block:: shell
      :caption: Displaying the credentials (Login Cache)

      cat ~/.aws/login/cache/*.json

   | The value to set in the credentials (Login Cache) is displayed on the screen.
   |
   | If you have run aws login with multiple accounts, multiple json files may exist under ~/.aws/login/cache.
   | In that case, use the json file from the time when you ran aws login.

.. tip::
   | The credentials (Login Cache) become invalid after a certain period of time. If they expire, set them again.

Model Settings
--------------

| Configure the AI models used by the AI Assistant.
| You select the default model of the AI Assistant screen and the models that can be switched during a conversation.


#. | Click the :guilabel:` Model` button.

   .. figure:: /images/ja/ai_assistant/settings/ai-service-setting-no-model.png
      :width: 814px
      :alt: AI service settings (no model)

#. | The model selection screen is displayed.

   .. figure:: /images/ja/ai_assistant/settings/ai-service-setting-model-init.png
      :width: 976px
      :alt: AI service settings (initial model selection screen)

#. | Select the models that can be switched among in the pickup models, select the default model, and click the :guilabel:`Settings` button.

   .. figure:: /images/ja/ai_assistant/settings/ai-service-setting-model-selected.png
      :width: 972px
      :alt: AI service settings (model selected screen)

