============
サービス一覧
============

| 本書では Exastro IT Automation の各サービスを以下に記載します。

サービス一覧詳細
================

| 以下の一覧の「監視対象」列には監視すべきサービスを記載しています。
| 監視対象のサービスは「○」、対象外のサービスは「×」を記載しています。

| 「Probe」列には、Kubernetes のヘルスチェック機能である Probe が設定されているサービスを記載しています。
| Probe が設定されているサービスは「○」、設定されていないサービスは「×」を記載しています。
| Probe の詳細は :doc:`Kubernetes の自動復旧<../../configuration/kubernetes/overview>` を参照してください。

フロントエンド系コンテナ
------------------------

.. list-table::
   :widths: 15 1 1 25 25
   :header-rows: 1
   :align: left

   * - | サービス
     - | 監視対象
     - | Probe
     - | 説明
     - | 備考
   * - | ita-api-admin
     - | ○
     - | ○
     - | システム管理関連の利用を受け付けるAPI
     - |
   * - | ita-api-oase-receiver
     - | ○
     - | ○
     - | OASE専用の利用を受け付けるAPI
     - |
   * - | ita-api-ansible-execution-receiver
     - | ○
     - | ○
     - | Ansible Execution Agent連携時に使用されるAPI
     - |
   * - | ita-api-organization
     - | ○
     - | ○
     - | ITA全般のAPI
     - |
   * - | ita-api-mcp-server
     - | ○
     - | ○
     - | MCPサーバー（AIアシスタント画面などからの要求を受けて、ITAのAPIを呼び出すサービス）
     - |
   * - | ita-web-server
     - | ○
     - | ○
     - | ITAのフロントエンドWebサービス
     - |
   * - | platform-api
     - | ○
     - | ○
     - | 共通基盤APIコントローラーサービス
     - |
   * - | platform-auth
     - | ○
     - | ○
     - | 共通基盤認証・認可サービス
     - |
   * - | platform-web
     - | ○
     - | ○
     - | 共通基盤フロントエンドWebサービス
     - |
   * - | keycloak
     - | ○
     - | ○
     - | ID管理・アクセス管理サービス
     - | Exastro システムのユーザー管理全般

サーバーサイドジョブ系コンテナ
------------------------------

.. list-table::
   :widths: 15 1 1 25 25
   :header-rows: 1
   :align: left

   * - | サービス
     - | 監視対象
     - | Probe
     - | 説明
     - | 備考
   * - | platform-job
     - | ○
     - | ○
     - | 共通基盤ジョブサービス
     - |
   * - | ita-by-ansible-execute
     - | ○
     - | ○
     - | Ansible作業実行を管理するバックグラウンド実行サービス
     - |
   * - | ita-by-ansible-legacy-role-vars-listup
     - | ○
     - | ○
     - | Ansible-LegacyRoleで利用する変数を刈り取るバックグラウンド実行サービス
     - |
   * - | ita-by-ansible-legacy-vars-listup
     - | ○
     - | ○
     - | Ansible-Legacyで利用する変数を刈り取るバックグラウンド実行サービス
     - |
   * - | ita-by-ansible-pioneer-vars-listup
     - | ○
     - | ○
     - | Ansible-Pioneerで利用する変数を刈り取るバックグラウンド実行サービス
     - |
   * - | ita-by-ansible-towermaster-sync
     - | ○
     - | ○
     - | Ansible Towerの登録情報をITAに同期するバックグラウンド実行サービス
     - |
   * - | ita-by-cicd-for-iac
     - | ○
     - | ○
     - | CI/CD for IaCの設定を元に、リモートリポジトリとITAの資材を紐づけるバックグラウンド実行サービス
     - |
   * - | ita-by-collector
     - | ○
     - | ○
     - | 収集項目値管理の設定を元に、Ansibleの作業実行結果をパラメータシートへ自動で登録するバックグラウンド実行サービス
     - |
   * - | ita-by-conductor-regularly
     - | ○
     - | ○
     - | Conductor定期作業実行を行うバックグラウンド実行サービス
     - |
   * - | ita-by-conductor-synchronize
     - | ○
     - | ○
     - | Conductor作業を管理するバックグラウンド実行サービス
     - |
   * - | ita-by-excel-export-import
     - | ○
     - | ×
     - | 一括Excelエクスポート/インポートを実行するバックグラウンド実行サービス
     - |
   * - | ita-by-execinstance-dataautoclean
     - | ○
     - | ×
     - | オペレーション削除管理の設定を元に、期限を過ぎたオペレーションに紐づくデータ削除を行うバックグラウンド実行サービス
     - |
   * - | ita-by-file-autoclean
     - | ○
     - | ×
     - | ファイル削除管理の設定を元に、期限を過ぎたファイル削除を行うバックグラウンド実行サービス
     - |
   * - | ita-by-hostgroup-split
     - | ○
     - | ○
     - | ホストグループの設定を元に、パラメータシートに登録されたデータをホストごとに分解して登録するバックグラウンド実行サービス
     - |
   * - | ita-by-menu-create
     - | ○
     - | ×
     - | メニュー（パラメータシート）を作成するバックグラウンド実行サービス
     - |
   * - | ita-by-menu-export-import
     - | ○
     - | ×
     - | メニューエクスポート/インポートを実行するバックグラウンド実行サービス
     - |
   * - | ita-by-oase-conclusion
     - | ○
     - | ○
     - | OASEのルール判定を実行するバックグラウンド実行サービス
     - |
   * - | ita-by-terraform-cli-execute
     - | ○
     - | ○
     - | Terraform-CLI作業実行を管理するバックグラウンド実行サービス
     - |
   * - | ita-by-terraform-cli-vars-listup
     - | ○
     - | ○
     - | Terraform-CLIで利用する変数を刈り取るバックグラウンド実行サービス
     - |
   * - | ita-by-terraform-cloud-ep-execute
     - | ○
     - | ○
     - | Terraform-Cloud/EP作業実行を管理するバックグラウンド実行サービス
     - |
   * - | ita-by-terraform-cloud-ep-vars-listup
     - | ○
     - | ○
     - | Terraform-Cloud/EPで利用する変数を刈り取るバックグラウンド実行サービス
     - |

外部サービスに設定できるコンテナ
--------------------------------

.. list-table::
   :widths: 15 1 1 25 25
   :header-rows: 1
   :align: left

   * - | サービス
     - | 監視対象
     - | Probe
     - | 説明
     - | 備考
   * - | mariadb
     - | ○
     - | ○
     - | データベース
     - | Exastro システムの主データベース
   * - | mongodb
     - | ○
     - | ○
     - | ドキュメント指向データベース
     - | 主にOASE機能で利用
   * - | gitlab
     - | ○
     - | ○
     - | DevSecOpsプラットフォームサービス
     - | Red Hat Ansible Automation Platform の連携で使用

エージェント系コンテナ
----------------------

.. list-table::
   :widths: 15 1 1 25 25
   :header-rows: 1
   :align: left

   * - | サービス
     - | 監視対象
     - | Probe
     - | 説明
     - | 備考
   * - | ita-ag-oase
     - | ○
     - | ×
     - | OASEとイベント収集したい外部サービスとのエージェント
     - |
   * - | ita-by-ansible-agent
     - | ×
     - | ×
     - | Ansible-Coreで作業実行を行う際の作業対象用エージェント
     - | ita-by-ansible-executeで監視しているため監視対象としない。

その他のコンテナ
----------------

.. list-table::
   :widths: 15 1 1 25 25
   :header-rows: 1
   :align: left

   * - | サービス
     - | 監視対象
     - | Probe
     - | 説明
     - | 備考
   * - | ita-qdrant
     - | ○
     - | ○
     - | ベクトルデータベース
     - |
   * - | ita-migration
     - | ×
     - | ×
     - | ITAのマイグレーション用サービス
     - | インストール/アップグレード時のみのため監視対象としない。
   * - | platform-migration
     - | ×
     - | ×
     - | 共通基盤マイグレーションサービス
     - | インストール/アップグレード時のみのため監視対象としない。
