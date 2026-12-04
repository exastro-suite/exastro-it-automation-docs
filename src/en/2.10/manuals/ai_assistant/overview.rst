=====================
AI Assistant Overview
=====================

Introduction
============

| This document describes an overview of the AI Assistant feature.

Overview
========

| Exastro's AI Assistant is a feature that supports the development and operation of ITA through dialogue with generative AI.
| In the AI Assistant launched from the AI Assistant menu (hereinafter, the AI Assistant screen), an AI agent can perform operations such as operating parameter sheets and executing Ansible Legacy based on instructions in natural language, making it easier for staff with little knowledge of Exastro IT Automation to carry out operational tasks.
| In the AI Assistant launched from editor screens such as Ansible Playbook (LLM editor), you can make inquiries in natural language and consult about code, which lets you create code such as Ansible Playbooks efficiently.

.. note::
   | The AI Assistant feature can be enabled or disabled for each organization by the system administrator.

.. note::
   | To use the AI Assistant feature, a separate AI service is required.


AI Assistant Overall Diagram
----------------------------

| The AI Assistant accepts requests from users in natural language, and the AI service and the MCP server cooperate to process them.
| The MCP server receives requests from the AI Assistant screen, which is the MCP host, and calls the ITA API.
| The RAG stores know-how on using ITA features, and the AI service refers to it as needed.


.. figure:: /images/ja/ai_assistant/overview/overhead_view.png
   :width: 1200px

.. note::
   | It is also possible to connect to Exastro's MCP server from an AI agent other than Exastro's AI Assistant feature.
   | For details, see ":ref:`mcp_external_agent`".


Support Status
==============

Features Supported by the AI Assistant
--------------------------------------

Among the Exastro IT Automation features in the table below, those marked ○ in the AI Assistant support column can be used with the AI Assistant.

.. list-table:: Features supported by the AI Assistant
   :widths: 5 1
   :header-rows: 1
   :align: left

   * - Exastro IT Automation feature
     - AI Assistant support
   * - Parameter sheet definition: create/update
     - | ○
   * - Parameter sheet data operations
     - | ○
   * - Ansible-Legacy execution (Movement)
     - | ○
   * - Ansible-Pioneer execution (Movement)
     - | ×
   * - Ansible-LegacyRole execution (Movement)
     - | ×
   * - Conductor definition: create/update
     - | ○
   * - Conductor execution
     - | ○
   * - Parameter collection
     - | ○
   * - Compare function
     - | ×
   * - OASE function
     - | ×
   * - CI/CD for IaC
     - | ×
   * - Terraform driver function
     - | ×
   * - Export/import function
     - | ×

| * The features supported by the AI Assistant are planned to be expanded in future versions.

.. note::
   | Conductor definition create/update, Conductor execution, and Parameter collection can be used with ITA version 2.10.1 or later.

Supported AI Services
---------------------

In the table below, the AI services marked ○ in the support status are the ones you can use.
They are required separately to use the AI Assistant.

.. list-table:: AI services
   :widths: 5 1
   :header-rows: 1
   :align: left

   * - AI service
     - Support status
   * - Amazon Bedrock
     - | ○
   * - OpenAI ChatGPT
     - | ×
   * - Google Gemini
     - | ×

| * The supported AI services are planned to be expanded in future versions.


Verified AI Models
------------------

| Answers and operation results from the AI are not guaranteed to be accurate or complete, but operation has been verified with the following models.
| Select an appropriate model according to the instructions you give to the AI Assistant.

.. list-table:: Verified AI models
   :widths: 2 4
   :header-rows: 1
   :align: left

   * - AI service
     - Model
   * - Amazon Bedrock
     - | Global Anthropic Claude Sonnet 5.5
   * - Amazon Bedrock
     - | Global Anthropic Claude Opus 5
   * - Amazon Bedrock
     - | Global Anthropic Claude Opus 5.5

