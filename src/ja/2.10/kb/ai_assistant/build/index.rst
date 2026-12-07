======
構築編
======

AIアシスタント機能で、AWS とオンプレミスを構築する方法を、実際に進めた事例にもとづいて紹介します。

.. rubric:: 概要

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - ページ
     - こんなときに読む
   * - :doc:`01_flow`
     - 何から始めて、どんな順に進めるのか
   * - :doc:`02_progress`
     - どのくらいかかり、何が詰まりやすいのか

.. rubric:: 準備

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - ページ
     - こんなときに読む
   * - :doc:`03_register_onprem`
     - 最初に何を準備し、何を確かめればよいか
   * - :doc:`04_runtime_agent`
     - 実行環境の版が合わないときは、どうするか
   * - :doc:`05_aws_permissions`
     - 権限エラーが出たら、どう直すか

.. rubric:: AWS を構築する

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - ページ
     - こんなときに読む
   * - :doc:`06_cloudformation_plan_apply`
     - 何から作り、どう確かめて進めるか
   * - :doc:`07_failed_stack_cleanup`
     - 失敗したスタックは、どうするか
   * - :doc:`08_change_set`
     - 更新で、何が変わるかを先に見たい
   * - :doc:`09_aws_parameter_values`
     - plan が通らない、作成で断られるのはなぜか

.. rubric:: オンプレミスを構築する

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - ページ
     - こんなときに読む
   * - :doc:`10_onprem_db_schema`
     - オンプレ側のデータベースは、どう準備するか
   * - :doc:`11_test_data`
     - 動作確認に使うデータは、どれくらい用意するか
   * - :doc:`12_aws_integration`
     - オンプレから AWS へ送る仕組みを、どう作るか
   * - :doc:`13_business_processing`
     - 業務処理は、どう作って入れるか

.. rubric:: AWS のアプリを作る

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - ページ
     - こんなときに読む
   * - :doc:`14_lambda_code`
     - コードの配置と更新は、どうするか
   * - :doc:`15_certificate`
     - 証明書は、どこで作ってどう入れるか
   * - :doc:`16_rds_schema`
     - データベースの準備と接続確認は

.. rubric:: 動作を確かめる

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - ページ
     - こんなときに読む
   * - :doc:`17_end_to_end_test`
     - 全体が動くことを、どう確かめるか
   * - :doc:`18_browser_check`
     - 社内の PC から画面が開けないときは

.. rubric:: 進め方の工夫

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - ページ
     - こんなときに読む
   * - :doc:`19_cost_saving`
     - 構築中の料金を、どう抑えるか
   * - :doc:`20_secret_protection`
     - キーやパスワードを、AI に渡さないには
   * - :doc:`21_small_iteration`
     - 失敗を少なくする作り方は
   * - :doc:`22_conversation_handover`
     - 会話が長くなって止まるときは

.. toctree::
   :hidden:
   :maxdepth: 2

   group_overview
   group_preparation
   group_aws_build
   group_onprem_build
   group_aws_app
   group_verification
   group_tips
