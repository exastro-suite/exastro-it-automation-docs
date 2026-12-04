=========
MCP Tools
=========

| This document describes the Exastro MCP tools.

MCP Tool List
=============

| The MCP tools provided by the MCP server are as follows.
| Note that the available tools vary depending on the permissions of the user. Tools for which the user has no permission are not included in the :program:`tools/list` result.

.. list-table:: MCP Tool List
   :header-rows: 1
   :widths: 25 20 20 35

   * - Tool name
     - Tool
     - Category
     - Overview
   * - Get accessible menu list
     - ``list-accessible-menus``
     - Menu / parameter sheet operations
     - Get the list of accessible menu groups and menus
   * - Get menu information
     - ``list-menu-info``
     - Menu / parameter sheet operations
     - Get basic information and item information of a menu
   * - Get pulldown values
     - ``list-menu-info-pulldown``
     - Menu / parameter sheet operations
     - Get the values that can be selected in the pulldown of IDColumn items
   * - Search menu records
     - ``menu-filter``
     - Menu / parameter sheet operations
     - Get menu records by search conditions
   * - Get menu record count
     - ``menu-filter-count``
     - Menu / parameter sheet operations
     - Get the number of records matching the search conditions
   * - Bulk record maintenance
     - ``maintenance-all``
     - Menu / parameter sheet operations
     - Bulk register, update, discard, restore, and physically delete records
   * - Create parameter sheet
     - ``create-menu``
     - Menu / parameter sheet operations
     - Create a new parameter sheet (menu)
   * - Update parameter sheet
     - ``update-menu``
     - Menu / parameter sheet operations
     - Update an existing parameter sheet
   * - Get parameter sheet definition
     - ``get-menu-definition``
     - Menu / parameter sheet operations
     - Get the definition information of a parameter sheet
   * - Create Conductor class
     - ``create-conductor``
     - Conductor management
     - Create a new Conductor class
   * - Update Conductor class
     - ``update-conductor``
     - Conductor management
     - Update a Conductor class
   * - Get Conductor class
     - ``get-conductor-class``
     - Conductor management
     - Get the definition of a Conductor class
   * - Execute Conductor
     - ``execute-conductor``
     - Conductor management
     - Execute a Conductor (creates a Conductor execution instance)
   * - Get Conductor instance details
     - ``get-conductor-instance``
     - Conductor management
     - Get the detailed information of a Conductor execution instance
   * - Get Conductor instance input data
     - ``get-conductor-input-data``
     - Conductor management
     - Get the input data of a Conductor execution instance
   * - Get Conductor instance result data
     - ``get-conductor-result-data``
     - Conductor management
     - Get the result data of a Conductor execution instance
   * - Execute Movement (production)
     - ``execute-driver``
     - Movement execution
     - Execute a Movement in production
   * - Execute Movement dry run
     - ``dry-run-driver``
     - Movement execution
     - Execute a Movement as a dry run (Ansible)
   * - Get execution status
     - ``get-driver-status``
     - Movement execution
     - Get the execution status from an execution number
   * - Get Parameter Collection preset (search conditions)
     - ``get-parameter-collection-filter``
     - Parameter Collection
     - Get the registered presets (search conditions) of a Parameter Collection
   * - Register Parameter Collection preset (search conditions)
     - ``register-parameter-collection-filter``
     - Parameter Collection
     - Register a preset (search conditions) of a Parameter Collection
   * - Delete Parameter Collection preset (search conditions)
     - ``delete-parameter-collection-filter``
     - Parameter Collection
     - Delete a preset (search conditions) of a Parameter Collection
   * - Search documents
     - ``search-docs``
     - Document search
     - Semantic search (RAG) of ITA documents. Queries are in English
   * - Get document
     - ``get-document``
     - Document search
     - Get the full text of a document
   * - Get user list
     - ``list-users``
     - User management
     - Get the list of users in the organization
   * - Create user
     - ``create-user``
     - User management
     - Create a new user (username / password / email)
   * - Create text file
     - ``create-attachment-text-file``
     - Attachment operations
     - Create an attachment from raw text and issue a file_id
   * - Get text file
     - ``get-attachment-text-file``
     - Attachment operations
     - Get the text content of an attachment
   * - Create ZIP file
     - ``create-attachment-zip-file``
     - Attachment operations
     - Combine multiple attachments into a ZIP and issue a new file_id
   * - Base64 encode
     - ``base64-encode``
     - Attachment operations
     - Encode text to Base64
   * - Base64 decode
     - ``base64-decode``
     - Attachment operations
     - Decode Base64 to text

.. note::
   | Tools belonging to the Conductor management and Parameter Collection categories are available in ITA version 2.10.1 and later.
