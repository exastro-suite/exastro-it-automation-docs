======
運用編
======

AIアシスタント機能で、運用を自動化する方法を、実際に進めた事例にもとづいて紹介します。

.. rubric:: 概要

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - ページ
     - こんなときに読む
   * - :doc:`01_flow`
     - 何をどこまで自動にできるのか
   * - :doc:`02_progress`
     - どんな順に自動化が進んだのか

.. rubric:: 稼働と停止

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - ページ
     - こんなときに読む
   * - :doc:`03_scheduled_stop_start`
     - 夜間などに止めて、費用を抑えたい
   * - :doc:`04_scheduled_execution`
     - 点検や停止を、決まった時刻に動かしたい

.. rubric:: 異常への対応

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - ページ
     - こんなときに読む
   * - :doc:`05_anomaly_detection_flow`
     - 異常が出たとき、どう自動で対応するのか
   * - :doc:`06_oase_agent`
     - OASE を使うには、何が要るか
   * - :doc:`07_event_not_matched`
     - 異常が起きても、OASE が反応しない
   * - :doc:`08_auto_fix_approval`
     - どこまで自動で直し、どこで人が許すか
   * - :doc:`09_failure_injection_test`
     - 自動回復が動くかを、事前に確かめたい

.. rubric:: 運用の限界と守り

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - ページ
     - こんなときに読む
   * - :doc:`10_limitations`
     - 全部を AI に任せられるのか
   * - :doc:`11_secret_protection`
     - 運用の実行ログに、キーが出ないようにするには
   * - :doc:`12_judgment_stopped`
     - 異常を検知しない、原因が分からないときは
   * - :doc:`13_rebuildable_config`
     - 環境を作り直すときに、何を決めておくか

.. toctree::
   :hidden:
   :maxdepth: 2

   group_overview
   group_start_stop
   group_anomaly_response
   group_limits_protection
