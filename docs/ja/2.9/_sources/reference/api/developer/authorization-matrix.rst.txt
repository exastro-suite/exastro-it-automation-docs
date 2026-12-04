.. _api_developer_authorization_matrix:

==============
認可マトリクス
==============

| 開発者向けAPIについて、ロールごとのアクセス可否をまとめます。
| APIのアクセス方法は :ref:`api_developer` を参照してください。

凡例
====

| ○：そのロールでアクセスできる

| ✕：そのロールではアクセスできない（403または401）

ロールの説明
============

.. list-table::
   :header-rows: 1
   :widths: 30, 70

   * - ロール
     - 説明
   * - システム管理者
     - システム管理者です。管理用ポートからアクセスします。
   * - オーガナイゼーション管理者
     - オーガナイゼーションのすべての操作ができます。
   * - ユーザー・ロール管理者
     - ユーザーとロールを管理できます。
   * - ユーザー管理者
     - ユーザーを管理できます。
   * - 当該ワークスペースメンバー
     - APIの対象のワークスペースに所属するユーザーです。
   * - 当該ワークスペース管理者
     - APIの対象のワークスペースの管理者です。
   * - 他ワークスペースメンバー
     - 同じオーガナイゼーションの、対象ではない別のワークスペースに所属するユーザーです。
   * - 他オーガナイゼーション
     - 別のオーガナイゼーションのユーザーです。
   * - OASEエージェント
     - OASEエージェントが使用するサービスアカウントです。
   * - Ansible実行エージェント
     - Ansible実行エージェントが使用するサービスアカウントです。

- OASEエージェントとAnsible実行エージェントは、Exastro Platform APIでワークスペースメンバーと同じ操作ができます。
- 他のワークスペースのメンバーは、そのワークスペースのAPIを利用できません。
- 他のオーガナイゼーションのユーザーは、どのAPIも利用できません。

APIごとのアクセス可否
=====================

| システム管理者向けのAPI（``/api/platform/...``、``/api/ita/...`` など）は、管理用ポートからのみ利用できます。

Exastro Platform API
--------------------

- トークン取得APIは、認証なしで利用できます。
- ``GET /api/{organization_id}/platform/settings/common/{config_key}`` は、取得する設定によって利用できるロールが異なります。表には、ユーザーの一括登録・エクスポート関連の設定の場合を示しています。監査ログ関連の設定は、オーガナイゼーション管理者のみ利用できます。

| ``/internal-api/...`` で始まるAPIは、Exastroの内部で使用するため、どのロールからも利用できません。

.. list-table::
   :header-rows: 1
   :widths: 8, 30, 22, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9

   * - メソッド
     - パス
     - 概要
     - システム管理者
     - オーガナイゼーション管理者
     - ユーザー・ロール管理者
     - ユーザー管理者
     - 当該ワークスペースメンバー
     - 当該ワークスペース管理者
     - 他ワークスペースメンバー
     - 他オーガナイゼーション
     - OASEエージェント
     - Ansible実行エージェント
   * - ``GET``
     - ``/api/{organization_id}/platform/setting``
     - get an organization settings
     - ✕
     - ○
     - ○
     - ○
     - ○
     - ○
     - ○
     - ✕
     - ○
     - ○
   * - ``PATCH``
     - ``/api/{organization_id}/platform/setting``
     - Update an organization settings
     - ✕
     - ○
     - ○
     - ○
     - ○
     - ○
     - ○
     - ✕
     - ○
     - ○
   * - ``GET``
     - ``/api/{organization_id}/platform/users/_current/refresh_tokens``
     - List returns refresh token
     - ✕
     - ○
     - ○
     - ○
     - ○
     - ○
     - ○
     - ✕
     - ○
     - ○
   * - ``DELETE``
     - ``/api/{organization_id}/platform/users/_current/refresh_tokens``
     - delete refresh token
     - ✕
     - ○
     - ○
     - ○
     - ○
     - ○
     - ○
     - ✕
     - ○
     - ○
   * - ``GET``
     - ``/api/{organization_id}/platform/limits``
     - Returns the current limits value
     - ✕
     - ○
     - ○
     - ○
     - ○
     - ○
     - ○
     - ✕
     - ○
     - ○
   * - ``GET``
     - ``/api/{organization_id}/platform/usages``
     - Returns the current value of resource
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/platform/settings/common/{config_key}``
     - Returns the current system config value
     - ✕
     - ○
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/platform/workspaces``
     - List returns list of workspaces
     - ✕
     - ○
     - ○
     - ○
     - ○
     - ○
     - ○
     - ✕
     - ○
     - ○
   * - ``POST``
     - ``/api/{organization_id}/platform/workspaces``
     - Create creates an workspace
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/platform/workspaces/{workspace_id}``
     - workspace info returns infmation of workspaces
     - ✕
     - ○
     - ○
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ○
     - ○
   * - ``PUT``
     - ``/api/{organization_id}/platform/workspaces/{workspace_id}``
     - Update updates an workspace
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``DELETE``
     - ``/api/{organization_id}/platform/workspaces/{workspace_id}``
     - Delete deletes an workspace
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/platform/workspaces/{workspace_id}/members``
     - Get all members for the workspace
     - ✕
     - ○
     - ○
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ○
     - ○
   * - ``GET``
     - ``/api/{organization_id}/platform/workspaces/{workspace_id}/settings/notifications``
     - List returns list of settings notifications
     - ✕
     - ○
     - ○
     - ○
     - ○
     - ○
     - ○
     - ✕
     - ○
     - ○
   * - ``POST``
     - ``/api/{organization_id}/platform/workspaces/{workspace_id}/settings/notifications``
     - Create creates an settings notifications
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/platform/workspaces/{workspace_id}/settings/notifications/{destination_id}``
     - Returns of settings destination
     - ✕
     - ○
     - ○
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ○
     - ○
   * - ``PUT``
     - ``/api/{organization_id}/platform/workspaces/{workspace_id}/settings/notifications/{destination_id}``
     - Put an settings notification
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``DELETE``
     - ``/api/{organization_id}/platform/workspaces/{workspace_id}/settings/notifications/{destination_id}``
     - Delete deletes an notification
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/platform/workspaces/{workspace_id}/notifications``
     - Returns a list of message notifications
     - ✕
     - ○
     - ○
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ○
     - ○
   * - ``POST``
     - ``/api/{organization_id}/platform/workspaces/{workspace_id}/notifications``
     - Register for message notifications
     - ✕
     - ○
     - ○
     - ○
     - ○
     - ○
     - ○
     - ✕
     - ○
     - ○
   * - ``GET``
     - ``/api/{organization_id}/platform/users``
     - List returns list of users
     - ✕
     - ○
     - ○
     - ○
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/platform/users``
     - Create creates user
     - ✕
     - ○
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/platform/users/{user_id}``
     - Get a user
     - ✕
     - ○
     - ○
     - ○
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``PUT``
     - ``/api/{organization_id}/platform/users/{user_id}``
     - Update a user
     - ✕
     - ○
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``DELETE``
     - ``/api/{organization_id}/platform/users/{user_id}``
     - Delete a user
     - ✕
     - ○
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/platform/roles``
     - List returns list of roles
     - ✕
     - ○
     - ○
     - ○
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/platform/roles``
     - Create creates an role
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``PUT``
     - ``/api/{organization_id}/platform/roles/{role_name}``
     - Update a role
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``DELETE``
     - ``/api/{organization_id}/platform/roles/{role_name}``
     - Delete a role
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/platform/roles/{role_name}/users``
     - Get user-role mapping for a role
     - ✕
     - ○
     - ○
     - ○
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/platform/roles/{role_name}/users``
     - Add roles to the user role mapping
     - ✕
     - ○
     - ○
     - ○
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``PATCH``
     - ``/api/{organization_id}/platform/roles/{role_name}/users``
     - Delete roles from user role mapping
     - ✕
     - ○
     - ○
     - ○
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/platform/jobs/users/bulk/format``
     - Download file for bulk import/delete user
     - ✕
     - ○
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/platform/jobs/users/bulk/import``
     - Bulk import user job call
     - ✕
     - ○
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/platform/jobs/users/bulk/delete``
     - Bulk delete user job call
     - ✕
     - ○
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/platform/jobs/users/bulk/status``
     - Get all bulk-import and bulk-delete status
     - ✕
     - ○
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/platform/jobs/users/bulk/status/{job_id}``
     - Get bulk-import and bulk-delete status
     - ✕
     - ○
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/platform/jobs/users/bulk/status/{job_id}/download``
     - Download import status
     - ✕
     - ○
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/platform/jobs/users/export``
     - Export user list
     - ✕
     - ○
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/platform/jobs/users/export/status``
     - Get all export status
     - ✕
     - ○
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/platform/jobs/users/export/status/{job_id}``
     - Get export status
     - ✕
     - ○
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/platform/jobs/users/export/status/{job_id}/download``
     - Download user export file
     - ✕
     - ○
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/platform/maintenance-mode-setting``
     - メンテナンスモードの設定を取得する
     - ✕
     - ○
     - ○
     - ○
     - ○
     - ○
     - ○
     - ✕
     - ○
     - ○
   * - ``GET``
     - ``/api/{organization_id}/platform/settings/mailserver``
     - Returns of settings Mailserver
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/platform/settings/mailserver``
     - Create creates an settings mailserver
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``DELETE``
     - ``/api/{organization_id}/platform/settings/mailserver``
     - Delete deletes an mailserver
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/platform/auditlog/download``
     - Get audit log download list
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/platform/auditlog/download``
     - Reserve audit log download
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/platform/auditlog/download/{download_id}``
     - Audit log download
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/platform/workspaces/{workspace_id}/service-account-users``
     - List returns list of service account users
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/platform/workspaces/{workspace_id}/service-account-users``
     - Create an service account user
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/platform/workspaces/{workspace_id}/service-account-users/{user_id}``
     - returns an service account user
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``PUT``
     - ``/api/{organization_id}/platform/workspaces/{workspace_id}/service-account-users/{user_id}``
     - Update an service account user
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``DELETE``
     - ``/api/{organization_id}/platform/workspaces/{workspace_id}/service-account-users/{user_id}``
     - Delete an service account user
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/platform/workspaces/{workspace_id}/service-account-users/{user_id}/refresh_tokens``
     - List returns list of service account user tokens
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/platform/workspaces/{workspace_id}/service-account-users/{user_id}/refresh_tokens``
     - Create an service account user token
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``DELETE``
     - ``/api/{organization_id}/platform/workspaces/{workspace_id}/service-account-users/{user_id}/refresh_tokens``
     - Delete service account user tokens
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/auth/realms/{organization_id}/protocol/openid-connect/token``
     - トークン取得
     - ✕
     - ○
     - ○
     - ○
     - ○
     - ○
     - ○
     - ✕
     - ○
     - ○
   * - ``GET``
     - ``/api/platform/users/_current/refresh_tokens``
     - List returns refresh token for system manager
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``DELETE``
     - ``/api/platform/users/_current/refresh_tokens``
     - delete refresh token for system manager
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/platform/organizations``
     - List returns list of organization
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/platform/organizations``
     - Create creates an organization
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/platform/{organization_id}/plans``
     - Get plan of the organization
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/platform/{organization_id}/plans``
     - Set plan to the organization
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/platform/organizations/{organization_id}``
     - get organization
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``PUT``
     - ``/api/platform/organizations/{organization_id}``
     - update an organization
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``DELETE``
     - ``/api/platform/organizations/{organization_id}``
     - Delete an organization
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``DELETE``
     - ``/api/platform/{organization_id}/plans/{plan_start_datetime}``
     - Delete plan to the organization
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/platform/plans``
     - List returns list of plans
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/platform/plans``
     - Create creates an plan
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/platform/plan_items``
     - List returns list of plan items
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/platform/usages``
     - List returns list of usage
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/platform/settings/common``
     - Returns the current system config value
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``PUT``
     - ``/api/platform/settings/common/{config_key}``
     - Update an system config value settings
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/platform/maintenance-mode-setting``
     - メンテナンスモードの設定を取得する
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``PATCH``
     - ``/api/platform/maintenance-mode-setting``
     - メンテナンスモードの設定を更新する
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/internal-api/platform/settings/common``
     - Returns the current system config value
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/internal-api/platform/settings/common``
     - Create creates an system config value
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/internal-api/platform/settings/common/{config_key}``
     - Returns the system config key value
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``PUT``
     - ``/internal-api/platform/settings/common/{config_key}``
     - Update an system config value settings
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``DELETE``
     - ``/internal-api/platform/settings/common/{config_key}``
     - delete an system config value settings
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/internal-api/{organization_id}/platform/limits``
     - Returns the current limits value
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/internal-api/platform/limits``
     - Returns the current limits value
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/internal-api/platform/plan_items``
     - Create a plan items
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/internal-api/platform/plan_items/{limit_id}``
     - Returns of plan item
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``PUT``
     - ``/internal-api/platform/plan_items/{limit_id}``
     - Update a plan item
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``DELETE``
     - ``/internal-api/platform/plan_items/{limit_id}``
     - Delete a plan item
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/internal-api/{organization_id}/platform/workspaces/{workspace_id}/roles``
     - Get all roles for the workspace
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/internal-api/{organization_id}/platform/workspaces/{workspace_id}/users``
     - Get all users for the workspace
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/internal-api/{organization_id}/platform/users/{user_id}/workspaces``
     - workspaces list of user posible
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/internal-api/platform/maintenance-mode-setting``
     - メンテナンスモードの設定を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/internal-api/{organization_id}/platform/workspaces/{workspace_id}/settings/notifications``
     - List returns list of settings notifications
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/internal-api/{organization_id}/platform/workspaces/{workspace_id}/settings/notifications/{destination_id}``
     - Returns of settings destination
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/internal-api/{organization_id}/platform/workspaces/{workspace_id}/notifications``
     - Returns a list of message notifications
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/internal-api/{organization_id}/platform/workspaces/{workspace_id}/notifications``
     - Register for message notifications
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/internal-api/health-check/liveness``
     - Internal health check liveness
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/internal-api/health-check/readiness``
     - Internal health check readiness
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/internal-api/{organization_id}/platform/workspaces/{workspace_id}/service-account-users``
     - List returns list of service account users
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/internal-api/{organization_id}/platform/workspaces/{workspace_id}/service-account-users``
     - Create an service account user
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/internal-api/{organization_id}/platform/workspaces/{workspace_id}/service-account-users/{user_id}/refresh_tokens``
     - List returns list of service account user tokens
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/internal-api/{organization_id}/platform/workspaces/{workspace_id}/service-account-users/{user_id}/refresh_tokens``
     - Create an service account user token
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕

Exastro IT Automation Admin API
-------------------------------

| ``/api/organizations/...`` と ``/api/{organization_id}/workspaces/{workspace_id}/ita/`` のAPIは、Exastro Platformが内部で呼び出すため、どのロールからも利用できません。
| ``/internal-api/...`` で始まるAPIは、Exastroの内部で使用するため、どのロールからも利用できません。

.. list-table::
   :header-rows: 1
   :widths: 8, 30, 22, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9

   * - メソッド
     - パス
     - 概要
     - システム管理者
     - オーガナイゼーション管理者
     - ユーザー・ロール管理者
     - ユーザー管理者
     - 当該ワークスペースメンバー
     - 当該ワークスペース管理者
     - 他ワークスペースメンバー
     - 他オーガナイゼーション
     - OASEエージェント
     - Ansible実行エージェント
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/``
     - Workspaceを作成する
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``DELETE``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/``
     - Workspaceを削除する
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/info/notifications/destinations/{column}/``
     - 指定のメニューのカラムで利用している通知先を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/organizations/{organization_id}/ita/``
     - Organization情報を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/organizations/{organization_id}/ita/``
     - Organizationを作成する
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``PATCH``
     - ``/api/organizations/{organization_id}/ita/``
     - Organizationへドライバを追加・削除する
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``DELETE``
     - ``/api/organizations/{organization_id}/ita/``
     - Organizationを削除する
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/ita/settings/``
     - Organizationで選択可能なドライバの一覧を取得する
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/ita/initial-settings/ansible/``
     - すべてのorganizationのAnsibleの初期データを取得する
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/ita/{organization_id}/initial-settings/ansible/``
     - Ansibleの初期データを取得する
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/ita/{organization_id}/initial-settings/ansible/``
     - Ansibleの初期データを登録・更新する
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/ita/loglevel-settings/``
     - すべてのServiceのログレベルを取得する
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``PATCH``
     - ``/api/ita/loglevel-settings/``
     - 複数のServiceのログレベルを更新する
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/ita/backyard-execute-check/``
     - すべてのバックヤードの実行状態を一括取得する
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/internal-api/health-check/liveness``
     - Internal health check liveness
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/internal-api/health-check/readiness``
     - Internal health check readiness
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕

Exastro IT Automation Organization API
--------------------------------------

| ロール・メニュー紐付管理（:ref:`role_menu_link`）の設定によって、メニューごとに実行できる操作が変わります。紐付がない場合は実行できません。権限は、閲覧のみ、メンテナンス可、メンテナンス可＋削除可の3種類があります。

| ``/internal-api/...`` で始まるAPIは、Exastroの内部で使用するため、どのロールからも利用できません。

.. list-table::
   :header-rows: 1
   :widths: 8, 30, 22, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9

   * - メソッド
     - パス
     - 概要
     - システム管理者
     - オーガナイゼーション管理者
     - ユーザー・ロール管理者
     - ユーザー管理者
     - 当該ワークスペースメンバー
     - 当該ワークスペース管理者
     - 他ワークスペースメンバー
     - 他オーガナイゼーション
     - OASEエージェント
     - Ansible実行エージェント
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/info/``
     - メニューの基本情報および項目情報を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/info/column/``
     - メニューの項目一覧(REST用項目名)を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/info/pulldown/``
     - IDColumn項目のプルダウン選択用の一覧を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/info/search/candidates/{column}/``
     - 表示フィルタで利用するプルダウン検索の候補一覧を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/filter/count/``
     - レコード全件の件数を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/filter/count/``
     - 検索条件を指定し、レコードの件数する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/filter/``
     - レコードを全件取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/filter/``
     - 検索条件を指定し、レコードを取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/filter/journal/{uuid}/``
     - レコードの履歴を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/{uuid}/{column}/file/``
     - アップロードファイルをダウンロードする
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/{uuid}/{column}/file/journal/{journal_uuid}/``
     - 履歴のアップロードファイルをダウンロードする
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/maintenance/``
     - レコードを登録する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``PATCH``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/maintenance/{uuid}/``
     - レコードを更新/廃止/復活する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/maintenance/all/``
     - レコードを一括で登録/更新/廃止/復活/物理削除する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/excel/format/``
     - 新規登録用Excelを取得する ※ダウンロードするのファイルの形式指定が2種類あります。
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/excel/``
     - 全件のExcelを取得する ※ダウンロードするのファイルの形式指定が2種類あります。
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/excel/``
     - 検索条件を指定し、Excelを取得する ※ダウンロードするのファイルの形式指定が2種類あります。
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/excel/maintenance/``
     - Excelでレコードを登録/更新/廃止/復活する ※ver2.5.0以降では、multipart/form-dataでのリクエストを推奨
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/excel/journal/``
     - 変更履歴のExcelを取得する ※ダウンロードするのファイルの形式指定が2種類あります。
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/user/``
     - ユーザの権限情報とWebのテーブル設定を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/user/menus/``
     - ユーザがアクセス可能なメニューグループ・メニューの一覧を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/user/menus/panels/``
     - メニューグループの画像を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/user/table_settings/``
     - Webのテーブル設定を登録する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/user/dashboard/``
     - Dashboardのwidget設定を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/user/dashboard/``
     - Dashboardのwidget設定を登録する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/version/``
     - ITAのバージョン情報を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/create/define/execute/``
     - パラメータシート定義および作成の実行
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/create/define/``
     - パラメータシート定義・作成(新規)用の情報取得
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/create/define/{menu_create}/``
     - パラメータシート定義・作成(既存)用の情報取得
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/create/define/pulldown/initial/{menu}/{column}/``
     - 「プルダウン選択」項目で選択した対象の「初期値」候補一覧取得
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/create/define/reference/item/{menu}/{column}/``
     - 「プルダウン選択」項目で選択した対象の「参照項目」候補一覧取得
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/parameter_collection/``
     - パラメータシートの一覧を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/parameter_collection/filter_data/``
     - パラメータ集の検索条件を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/parameter_collection/filter_data/``
     - パラメータ集の検索条件を登録・更新する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``DELETE``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/parameter_collection/filter_data/{uuid}``
     - パラメータ集の検索条件を削除する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/conductor/class/info/``
     - ConductorClassの基本情報取得
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/conductor/class/{conductor_class_id}/``
     - ConductorClassの情報取得
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/conductor/class/maintenance/``
     - Conductorの新規登録
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``PATCH``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/conductor/class/maintenance/{conductor_class_id}/``
     - Conductorの更新
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/conductor/execute/info/``
     - Conductor,Operationのメニューの基本情報および項目情報を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/conductor/execute/filter/{target}/``
     - Conductor,Operationを対象に、検索条件を指定し、レコードを取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/conductor/execute/filter/{target}/search/candidates/{column}/``
     - 表示フィルタで利用するプルダウン検索の候補一覧を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/conductor/execute/class/info/``
     - ConductorClassの基本情報取得
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/conductor/execute/class/{conductor_class_id}/``
     - ConductorClassの情報取得
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/conductor/execute/``
     - Conductor作業実行
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/conductor/info/{conductor_instance_id}/``
     - Conductorの基本情報取得
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/conductor/{conductor_instance_id}/``
     - Conductor作業の情報取得
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``PATCH``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/conductor/{conductor_instance_id}/cancel/``
     - Conductor作業の予約取り消し
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``PATCH``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/conductor/{conductor_instance_id}/scram/``
     - Conductor作業の緊急停止
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``PATCH``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/conductor/{conductor_instance_id}/node/{node_instance_id}/relese/``
     - Conductor作業の一時停止解除
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/conductor/{conductor_instance_id}/input_data/``
     - Conductor作業の投入データ ※ダウンロードするのファイルの形式指定が2種類あります。
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/conductor/{conductor_instance_id}/result_data/``
     - Conductor作業の結果データ ※ダウンロードするのファイルの形式指定が2種類あります。
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/driver/execute/``
     - Driver作業実行
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/driver/execute_dry_run/``
     - Driver作業実行（ドライラン） AnsibleDriverの場合はDryRun、TerraformDriverの場合はPlanのみの実行
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/driver/execute_check_parameter/``
     - Driver作業実行(実行時に使用するパラメータ確認)
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/driver/execute_delete_resource/``
     - Driver作業実行(リソース削除)
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/driver/{execution_no}/``
     - Driver作業実行の状態取得
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/driver/{execution_no}/populated_data``
     - 【2.5.0以降非推奨】作業実行の投入データ取得  [Menu Filter](#Menu%20Filter)にある下記ファイルダウンロード
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/driver/{execution_no}/result_data``
     - 【2.5.0以降非推奨】作業実行の結果データ取得  [Menu Filter](#Menu%20Filter)にある下記ファイルダウンロード
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``PATCH``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/driver/{execution_no}/cancel/``
     - Driver作業実行の予約取消
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``PATCH``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/driver/{execution_no}/scram/``
     - Driver作業実行の緊急停止
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/driver/execute/info/``
     - Movement,Operationのメニューの基本情報および項目情報を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/driver/execute/filter/{target}/``
     - Movement,Operationを対象に、検索条件を指定し、レコードを取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/driver/execute/filter/{target}/search/candidates/{column}/``
     - 表示フィルタで利用するプルダウン検索の候補一覧を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/export/info/``
     - メニューエクスポート対象メニュー一覧取得
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/bulk/export/execute/``
     - メニュー一括エクスポート実行
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/import/upload/``
     - メニューインポートのアップロード ※ver2.5.0以降では、multipart/form-dataでのリクエストを推奨
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/import/execute/``
     - メニューインポート実行
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/excel/bulk/export/info/``
     - Excel一括エクスポート対象メニュー一覧取得
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/excel/bulk/export/execute/``
     - Excel一括エクスポート実行
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/excel/bulk/upload/``
     - Excel一括インポートのアップロード ※ver2.5.0以降では、multipart/form-dataでのリクエストを推奨
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/excel/bulk/import/execute/``
     - Excel一括インポート実行
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/compare/info/``
     - 比較実行の基本情報取得
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/compare/execute/info/``
     - Compare,Deviceのメニューの基本情報および項目情報を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/compare/execute/filter/{target}/``
     - Compare,Deviceを対象に、検索条件を指定し、レコードを取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/compare/execute/filter/{target}/search/candidates/{column}/``
     - 表示フィルタで利用するプルダウン検索の候補一覧を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/compare/execute/``
     - 比較実行
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/compare/execute/output/``
     - 比較実行ファイル出力 ※ダウンロードするのファイルの形式指定が2種類あります。
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/menu/{menu}/compare/execute/file/``
     - 比較実行(ファイル)
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/terraform/organization/``
     - 連携しているTerraform Cloud/EnterpriseからOrganizationの一覧を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/terraform/organization/``
     - 連携しているTerraform Cloud/EnterpriseにOrganizationを作成する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``PATCH``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/terraform/organization/{tf_organization_name}/``
     - 連携しているTerraform Cloud/Enterpriseに登録されているOrganizationを更新する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``DELETE``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/terraform/organization/{tf_organization_name}/``
     - 連携しているTerraform Cloud/Enterpriseに登録されているOrganizationを削除する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/terraform/organization/{tf_organization_name}/check/``
     - 対象のOrganizatinoの連携状態を確認する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/terraform/workspace/``
     - 連携しているTerraform Cloud/EnterpriseからWorkspaceの一覧を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/terraform/workspace/{tf_organization_name}/``
     - 連携しているTerraform Cloud/EnterpriseにWorkspaceを作成する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``PATCH``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/terraform/workspace/{tf_organization_name}/{tf_workspace_name}/``
     - 連携しているTerraform Cloud/Enterpriseに登録されているWorkspaceを更新する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``DELETE``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/terraform/workspace/{tf_organization_name}/{tf_workspace_name}/``
     - 連携しているTerraform Cloud/Enterpriseに登録されているWorkspaceを削除する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/terraform/organization/{tf_organization_name}/{tf_workspace_name}/check/``
     - 対象のWorkspaceの連携状態を確認する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/terraform/policy/``
     - 連携しているTerraform Cloud/EnterpriseからPolicyの一覧を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/terraform/policy/{tf_organization_name}/download/{policy_name}/``
     - 連携しているTerraform Cloud/EnterpriseからPolicyコードをダウンロードする ※ダウンロードするのファイルの形式
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``DELETE``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/terraform/policy/{tf_organization_name}/delete/{policy_name}/``
     - 連携しているTerraform Cloud/EnterpriseからPolicyを削除する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/terraform/policyset/``
     - 連携しているTerraform Cloud/EnterpriseからPolicySetの一覧を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``DELETE``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/terraform/policyset/{tf_organization_name}/delete/{policy_set_name}/``
     - 連携しているTerraform Cloud/EnterpriseからPolicySetを削除する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``DELETE``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/terraform/policyset/{tf_organization_name}/relationship/{policy_set_name}/workspace/{tf_workspace_name}/``
     - 連携しているTerraform Cloud/EnterpriseからPolicySetとWorkspaceの紐付けを解除する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``DELETE``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/terraform/policyset/{tf_organization_name}/relationship/{policy_set_name}/policy/{policy_name}/``
     - 連携しているTerraform Cloud/EnterpriseからPolicySetとPolicyの紐付けを解除する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/cicd_for_iac/resume/repository/{uuid}/``
     - リモートリポジトリの再開
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/cicd_for_iac/resume/file_link/{uuid}/``
     - 資材紐付の再開
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/oase/filter/{menu}/``
     - OASEのレコードを全件取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/oase/filter/{menu}/``
     - 検索条件を指定し、レコードを取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/oase/event_flow/history/``
     - 検索条件を指定し、イベントフローで扱う履歴情報（イベント履歴、アクション履歴）を取得する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ita/apply/``
     - オペレーションの生成からパラメータの適用までを行いConductor作業実行する
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ○
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/internal-api/health-check/liveness``
     - Internal health check liveness
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/internal-api/health-check/readiness``
     - Internal health check readiness
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕

Exastro ITA OASE Receiver API
-----------------------------

| ``/internal-api/...`` で始まるAPIは、Exastroの内部で使用するため、どのロールからも利用できません。

.. list-table::
   :header-rows: 1
   :widths: 8, 30, 22, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9

   * - メソッド
     - パス
     - 概要
     - システム管理者
     - オーガナイゼーション管理者
     - ユーザー・ロール管理者
     - ユーザー管理者
     - 当該ワークスペースメンバー
     - 当該ワークスペース管理者
     - 他ワークスペースメンバー
     - 他オーガナイゼーション
     - OASEエージェント
     - Ansible実行エージェント
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/oase_agent/event_collection/settings``
     - 対象のイベント収集設定を取得
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ✕
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/oase_agent/events``
     - イベントを受け取り、ラベリングして保存する
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
     - ✕
   * - ``GET``
     - ``/internal-api/health-check/liveness``
     - Internal health check liveness
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/internal-api/health-check/readiness``
     - Internal health check readiness
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕

Exastro ITA Ansible Execution Receiver API
------------------------------------------

| ``/internal-api/...`` で始まるAPIは、Exastroの内部で使用するため、どのロールからも利用できません。

.. list-table::
   :header-rows: 1
   :widths: 8, 30, 22, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9

   * - メソッド
     - パス
     - 概要
     - システム管理者
     - オーガナイゼーション管理者
     - ユーザー・ロール管理者
     - ユーザー管理者
     - 当該ワークスペースメンバー
     - 当該ワークスペース管理者
     - 他ワークスペースメンバー
     - 他オーガナイゼーション
     - OASEエージェント
     - Ansible実行エージェント
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ansible_execution_agent/instance/unexecuted``
     - 未実行インスタンス取得
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ansible_execution_agent/{execution_no}/notification/status``
     - 作業状態通知
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ansible_execution_agent/{execution_no}/populated_data``
     - 投入データ取得
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ansible_execution_agent/{execution_no}/result_data``
     - 結果データ受け取り・更新
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ansible_execution_agent/version``
     - バージョン通知
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/ansible_execution_agent/notification/execution``
     - 作業中通知
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
   * - ``GET``
     - ``/api/{organization_id}/workspaces/{workspace_id}/aap/{execution_no}/populated_data``
     - 投入データ取得
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
   * - ``POST``
     - ``/api/{organization_id}/workspaces/{workspace_id}/aap/{execution_no}/result_data``
     - 結果データ受け取り・更新
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ○
   * - ``GET``
     - ``/internal-api/health-check/liveness``
     - Internal health check liveness
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
   * - ``GET``
     - ``/internal-api/health-check/readiness``
     - Internal health check readiness
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
     - ✕
