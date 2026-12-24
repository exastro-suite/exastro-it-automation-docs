.. tip:: | About TITLE
   | When ServiceNow is selected as the notification method, what is written in TITLE is not used.

.. tip:: | About BODY

   | When ServiceNow is selected as the notification method, what is written in BODY is used as the request body.

   | Therefore, BODY must be written in the format of the request body used when registering a record with the ServiceNow REST API.

   - The template example is only an example. Customize it as appropriate for your actual operation.

   - For the parameters to use, see the manuals and the REST API reference for the ServiceNow application you use.

     - See the `ServiceNow Table API manual <https://www.servicenow.com/docs/en-US/bundle/washingtondc-api-reference/page/integrate/inbound-rest/concept/c_TableAPI.html>`_.

     - REST API Explorer

       - `https://<instance-name>.service-now.com/$restapi.do`

       -  For how to use the REST API Explorer, see the `ServiceNow manual <https://www.servicenow.com/docs/en-US/bundle/washingtondc-api-reference/page/integrate/inbound-rest/task/t_GetStartedAccessExplorer.html>`_.
