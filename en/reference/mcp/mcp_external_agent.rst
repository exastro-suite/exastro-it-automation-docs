.. _mcp_external_agent:


=============================================
MCP Server Connection from External AI Agents
=============================================

| This document describes how to access the Exastro MCP server from AI agents other than the Exastro AI assistant function.


MCP Server Access (Authentication)
==================================

| Exastro authentication is required to access the MCP server.
| The authentication method is the same as for the API. For details, see ":ref:`operator_certifications`".

MCP Server Connection Information
=================================

.. list-table:: MCP Server Connection Information
    :widths: 20, 40
    :header-rows: 1
    :align: left

    * - Item
      - Value
    * - Endpoint
      - {BASEURL}/api/{Organization ID}/workspaces/{Workspace ID}/mcp
    * - Protocol
      - JSON-RPC 2.0
    * - Protocol version
      - 2024-11-05


Execution Procedure (Sample)
============================

| This is a sample of calling a tool of the MCP server.
| Issue a token in advance. For details, see ":ref:`get_refresh_token`".

| The following sample performs these steps.

#. Issue an access token from the refresh token
#. Call MCP :program:`initialize`
#. Call MCP :program:`tools/list`
#. Call the MCP :program:`list-accessible-menus` tool

.. code-block:: bash

  BASEURL="https://severname"
  REFRESH_TOKEN="eyJhbGci..." # refresh_token obtained beforehand by issuing a token
  ORG_ID="Organization ID"
  WORKSPACE_ID="Workspace ID"

  # Issue an access token from the refresh token
  ACCESS_TOKEN=$(\
      curl -X POST \
      -d "client_id=_${ORGANIZATION_ID}-api" \
      -d "grant_type=refresh_token" \
      -d "refresh_token=${REFRESH_TOKEN}" \
      "${BASEURL}/auth/realms/${ORGANIZATION_ID}/protocol/openid-connect/token" \
      | jq -r ".access_token" \
  )

  # Call MCP initialize
  curl -X POST \
   -H "Authorization: Bearer ${ACCESS_TOKEN}" \
   -H "Content-Type: application/json" \
   -d '{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}' \
   "${BASEURL}/api/${ORG_ID}/workspaces/${WORKSPACE_ID}/mcp"

  # Call MCP tools/list
  curl -X POST \
   -H "Authorization: Bearer ${ACCESS_TOKEN}" \
   -H "Content-Type: application/json" \
   -d '{"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}' \
   "${BASEURL}/api/${ORG_ID}/workspaces/${WORKSPACE_ID}/mcp"

  # Call the MCP list-accessible-menus tool
  curl -X POST \
   -H "Authorization: Bearer ${ACCESS_TOKEN}" \
   -H "Content-Type: application/json" \
   -d '{"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "list-accessible-menus", "arguments": {}}}' \
   "${BASEURL}/api/${ORG_ID}/workspaces/${WORKSPACE_ID}/mcp"


Reference: Integration with Claude Code
=======================================

| With the following settings, you can call the Exastro MCP server from Claude Code.
| Store the following files in the same directory and start Claude Code with claude.sh.
| Create CLAUDE.md as needed.

.. code-block:: bash
   :name: claude.sh
   :caption: claude.sh
 
   #!/bin/bash
   # Parameters for connecting to the Exastro MCP server
   export BASE_URL=http://localhost:8000
   export ORGANIZATION_ID=org1
   export WORKSPACE_ID=ws1
   # Refresh token issued by Exastro
   export REFRESH_TKN='eyJhbGci...'

   cd $(dirname $0)
   claude

.. code-block:: json
   :name: .mcp.json
   :caption: .mcp.json
 
   {
       "mcpServers": {
           "exastro-mcp": {
               "type": "http",
               "url": "${BASE_URL}/api/${ORGANIZATION_ID}/workspaces/${WORKSPACE_ID}/mcp",
               "headersHelper": "bash ./mcp-headers.sh"
           }
       }
   }

.. code-block:: bash
   :name: mcp-headers.sh
   :caption: mcp-headers.sh

   #!/bin/bash

   ACCESS_TOKEN=$(\
       curl -X POST \
       -d "client_id=_${ORGANIZATION_ID}-api" \
       -d "grant_type=refresh_token" \
       -d "refresh_token=${REFRESH_TKN}" \
       "${BASE_URL}/auth/realms/${ORGANIZATION_ID}/protocol/openid-connect/token" \
       | jq -r ".access_token" \
   )

   if [ -n "${ACCESS_TOKEN}" ]; then 
       printf '{"Authorization": "Bearer %s"}\n' "${ACCESS_TOKEN}"
   fi


| This is an example of the screen when Claude Code has connected to the Exastro MCP server with the above settings.

.. figure:: /images/ja/ai_assistant/reference/claude-code-01.png
   :width: 1000px
   :align: left
