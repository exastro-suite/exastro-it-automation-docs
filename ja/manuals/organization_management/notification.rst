========
通知管理
========

はじめに
========

| 本書では、Exastro システム における 通知管理 について説明します。

.. _notification_management:

通知先設定の登録
================

| 通知管理では、IT AutomationやOASEで利用するイベントごとの通知を受け取るための設定を行うことが出来ます。

.. _notification_entry:

通知先設定の登録手順
--------------------

| 通知先設定は、下記の手順で行ないます。

#. | Exastro システムにオーガナイゼーション管理者でログインします。

#. | メニューより :menuselection:`通知管理` をクリックします。

   .. figure:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

   .. note:: | OASE機能について
      | OASE機能の詳細につきましては :doc:`../oase/oase_common` をご参照ください。

#. | :menuselection:`通知先ワークスペース一覧` 画面が表示されるので、通知先設定を行いたいワークスペースを選択、または :guilabel:`通知先設定` をクリックします。

   .. figure:: /images/ja/manuals/platform/notification/通知先ワークスペース一覧画面.png
      :width: 600px
      :align: left

   .. note:: | アクセス権限のあるワークスペースのみ表示されます。


#. | :menuselection:`通知先設定一覧` 画面が表示されるので、 :guilabel:`作成` をクリックします。

   .. figure:: /images/ja/manuals/platform/notification/通知先設定一覧画面.png
      :width: 600px
      :align: left

#. | :menuselection:`新規通知先設定` 画面が表示されるので、通知先の情報を入力し、 :guilabel:`登録` をクリックします。

   - 新規通知先設定画面（共通部、送信設定）

     .. figure:: /images/ja/manuals/platform/notification/新規通知先設定画面_共通_v2-11.png
        :width: 600px
        :align: left

     .. list-table:: 新規通知先設定登録 - 共通部、送信設定
        :widths: 30 70
        :header-rows: 1
        :align: left

        * - 項目名
          - 説明
        * - 通知先ID
          - | 通知先に割り当てる一意のIDを指定します。
            | ここで指定した ID を使ってシステム間の連携を行います。
            | 初期値として自動的にIDが付与されます。
        * - 通知先名
          - | 通知先に割り当てる名前を指定します。
        * - 通知方法
          - | 通知方法を指定します。
            | 選択した通知方法に応じて、以下の各設定項目が表示されます。
        * - 送信設定
          - | OASEで利用できるイベント種別ごとの通知有無を選択します。



   |

   - 通知方法がMailの時の画面

     .. figure:: /images/ja/manuals/platform/notification/新規通知先設定画面_Mail_v2-11.png
        :width: 600px
        :align: left

     .. list-table:: 新規通知先設定登録 - Mail
        :widths: 20 80
        :header-rows: 1
        :align: left

        * - 項目名
          - 説明
        * - | 通知先(to, cc, bcc)
          - | Mailで通知するメールアドレスを指定します。

   |

   - 通知方法がTeams(Workflows)の時の画面

     .. figure:: /images/ja/manuals/platform/notification/新規通知先設定画面_TeamsWF_v2-11.png
        :width: 600px
        :align: left

     .. list-table:: 新規通知先設定登録 - Teams(Workflows)
        :widths: 30 70
        :header-rows: 1
        :align: left

        * - 項目名
          - 説明
        * - 通知先(URL)
          - | Teamsのワークフローの「Webhook要求を受信するとチャネルに投稿する」で発行したURLを指定します。

   |

   - 通知方法がWebhookの時の画面

     .. figure:: /images/ja/manuals/platform/notification/新規通知先設定画面_Webhook_v2-11.png
        :width: 600px
        :align: left

     .. list-table:: 新規通知先設定登録 - Webhook
        :widths: 30 70
        :header-rows: 1
        :align: left

        * - 項目名
          - 説明
        * - 通知先(URL)
          - | Webhookを送信するURLを指定します。
        * - 通知先(Header)
          - | Webhookを送信する際のHTTP HeaderをJSON形式で指定します。

   .. note::
      | 通知先(URL)はグローバルなIPアドレスでないホストを指定することはできません。
      | グローバルなIPアドレスでないホストを指定する場合は、事前にシステム管理者にて通知先の許可ホストに追加する必要があります。
      | 詳細は「 :ref:`systemcommonsetting` 」を参照してください。

   |

   - 通知方法がServiceNowの時の画面

     .. figure:: /images/ja/manuals/platform/notification/新規通知先設定画面_ServiceNow_v2-11.png
        :width: 600px
        :align: left

     .. list-table:: 新規通知先設定登録 - ServiceNow
        :widths: 30 70
        :header-rows: 1
        :align: left

        * - 項目名
          - 説明
        * - 通知先(ServiceNow API URL (個別登録用))
          - | ServiceNow テーブルAPIのURLを入力します。
        * - 通知先(ServiceNow ユーザー)
          - | ServiceNowに送信する際のユーザーを指定します。
        * - 通知先(ServiceNow パスワード)
          - | ServiceNowに送信する際のユーザーパスワードを指定します。
        * - 通知先(一括登録)
          - | バッチAPIを利用して一括で登録を行いたい場合は「一括登録」にチェックを入れます。
        * - 通知先(ServiceNow API URL (一括登録用))
          - | ServiceNow バッチAPIのURLを入力します。
        * - 通知先(送信間隔 (秒))
          - | 一括登録を実行する間隔を指定します。ここで指定した秒数毎にバッチAPIがコールされます。
        * - 通知先(一回に送信する最大件数)
          - | 一括登録を実行する際に送信されるメッセージの最大件数を指定します。

   |

   .. note:: | ServiceNowへの通知（登録／更新）について
      | ServiceNowへの通知は、新規レコードの登録（POST）と、既存レコードの更新（PATCH）の両方に対応しています。
      | 通知ジョブの登録時に、更新先のレコードを一意に特定する情報（sys_id）が連携された場合は更新（PATCH）、連携されなかった場合は新規登録（POST）として送信されます。
      | 例：OASEでインシデントの起票→対処→クローズを行う場合、起票時は新規登録（POST）され、対処・クローズ時は同じ通知先であれば起票時のレコードが更新（PATCH）されます。
      |
      | OASEのルール設定で、事前通知と事後通知の通知先が同一のServiceNow宛先として設定されている場合、事前通知で新規登録されたレコードのsys_idが自動的に事後通知に引き継がれ、事後通知は当該レコードの更新（PATCH）として送信されます。
      | 事前通知と事後通知の通知先が異なる場合や、事前通知を行っていない場合は、sys_idの引き継ぎは行われず、事後通知は新規登録（POST）として送信されます。
      | OASEのルール設定（事前・事後通知）については、 :doc:`../oase/oase` を参照してください。
      | 送信された通知の登録（POST）／更新（PATCH）の結果は、 :ref:`notification_job_list` から確認できます。

   |

   .. tip:: | 通知のテンプレートについて
      | ServiceNowの通知方法を利用する場合は、テンプレートのフォーマット調整が必須です。
      | 通知のテンプレートについては、 :ref:`notification_template_common` を参照してください。
      | 設定変更、設定例については、 :ref:`notification_template_sample_servicenow_register` を参照してください。

   |
   | 送信設定で選択可能なイベント種別とタイミングは :ref:`こちら<oase_event_category>` を参照してください。

通知先設定の詳細確認
--------------------

| 通知先設定の詳細確認は、下記の手順で行ないます。

#. | Exastro システムにオーガナイゼーション管理者でログインします。

#. | メニューより :menuselection:`通知管理` をクリックします。

   .. figure:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | :menuselection:`通知先ワークスペース一覧` 画面が表示されるので、通知先設定の詳細確認を行いたいワークスペースを選択、または :guilabel:`通知先設定` をクリックします。

   .. figure:: /images/ja/manuals/platform/notification/通知先ワークスペース一覧画面.png
      :width: 600px
      :align: left

   .. tip:: | アクセス権限のあるワークスペースのみ表示されます。

#. | :menuselection:`通知先設定一覧` 画面が表示されるので、詳細確認を行いたい通知先設定をクリックします。

   .. figure:: /images/ja/manuals/platform/notification/通知先設定一覧画面_edit_v2-8.png
      :width: 600px
      :align: left

#. | :menuselection:`通知先設定詳細` 画面が表示されます。
   | 詳細確認の他、編集、削除、通知テストが実施できます。

   .. figure:: /images/ja/manuals/platform/notification/通知先設定詳細画面_v2-11.png
      :width: 600px
      :align: left

   .. tip::
      | 通知テストについて
      | 登録されている通知先設定の内容で、メッセージの通知テストを行う場合は、:guilabel:`通知テスト` ボタンを押下して、メッセージ通知を確認できます。
      | :guilabel:`通知テスト` ボタン押下後、確認画面が表示され、応答後、メッセージが指定された通知先に送信されます。
      | 送信されるタイトル・本文は"notification test"となります。

   |


通知先設定編集
--------------

| 通知先設定の編集は、下記の手順で行ないます。

#. | Exastro システムにオーガナイゼーション管理者でログインします。
#. | メニューより :menuselection:`通知管理` をクリックします。

   .. figure:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | :menuselection:`通知先ワークスペース一覧` 画面が表示されるので、通知先設定の編集を行いたいワークスペースを選択、または :guilabel:`通知先設定` をクリックします。

   .. figure:: /images/ja/manuals/platform/notification/通知先ワークスペース一覧画面.png
      :width: 600px
      :align: left

   .. note:: | アクセス権限のあるワークスペースのみ表示されます。

#. | :menuselection:`通知先設定一覧` 画面が表示されるので、 :guilabel:`編集` をクリックします。

   .. figure:: /images/ja/manuals/platform/notification/通知先設定一覧画面_edit_v2-8.png
      :width: 600px
      :align: left

#. | :menuselection:`通知先設定編集` 画面が表示されるので、通知先の情報を編集し、 :guilabel:`登録` をクリックします。

   .. figure:: /images/ja/manuals/platform/notification/新規通知先設定画面_Mail_v2-11.png
      :width: 600px
      :align: left

   |

   .. list-table:: 通知先設定編集
      :widths: 30 70
      :header-rows: 1
      :align: left

      * - 項目名
        - 説明
      * - | 通知先ID
        - | 通知先IDは変更出来ません。
      * - | 通知先名
        - | 通知先に割り当てる名前を指定します。
      * - | 通知方法
        - | 通知方法を指定します。
      * - | 通知先
        - | 指定した通知方法によって設定が異なります。
          | 詳細は :ref:`notification_entry` を参照ください。

   |

通知先設定削除
--------------

#. | Exastro システムにオーガナイゼーション管理者でログインします。
#. | メニューより :menuselection:`通知管理` をクリックします。

   .. figure:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | :menuselection:`通知先ワークスペース一覧` 画面が表示されるので、通知先設定の編集を行いたいワークスペースを選択、または :guilabel:`通知先設定` をクリックします。

   .. figure:: /images/ja/manuals/platform/notification/通知先ワークスペース一覧画面.png
      :width: 600px
      :align: left

   .. note:: | アクセス権限のあるワークスペースのみ表示されます。

#. | :menuselection:`通知先設定一覧` 画面が表示されるので、 :guilabel:`削除` をクリックします。

   .. figure:: /images/ja/manuals/platform/notification/通知先設定一覧画面_delete_v2-8.png
      :width: 600px
      :align: left

#. | 確認メッセージが表示されるので、:kbd:`ワークスペースID/通知先ID` を入力し、 :guilabel:`はい、削除します` をクリックします。

   .. figure:: /images/ja/manuals/platform/notification/通知先設定削除実行確認画面.png
      :width: 600px
      :align: left

   .. tip::
      | 一度削除した通知先設定を復元することは出来ません。

.. _notification_job_list:

通知ジョブの確認
================

| 通知管理の設定に基づいて送信された通知（ServiceNowへのインシデント登録・更新を含む）は、「通知ジョブ」として記録されており、一覧・詳細画面でその送信結果を確認することができます。

通知ジョブ一覧の確認
---------------------

| 通知ジョブ一覧の確認は、下記の手順で行ないます。

#. | Exastro システムにオーガナイゼーション管理者でログインします。

#. | メニューより :menuselection:`ジョブ管理 --> 通知ジョブ一覧` をクリックします。

#. | :menuselection:`通知ジョブ対象ワークスペース一覧` 画面が表示されるので、確認したいワークスペースを選択、または :guilabel:`通知ジョブ一覧` をクリックします。

   .. figure:: /images/ja/manuals/platform/notification/通知ジョブ対象ワークスペース一覧画面_v2-11.png
      :width: 600px
      :align: left

   .. tip:: | アクセス権限のあるワークスペースのみ表示されます。

#. | :menuselection:`通知ジョブ一覧` 画面が表示されます。

   .. figure:: /images/ja/manuals/platform/notification/通知ジョブ一覧画面_v2-11.png
      :width: 900px
      :align: left

   | 一覧画面では、以下の検索条件での絞り込みおよび並び替え（昇順／降順）ができます。

   .. list-table:: 通知ジョブ一覧 - 検索条件
      :widths: 30 70
      :header-rows: 1
      :align: left

      * - 項目名
        - 説明
      * - 通知ID
        - 通知ジョブIDを指定して絞り込みます（完全一致）。
      * - ステータス
        - | 通知の送信結果ステータス（Unsent／Successful／Failed／AbortedExpired）をプルダウンから選択して絞り込みます。
      * - 通知方式
        - | Mail／Teams(Workflows)／Teams／Webhook／ServiceNowをプルダウンから選択して絞り込みます。
      * - 宛先名
        - 通知先名を指定して絞り込みます（部分一致）。
      * - 登録日時（From/To）
        - 通知ジョブが登録された日時の範囲で絞り込みます。
      * - 送信日時（From/To）
        - 通知が送信（成功）された日時の範囲で絞り込みます。未送信・送信失敗の通知ジョブは対象になりません。
      * - HTTPレスポンスコード
        - 送信先から返却されたHTTPレスポンスコードを指定して絞り込みます。
      * - リトライ回数
        - 送信リトライが行われた回数を指定して絞り込みます。

   | 複数の条件を指定した場合は、すべての条件を満たす通知ジョブに絞り込まれます（AND条件）。

   | 一覧画面には、以下の項目が表示されます。

   .. list-table:: 通知ジョブ一覧 - 表示項目
      :widths: 30 70
      :header-rows: 1
      :align: left

      * - 項目名
        - 説明
      * - 通知ID
        - 通知ジョブを一意に識別するIDを表示します。
      * - 宛先名
        - 送信先の通知先名を表示します。
      * - 通知方式
        - Mail／Teams(Workflows)／Teams／Webhook／ServiceNowのいずれかを表示します。
      * - ステータス
        - | 通知の送信結果ステータスを表示します。
          | Unsent：未送信、Successful：送信成功、Failed：送信失敗、AbortedExpired：有効期限切れで処理中止（送信キューを捌き切れず一定時間以上経過した場合）
      * - 登録日時
        - 通知ジョブが登録された日時を表示します。
      * - 送信日時
        - 通知が送信（成功）した日時を表示します。
      * - HTTP応答
        - 送信先から返却されたHTTPレスポンスコードを表示します。
      * - ServiceNow送信方式
        - | 通知方式がServiceNowの場合のみ表示されます。
          | 新規登録（POST）／更新（PATCH）のいずれで送信されたかを表示します。
      * - リトライ回数
        - 送信リトライが行われた回数を表示します。

   | また、一覧の内容はCSV形式で出力することができます。

通知ジョブ詳細の確認
---------------------

| 通知ジョブ詳細の確認は、下記の手順で行ないます。

#. | :ref:`notification_job_list` の手順に従い、 :menuselection:`通知ジョブ一覧` 画面を表示します。

#. | 詳細を確認したい通知ジョブをクリックします。

#. | :menuselection:`通知ジョブ詳細` 画面が表示されます。

   .. figure:: /images/ja/manuals/platform/notification/通知ジョブ詳細画面_v2-11.png
      :width: 900px
      :align: left

   | 詳細画面では、以下の項目を確認できます。

   .. list-table:: 通知ジョブ詳細 - 表示項目
      :widths: 30 70
      :header-rows: 1
      :align: left

      * - 項目名
        - 説明
      * - 通知ID
        - 通知ジョブを一意に識別するIDを表示します。
      * - 宛先ID
        - 送信先の通知先IDを表示します。
      * - 宛先名
        - 送信先の通知先名を表示します。
      * - 通知方式
        - Mail／Teams(Workflows)／Teams／Webhook／ServiceNowのいずれかを表示します。
      * - Func ID
        - 通知の発生元となった機能のIDを表示します。
      * - ステータス
        - | 通知の送信結果ステータスを表示します。
          | Unsent：未送信、Successful：送信成功、Failed：送信失敗、AbortedExpired：有効期限切れで処理中止（送信キューを捌き切れず一定時間以上経過した場合）
      * - 送信日時
        - 通知が送信（成功）した日時を表示します。
      * - ServiceNow送信方式
        - | 通知方式がServiceNowの場合のみ表示されます。
          | 新規登録（POST）／更新（PATCH）のいずれで送信されたかを表示します。
      * - Func情報
        - 通知の発生元から連携された付加情報を表示します。
      * - 通知メッセージ内容
        - 送信した通知のタイトル・本文の内容を表示します。
      * - HTTPレスポンスコード
        - 送信先から返却されたHTTPレスポンスコードを表示します。
      * - HTTPレスポンスボディ
        - 送信先から返却されたHTTPレスポンスボディの内容を表示します。
      * - リトライ有効
        - 送信失敗時のリトライが有効かどうかを表示します。
      * - リトライ回数
        - 実際に送信リトライが行われた回数を表示します。
      * - リトライ上限
        - 送信リトライの上限回数を表示します。
      * - 登録日時
        - 通知ジョブが登録された日時を表示します。
      * - 更新日時
        - 通知ジョブが最後に更新された日時を表示します。
