==================================
Performing Instance Scale-Out
==================================

About the work to be automated in this scenario
================================================

| In this scenario, the following maintenance work is executed automatically.

- Work A: Scale out the instances

|

| In the assumed configuration, Work A is executed

 | when the number of requests exceeds the threshold, provided that the number of running instances is at most three.

| In other words, since normally one instance is running, the situations in which the number of requests exceeds the threshold and a scale-out occurs are

 | when the request count exceeds 50 requests/min, the threshold for one running instance

 | when the request count exceeds 100 requests/min, the threshold for two running instances

Considering the specific settings
=================================

| Let's now plan how to configure OASE for this series of operation and maintenance tasks.

| To execute Work A according to the conditions, the following settings are required in OASE.

- Setting a: Settings for collecting events from an external service
- Setting b: Settings for identifying, among the collected events, the events related to the request count being exceeded
- Setting c: Settings for the condition that detects, among the events related to the request count being exceeded, the events that match the conditions of Work A to be automated
- Setting d: Registering Work A to be automated
- Setting e: Settings that link the sorting condition set in setting c with the work registered in setting d

| Now that this is organized, let's configure OASE concretely in the following order.

1. Event collection settings
2. Label settings
3. OASE Agent settings
4. Rule settings

Event collection settings
=========================

| The agent collects events from the external service specified in the event collection settings.
| Let's configure which external service the agent collects the request-count-exceeded events from.

.. tip::
  | To configure this, you need information about the target external service. Please have it ready.

How to configure event collection
---------------------------------

| In the event collection settings, you configure which external service the agent collects events from.
| Let's configure it based on the information of the mail server prepared in advance.

| Register the external service information from :menuselection:`OASE Management --> Event Collection`.

| Click the :guilabel:`Register` button and register the following agent.

.. figure:: /images/learn/quickstart/oase/OASE_scenario_scale-out/OASE_scenario_scale-out_エージェント登録詳細画面.png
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

| When you have finished entering the values, click the :guilabel:`Edit Confirm` button to register.

.. tip::
   | For the `*` parts, enter the information of your own external service.

Label settings
==============

| Create the labels to be assigned to the collected events and configure the conditions for assigning them.

| The label keys required this time are as follows.

.. list-table:: Label key list
   :widths: 10 15
   :header-rows: 1

   * - Label key
     - Purpose
   * - subject
     - A label that makes it possible to identify the content of the event
   * - requestcount
     - A label for identifying the threshold that served as the basis
   * - instance
     - A label that indicates the result of Work A

.. note::
   | You do not need to manage all the information contained in an event as labels. Add or review them as appropriate when they become necessary.

Creating labels
---------------

| In :menuselection:`Label Creation`, you create the keys (labels) used to identify events.

| Create the labels from :menuselection:`OASE --> Label --> Label Creation`.

| Click the :guilabel:`Register` button and add the following label settings.
| Click the :guilabel:`Add` button to add rows as needed.

.. figure:: /images/learn/quickstart/oase/OASE_scenario_scale-out/OASE_scenario_scale-out_ラベル作成登録詳細画面.png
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
| This time, you need to assign labels that indicate whether the event notifies that the request count was exceeded and what the threshold used as the basis was.

| Configure the settings for assigning labels from :menuselection:`OASE --> Label --> Label Assignment`.

| Click the :guilabel:`Register` button and add the following label assignment settings.
| Click the :guilabel:`Add` button to add rows as needed.

.. figure:: /images/learn/quickstart/oase/OASE_scenario_scale-out/OASE_scenario_scale-out_ラベル付与詳細画面.png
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
     - :kbd:`[alert] Requests: Threshold reached`
     - :kbd:`subject`
     - :kbd:`Request count exceeded`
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
| As a result, events are collected from the external service specified in the "Event collection settings", and labels are assigned to the events that match the "conditions for assigning labels".

.. note::
   | For details on the OASE Agent, see the following page.
   | :doc:`OASE Agent on Docker Compose - Online <../../installation/online/oase_agent/docker_compose>`

Configuring .env
----------------

| Set the values configured in the previous steps in the items of .env.

| Enter the following content in :file:`exastro-docker-compose/ita_ag_oase/.env`.

.. figure:: /images/learn/quickstart/oase/OASE_scenario_scale-out/OASE_scenario_scale-out_OASEエージェント設定画面.png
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

.. Warning::
  | If you run as a user whose UID is not 1000, run "chown -R 1000:1000 <path of the destination volume>".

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

| First, let's proceed with the settings by generating a request-count-exceeded event with one instance running, as shown below.

.. list-table:: Notification email list
   :widths: 5 10
   :header-rows: 1

   * - Notification content
     - Request count exceeded
   * - :kbd:`Subject`
     - :kbd:`[alert] Requests: Threshold reached`
   * - :kbd:`Body`
     - | :kbd:`The number of requests has exceeded the threshold.`
       | :kbd:`RequestCount > 50`

Configuring filters
-------------------

| In :menuselection:`Filter`, you configure the condition for detecting events based on labels.
| Let's set a condition that can identify, from the subject and body of the event, the events that match the conditions for scaling out.

.. note::
  | A scale-out is performed when the number of requests exceeds the threshold while fewer than three instances are running.
  | The threshold is 50 requests/min per instance.

| Configure the :menuselection:`Filter` from :menuselection:`OASE --> Rule --> Filter`.

| Click the :guilabel:`Register` button and add the following filter settings.

.. figure:: /images/learn/quickstart/oase/OASE_scenario_scale-out/OASE_scenario_scale-out_フィルター設定詳細画面.png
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
     - :kbd:`request_limit`
     - :kbd:`[["subject", "==", "Request count exceeded"], ["requestcount", "≠", "150"]]`
     - :kbd:`Unique`

| When you have finished entering the values, click the :guilabel:`Edit Confirm` button to register.

.. tip::
   | The filter name can be set arbitrarily. Choose a name that is easy to understand.
   | The filter condition is set so that the value of the label "subject" identifies the event as a notification that the request count was exceeded.
   | The filter condition is set so that the value of the label "requestcount" identifies the threshold that served as the basis of the notification.

   | This time, the same action is executed when the threshold is 50 or 100, so the condition is set to anything other than 150. If you want separate settings, such as different actions for each threshold, set a separate filter for each threshold.

   | The label "requestcount" alone cannot tell whether the event is an exceeded event or a recovery event, so the label "subject" is also set in the filter condition so that the event can be identified uniquely.
   | In this way, even if a specific label is not assigned to each event, you can identify an event uniquely by setting multiple filter conditions as needed.

| Filters can also be configured from :menuselection:`OASE --> Event --> Event Flow`.

.. note::
  | When an unknown event occurs, we recommend configuring from :menuselection:`OASE --> Event --> Event Flow`.
  | You can configure intuitively while referring to the event.

| From :menuselection:`OASE --> Event --> Event Flow`, configure as follows.

.. figure:: /images/learn/quickstart/oase/OASE_scenario_scale-out/scale-out_フィルター設定.gif
   :width: 1200px
   :alt: Event flow - Filter

.. Warning::
  | To detect an event with a filter, the filter must be configured before the event occurs.

Configuring actions
-------------------

| In :menuselection:`Action`, you can specify a Conductor and an operation created in ITA.
| Let's register an action that scales out by one instance.

| Let's configure the :menuselection:`Action` from :menuselection:`OASE --> Event --> Event Flow`.

.. figure:: /images/learn/quickstart/oase/OASE_scenario_scale-out/scale-out_アクション設定.gif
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
   * - :kbd:`scale-out`
     - :kbd:`Instance scale-out`
     - :kbd:`Instance scale-out`
     - :kbd:`false`

.. tip::
   | The action name can be set arbitrarily. Choose a name that is easy to understand.
   | The Conductor name and the operation name are selected from those configured in advance. This time, select the ones prepared for scale-out.

.. Warning::
  | To apply it to an event that has already occurred, the setting must be made within the TTL of that event.
  | If it is difficult to configure within the TTL, configure it in advance.

| From :menuselection:`OASE --> Rule --> Action`, configure as follows.

| Click the :guilabel:`Register` button and add the following action settings.

.. figure:: /images/learn/quickstart/oase/OASE_scenario_scale-out/OASE_scenario_scale-out_アクション設定詳細画面.png
   :width: 1200px
   :alt: Action

| When you have finished entering the values, click the :guilabel:`Edit Confirm` button to register.

How to configure rules
----------------------

| In :menuselection:`Rule`, you link a filter and an action.
| Link the action you want to execute when an event is detected by that filter.

.. note::
  | A scale-out is performed when the number of requests exceeds the threshold while fewer than three instances are running.
  | The threshold is 50 requests/min per instance.

| Let's configure the :menuselection:`Rule` from :menuselection:`OASE --> Event --> Event Flow`.

.. figure:: /images/learn/quickstart/oase/OASE_scenario_scale-out/scale-out_ルールの設定.gif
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
     - :kbd:`Scale-out`
     - :kbd:`Scale-out`
     - :kbd:`1`
     - :kbd:`request_limit`
     - :kbd:`scale-out`
     - :kbd:`True`
     - :kbd:`False`
     - :kbd:`["instance", "scale-out"]`
     - :kbd:`60`

.. tip::
   | The rule name and the rule label name can be set arbitrarily. Choose names that are easy to understand.
   | For the condition, select the filter "request_limit" configured in the filter settings.
   | For the action, select the action "scale-out" configured in the action settings.
   | As a result, when the filter "request_limit" detects an event, the action "scale-out" is executed.

   | In the conclusion label setting, set the label to assign to the conclusion event that indicates that the action was executed.
   | It is a good idea to set a label that makes the conclusion event easy to identify.

   | The notification is based on the request count aggregated per minute, so the TTL is set to 60 seconds.

.. Warning::
  | To apply it to an event that has already occurred, the setting must be made within the TTL of that event.
  | If it is difficult to configure within the TTL, configure it in advance.

| From :menuselection:`OASE --> Rule --> Rule`, configure as follows.

| Click the :guilabel:`Register` button and add the following rule settings.

.. figure:: /images/learn/quickstart/oase/OASE_scenario_scale-out/OASE_scenario_scale-out_ルール設定詳細画面.png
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
     - Request count exceeded
   * - :kbd:`Subject`
     - :kbd:`[alert] Requests: Threshold reached`
   * - :kbd:`Body`
     - | :kbd:`The number of requests has exceeded the threshold.`
       | :kbd:`RequestCount > 50`

| On the :menuselection:`OASE --> Event --> Event Flow` screen, you can see the events occurring in chronological order.
| Also confirm that the label set in the :menuselection:`Rule` is assigned to the conclusion event that indicates that the action was executed.

.. figure:: /images/learn/quickstart/oase/OASE_scenario_scale-out/scale-out_イベントフロー.gif
   :width: 1200px
   :alt: Event flow - Conclusion event

| Next, with two instances running, let's generate the following request-count-exceeded event.

.. list-table:: Notification email list
   :widths: 5 10
   :header-rows: 1

   * - Notification content
     - Request count exceeded
   * - :kbd:`Subject`
     - :kbd:`[alert] Requests: Threshold reached`
   * - :kbd:`Body`
     - | :kbd:`The number of requests has exceeded the threshold.`
       | :kbd:`RequestCount > 100`

| Then the rule configured in advance is applied, and you can confirm up to the occurrence of the conclusion event.

.. figure:: /images/learn/quickstart/oase/OASE_scenario_scale-out/scale-out_イベントフロー2回目.gif
   :width: 1200px
   :alt: Event flow - Conclusion event (second time)

| In this way, as long as the rule is configured once and enabled, it is applied every time an event matching the filter occurs.
