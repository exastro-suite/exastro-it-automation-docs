=====================================================
Performing Instance Scale-In (Answer)
=====================================================

Problem (restated)
==================

| Configure OASE so that the scale-in action is executed when an event occurs indicating that the number of requests has recovered to within the threshold, as shown below.

.. list-table:: Notification email list
   :widths: 5 10 10
   :header-rows: 1

   * - Notification content
     - When the number of requests recovers to within the threshold with 2 instances running
     - When the number of requests recovers to within the threshold with 3 instances running
   * - :kbd:`Subject`
     - :kbd:`[info] Requests: Threshold recovery`
     - :kbd:`[info] Requests: Threshold recovery`
   * - :kbd:`Body`
     - | :kbd:`The number of requests has recovered to within the threshold.`
       | :kbd:`RequestCount < 50`
     - | :kbd:`The number of requests has recovered to within the threshold.`
       | :kbd:`RequestCount < 100`

Considering the work to be automated in detail
==============================================

| First, let's plan the work.

| In this scenario, the following maintenance work is executed automatically.

- Work C: Scale in the instances

|

| In the assumed configuration, Work C is executed

 | when, with one instance already scaled out and two instances running, the number of requests recovers to within the post-scale-in threshold of 50 requests/min.
 | when, with two instances already scaled out and three instances running, the number of requests recovers to within the post-scale-in threshold of 100 requests/min.

| Now that this is organized, let's perform the following OASE settings concretely.

1. Event collection settings
2. Label settings
3. OASE Agent settings
4. Rule settings

Event collection settings
=========================

How to configure event collection
---------------------------------

| In the event collection settings, you configure which external service the agent collects events from.

.. Warning::
   | If the settings from the previous scenarios remain, these settings are not required.

| Register the external service information from :menuselection:`OASE Management --> Event Collection`.

| Click the :guilabel:`Register` button and register the following event collection.

.. figure:: /images/learn/quickstart/oase/OASE_answer_scale-in/OASE_answer_scale-in_エージェント登録詳細画面.png
   :width: 1200px
   :alt: Event collection registration screen

.. list-table:: Event collection setting values
   :widths: 15 10 10 10 10 10 10
   :header-rows: 2

   * - Event collection setting name
     - Connection method
     - Request method
     - Destination
     - Authentication method
     -
     - TTL
   * -
     -
     -
     -
     - User name
     - Password
     -
   * - :kbd:`Request monitoring`
     - :kbd:`IMAP password authentication`
     - :kbd:`IMAP: Plaintext`
     - :kbd:`**.***.**.***`
     - :kbd:`*****@**.***`
     - :kbd:`**`
     - :kbd:`60`

| When you have finished entering the values, click the :menuselection:`Edit Confirm` button to register.

.. tip::
   | For the `*` parts, enter the information of your own external service.

Label settings
==============

| Create the labels to be assigned to the collected events and configure the conditions for assigning them.

.. list-table:: Label list
   :widths: 10 15
   :header-rows: 1

   * - Label key
     - Purpose
   * - subject
     - A label that makes it possible to identify the content of the event
   * - requestcount
     - A label for identifying the threshold that served as the basis
   * - instance
     - A label that indicates the result of Work C

.. note::
   | You do not need to manage all the information contained in an event as labels. Add or review them as appropriate when they become necessary.

Creating labels
---------------

.. Warning::
   | If the settings from the previous scenarios remain, these settings are not required.

| In :menuselection:`Label Creation`, you create the keys (labels) used to identify events.

| Create the labels from :menuselection:`OASE --> Label --> Label Creation`.

| Click the :guilabel:`Register` button and add the following label settings.
| Click the :guilabel:`Add` button to add rows as needed.

.. figure:: /images/learn/quickstart/oase/OASE_answer_scale-in/OASE_answer_scale-in_ラベル作成登録詳細画面.png
   :width: 1200px
   :alt: Label creation screen

.. list-table:: Label creation setting values
   :widths: 10 10
   :header-rows: 1

   * - Label key
     - Color code
   * - :kbd:`subject`
     - :kbd:`#FBFF00`
   * - :kbd:`requestcount`
     - :kbd:`#7F76F9`
   * - :kbd:`instance`
     - :kbd:`#00FF33`

| When you have finished entering the values, click the :guilabel:`Edit Confirm` button to register.

.. note::
   | Setting a color code for each label makes the labels easy to tell apart when they are assigned.

Configuring the conditions for assigning labels
-----------------------------------------------

| In :menuselection:`Label Assignment`, you configure the conditions for assigning labels to events and the content of the labels to assign when the conditions are met.
| This time, you need to assign a label that indicates whether the event notifies that the request count has recovered to within the threshold.

.. Warning::
   | For "Request count monitoring", if the setting from the previous scenarios remains, it does not need to be configured.

| Configure the settings for assigning labels from :menuselection:`OASE --> Label --> Label Assignment`.

| Click the :guilabel:`Register` button and add the following label assignment settings.
| Click the :guilabel:`Add` button to add rows as needed.

.. figure:: /images/learn/quickstart/oase/OASE_answer_scale-in/OASE_answer_scale-in_ラベル付与詳細画面.png
   :width: 1200px
   :alt: Label assignment

.. list-table:: Label assignment setting values
   :widths: 10 10 10 10 10 20 10 10
   :header-rows: 2

   * - Labeling setting name
     - Event collection setting name
     - Search conditions
     -
     -
     -
     - Label
     -
   * -
     -
     - Key
     - Value data type
     - Comparison method
     - Value to compare
     - Key
     - Value
   * - :kbd:`Notification name`
     - :kbd:`Request monitoring`
     - :kbd:`subject`
     - :kbd:`String`
     - :kbd:`==`
     - :kbd:`[info] Requests: Threshold recovery`
     - :kbd:`subject`
     - :kbd:`Request count recovered`
   * - :kbd:`Request count monitoring`
     - :kbd:`Request monitoring`
     - :kbd:`body.plain`
     - :kbd:`Other`
     - :kbd:`RegExp`
     - :kbd:`RequestCount . (\\d{2,3})`
     - :kbd:`requestcount`
     - :kbd:`\\1`

| When you have finished entering the values, click the :guilabel:`Edit Confirm` button to register.

.. tip::
   | The labeling setting name and the event collection setting name can be set arbitrarily. Choose names that are easy to understand.
   | This configures the assignment of the "subject" label, which identifies the notification content from the email subject.
   | It also configures the assignment of the "requestcount" label, which refers to the threshold that served as the basis of the notification from the email body.

OASE Agent settings
===================

| Configure the OASE Agent and run it.

.. Warning::
   | If the settings from the previous scenarios remain, these settings are not required.

.. note::
   | For details on the OASE Agent, see the following page.
   | :doc:`OASE Agent on Docker Compose - Online <../../installation/online/oase_agent/docker_compose>`

Configuring .env
----------------

| Set the values configured in the previous steps in the items of .env.

| Enter the following content in :file:`exastro-docker-compose/ita_ag_oase/.env`.

.. figure:: /images/learn/quickstart/oase/OASE_answer_scale-in/OASE_answer_scale-in_OASEエージェント設定画面.png
   :width: 1200px
   :alt: .env

.. list-table:: .env setting values
   :widths: 10 10
   :header-rows: 1

   * - Item name
     - Setting value
   * - :kbd:`AGENT_NAME`
     - :kbd:`ita-oase-agent-01`
   * - :kbd:`EXASTRO_URL`
     - :kbd:`http://********`
   * - :kbd:`EXASTRO_ORGANIZATION_ID`
     - :kbd:`********`
   * - :kbd:`EXASTRO_WORKSPACE_ID`
     - :kbd:`********`
   * - :kbd:`EXASTRO_USERNAME`
     - :kbd:`********`
   * - :kbd:`EXASTRO_PASSWORD`
     - :kbd:`********`
   * - :kbd:`EVENT_COLLECTION_SETTINGS_NAMES`
     - :kbd:`Request monitoring`
   * - :kbd:`EXECUTE_INTERVAL`
     - :kbd:`5`
   * - :kbd:`LOG_LEVEL`
     - :kbd:`INFO`

.. tip::
   | For the `*` parts, enter your own information.
   | "EXASTRO_USERNAME" and "EXASTRO_PASSWORD" are those of the workspace.
   | For details on each item, see :menuselection:`2.8.1. OASE Agent processing flow and .env setting values` on the following page.
   | :doc:`OASE Management <../../manuals/oase/oase_management>`

Running the agent
-----------------

| Let's start the container using the following commands.

.. code-block:: shell
   :caption: When using the docker command (Docker environment)

   docker compose up -d --wait

.. code-block:: shell
   :caption: When using the docker-compose command (Podman environment)

   docker-compose up -d --wait

| Confirm that the status is `Healthy`.

| Check the logs with the following command to confirm that the connection is successful.

.. code-block:: shell
   :caption: When using the docker command (Docker environment)

   docker compose logs -f

.. code-block:: shell
   :caption: When using the docker-compose command (Podman environment)

   docker-compose logs -f

| If errors appear, check that each setting value in the .env file is correct.

Rule settings
=============

| In :menuselection:`Rule`, you can link the condition that identifies an event with the work you want to execute when an event matching that condition occurs.
| The condition that identifies the event is set in :menuselection:`Filter`, and the work to execute is set in :menuselection:`Action`.
| In :menuselection:`Rule`, you link a :menuselection:`Filter` and an :menuselection:`Action`.

.. note::
  | The :menuselection:`Event Flow` displays events, such as those collected by the OASE Agent, in chronological order.
  | The displayed events have labels assigned according to the label assignment settings.
  | From this screen, you can also configure :menuselection:`Filter`, :menuselection:`Action`, and :menuselection:`Rule`.

| First, let's proceed with the settings by generating a request-count-recovered event with two instances running, as shown below.

.. list-table:: Notification email list
   :widths: 5 10
   :header-rows: 1

   * - Notification content
     - Request count recovered
   * - :kbd:`Subject`
     - :kbd:`[info] Requests: Threshold recovery`
   * - :kbd:`Body`
     - | :kbd:`The number of requests has recovered to within the threshold.`
       | :kbd:`RequestCount < 50`

Configuring filters
-------------------

| In :menuselection:`Filter`, you configure the condition for detecting events based on labels.
| Let's set a condition that can identify, from the subject and body of the event, the events that match the conditions for scaling in.

.. note::
  | A scale-in is performed when the number of requests recovers to within the threshold while fewer than three instances are running.
  | The threshold is 50 requests/min per instance.

| Configure the :menuselection:`Filter` from :menuselection:`OASE --> Rule --> Filter`.

| Click the :guilabel:`Register` button and add the following filter settings.

.. figure:: /images/learn/quickstart/oase/OASE_answer_scale-in/OASE_answer_scale-in_フィルター設定詳細画面.png
   :width: 1200px
   :alt: Filter

.. list-table:: Filter setting values
   :widths: 10 10 20 10
   :header-rows: 1

   * - Enabled
     - Filter name
     - Filter condition
     - Search method
   * - :kbd:`True`
     - :kbd:`request_range`
     - :kbd:`[["subject", "==", "Request count recovered"], ["requestcount", "≠", "150"]]`
     - :kbd:`Unique`

| When you have finished entering the values, click the :guilabel:`Edit Confirm` button to register.

| Filters can also be configured from :menuselection:`OASE --> Event --> Event Flow`.

.. tip::
   | The filter name can be set arbitrarily. Choose a name that is easy to understand.
   | The filter condition is set so that the value of the label "subject" identifies the event as a notification that the request count has recovered to within the threshold.
   | The filter condition is set so that the value of the label "requestcount" identifies the threshold that served as the basis of the notification.
   | This time, the same action is executed when the threshold is 50 or 100, so the condition is set to anything other than 150. If you want separate settings, such as different actions for each threshold, set a separate filter for each threshold.

   | The label "requestcount" alone cannot tell whether the event is an exceeded event or a recovery event, so the label "subject" is also set in the filter condition so that the event can be identified uniquely.
   | In this way, even if a specific label is not assigned to each event, you can identify an event uniquely by setting multiple filter conditions as needed.

.. note::
  | When an unknown event occurs, we recommend configuring from :menuselection:`OASE --> Event --> Event Flow`.
  | You can configure intuitively while referring to the event.

| From :menuselection:`OASE --> Event --> Event Flow`, configure as follows.

.. figure:: /images/learn/quickstart/oase/OASE_answer_scale-in/OASE_answer_scale-in_フィルター設定.gif
   :width: 1200px
   :alt: Event flow - Filter

.. Warning::
  | To detect an event with a filter, the filter must be configured before the event occurs.

Configuring actions
-------------------

| In :menuselection:`Action`, you can specify a Conductor and an operation created in ITA.
| Let's register an action that scales in by one instance.

| Configure the :menuselection:`Action` from :menuselection:`OASE --> Event --> Event Flow`.

.. figure:: /images/learn/quickstart/oase/OASE_answer_scale-in/OASE_answer_scale-in_アクション設定.gif
   :width: 1200px
   :alt: Event flow - Action

.. list-table:: Action setting values
   :widths: 10 10 10 10
   :header-rows: 2

   * - Action name
     - Conductor name
     - Operation name
     - Host
   * -
     -
     -
     - Event integration
   * - :kbd:`scale-in`
     - :kbd:`Instance scale-in`
     - :kbd:`Instance scale-in`
     - :kbd:`false`

.. tip::
   | The action name can be set arbitrarily. Choose a name that is easy to understand.
   | The Conductor name and the operation name are selected from those configured in advance. This time, select the ones prepared for scale-in.

.. Warning::
  | To apply it to an event that has already occurred, the setting must be made within the TTL of that event.
  | If it is difficult to configure within the TTL, configure it in advance.

| From :menuselection:`OASE --> Rule --> Action`, configure as follows.

| Click the :guilabel:`Register` button and add the following action settings.

.. figure:: /images/learn/quickstart/oase/OASE_answer_scale-in/OASE_answer_scale-in_アクション設定詳細画面.png
   :width: 1200px
   :alt: Action

| When you have finished entering the values, click the :guilabel:`Edit Confirm` button to register.

How to configure rules
----------------------

| In :menuselection:`Rule`, you link a filter and an action.
| Link the action you want to execute when an event is detected by that filter.

| Configure the :menuselection:`Rule` from :menuselection:`OASE --> Event --> Event Flow`.

.. figure:: /images/learn/quickstart/oase/OASE_answer_scale-in/OASE_answer_scale-in_ルール設定.gif
   :width: 1200px
   :alt: Event flow - Rule

.. list-table:: Rule setting values
   :widths: 10 10 10 10 10 10 20 10 15 10
   :header-rows: 3

   * - Enabled
     - Rule name
     - Rule label name
     - Priority
     - Condition
     - Action
     - Conclusion event
     -
     -
     -
   * -
     -
     -
     -
     - Filter A
     - Action ID
     - Label Inheritance
     -
     - Conclusion label setting
     - TTL
   * -
     -
     -
     -
     -
     -
     - Action
     - Event
     -
     -
   * - :kbd:`True`
     - :kbd:`Scale-in`
     - :kbd:`Scale-in`
     - :kbd:`1`
     - :kbd:`request_range`
     - :kbd:`scale-in`
     - :kbd:`True`
     - :kbd:`False`
     - :kbd:`[["instance", "scale-in"]]`
     - :kbd:`60`

.. tip::
   | The rule name and the rule label name can be set arbitrarily. Choose names that are easy to understand.
   | For the condition, select the filter "request_range" configured in the filter settings.
   | For the action, select the action "scale-in" configured in the action settings.
   | As a result, when the filter "request_range" detects an event, the action "scale-in" is executed.

   | In the conclusion label setting, set the label to assign to the conclusion event that indicates that the action was executed.
   | It is a good idea to set a label that makes the conclusion event easy to identify.
   | The notification is based on the request count aggregated per minute, so the TTL is set to 60 seconds.

.. Warning::
  | To apply it to an event that has already occurred, the setting must be made within the TTL of that event.
  | If it is difficult to configure within the TTL, configure it in advance.

| From :menuselection:`OASE --> Rule --> Rule`, configure as follows.

| Click the :guilabel:`Register` button and add the following rule settings.

.. figure:: /images/learn/quickstart/oase/OASE_answer_scale-in/OASE_answer_scale-in_ルール設定詳細画面.png
   :width: 1200px
   :alt: Rule

| When you have finished entering the values, click the :guilabel:`Edit Confirm` button to register.

Checking the result
-------------------
| When the above settings are complete, check on the :menuselection:`Event Flow` screen how the action is executed based on the event that occurred.

.. tip::
   | If the TTL of the event you generated while configuring the rule has expired, generate the same event again.

.. list-table:: Notification email list
   :widths: 5 10
   :header-rows: 1

   * - Notification content
     - Request count recovered
   * - :kbd:`Subject`
     - :kbd:`[info] Requests: Threshold recovery`
   * - :kbd:`Body`
     - | :kbd:`The number of requests has recovered to within the threshold.`
       | :kbd:`RequestCount < 50`

| On the :menuselection:`OASE --> Event --> Event Flow` screen, you can see the events occurring in chronological order.
| Also confirm that the label set in the :menuselection:`Rule` is assigned to the conclusion event that indicates that the action was executed.

.. figure:: /images/learn/quickstart/oase/OASE_answer_scale-in/OASE_answer_scale-in_結果確認.gif
   :width: 1200px
   :alt: Event flow - Conclusion event

| Next, let's generate a request-count-recovered event with three instances running.

.. list-table:: Notification email list
   :widths: 5 10
   :header-rows: 1

   * - Notification content
     - Request count recovered
   * - :kbd:`Subject`
     - :kbd:`[info] Requests: Threshold recovery`
   * - :kbd:`Body`
     - | :kbd:`The number of requests has recovered to within the threshold.`
       | :kbd:`RequestCount < 100`

| Then the rule configured in advance is applied, and you can confirm up to the occurrence of the conclusion event.

.. figure:: /images/learn/quickstart/oase/OASE_answer_scale-in/OASE_answer_scale-in_結果確認2.gif
   :width: 1200px
   :alt: Event flow - Conclusion event (second time)
