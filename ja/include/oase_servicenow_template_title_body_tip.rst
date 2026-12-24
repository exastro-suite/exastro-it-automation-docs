.. tip:: | TITLEについて
   | ServiceNow を通知方法として選択した場合、TITLE に記載した内容は使用されません。

.. tip:: | BODYについて

   | ServiceNow を通知方法として選択した場合、BODY に記載した内容をリクエストボディとして使用します。

   | そのため、BODY には、ServiceNow の REST API でレコード登録を行う際のリクエストボディの形式で記載する必要があります。

   - テンプレート例はあくまで一例です。実際の運用に合わせて、適宜カスタマイズしてください。

   - 使用するパラメータについては、ServiceNow の 利用するアプリケーションに応じて、 マニュアルや、REST API リファレンスを参照してください。

     - `ServiceNowテーブルAPIマニュアル <https://www.servicenow.com/docs/ja-JP/bundle/washingtondc-api-reference/page/integrate/inbound-rest/concept/c_TableAPI.html>`_ を参照してください

     - REST APIエクスプローラー

       - `https://<instance-name>.service-now.com/$restapi.do`

       -  REST APIエクスプローラーの利用については、`ServiceNowのマニュアル <https://www.servicenow.com/docs/ja-JP/bundle/washingtondc-api-reference/page/integrate/inbound-rest/task/t_GetStartedAccessExplorer.html>`_ を参照してください
