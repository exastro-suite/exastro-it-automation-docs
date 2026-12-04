==========================================
About Rule Settings
==========================================

.. tip::
   | Create a new workspace and carry out the following scenario.

| Based on the considerations so far, let's configure OASE concretely in the following order.

1. Event collection settings
2. Label settings
3. OASE Agent settings
4. Rule settings

Event collection settings
=========================

How to configure event collection
---------------------------------

| In the event collection settings, you configure which external service the agent collects events from.

| Register the external service information from :menuselection:`OASE Management --> Event Collection`.

| Click the :guilabel:`Register` button and register the following agent.

.. figure:: /images/learn/quickstart/oase/OASE_answer_sorry-switch-back/OASE_answer_sorry-switch-back_エージェント登録詳細画面.png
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
     - A label that indicates the current number of instances
   * - page
     - A label that indicates whether the system is switched to the Sorry page

Creating labels
---------------

| In :menuselection:`Label Creation`, you create the keys (labels) used to identify events.

| Create the labels from :menuselection:`OASE --> Label --> Label Creation`.

| Click the :guilabel:`Register` button and add the following label settings.

.. figure:: /images/learn/quickstart/oase/OASE_master_setting/OASE_master_setting_ラベル.png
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
   * - :kbd:`page`
     - :kbd:`#FF2600`
   * - :kbd:`pattern`
     - :kbd:`#A1DEB8`

| When you have finished entering the values, click the :guilabel:`Edit Confirm` button to register.

.. note::
   | Setting a color code for each label makes the labels easy to tell apart when they are assigned.

Configuring the conditions for assigning labels
-----------------------------------------------

| Configure the settings for assigning labels from :menuselection:`OASE --> Label --> Label Assignment`.

| Click the :guilabel:`Register` button and add the following label assignment settings.
| Click the :guilabel:`Add` button to add rows as needed.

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

.. note::
   | For details on the OASE Agent, see the following page.
   | :doc:`OASE Agent on Docker Compose - Online <../../installation/online/oase_agent/docker_compose>`

Configuring .env
----------------

| Set the values configured in the previous steps in the items of .env.

| Enter the following content in :file:`exastro-docker-compose/ita_ag_oase/.env`.

.. figure:: /images/learn/quickstart/oase/OASE_answer_sorry-switch-back/OASE_answer_sorry-switch-back_OASEエージェント設定画面.png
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

| Now, let's create rules whose actions are executed depending on the event that occurred and the number of instances running when the event occurred.

| As conditions, we will set not only the events related to the request count, but also whether the system is currently switched to the Sorry page.

Configuring filters
-------------------

| Configure the :menuselection:`Filter` from :menuselection:`OASE --> Rule --> Filter`.

| As considered in :doc:`OASE_master_design`, you need filters for

 | how many instances are running
 | what kind of notification arrived

| and, in addition,

 | whether the system is switched to the Sorry page

| that is, three kinds of filters.

| Click the :guilabel:`Register` button and add the following filter settings.

.. figure:: /images/learn/quickstart/oase/OASE_master_setting/OASE_master_setting_フィルター.png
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
     - :kbd:`Pattern 2`
     - :kbd:`[["instance", "==", "2"], ["pattern", "≠", "2"]]`
     - :kbd:`Unique`
   * - :kbd:`True`
     - :kbd:`Pattern 3`
     - :kbd:`[["instance", "==", "3"], ["pattern", "≠", "3"]]`
     - :kbd:`Unique`
   * - :kbd:`True`
     - :kbd:`Pattern 4`
     - :kbd:`[["page", "==", "sorry"], ["pattern", "≠", "4"]]`
     - :kbd:`Unique`
   * - :kbd:`True`
     - :kbd:`Pattern 5`
     - :kbd:`[["instance", "==", "3"], ["pattern", "≠", "5"]]`
     - :kbd:`Unique`
   * - :kbd:`True`
     - :kbd:`Pattern 6`
     - :kbd:`[["instance", "==", "2"], ["pattern", "≠", "6"]]`
     - :kbd:`Unique`
   * - :kbd:`True`
     - :kbd:`Exceeded_notification`
     - :kbd:`[["subject", "==", "Request count exceeded"], ["_exastro_type", "≠", "conclusion"]]`
     - :kbd:`Unique`
   * - :kbd:`True`
     - :kbd:`Exceeded_threshold_not_50`
     - :kbd:`[["requestcount", "≠", "50"], ["subject", "==", "Request count exceeded"]]`
     - :kbd:`Unique`
   * - :kbd:`True`
     - :kbd:`Exceeded_threshold_150`
     - :kbd:`[["requestcount", "==", "150"], ["subject", "==", "Request count exceeded"]]`
     - :kbd:`Unique`
   * - :kbd:`True`
     - :kbd:`Recovered_notification`
     - :kbd:`[["subject", "==", "Request count recovered"], ["_exastro_type", "≠", "conclusion"]]`
     - :kbd:`Unique`
   * - :kbd:`True`
     - :kbd:`Recovered_threshold_not_150`
     - :kbd:`[["requestcount", "≠", "150"], ["subject", "==", "Request count recovered"]]`
     - :kbd:`Unique`
   * - :kbd:`True`
     - :kbd:`Recovered_threshold_50`
     - :kbd:`[["requestcount", "==", "50"], ["subject", "==", "Request count recovered"]]`
     - :kbd:`Unique`

| When you have finished entering the values, click the :guilabel:`Edit Confirm` button to register.

Key points of filter settings
-----------------------------

About filter names
 | They can be set arbitrarily. Choose names that are easy to understand.

About the nature of each filter
 | The "Pattern N" filters are for grasping the situation of each pattern.
 | The others are for checking the notification content.

About "Exceeded_notification" and "Recovered_notification"
 | These filters are used in the following patterns.

 - Pattern 1: With 1 instance, request count exceeded notification: 50/100/150
 - Pattern 4: When switched to the Sorry page, request count recovered notification: 50/100/150

 | The action is executed whenever the event occurs, regardless of the threshold.
 | ["_exastro_type", "≠", "conclusion"] is set because "subject" alone would also match other conclusion events that inherited labels through "Label Inheritance".
 | It is set to avoid matching the condition unintentionally.

About the filters that check the notification content other than "Exceeded_notification" and "Recovered_notification"
 | For these filters,

   | the notification content may be filtered from the event at the time the notification arrived
   | or from the conclusion event after an action was executed based on the notification content and the situation

 | so ["_exastro_type", "≠", "conclusion"] is not included in the conditions.

 | The thresholds are specified in each of them in order to handle the patterns that are conditioned by the thresholds of

 - Pattern 2: With 2 instances, request count exceeded notification: 100/150
 - Pattern 3: With 3 instances, request count exceeded notification: 150
 - Pattern 5: With 3 instances, request count recovered notification: 50/100
 - Pattern 6: With 2 instances, request count recovered notification: 50

Configuring actions
-------------------

| Configure the :menuselection:`Action` from :menuselection:`OASE --> Rule --> Action`.

| Click the :guilabel:`Register` button and add the following action settings.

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
   * - :kbd:`scale-in`
     - :kbd:`Instance scale-in`
     - :kbd:`Instance scale-in`
     - :kbd:`false`
   * - :kbd:`sorry_switch`
     - :kbd:`Switch to Sorry page`
     - :kbd:`Switch to Sorry page`
     - :kbd:`false`
   * - :kbd:`sorry_switch-back`
     - :kbd:`Switch back from Sorry page`
     - :kbd:`Switch back from Sorry page`
     - :kbd:`false`

| When you have finished entering the values, click the :guilabel:`Edit Confirm` button to register.

.. tip::
   | The action name can be set arbitrarily. Choose a name that is easy to understand.
   | The Conductor name and the operation name are selected from those configured in advance.

How to configure rules
----------------------

| Now, let's link the filters and actions according to the following six patterns.

| Situations in which scale-out is executed

- Pattern 1: With 1 instance, request count exceeded notification: 50/100/150
- Pattern 2: With 2 instances, request count exceeded notification: 100/150

| Situation in which switching to the Sorry page is executed

- Pattern 3: With 3 instances, request count exceeded notification: 150

| Situation in which switching back from the Sorry page is executed

- Pattern 4: When switched to the Sorry page, request count recovered notification: 50/100/150

| Situations in which scale-in is executed

- Pattern 5: With 3 instances, request count recovered notification: 50/100
- Pattern 6: With 2 instances, request count recovered notification: 50

| Configure the :menuselection:`Rule` from :menuselection:`OASE --> Rule --> Rule`.

| Click the :guilabel:`Register` button and add the following rule settings.

.. figure:: /images/learn/quickstart/oase/OASE_master_setting/OASE_master_setting_ルール.png
   :width: 1200px
   :alt: Rule

.. list-table:: Rule setting values
   :widths: 6 10 15 10 18 15 16 15 20 9 16 6
   :header-rows: 3

   * - Enabled
     - Rule name
     - Rule label name
     - Priority
     - Condition
     -
     -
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
     - Filter operator
     - Filter B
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
     -
     -
     - Action
     - Event
     -
     -
   * - :kbd:`True`
     - :kbd:`Pattern 1`
     - :kbd:`Scale out to 2 instances`
     - :kbd:`2`
     - :kbd:`Exceeded_notification`
     -
     -
     - :kbd:`scale-out`
     - :kbd:`True`
     - :kbd:`True`
     - :kbd:`[["instance", "2"], ["pattern", "1"]]`
     - :kbd:`3600`
   * - :kbd:`True`
     - :kbd:`Pattern 2`
     - :kbd:`Scale out to 3 instances`
     - :kbd:`1`
     - :kbd:`Exceeded_threshold_not_50`
     - :kbd:`A and B`
     - :kbd:`Pattern 2`
     - :kbd:`scale-out`
     - :kbd:`True`
     - :kbd:`True`
     - :kbd:`[["instance", "3"], ["pattern", "2"]]`
     - :kbd:`3600`
   * - :kbd:`True`
     - :kbd:`Pattern 3`
     - :kbd:`Switch to Sorry`
     - :kbd:`1`
     - :kbd:`Exceeded_threshold_150`
     - :kbd:`A and B`
     - :kbd:`Pattern 3`
     - :kbd:`sorry_switch`
     - :kbd:`True`
     - :kbd:`false`
     - :kbd:`[["page", "sorry"], ["pattern", "3"]]`
     - :kbd:`3600`
   * - :kbd:`True`
     - :kbd:`Pattern 4`
     - :kbd:`Switch back from Sorry`
     - :kbd:`1`
     - :kbd:`Recovered_notification`
     - :kbd:`A and B`
     - :kbd:`Pattern 4`
     - :kbd:`sorry_switch-back`
     - :kbd:`True`
     - :kbd:`True`
     - :kbd:`[["page", "normal"], ["pattern", "4"], ["instance", "3"]]`
     - :kbd:`3600`
   * - :kbd:`True`
     - :kbd:`Pattern 5`
     - :kbd:`Scale in to 2 instances`
     - :kbd:`1`
     - :kbd:`Recovered_threshold_not_150`
     - :kbd:`A and B`
     - :kbd:`Pattern 5`
     - :kbd:`scale-in`
     - :kbd:`True`
     - :kbd:`True`
     - :kbd:`[["instance", "2"], ["pattern", "5"]]`
     - :kbd:`3600`
   * - :kbd:`True`
     - :kbd:`Pattern 6`
     - :kbd:`Scale in to 1 instance`
     - :kbd:`1`
     - :kbd:`Recovered_threshold_50`
     - :kbd:`A and B`
     - :kbd:`Pattern 6`
     - :kbd:`scale-in`
     - :kbd:`True`
     - :kbd:`false`
     - :kbd:`[["instance", "1"], ["pattern", "6"]]`
     - :kbd:`10`

| When you have finished entering the values, click the :guilabel:`Edit Confirm` button to register.

Key points of rule settings
---------------------------

About the rule name and rule label name
 | They can be set arbitrarily. Choose names that are easy to understand.

About conditions
 | Select the filters that match the conditions of each pattern.

 | In Pattern 1, the normal state of one running instance is not managed as an OASE event, so the only condition is "Exceeded_notification".
 | The priority is set to "2" so that this rule is applied when a request count exceeded notification event occurs and there is no conclusion event indicating the prerequisite situation.

 | In patterns other than Pattern 1, a conclusion event indicating the prerequisite situation is one of the conditions, so select that filter as well.

 | When there are multiple conditions, set each item as follows.

  | Filter A: The filter for filtering the notification content
  | Filter operator: "A and B"
  | Filter B: The filter for filtering the prerequisite situation

 | This is because, when the same key is assigned to both of the events filtered by Filter A and Filter B,
 | the specification is that the value of the label of the event filtered by Filter A is inherited.
 | The label that indicates the notification content is needed for the next action, so set the filter that filters the label of the event indicating the notification content as Filter A.

About conclusion labels
 | Configure labels to be assigned so that the result of the action's execution can be seen.
 | If the labels inherited from the original event include a key set in the conclusion label setting, the specification is that the value set in the conclusion label setting is assigned.
 | Using this specification, configure the label values that indicate the situation before the action was executed to be updated to values that indicate the situation after the action was executed.
 | This also avoids the occurrence of a loop in which the conclusion event is re-applied to the rule that generated it.

About TTL
 | Because the conclusion event indicating the prerequisite situation is a condition of each rule, as also explained in :doc:`OASE_advanced_sorry-switch-back`,
 | the TTL needs to be extended until the event indicating the notification content occurs.
 | This time, of the methods for preventing the TTL from expiring presented in :doc:`OASE_advanced_sorry-switch-back`, we adopted the method of setting a long TTL.
 | If you want to loop the conclusion event, assign ["event_status", "progress"] or a similar label for looping to the conclusion event generated by each rule,
 | and add a rule whose condition is a filter that filters events with that label.
 | In that rule, set "Label Inheritance" to True so that the loop occurs, and set the priority to "3".
 | This way, this rule is applied when no other rule is applied.

About Pattern 6
 | The system returns to the normal state, and this will never become a condition for the next event.
 | Therefore, so that it does not unintentionally become a condition for other rules, it is a good idea to set the TTL to the minimum value and, just in case, set "Label Inheritance" to "false".

Checking the result
-------------------

| Now, let's check on the :menuselection:`Event Flow` screen how events occur according to the rules.

| On the :menuselection:`OASE --> Event --> Event Flow` screen, you can see the events occurring in chronological order.
| Check how multiple actions occur in succession.

| The following shows the case where a request count exceeded notification saying the threshold of 150 requests/min was exceeded arrives with one instance running,
| followed by a request count recovered notification saying the count recovered to below the threshold of 150 requests/min.

.. figure:: /images/learn/quickstart/oase/OASE_master_setting/OASE_master_setting_結果確認.gif
   :width: 1200px
   :alt: Event flow - Conclusion event
