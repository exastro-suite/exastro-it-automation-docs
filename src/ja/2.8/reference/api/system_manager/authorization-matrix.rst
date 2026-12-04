.. _api_system_manager_authorization_matrix:

==============
認可マトリクス
==============

| システム管理者向けAPIについて、ロールごとのアクセス可否をまとめます。
| APIのアクセス方法は :ref:`api_system_manager` を参照してください。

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

| システム管理者向けのAPIは、管理用ポートからのみ利用できます。

Exastro Platform API
--------------------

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
     - ``/auth/realms/master/protocol/openid-connect/token``
     - create token for system manager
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
