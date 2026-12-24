====
OASE
====

Introduction
============

| This document describes the OASE feature and how to use it.

OASE Overview
=============

| This chapter describes OASE events.

Event processing overview
-------------------------

| In OASE, changes in the state of a system detected by a monitoring system are first collected as events and then evaluated.
| In evaluation, events are narrowed down by filters, rules determine whether conditions are matched, and when they match, the next action is decided and executed.
| To show the overall picture of event processing in an easy-to-understand way, this section explains the flow from the occurrence of an event to the execution of an action, using an example that assumes events that actually occur.

Event example
^^^^^^^^^^^^^

| Automatic restart when a web server stops

.. figure:: /images/ja/oase/oase/oase_eventflow_example.png
   :alt: Processing flow of automatic restart when a web server stops

For the terms that appear, see :ref:`oase_definition`.

How to Use OASE
===============

| This chapter describes how to use each OASE menu.

OASE work flow
--------------

| The standard work flow for each OASE menu is as follows.
| Details of each task are described in the next section.

.. figure:: /images/ja/oase/oase/oase_rure_process.png
   :width: 700px
   :alt: OASE work flow

-  **Work flow details and references**

   #. | **Registering labels**
      | From the Label Creation and Labeling screens of the menu group "Label", define the labels used in events and register the settings that attach labels to events.
      | In a redundant configuration, deduplication can also be performed.
      | For details, see :ref:`label_creation`, :ref:`labeling`, and :ref:`deduplication`.

   #. | **Registering filters**
      | From the Filter screen of the menu group "Rule", register filters that set the label conditions used in rules.
      | For details, see :ref:`filter`.

   #. | **Registering actions**
      | From the Action screen of the menu group "Rule", register the actions to execute when the conditions are met in rule evaluation.
      | For details, see :ref:`action`.

   #. | **Registering rules**
      | From the Rule screen of the menu group "Rule", register the rules, which set the conditions for rule evaluation, the actions to use, and so on.
      | For details, see :ref:`rule`.

OASE Menu Structure
===================

| This chapter describes the OASE menu structure.

List of menus and screens
-------------------------

#. | **OASE menus**
   | The OASE menus are listed below.

   .. table::  List of OASE menus and screens
      :widths: 1 1 1 1 5
      :align: left

      +--------+-----------------------+-----------------+-------------------+----------------------------------------------------+
      | **No** | **Parent menu group** | **Menu group**  | **Menu / screen** | **Description**                                    |
      +========+=======================+=================+===================+====================================================+
      | 1      | OASE                  | Event           | Event Flow        | You can maintain (view/register/update/discard)    |
      |        |                       |                 |                   | various OASE settings.                             |
      +--------+                       |                 +-------------------+----------------------------------------------------+
      | 2      |                       |                 | Event History     | You can view a list of the events obtained by the  |
      |        |                       |                 |                   | agent.                                             |
      +--------+                       +-----------------+-------------------+----------------------------------------------------+
      | 3      |                       | Label           | Label Creation    | You can maintain (view/register/update/discard)    |
      |        |                       |                 |                   | labels.                                            |
      +--------+                       |                 +-------------------+----------------------------------------------------+
      | 4      |                       |                 | Labeling          | To attach labels, you can link                     |
      |        |                       |                 |                   | (view/register/update/discard) the event           |
      |        |                       |                 |                   | collection target, the labeling conditions, and    |
      |        |                       |                 |                   | the corresponding labels.                          |
      +--------+                       |                 +-------------------+----------------------------------------------------+
      | 5      |                       |                 | Deduplication     | You can maintain (view/register/update/discard)    |
      |        |                       |                 |                   | the settings for deduplicating events.             |
      +--------+                       +-----------------+-------------------+----------------------------------------------------+
      | 6      |                       | Rule            | Filter            | You can maintain (view/register/update/discard)    |
      |        |                       |                 |                   | filters.                                           |
      +--------+                       |                 +-------------------+----------------------------------------------------+
      | 7      |                       |                 | Action            | You can maintain (view/register/update/discard)    |
      |        |                       |                 |                   | the combination of an Operation and a Conductor    |
      |        |                       |                 |                   | that are executed when the conditions are met in   |
      |        |                       |                 |                   | OASE rule evaluation.                              |
      +--------+                       |                 +-------------------+----------------------------------------------------+
      | 8      |                       |                 | Rule              | You can maintain (view/register/update/discard)    |
      |        |                       |                 |                   | rules.                                             |
      +--------+                       |                 +-------------------+----------------------------------------------------+
      | 9      |                       |                 | Evaluation Result | You can view the action history. Clicking          |
      |        |                       |                 |                   | "Details" moves to the Conductor confirmation      |
      |        |                       |                 |                   | menu.                                              |
      +--------+-----------------------+-----------------+-------------------+----------------------------------------------------+

OASE Menu Operation Description
===============================

| This chapter describes the menu operations of the OASE feature.

OASE menus
----------

| This section describes the operation of the menus displayed when OASE is installed.

.. _event_flow:

Event Flow
----------

About events
^^^^^^^^^^^^
| An event is data representing a state change or occurrence that a monitoring system collected from a monitored system.
| When a state change (such as a service stop or high CPU load) occurs in a monitored system, the monitoring system detects it and creates an event.
| Exastro OASE obtains the events created by the monitoring system (such as Zabbix, Prometheus, or Datadog) and performs automated evaluation and response.
|
| Once taken into OASE, an event holds its information as multiple labels (key and value pairs).
| For example, the content of an event is expressed with labels such as "process:  httpd", "status:  down", and "timestamp: 2025-12-25T10:00:00Z".
| These are set based on what is defined in the :menuselection:`OASE --> Labeling` screen.
| In addition, system labels (reserved labels beginning with _exastro_) are automatically attached to events.
| System labels include the date and time the event was obtained and the event's expiration (TTL).
| For details on system labels, see :ref:`label_creation_systemlabel`.
|
| There are two kinds of events, "normal events" and "conclusion events", which are distinguished by the _exastro_type label.
| A normal event is data representing a state change that a monitoring system collected from a monitored system, obtained by OASE as an event.
| A conclusion event is an event that OASE generates, based on user settings, after a rule match.
| Events are processed in the order of labeling, filtering, and rule evaluation, and actions are executed when a rule matches.
|
| Conclusion events are also subject to the evaluation flow in the same way as normal events, so chained automated responses and multi-stage processing are possible.

Event Flow screen
^^^^^^^^^^^^^^^^^

| The :menuselection:`OASE --> Event Flow` screen visualizes the flow of evaluation processing for a specific event.
| You can check, in chronological order, the processing status and results at each stage: obtaining the event, changes in the event state, rule evaluation, action execution, and conclusion event generation.
| You can also maintain the settings of filters, actions, and rules directly from this screen.

.. figure:: /images/ja/oase/oase/event_flow_menu.png
   :width: 800px
   :alt: Event Flow screen

   Event Flow screen

.. figure:: /images/ja/oase/oase/event_flow_screen_v2-4.png
   :width: 800px
   :alt: Usage image (Event Flow)

   Usage image (Event Flow)

.. note::
   | When the value of :menuselection:`Enabled` for a :menuselection:`Filter`, :menuselection:`Action`, or :menuselection:`Rule` is False, its name is displayed dimmed.

About event RAW data
^^^^^^^^^^^^^^^^^^^^
| You can check the original data of the collected event.

.. figure:: /images/ja/oase/oase/event_flow_event_raw_data.png
   :width: 800px
   :alt: Event RAW data (Event Flow)

   Event RAW data (Event Flow)

About display pattern selection
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| By clicking :guilabel:`Select display pattern`, you can select the events to display. (Multiple selections are possible.)

.. figure:: /images/ja/oase/oase/event_flow_display_pattern_v2-4.png
   :width: 200px
   :alt: Display pattern selection (Event Flow)

   Display pattern selection (Event Flow)

.. raw:: html

   <style type="text/css">
      #eventflowDisplayTable table td {
         vertical-align: top;
      }
   </style>

   <div id="eventflowDisplayTable">

.. list-table:: Display pattern selection on the Event Flow screen
   :widths: 20 100 10
   :header-rows: 1

   * - Item
     - Description
     - Icon
   * - New event
     - | The state in which an event has been collected but has not yet been detected by the evaluation function.
       | After the judgment time passes, it changes to one of Known (evaluated), Unknown, or Timed out.
     - .. image:: /images/ja/oase/oase/eventflow_icon_new.png
           :width: 50px
           :alt: New event icon
   * - Known event
     - | The state of, or the target that has been, detected by the evaluation function.
     -  .. image:: /images/ja/oase/oase/eventflow_icon_known.png
          :width: 50px
          :alt: Known event icon
   * - Unknown event
     - | The state of, or the target that was not extracted by a filter (not detected by the evaluation function). \*
       | Because it is an unknown phenomenon, it may need to be considered as an evaluation target in the future.
     -  .. image:: /images/ja/oase/oase/eventflow_icon_unknown.png
          :width: 50px
          :alt: Unknown event icon
   * - Timed-out event
     - | A target that was removed from rule evaluation for one of the following reasons.
       | - A period of at least twice the TTL has elapsed, so it is too old to be an evaluation target
       | - It could not be matched by the evaluation timing immediately after the TTL elapsed (the final timing at which it can be matched to a rule)
     -  .. image:: /images/ja/oase/oase/eventflow_icon_timeout.png
          :width: 50px
          :alt: Timed-out event icon
   * - Conclusion event
     - An event that occurs when a rule is matched.
     - .. image:: /images/ja/oase/oase/eventflow_icon_conclusion.png
          :width: 50px
          :alt: Conclusion event icon
   * - Executed action
     - Displays information on the action executed as a result of matching a rule.
     - .. image:: /images/ja/oase/oase/eventflow_icon_action.png
          :width: 50px
          :alt: Executed action icon
   * - Rule
     - Displays the rule ID and rule name.
     - .. image:: /images/ja/oase/oase/eventflow_icon_rule.png
          :width: 50px
          :alt: Rule icon

.. raw:: html

   </div>

| \*  If the following settings in :menuselection:`OASE Management --> Event Collection` are incorrect, the event is taken in as an unknown event.
| (A label with "_exastro_not_available" as the key is attached.)
| Compare with the event RAW data to check the types, and review the settings in :menuselection:`OASE Management --> Event Collection`.
| For the response key and event ID key, see :ref:`here<oase_agent_respons_key_enevnt_id_key>`.

.. list-table:: How to read a configuration error (_exastro_not_available)
 :widths: 3 2 5
 :header-rows: 1
 :align: left

 * - Value of the attached label
   - Setting to correct
   - Description
 * - RESPONSE_KEY not found
   - Response key
   - The label is attached when a key that does not exist in the event is specified.
 * - | RESPONSE_LIST_FLAG is incorrect.(Not Dict Type)
     | RESPONSE_LIST_FLAG is incorrect.(Not List Type)
   - Response list flag
   - | The label is attached when False is selected in the settings although the actual value is a list.
     | The label is attached when True is selected in the settings although the actual value is not a list.
 * - EVENT_ID_KEY not found
   - Event ID key
   - The label is attached when a key that does not exist is specified in the data corresponding to the event's "response key".


About specifying date, time, and range
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| By clicking :guilabel:`Specify range`, you can specify the range of dates and times to display.

.. figure:: /images/ja/oase/oase/event_flow_time.png
   :width: 800px
   :alt: Range specification (Event Flow)

   Range specification (Event Flow)

| By clicking :guilabel:`N hours`, you can specify the time to display.
| The default is 1 hour, and the specifiable range is a minimum of 5 minutes to a maximum of 5 years.

.. figure:: /images/ja/oase/oase/event_flow_time_select.png
   :width: 100px
   :alt: Time specification (Event Flow)

   Time specification (Event Flow)

About operation
^^^^^^^^^^^^^^^

| :menuselection:`Filter`, :menuselection:`Action`, and :menuselection:`Rule` can be maintained (viewed/registered/updated/discarded) both on their own screens and within the Event Flow. Drag and drop can also be used.

.. figure:: /images/ja/oase/oase/event_flow_drag_drop_v2-4.gif
   :width: 800px
   :alt: Input by drag and drop (Event Flow)

   Input by drag and drop (Event Flow)

Filter
******

.. figure:: /images/ja/oase/oase/event_flow_filter_v2-4.png
   :width: 800px
   :alt: Filter input screen (Event Flow)

   Filter input screen (Event Flow)

| For the input items of :menuselection:`Filter`, see :ref:`filter`.

Action
******

.. figure:: /images/ja/oase/oase/event_flow_action_v2-4.png
   :width: 800px
   :alt: Action input screen (Event Flow)

   Action input screen (Event Flow)

| For the input items of :menuselection:`Action`, see :ref:`action`.

Rule
****

.. figure:: /images/ja/oase/oase/event_flow_rule_v2-4.png
   :width: 800px
   :alt: Rule input screen (Event Flow)

   Rule input screen (Event Flow)

| For the input items of :menuselection:`Rule`, see :ref:`rule`.

.. _event_history:

Event History
-------------

1. | The :menuselection:`OASE --> Event History` screen displays the collected events as a list and allows you to search and filter them.
   | You can check each event's label contents, evaluation state (evaluated/not evaluated), expiration (TTL), and so on.
   | Operations such as deleting events and re-evaluating them are also possible, and multiple events can be managed together.

.. figure:: /images/ja/oase/oase/event_history_menu_v2-10.png
   :width: 800px
   :alt: Event History screen

   Event History screen

1. | The items on the Event History screen are as follows.

.. list-table:: List of items on the Event History screen
   :widths: 50 100
   :header-rows: 1
   :align: left

   * - Item
     - Description
   * - Object ID
     - Automatically numbered, so it cannot be edited.
   * - Event collection setting ID
     - [Source data] OASE Management/Event Collection/Event collection setting ID
   * - Fetched time
     - The date and time the agent obtained the event.
   * - End time
     - The valid date and time of the event.
   * - Event status
     - | The following statuses exist.
       | - Under consideration
       | - Unknown
       | - Evaluated
       | - Timed out
   * - Event type
     - | The following statuses exist.
       | - Event
       | - Conclusion event
   * - Label
     - The attached label information.
   * - Evaluation rule name
     - | [Source data]
       | OASE/Rule/Rule label name
   * - Event used
     - The events used in the evaluation.
   * - Grouping information
     - Grouping information of the event


| For how to search, see :ref:`event_history_search_method`.

.. _label_creation:

Label Creation
--------------

About labels
^^^^^^^^^^^^

| A label is attribute information attached to an event, consisting of a key and value pair.
| There are two kinds of labels: "system labels", which Exastro attaches automatically, and "user labels", which the user sets.
| System labels include the event type (_exastro_type) and the evaluated flag (_exastro_evaluated), and are used to manage the state of events.

.. _label_creation_systemlabel:

..  list-table:: List of system labels
   :widths: 40 60
   :header-rows: 1

   * - Label key
     - Description
   * - _exastro_event_collection_settings_id
     - An ID indicating by which event collection setting the event was collected
   * - _exastro_fetched_time
     - The date and time the event was obtained
   * - _exastro_end_time
     - The expiration date and time (TTL) of the event
   * - _exastro_agent_name
     - The name of the agent that collected the event
   * - _exastro_agent_version
     - The version of the agent that collected the event
   * - _exastro_type
     - The type of event (normal event / conclusion event)
   * - _exastro_checked
     - Flag indicating whether the new event notification has been sent (0: not yet, 1: done)
   * - _exastro_evaluated
     - Flag indicating whether the event has been evaluated by rules (0: not yet, 1: done)
   * - _exastro_undetected
     - Flag indicating whether the event is unknown (0: normal, 1: unknown)
   * - _exastro_timeout
     - Flag indicating whether the event has timed out (0: valid, 1: timed out)

| In the :menuselection:`OASE --> Label Creation` screen, you can define the keys of user labels.
| In the :menuselection:`OASE --> Labeling` screen, you can set a fixed value or the value of a specific field for a label, using the value of a specific field of the received event as a condition.
|
| Attached labels are used for narrowing down by filter conditions and for rule evaluation.

Label Creation screen
^^^^^^^^^^^^^^^^^^^^^

1. | The :menuselection:`OASE --> Label Creation` screen is used to create and manage label definitions (label key, data type, description, and so on) used in events.
   | The labels defined here can be used when collecting events and attaching labels, and can also be referenced when setting filter and rule conditions.

.. figure:: /images/ja/oase/oase/label_creation_menu.png
   :width: 800px
   :alt: Label Creation screen

   Label Creation screen

2. | The input items of the Label Creation screen are as follows.

.. list-table:: List of input items on the Label Creation screen
   :widths: 50 100 30 30 30
   :header-rows: 1
   :align: left

   * - Item
     - Description
     - Required
     - Input method
     - Constraints
   * - Label key
     - | You can enter a label key using single-byte alphanumeric characters and the available symbols (_-).
       | A symbol cannot be used at the beginning.
     - Yes
     - Manual input
     - Maximum length 255 bytes
   * - Color code
     - | If set, the color is applied on the Event Flow screen.
       | If not set, a default color is applied.
     - \-
     - Manual input
     - Maximum length 40 bytes
   * - Remarks
     - Free-form field. It can also be entered when discarding or restoring a record.
     - \-
     - Manual input
     - Maximum length 4000 bytes

.. _labeling:

Labeling
--------

1. | The :menuselection:`OASE --> Labeling` screen is used to create settings that automatically add or update labels on collected events.
   | For example, labels can be attached dynamically based on a condition such as "if the event's 'state' matches '0', attach 'down' to the label 'status'".
   | While the Label Creation screen defines "what labels exist", the Labeling screen sets "which labels are attached to events and how".

.. figure:: /images/ja/oase/oase/labeling_menu.png
   :width: 800px
   :alt: Labeling screen

   Labeling screen

2. | The input items of the Labeling screen are as follows.

   .. table:: List of input items on the Labeling screen
      :widths: 1 1 7 1 1 2
      :align: left

      +-------------------------------------+------------------------------------------------------------+--------------+------------------+--------------------------+
      | **Item**                            | **Description**                                            | **Required** | **Input method** | **Constraints**          |
      +=====================================+============================================================+==============+==================+==========================+
      | Labeling setting name               | Enter any name for the labeling setting.                   | Yes          | Automatic input  | Maximum length 255 bytes |
      +-------------------------------------+------------------------------------------------------------+--------------+------------------+--------------------------+
      | Event collection setting name       | The event collection setting name registered in Event      | Yes          | Select from list | \-                       |
      |                                     | Collection is displayed.                                   |              |                  |                          |
      +--------------+----------------------+------------------------------------------------------------+--------------+------------------+--------------------------+
      |              | Key                  | Specify the key of the event property used as the search   | \-           | Manual input     | Maximum length 255 bytes |
      |              |                      | condition, using the JSON query language (JMESPath).       |              |                  | \*1                      |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | Alphanumeric characters and the symbols                    |              |                  |                          |
      |              |                      | (!#%&()\*+,-.;<=>?@[]^_{|}~) can be used.                  |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | The following keys can also be entered.                    |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | - _exastro_event_collection_settings_id                    |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | - _exastro_fetched_time                                    |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | - _exastro_end_time                                        |              |                  |                          |
      |              +----------------------+------------------------------------------------------------+--------------+------------------+--------------------------+
      |              | Data type of value   | Select the data type of the value.                         | \-           | Select from list | \*1, \*2                 |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | - Boolean, object, array, empty check:                     |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | Specify one of these when the comparison method is [==,    |              |                  |                          |
      |              |                      | ≠].                                                        |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | - Other:                                                   |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | Specify this when the comparison method is [RegExp,        |              |                  |                          |
      |              |                      | RegExp(DOTALL), RegExp(MULTILINE)].                        |              |                  |                          |
      |              +----------------------+------------------------------------------------------------+--------------+------------------+--------------------------+
      |              | Comparison method    | Select the comparison method.                              | \-           | Select from list | \*1                      |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | - <, <=, >, >=:                                            |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | Selectable only when the data type of the value is         |              |                  |                          |
      |              |                      | [string, integer, decimal].                                |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | - RegExp, RegExp(DOTALL), RegExp(MULTILINE) (\*3):         |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | Selectable only when the data type of the value is         |              |                  |                          |
      |              |                      | [other].                                                   |              |                  |                          |
      |              +----------------------+------------------------------------------------------------+--------------+------------------+--------------------------+
      |              | Value to compare     | Enter the value to compare.                                | \-           | Manual input     | Maximum length 4000      |
      |              |                      |                                                            |              |                  | bytes                    |
      |              |                      | - When [Boolean] is selected as the data type of the       |              |                  | \*1                      |
      |              |                      |   value:                                                   |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | Enter true or false (uppercase letters are also accepted). |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | - When [Object] is selected as the data type of the value: |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | Enclose it in {}.                                          |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | - When [Array] is selected as the data type of the value:  |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | Enclose it in [].                                          |              |                  |                          |
      +--------------+----------------------+------------------------------------------------------------+--------------+------------------+--------------------------+
      | Label        | Key                  | You can select the label keys registered in Label          | Yes          | Select from list | \*1                      |
      |              |                      | Creation, as well as the following key.                    |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | - _exastro_host                                            |              |                  |                          |
      |              +----------------------+------------------------------------------------------------+--------------+------------------+--------------------------+
      |              | Value                | Enter the value you want to attach as the label.           | \-           | Manual input     | Maximum length 255 bytes |
      |              |                      |                                                            |              |                  | \*1                      |
      |              |                      | To use regular expressions, enter it as follows.           |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | (1) To search using a regular expression (by the "Value to |              |                  |                          |
      |              |                      | compare") and attach an arbitrary value to the label       |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | Enter the arbitrary value.                                 |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | (2) To search using a regular expression (by the "Value to |              |                  |                          |
      |              |                      | compare") and use the matched result as is as the label    |              |                  |                          |
      |              |                      | value                                                      |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | Leave the value blank.                                     |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | (3) To perform regular expression replacement on the       |              |                  |                          |
      |              |                      | matched result of (2)                                      |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | This assumes cases such as using the value of a capture    |              |                  |                          |
      |              |                      | group of the search result.                                |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | ex.                                                        |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | - To use the first capture group as the label value        |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      |   → \\1                                                    |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      | - To use the first capture group + an arbitrary value      |              |                  |                          |
      |              |                      |   (.com) as the label value                                |              |                  |                          |
      |              |                      |                                                            |              |                  |                          |
      |              |                      |   → \\1.com                                                |              |                  |                          |
      +--------------+----------------------+------------------------------------------------------------+--------------+------------------+--------------------------+
      | Remarks                             | Free-form field.                                           | \-           | Manual input     | Maximum length 4000      |
      |                                     |                                                            |              |                  | bytes                    |
      +-------------------------------------+------------------------------------------------------------+--------------+------------------+--------------------------+

| \*1 The required items for each use case in labeling are as follows.

.. table:: Use cases in labeling
 :widths: 9 1 2 3 1 1 2
 :align: left

 +----------------------------------------+-----------------------------------------------------------------------------+---------------------------------------------+
 | **Use case**                           | **Search conditions**                                                       | **Label**                                   |
 |                                        +----------------------+----------------+------------------+------------------+----------------------+----------------------+
 |                                        | **Key**              | **Data type of | **Comparison     | **Value to       | **Key**              | **Value**            |
 |                                        |                      | value**        | method**         | compare**        |                      |                      |
 +========================================+======================+================+==================+==================+======================+======================+
 | I want to attach a label when the      | Yes                  | Yes            | Yes              | Yes              | Yes                  | Yes                  |
 | search condition matches               |                      |                |                  |                  |                      |                      |
 +----------------------------------------+----------------------+----------------+------------------+------------------+----------------------+----------------------+
 | I want to use the matched value as is  | Yes                  | Yes            | Yes              | Yes              | Yes                  | \-                   |
 | as the label value when the search     |                      |                |                  |                  |                      |                      |
 | condition matches                      |                      |                |                  |                  |                      |                      |
 +----------------------------------------+----------------------+----------------+------------------+------------------+----------------------+----------------------+
 | I want to attach a label when the key  | Yes                  | \-             | \-               | \-               | Yes                  | Yes / \-             |
 | of the search condition matches        |                      |                |                  |                  |                      |                      |
 +----------------------------------------+----------------------+----------------+------------------+------------------+----------------------+----------------------+
 | I want to attach a label when the      | Yes                  | \-             | Only == (equal)  | \-               | Yes                  | == → Yes / \-        |
 | value of the search condition matches  |                      |                |                  |                  |                      |                      |
 | a false value (empty string, [], {},   |                      |                | and ≠ (not       |                  |                      | ≠ → Yes only         |
 | 0, False)                              |                      |                | equal)           |                  |                      |                      |
 +----------------------------------------+----------------------+----------------+------------------+------------------+----------------------+----------------------+
 | I want to use a regular expression in  | Yes                  | Only "Other"   | Only RegExp,     | Yes              | Yes                  | Yes / \-             |
 | the search condition                   |                      |                |                  |                  |                      |                      |
 |                                        |                      |                | RegExp(DOTALL),  |                  |                      |                      |
 |                                        |                      |                |                  |                  |                      |                      |
 |                                        |                      |                | RegExp(MULTILINE)|                  |                      |                      |
 +----------------------------------------+----------------------+----------------+------------------+------------------+----------------------+----------------------+
 | I want to attach a label to all events | \-                   | \-             | \-               | \-               | Yes                  | Yes                  |
 +----------------------------------------+----------------------+----------------+------------------+------------------+----------------------+----------------------+

| For specific setting examples, see :ref:`labeling_sample`.

| \*2 The data types of values are described below.

.. list-table:: Data types of values in labeling
   :widths: 1 2 3
   :header-rows: 1
   :align: left

   * - Data type of value
     - Comparison method
     - Value to compare
   * - String
     - | All except RegExp, RegExp(DOTALL),
       | and RegExp(MULTILINE) can be used
     - | \-
       | Example: sample
   * - Integer
     - | All except RegExp, RegExp(DOTALL),
       | and RegExp(MULTILINE) can be used
     - | \-
       | Example: 10
   * - Decimal
     - | All except RegExp, RegExp(DOTALL),
       | and RegExp(MULTILINE) can be used
     - | \-
       | Example: 1.1
   * - Boolean
     - Only == (equal) and ≠ (not equal)
     - Only true and false (uppercase letters are also accepted)
   * - Object
     - Only == (equal) and ≠ (not equal)
     - | Enclose it in {}.
       | Example: {Key: Value}
   * - Array
     - Only == (equal) and ≠ (not equal)
     - | Enclose it in [].
       | Example: [aa, bb, cc]
   * - Empty check
     - Only == (equal) and ≠ (not equal)
     - | Only empty string, [], {}, 0, and False
       | Example: ""
   * - Other
     - | All except RegExp, RegExp(DOTALL),
       | Only RegExp(MULTILINE)
     - \-

| \*3 Regular expressions in labeling are as follows.

.. table:: Types of regular expressions in labeling
 :widths: 1 3
 :align: left

 +------------------------+------------------------------------------------------------------+
 | **Comparison method**  | **Description**                                                  |
 +========================+==================================================================+
 | RegExp                 | Performs regular expression matching without options.            |
 +------------------------+------------------------------------------------------------------+
 | RegExp(DOTALL)         | Allows "." to match all characters including newlines.           |
 |                        |                                                                  |
 |                        | Without this option, it matches all characters except newlines.  |
 +------------------------+------------------------------------------------------------------+
 | RegExp(MULTILINE)      | Allows "^" and "$" to match the beginning and end of each line.  |
 +------------------------+------------------------------------------------------------------+

| For specific usage examples, see :ref:`labeling_regexp_sample`.



.. _deduplication:

Deduplication
-------------

About deduplication
^^^^^^^^^^^^^^^^^^^
| This feature assumes that the event collection system or the OASE agent is made redundant. Even if multiple pieces of event information with essentially identical content are obtained, only the first event is taken in, so that duplicate processing is not performed.
| When deduplication is enabled in the event collection settings, events whose values for the label keys specified for deduplication match are regarded as duplicates.
| For example, if "host" and "status" are specified as keys, then even if events with the same state on the same host occur from multiple collection destinations or multiple agents, only the first one is processed.
|
| Events removed by deduplication are not fed into the evaluation flow either, so unnecessary action execution is prevented.

.. figure:: /images/ja/oase/oase/oase_deduplication_example.png
   :width: 800px
   :alt: Example of deduplication

   Example of deduplication

| Multiple labels can be specified as deduplication keys, and events are regarded as duplicates only when the values of all keys match.
| Configuring the deduplication feature appropriately reduces the number of events and the consumption of system resources.

Deduplication screen
^^^^^^^^^^^^^^^^^^^^

1. | In the :menuselection:`OASE --> Deduplication` screen, you can maintain (view/register/update/discard) the deduplication settings.

.. figure:: /images/ja/oase/oase/oase_deduplication_menu.png
   :width: 800px
   :alt: Deduplication screen

   Deduplication screen

2. | The input items of the Deduplication screen are as follows.


   .. table:: List of input items on the Deduplication screen
      :widths: 1 1 7 1 1 2
      :align: left

      +-------------------------------------+------------------------------------------------------------+--------------+------------------+----------------------------+
      | **Item**                            | **Description**                                            | **Required** | **Input method** | **Constraints**            |
      +=====================================+============================================================+==============+==================+============================+
      | Deduplication setting ID            | ID assigned at registration                                | \-           | Automatic        | \-                         |
      |                                     |                                                            |              | numbering        |                            |
      +-------------------------------------+------------------------------------------------------------+--------------+------------------+----------------------------+
      | Deduplication setting name          | Enter any name for the deduplication setting.              | Yes          | Manual input     | Maximum length 255 bytes   |
      +-------------------------------------+------------------------------------------------------------+--------------+------------------+----------------------------+
      | Priority                            | Enter any priority as a positive integer.                  | Yes          | Manual input     | Number                     |
      |                                     | Deduplication is processed in ascending order of the       |              |                  | Minimum: 1                 |
      |                                     | number.                                                    |              |                  | Maximum: 2147483647        |
      +-------------------------------------+------------------------------------------------------------+--------------+------------------+----------------------------+
      | Event Source Redundancy Group       | Select the group to make redundant.                        | Yes          | Select from list | Maximum length 255 bytes   |
      |                                     | The event collection destination setting names registered  |              |                  |                            |
      |                                     | in Event Collection are displayed.                         |              |                  |                            |
      |                                     |                                                            |              |                  |                            |
      |                                     | Select this when specifying the information that is        |              |                  |                            |
      |                                     | redundant across event collection destinations pointing to |              |                  |                            |
      |                                     | the same collection target as deduplication.               |              |                  |                            |
      |                                     |                                                            |              |                  |                            |
      |                                     | To configure deduplication for a single destination,       |              |                  |                            |
      |                                     | select a single event collection destination.              |              |                  |                            |
      +--------------+----------------------+------------------------------------------------------------+--------------+------------------+----------------------------+
      | Condition    | Label                | Specify the labels that serve as the deduplication         | \-           | Select from list |                            |
      |              |                      | condition.                                                 |              |                  |                            |
      |              |                      |                                                            |              |                  |                            |
      |              |                      | You can select the label keys created in Label Creation.   |              |                  |                            |
      |              |                      |                                                            |              |                  |                            |
      |              |                      | Multiple labels can be selected, and deduplication is      |              |                  |                            |
      |              |                      | performed according to the content selected in Condition:  |              |                  |                            |
      |              |                      | Expression.                                                |              |                  |                            |
      |              +----------------------+------------------------------------------------------------+--------------+------------------+----------------------------+
      |              | Expression           | Select the expression.                                     | \-           | Select from list |                            |
      |              |                      |                                                            |              |                  |                            |
      |              |                      | - "Ignore":                                                |              |                  |                            |
      |              |                      |                                                            |              |                  |                            |
      |              |                      | Deduplication is performed on the condition that the       |              |                  |                            |
      |              |                      | values of the items selected in Label do not match and the |              |                  |                            |
      |              |                      | items not specified match.                                 |              |                  |                            |
      |              |                      |                                                            |              |                  |                            |
      |              |                      | - "Match":                                                 |              |                  |                            |
      |              |                      |                                                            |              |                  |                            |
      |              |                      | Deduplication is performed when the values of the items    |              |                  |                            |
      |              |                      | selected in Label match.                                   |              |                  |                            |
      +--------------+----------------------+------------------------------------------------------------+--------------+------------------+----------------------------+
      | Remarks                             | Free-form field.                                           | \-           | Manual input     | Maximum length 4000 bytes  |
      +-------------------------------------+------------------------------------------------------------+--------------+------------------+----------------------------+

.. _filter:

Filter Details
--------------

About filters
^^^^^^^^^^^^^
| A filter is a feature that narrows down events by label conditions.
| In the :menuselection:`OASE --> Filter` screen, you define multiple label conditions and extract the events that match all the conditions.
|
| Events narrowed down by a filter become targets of rule evaluation.
| One filter can be reused in multiple rules.

.. _filter_search_method:

Search methods
^^^^^^^^^^^^^^
| There are four search methods for filters: Unique, Queuing, Grouping (with period extension), and Grouping (without period extension).

Unique
******

| Evaluation is performed on the unique event that matches the filter conditions.
| If multiple events match the conditions, all the matched events are processed as unknown events.

.. figure:: /images/ja/oase/oase/filter_unique.png

   Search method (Unique)

Queuing
*******

| Multiple events that match the filter conditions are detected and evaluated in order from the oldest.

.. figure:: /images/ja/oase/oase/filter_queing.png

   Search method (Queuing)

Grouping (with period extension / without period extension)
***********************************************************

| Events that have the same attributes (the same combination of label keys and values) and occur consecutively are regarded as the same group, and evaluation is performed per group.
| When multiple events are grouped into the same group, the first event is used and the other events are ignored.
| Only the first event is displayed on the Event Flow screen.
| With "with period extension", the TTL of the first event is extended each time an event to be grouped occurs.
| With "without period extension", grouping is performed within the TTL of the first event, or within a period specified individually.

.. figure:: /images/ja/oase/oase/filter_grouping.png

   Search method (Grouping)

.. figure:: /images/ja/oase/oase/filter_grouping_eventflow.png
   :width: 800px

   Event Flow screen (display of grouping)


| In a grouping filter, events are grouped by the value of the specified labels and the TTL, and the action is executed only once per group.

| The images of Grouping (with period extension / without period extension) are as follows.

.. figure:: /images/ja/oase/oase/filter_grouping_image.svg
   :width: 900px

   Grouping image

Filter screen
^^^^^^^^^^^^^

1. | In the :menuselection:`OASE --> Filter` screen, you can maintain (view/register/update/discard) filters.

.. figure:: /images/ja/oase/oase/filter_create_menu_v2-8.png
   :width: 800px
   :alt: Filter screen

   Filter screen

2. | The input items of the Filter screen are as follows.

.. list-table::
   :widths: 50 100 35 30 30
   :header-rows: 1
   :align: left

   * - Item
     - Description
     - Required
     - Input method
     - Constraints
   * - Enabled
     - | Select whether the filter is enabled or disabled.
       | True: Enabled
       | False: Disabled
     - Yes
     - Select from list
     - \-
   * - Filter name
     - Enter any filter name.
     - Yes
     - Manual input
     - Maximum length 255 bytes
   * - Filter conditions
     - Opens the window for setting filter conditions.
     - Yes
     - \-
     - \-
   * - Search method
     - | Select the search method.
       | Unique: Allows only the extraction of a unique event. If multiple events match the filter conditions, all the matched events are processed as unknown events.
       | Queuing: Extracts a unique event, but if multiple events match the filter conditions, the oldest event is used. Note that it may match a rule multiple times.
       | Grouping: Among the events that match the filter conditions, groups the events that correspond to the labels and conditions specified in the grouping conditions. You can choose "with period extension", where the period of the first event is extended each time an event is grouped, or "without period extension", where events are grouped within the TTL of the first event.
     - Yes
     - Manual input
     - \-
   * - Label (grouping target)
     - | Select the labels to be grouped.
       | You can select a label key registered in Label Creation, or "_exastro_host".
     - Yes (for Grouping (with period extension / without period extension))
     - Select from list
     - \-
   * - Condition (grouping target)
     - | Select the condition for the grouping target.
       | Target the selected: Events are grouped into the same group when the values of all the items selected in Label (grouping target) match.
       | Target other than the selected: Events are grouped into the same group when the values of all the items other than those selected in Label (grouping target) match.
     - Yes (for Grouping (with period extension / without period extension))
     - Select from list
     - \-
   * - Period (grouping target)
     - | Enter this when you select "Grouping (without period extension)" as the search method and want to specify the period for grouping separately from the TTL of the first event.
     - \-
     - Manual input
     - | Number (seconds)
       | Minimum: 10
       | Maximum: 2147483647
   * - Remarks
     - Free-form field. It can also be entered when discarding or restoring a record.
     - \-
     - Manual input
     - Maximum length 4000 bytes

Filter conditions can be set in the window displayed by clicking the :guilabel:`Filter conditions` field.

.. figure:: /images/ja/oase/oase/filter_condition_v2-4.png
   :width: 600px
   :alt: Filter condition settings

   Filter condition settings

1. | The input items of the filter conditions are as follows.

.. list-table::
   :widths: 50 100 30 30 30
   :header-rows: 1
   :align: left

   * - Item
     - Description
     - Required
     - Input method
     - Constraints
   * - Label key
     - | You can select the following keys and the label keys registered in Label Creation.
       | - _exastro_event_collection_settings_id
       | - _exastro_fetched_time
       | - _exastro_end_time
       | - _exastro_type
       | - _exastro_host
       | - _exastro_agent_name
     - Yes
     - Select from list
     - \-
   * - Condition
     - You can select == (equal) or ≠ (not equal).
     - Yes
     - Select from list
     - \-
   * - Condition value
     - Enter the value to set for the label key.
     - Yes
     - Manual input
     - Maximum length 4000 bytes

.. tip::
   | When Grouping is selected as the search method, "\*" (wildcard) can be used in the condition value of the filter, and events can be grouped by the value of a specific label key.
   | For example, setting "host == \*" creates a separate group for each host, and the first event of each group becomes the target of evaluation.

.. _action:

Action Details
--------------

About actions
^^^^^^^^^^^^^
| An action is the response process executed when a rule matches.
| In the :menuselection:`OASE --> Action` screen, you specify the Conductor, Operation, target host, and so on, and define the work to be executed.
| An Ansible Playbook is executed through the Conductor, and actual work such as restarting services and changing parameters is performed automatically on the target server.
| When an action is executed, the label values of the event can be referenced, so the work target and content can be changed dynamically for each event.
|
| Setting an action is optional for each rule. If none is specified, no action is executed and only the conclusion event is generated.
|
| One action can be reused in multiple rules.

Action screen
^^^^^^^^^^^^^

1. | In :menuselection:`OASE --> Action`, you can maintain (view/register/update/discard) actions.

.. figure:: /images/ja/oase/oase/action_create_menu_v2-4.png
   :width: 800px
   :alt: Action screen

   Action screen

1. | The input items of the Action screen are as follows.

.. list-table::
   :widths: 50 60 30 30 30
   :header-rows: 1
   :align: left

   * - Item
     - Description
     - Required
     - Input method
     - Constraints
   * - Action name
     - Enter any action name.
     - Yes
     - Manual input
     - Maximum length 255 bytes
   * - Conductor name
     - | [Source data]
       | Conductor/Conductor class list/Conductor name
     - Yes
     - Select from list
     - \-
   * - Operation name
     - | [Source data]
       | Basic Console/Operation List/Operation name
     - Yes
     - Select from list
     - \-
   * - Event linkage (host)
     - Select whether to specify the label "_exastro_host" of the original event as the target host of the action.
     - Yes
     - Select from list
     - Default value: False
   * - Specify (host)
     - | Select the target host of the action.
       | [Source data]
       | Ansible Common/Device List/Hostname
     - \-
     - Select from list
     - \-
   * - Parameter sheet to use
     - | Select the parameter sheet used by the action.
       | [Source data]
       | Parameter Sheet (Input)/Parameter sheet name (ja)
     - \-
     - Select from list
     - \-
   * - Remarks
     - Free-form field. It can also be entered when discarding or restoring a record.
     - \-
     - Manual input
     - Maximum length 4000 bytes


.. tip::
   | If no Operation is specified, set "Host" and "Parameter sheet to use".

.. _rule:

Rule Details
------------

About rules
^^^^^^^^^^^
| A rule is a setting that determines, based on filter results, "which action to execute" and "what conclusion event to generate".
| In the rule settings, you define the rule match conditions by combining Filter A, Filter B, and a filter operator.
| If only Filter A is specified, an event that matches that filter is a rule match.
| If both Filter A and Filter B are specified, the conditions are combined and evaluated with the filter operator (AND, XOR, ->).
|
| For an event that matches a rule, the configured action is executed and a conclusion event is generated based on the conclusion label settings.
| Executing an action is optional and can be combined as needed.
|
| A priority can be set for rules, and when multiple rules match, the one with the higher priority is matched.
|
| Designing rules appropriately enables flexible automated responses according to the state of events.

Rule screen
^^^^^^^^^^^

1. | In :menuselection:`OASE --> Rule`, you can maintain (view/register/update/discard) rules.

.. figure:: /images/ja/oase/oase/rule_create_menu.png
   :width: 800px
   :alt: Rule screen

   Rule screen

2. | The input items of the Rule screen are as follows.

.. list-table::
   :widths: 50 100 30 30 40
   :header-rows: 1
   :align: left

   * - Item
     - Description
     - Required
     - Input method
     - Constraints
   * - Enabled
     - | Select whether the filter is enabled or disabled.
       | True: Enabled
       | False: Disabled
     - Yes
     - Select from list
     - \-
   * - Rule name
     - Enter any rule name.
     - Yes
     - Manual input
     - Maximum length 255 bytes
   * - Rule label name
     - | Enter any name to set in the "_exastro_rule_name" label,
       | in order to permanently identify which rule created a conclusion event.
     - Yes
     - Manual input
     - | Maximum length 255 bytes
       | Note: It cannot be changed later.
   * - Priority
     - | Enter the priority as a positive integer.
       | A smaller number takes priority.
     - Yes
     - Manual input
     - Maximum length 255 bytes
   * - Filter A
     - | [Source data]
       | OASE/Rule/Filter/Filter ID
     - Yes
     - Select from list
     - \-
   * - Filter operator
     - | Select the filter operator.
       | A and B: To match both A and B
       | A xor B: To match either A or B
       | A -> B: To match when B occurs after A
     - Yes
     - Select from list
     - \-
   * - Filter B
     - | [Source data]
       | OASE/Rule/Filter/Filter ID
     - \-
     - Select from list
     - \-
   * - Advance notice
     -
     - \-
     - Select file
     - | Maximum size 2 MB
       | ※1
   * - Wait for approval before work
     - Note: This feature is planned to be added in the future.
     - \-
     - \-
     - \-
   * - Pre-notification destination
     - Select the notification destination.
     - \-
     - Select from list
     - | \-
       | ※2
   * - Action name
     - | [Source data]
       | OASE/Action/Action name
     - \-
     - Select from list
     - | \-
       | ※2
   * - Post-event notification
     -
     - \-
     - Select file
     - | Maximum size 2 MB
       | ※1
   * - Wait for approval after work
     - Note: This feature is planned to be added in the future.
     - \-
     - \-
     - \-
   * - Post-notification destination
     - Select the notification destination.
     - \-
     - Select from list
     - | \-
       | ※2
   * - Action (Label Inheritance)
     - Select whether to use the labels of the original event used in the rule as the parameters of the action.
     - \-
     - Select from list
     - Default value: True
   * - Conclusion event (Label Inheritance)
     - Select whether the conclusion event inherits the labels of the original event used in the rule.
     - \-
     - Select from list
     - Default value: False
   * - Conclusion label settings
     - Opens the window for setting the labels to attach to the conclusion event.
     - Yes
     - Select from list
     - \-
   * - TTL
     - | TTL (Time To Live) is the period (in seconds) during which an event obtained by the agent is treated as a target of rule evaluation.
     - Yes
     - Manual input
     - | Minimum value 10 (seconds)
       | Maximum value 2147483647 (seconds)
       | Default value: 3600 (seconds)
   * - Remarks
     - Free-form field. It can also be entered when discarding or restoring a record.
     - \-
     - Manual input
     - Maximum length 4000 bytes

| \*1 For the templates that can be used for pre- and post-notifications, see :ref:`variables_available_templates`.
| \*2 For the pre-notification/action/post-notification setting patterns and whether each notification is actually sent, see :ref:`notification_pattern_matrix`.

Conclusion labels can be set in the window displayed by clicking the :guilabel:`Conclusion label settings` field.

.. figure:: /images/ja/oase/oase/conclusion_label_settings_v2-4.png
   :width: 600px
   :alt: Conclusion label settings

   Conclusion label settings


1. | The input items of the conclusion labels are as follows.

.. list-table::
   :widths: 50 100 30 30 30
   :header-rows: 1
   :align: left

   * - Item
     - Description
     - Required
     - Input method
     - Constraints
   * - Conclusion label key
     - | You can select the following keys and the label keys registered in Label Creation.
       | - _exastro_host
     - Yes
     - Select from list
     - \-
   * - Conclusion label value
     - Enter the value to set for the conclusion label key.
     - Yes
     - Manual input
     - Maximum length 4000 bytes


.. _evaluation_results:

Evaluation Result
-----------------

1. | In :menuselection:`OASE --> Evaluation Result`, you can view the evaluation results.

.. figure:: /images/ja/oase/oase/evaluation_results_menu.v2-10.drawio.png
   :width: 800px
   :alt: Evaluation Result screen

   Evaluation Result screen

2. | The items on the Evaluation Result screen are as follows.
   | With the :guilabel:`Details` button, you can move to :menuselection:`Conductor --> Check operation status` and view the details of the execution status.

.. list-table::
   :widths: 50 100
   :header-rows: 1
   :align: left

   * - Item
     - Description
   * - Action log ID
     - Automatically numbered, so it cannot be edited.
   * - Rule ID
     - | [Source data]
       | OASE/Rule/Rule ID
   * - Rule name
     - | [Source data]
       | OASE/Rule/Rule name
   * - Status
     - | The following statuses exist for Status.
       | - Evaluated
       | - Executing
       | - Waiting for approval
       | - Approved
       | - Approval rejected
       | - Completed
       | - Completed (abnormal)
       | - Waiting for completion confirmation
       | - Completion confirmed
       | - Completion confirmation rejected
       | - Launch failed
       |
       | \*Launch failed: A state in which the action could not be executed because of a defect in the linkage information from the event to the action (such as parameter sheet linkage or the target host).
   * - Action ID
     - | [Source data]
       | OASE/Action/Action ID
   * - Action name
     - | [Source data]
       | OASE/Action/Action name
   * - Action result
     - | Displays the details of the action launch and execution in JSON format.
       | - type: The type of action (Conductor)
       | - result: The result of the action (true / false). If false, it indicates that the action did not complete normally for some reason.
       | - msg: A message such as the reason the launch failed. If there is no message, it is null.
   * - Conductor instance ID
     - | [Source data]
       | Conductor/Conductor history/Conductor instance ID
   * - Conductor name
     - | [Source data]
       | Conductor/Conductor history/Conductor name
   * - Operation ID
     - | [Source data]
       | Basic Console/Operation List/Operation ID
   * - Operation name
     - | [Source data]
       | Basic Console/Operation List/Operation name
   * - Event linkage
     - [Source data] Rule
   * - Specified host ID
     - | [Source data]
       | Ansible Common/Device List/Managed system item number
   * - Specified host name
     - | [Source data]
       | Ansible Common/Device List/Hostname
   * - Parameter sheet name used
     - | [Source data]
       | Parameter Sheet Definition List/Parameter sheet name (ja)
   * - Parameter sheet used (rest)
     - | [Source data]
       | Parameter Sheet Definition List/Parameter sheet name rest
   * - Event ID used
     - The list of IDs of the events that led to the action being executed.
   * - Action (Label Inheritance)
     - [Source data] Rule
   * - Event (Label Inheritance)
     - [Source data] Rule
   * - Action Parameters
     - Displays the parameters linked to the action.
   * - Conclusion event label
     - Displays the labels used in the conclusion event.
   * - Register time
     - YYYY/MM/DD HH:MM:SS
   * - Remarks
     - Free-form field. It can also be entered when discarding or restoring a record.


.. note::
   | The display patterns of the status and action result are as follows.

   - When launching the action (registering the Conductor) fails: [Status: Launch failed]
   - When the action is executed and the Conductor ends normally: [Status: Completed]
   - When the action is executed and the Conductor ends abnormally: [Status: Completed (abnormal)]

   | In the case of Completed (abnormal), move from the :guilabel:`Details` button to :menuselection:`Conductor --> Check operation status` and check the cause.

   .. code-block:: none
      :name: Display example of status and action result (formatted for documentation)
      :caption: Display example of status and action result (formatted for documentation)
      :lineno-start: 1

      # When launching the action (registering the Conductor) fails: [Status: Launch failed]
      # Note: The content of the message varies depending on the reason for the launch failure. (The following is an example for a defect related to the target host.)
      {
          "action": {
              "msg": "Cannot execute the Action because host_name is invalid.(action_log_id=4a73447e-cd62-49ca-a0f1-cac3904bc8f7)",
              "result": false,
              "type": "Conductor"
          }
      }

      # When the action is executed and the Conductor ends normally: [Status: Completed]
      {
          "action": {
              "msg": null,
              "result": true,
              "type": "Conductor"
          }
      }

      # When the action is executed and the Conductor ends abnormally: [Status: Completed (abnormal)]
      {
          "action": {
              "msg": null,
              "result": false,
              "type": "Conductor"
          }
      }

   | When pre-notification and post-notification are configured, the action result also includes `before_action` (the pre-notification result) and `after_action` (the post-notification result).
   | `notification_ids` is a dictionary keyed by the destination ID (notification destination ID), whose value is the notification ID of the notification sent to that destination.
   | When the pre-notification and post-notification destinations are the same, the same destination ID is included in both `before_action.notification_ids` and `after_action.notification_ids` (for a ServiceNow destination, this is when the sys_id is carried over — see :ref:`variables_available_templates` for details).

   .. code-block:: none
      :name: Display example when pre-notification, post-notification, and an action are all configured (formatted for documentation)
      :caption: Display example when pre-notification, post-notification, and an action are all configured (formatted for documentation)
      :lineno-start: 1

      # Example when pre-notification, post-notification, and an action are all configured (one notification destination)
      {
          "action": {
              "msg": null,
              "result": true,
              "type": "Conductor"
          },
          "after_action": {
              "msg": null,
              "notification_ids": {
                  "DESTINATION_ID_xxxxxxxxxxxx": "NOTIFICATION_ID_AFTER_xxxxxxxxxxxx"
              },
              "result": true,
              "type": "after_notification"
          },
          "before_action": {
              "msg": null,
              "notification_ids": {
                  "DESTINATION_ID_xxxxxxxxxxxx": "NOTIFICATION_ID_BEFORE_xxxxxxxxxxxx"
              },
              "result": true,
              "type": "before_notification"
          }
      }

      # Example when pre-notification, post-notification, and an action are all configured (two notification destinations)
      {
          "action": {
              "msg": null,
              "result": true,
              "type": "Conductor"
          },
          "after_action": {
              "msg": null,
              "notification_ids": {
                  "DESTINATION_ID_A_xxxxxxxxxxxx": "NOTIFICATION_ID_AFTER_A_xxxxxxxxxxxx",
                  "DESTINATION_ID_B_xxxxxxxxxxxx": "NOTIFICATION_ID_AFTER_B_xxxxxxxxxxxx"
              },
              "result": true,
              "type": "after_notification"
          },
          "before_action": {
              "msg": null,
              "notification_ids": {
                  "DESTINATION_ID_A_xxxxxxxxxxxx": "NOTIFICATION_ID_BEFORE_A_xxxxxxxxxxxx",
                  "DESTINATION_ID_B_xxxxxxxxxxxx": "NOTIFICATION_ID_BEFORE_B_xxxxxxxxxxxx"
              },
              "result": true,
              "type": "before_notification"
          }
      }


Appendix
========

.. _labeling_sample:

Labeling setting examples
-------------------------

| Labeling setting examples are as follows.

.. figure:: /images/ja/oase/oase/labeling_sample.png
   :width: 800px
   :alt: Entry example in labeling (Labeling)

   Entry example in labeling (Labeling)

.. _labeling_regexp_sample:

Usage examples in labeling (regular expressions)
------------------------------------------------

| Usage examples in labeling using regular expressions are as follows.

.. table:: Examples with and without regular expression options
 :widths: 2 2 3 1 1 2
 :align: left

 +----------------------+----------------------------------------------------------------+---------------------------------------------+--------------------------------------+
 |                      | **Search conditions**                                          | **Label**                                   |                                      |
 +----------------------+-----------------------+----------------------------------------+----------------------+----------------------+--------------------------------------+
 | **Mail body**        | **Comparison method** | **Value to compare**                   | **Key**              | **Value**            | **Attached label (key: value)**      |
 +======================+=======================+========================================+======================+======================+======================================+
 | Target               | RegExp                | Server:(.*).com                        | Server               | \-                   | Server: web01                        |
 |                      |                       |                                        |                      |                      |                                      |
 | Server:web01.com     |                       |                                        |                      |                      |                                      |
 +----------------------+-----------------------+----------------------------------------+----------------------+----------------------+--------------------------------------+
 | ... (text)           | RegExp(DOTALL)        | Server:(\\w+).com\\r\\n(.*) has        | Server               | \\2: \\1             | Server: Failure: web01               |
 |                      |                       | occurred.                              |                      |                      |                                      |
 | Target               |                       |                                        |                      |                      |                                      |
 |                      |                       |                                        |                      |                      |                                      |
 | Server:web01.com     |                       |                                        |                      |                      |                                      |
 |                      |                       |                                        |                      |                      |                                      |
 | ... (text)           |                       |                                        |                      |                      |                                      |
 +----------------------+-----------------------+----------------------------------------+----------------------+----------------------+--------------------------------------+
 | Server:web01.com     | RegExp(MULTILINE)     | ^Server:(.*).com\\r$                   | Server               | \\1                  | Server: web01                        |
 |                      |                       |                                        |                      |                      |                                      |
 | A failure has        |                       |                                        |                      |                      |                                      |
 | occurred.            |                       |                                        |                      |                      |                                      |
 +----------------------+-----------------------+----------------------------------------+----------------------+----------------------+--------------------------------------+


.. figure:: /images/ja/oase/oase/labeling_regexp.png
   :width: 800px
   :alt: Settings when using regular expressions

   Settings when using regular expressions


Format of event data sent from the agent
----------------------------------------

| The format of the event data sent from the agent is as follows.

.. code-block:: none
   :name: Sample of data received from a mail server
   :caption: Sample of data received from a mail server
   :lineno-start: 1

   {
           "event": [{
               "message_id": "<20231004071711.06338770D0A0@ita-oase-mailserver.localdomain>",
               "envelope_from": "root@ita-oase-mailserver.localdomain",
               "envelope_to": "user1@localhost",
               "header_from": "<root@ita-oase-mailserver.localdomain>",
               "header_to": "user1@localhost",
               "mailaddr_from": "root <root@ita-oase-mailserver.localdomain>",
               "mailaddr_to": "user1@localhost",
               "date": "2023-10-04 16:17:10",
               "lastchange": 1696403830.0,
               "subject": "test mail",
               "body": "sample\r\n"
               "_exastro_event_collection_settings_id": "d0c9a70c-a1c0-4c7b-9e96-82e602ebc55e",
               "_exastro_fetched_time": 1696406510,
               "_exastro_end_time": 1696406810,
               "_exastro_type": "event"
               "_exastro_event_collection_settings_name": "agent01"
           }]
   }

.. _loop_care_notes:

What to check when a large number of records are displayed in Event History or Evaluation Result
------------------------------------------------------------------------------------------------

| If the conclusion event set in a certain rule is configured to match a filter that leads to that same rule,
| the behavior of matching the rule again and producing another conclusion event repeats,
| resulting in an infinite loop, and a large number of records continue to be registered in Event History and Evaluation Result.
| As necessary, review the settings, for example by disabling the filters or rules.


.. _event_history_search_method:

Searching in Event History
--------------------------

| The search methods are as follows.

.. table:: List of search methods on the Event History screen
 :widths: 3 2 2 2
 :align: left

 +----------------------------------+--------------------------------------------------------------+
 | **Item**                         | **Search**                                                   |
 |                                  +----------------+--------------------+------------------------+
 |                                  | **Exact        | **Partial match**  | **No match**           |
 |                                  | match**        |                    |                        |
 +==================================+================+====================+========================+
 | Object ID                        | Search hits    | Validation error   | Validation error       |
 +----------------------------------+----------------+--------------------+------------------------+
 | Event collection setting ID      | Search hits    | Search hits        | Not displayed          |
 +----------------------------------+----------------+--------------------+------------------------+
 | Fetched time                     | Search hits    | \*1                | Not displayed          |
 +----------------------------------+----------------+--------------------+------------------------+
 | End time                         | Search hits    | \*1                | Not displayed          |
 +----------------------------------+----------------+--------------------+------------------------+
 | Event status                     | Search hits    | Search hits        | Not displayed          |
 +----------------------------------+----------------+--------------------+------------------------+
 | Event type                       | Search hits    | Search hits        | Not displayed          |
 +----------------------------------+----------------+--------------------+------------------------+
 | Label                            | Search hits    | Search hits        | Not displayed          |
 +----------------------------------+----------------+--------------------+------------------------+
 | Evaluation rule name             | Search hits    | Search hits        | Not displayed          |
 +----------------------------------+----------------+--------------------+------------------------+
 | Event used \*2                   | Search hits    | Validation error   | Validation error       |
 +----------------------------------+----------------+--------------------+------------------------+
 | Grouping information             | Search hits    | Search hits        | Not displayed          |
 +----------------------------------+----------------+--------------------+------------------------+

 

| \*1 Partial matching of the Fetched time and End time is as follows.

Examples of partial matches that can be searched
  | YYYY/MM/DD
  | YYYY/MM/DD hh
  | YYYY/MM/DD hh:mm
  |

Examples of partial matches that cannot be searched (validation error)
  | Cases where the last character is cut off as below, or the last character is a colon
  | YYYY/MM/D
  | YYYY/MM/DD h
  | YYYY/MM/DD hh:
  | YYYY/MM/DD hh:mm:
  | Specific example: 2024/09/01 12:2
  |


| \*2 How to search for the event used is as follows.

Using the whole value of "Event used" in the record
  | Multiple
  | ["ObjectId('xxxxxxxxxxxxxxxxxxxxxxxx')",... "ObjectId('yyyyyyyyyyyyyyyyyyyyyyyy')"]
  | One
  | ["ObjectId('xxxxxxxxxxxxxxxxxxxxxxxx')"]
  |

Using the contents of the array in the "Event used" value of the record
  | Multiple
  | "ObjectId('xxxxxxxxxxxxxxxxxxxxxxxx')",... "ObjectId('yyyyyyyyyyyyyyyyyyyyyyyy')"
  | One
  | "ObjectId('xxxxxxxxxxxxxxxxxxxxxxxx')"
  |

Using the "Event used" value with the "ObjectId" characters included
  | Multiple
  | ObjectId('xxxxxxxxxxxxxxxxxxxxxxxx'),... ObjectId('yyyyyyyyyyyyyyyyyyyyyyyy')
  | One
  | ObjectId('xxxxxxxxxxxxxxxxxxxxxxxx')
  |

Using the value inside the ObjectId of the "Event used" value of the record
  | Multiple
  | xxxxxxxxxxxxxxxxxxxxxxxx,... yyyyyyyyyyyyyyyyyyyyyyyy
  | One
  | xxxxxxxxxxxxxxxxxxxxxxxx'  
  |



.. _variables_available_templates:

Pre- and post-notification templates
------------------------------------

| The pre- and post-notification templates are as follows.

.. code-block:: none
   :name: Pre-notification template
   :caption: Pre-notification template
   :lineno-start: 1

   [TITLE]
   Pre-notification

   [BODY]
   Events
   {%- for event in events -%}
   {%- set i = loop.index %}
       Original event data #{{ i }}
   {%- for  key, value in event._exastro_events.items() %}
         ・{{ key }}: {{ value }}
   {%- endfor -%}
   {%- endfor %}
       Conclusion event labels  : {{ action_log.conclusion_event_labels }}

   Rule information
       Matched rule ID          : {{ rule.rule_id }}
       Matched rule name        : {{ rule.rule_name }}
       Conditions
         Filter A
           Filter ID            : {{ rule.filter_a }}
           Filter name          : {{ rule.filter_a_name }}
           Filter conditions    : {{ rule.filter_a_condition_json }}
         Filter operator         : {{ rule.filter_operator }}
         Filter B
           Filter ID            : {{ rule.filter_b }}
           Filter name          : {{ rule.filter_b_name }}
           Filter conditions    : {{ rule.filter_b_condition_json }}
       Conclusion event
         Inherit labels of the original event
           Action               : {{ rule.action_label_inheritance_flag }}
           Event                : {{ rule.event_label_inheritance_flag }}
         Conclusion label settings: {{ rule.conclusion_label_settings }}
       TTL                      : {{ rule.ttl }}
       Remarks                  : {{ rule.note }}

   Action information
       Action ID                : {{ action.action_id }}
       Action name              : {{ action.action_name }}
       Operation ID             : {{ action.operation_id }}
       Operation name           : {{ action.operation_name }}
       Conductor ID to execute  : {{ action.conductor_class_id }}
       Conductor name to execute: {{ action.conductor_name }}
       Host
         Event linkage          : {{ action.event_collaboration }}
         Specified              : {{ action.host_id }}
       Parameter sheet used     : {{ action.parameter_sheet_id }}
       Remarks                  : {{ action.note }}


.. code-block:: none
   :name: Post-notification template
   :caption: Post-notification template
   :lineno-start: 1

   [TITLE]
   Post-notification

   [BODY]
   Events
   {%- for event in events -%}
   {%- set i = loop.index %}
     Event #{{ i }}
       Event ID                 : {{ event.labels._id }}
       Event collection setting ID  : {{ event.labels._exastro_event_collection_settings_id }}
       Event collection setting name: {{ event.labels._exastro_event_collection_settings_name }}
       Event fetch time         : {{ event.labels._exastro_fetched_time }}
       Event labels
   {%- for key, value in event.labels.items() %}
         ・{{ key }}: {{ value }}
   {%- endfor %}
       Original event data
   {%- for  key, value in event._exastro_events.items() %}
         ・{{ key }}: {{ value }}
   {%- endfor -%}
   {%- endfor %}

   Matched result
     Status                   : {{ action_log.status }}
     Registration date/time   : {{ action_log.time_register }}
     Executed Conductor ID    : {{ action_log.conductor_instance_id }}
     Executed Conductor name  : {{ action_log.conductor_instance_name }}
     Conclusion event labels  : {{ action_log.conclusion_event_labels }}

   Rule information
     Matched rule ID          : {{ rule.rule_id }}
     Matched rule name        : {{ rule.rule_name }}
     Conditions
       Filter A
         Filter ID            : {{ rule.filter_a }}
         Filter name          : {{ rule.filter_a_name }}
         Filter conditions    : {{ rule.filter_a_condition_json }}
       Filter operator         : {{ rule.filter_operator }}
       Filter B
         Filter ID            : {{ rule.filter_b }}
         Filter name          : {{ rule.filter_b_name }}
         Filter conditions    : {{ rule.filter_b_condition_json }}
     Conclusion event
       Inherit labels of the original event
         Action               : {{ rule.action_label_inheritance_flag }}
         Event                : {{ rule.event_label_inheritance_flag }}
       Conclusion label settings: {{ rule.conclusion_label_settings }}
     TTL                      : {{ rule.ttl }}
     Remarks                  : {{ rule.note }}

   Action information
     Action ID                : {{ action.action_id }}
     Action name              : {{ action.action_name }}
     Operation ID             : {{ action.operation_id }}
     Operation name           : {{ action.operation_name }}
     Conductor ID to execute  : {{ action.conductor_class_id }}
     Conductor name to execute: {{ action.conductor_name }}
     Host
       Event linkage          : {{ action.event_collaboration }}
       Specified              : {{ action.host_id }}
     Parameter sheet used     : {{ action.parameter_sheet_id }}
     Remarks                  : {{ action.note }}

   Conductor information
     Status                   : {{ conductor.status }}
     Operation ID             : {{ conductor.operation_id }}
     Operation name           : {{ conductor.operation_name }}
     Registration date/time   : {{ conductor.time_register }}
     Reservation date/time    : {{ conductor.time_book }}
     Start date/time          : {{ conductor.time_start }}
     End date/time            : {{ conductor.time_end }}
     Emergency stop flag      : {{ conductor.abort_execute_flag }}
     Remarks                  : {{ conductor.note }}


Variables available in templates
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| The main variables available in the pre-notification and post-notification templates are as follows.

.. list-table::
   :widths: 25 15 15 60
   :header-rows: 1
   :align: left

   * - Variable
     - Pre-notification
     - Post-notification
     - Remarks
   * - events
     - Yes
     - Yes
     - The list of events used for rule evaluation.
   * - rule
     - Yes
     - Yes
     - Information about the matched rule.
   * - action
     - Yes
     - Yes
     - | Information about the configured action.
       | Has no value if no action is configured.
   * - action_log
     - Yes
     - Yes
     - Action history information.
   * - conclusion_event
     - Yes
     - Yes
     - Information about the conclusion event.
   * - conductor
     - \-
     - Yes
     - | The Conductor's execution status.
       | Not available at the time of pre-notification, because the Conductor has not been launched yet.
   * - _servicenow_sys_ids
     - \-
     - Yes
     - | A dictionary keyed by the destination ID.
       | A value is set only when the pre-notification and post-notification destinations are configured as the same ServiceNow destination.
       | This variable is for referencing the sys_id of the record registered by the pre-notification — its value cannot be updated or set to an arbitrary value (read-only).
       | For the ServiceNow integration in pre-/post-notification, see :doc:`../organization_management/notification`.

| An example of the `_servicenow_sys_ids` structure is as follows. The key is the destination ID, and the value is the sys_id of the record registered in ServiceNow for that destination.

.. code-block:: none

   {'DESTINATION_ID_xxxxxxxxxxxx': 'SYS_ID_xxxxxxxxxxxxxxxxxxxxxxxxxx'}

Result patterns when variables are used
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| The variables that have result patterns are as follows.

- | action_log.status
  | Rule matched
  | Executing
  | Completed
  | Completed (abnormal)
  | Waiting for completion confirmation
  | Completion confirmed
  | Completion confirmation rejected
  | Launch failed
  |

- | rule.action_label_inheritance_flag
  | Used as a parameter
  | Not use as a parameter
  |

- | rule.event_label_inheritance_flag
  | Inheriting Conclusion Events
  | Not Inheriting Conclusion Events
  |

- | conductor.status
  | Unexecuted
  | Unexecuted (scheduled)
  | Executing
  | Executing (delayed)
  | Paused
  | Completed
  | Abend
  | Ended with warning
  | Emergency stop
  | Cancelled reservation
  | Unexpected error
  |

- | conductor.note
  | Issued
  | Not issued


.. _notification_pattern_matrix:

Pre-notification/action/post-notification setting patterns
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| The setting patterns for pre-notification, action, and post-notification in the rule settings, and whether each notification is actually sent, are as follows.
| If you configure post-notification only, or both pre-notification and post-notification, without configuring an action, post-notification would never fire, so this combination cannot be registered/updated and results in an error.

.. list-table::
   :widths: 35 15 30 10
   :header-rows: 1
   :align: left

   * - Setting pattern
     - Pre-notification
     - Post-notification
     - Allowed
   * - Neither pre- nor post-notification configured (action only)
     - Not sent
     - Not sent
     - Yes
   * - Pre-notification only, with an action
     - Sent
     - Not sent
     - Yes
   * - Pre-notification only, without an action
     - Sent
     - Not sent
     - Yes
   * - Pre-notification + post-notification, with an action
     - Sent
     - | Sent
       | (sent regardless of whether the result is Completed, Completed (abnormal), or Launch failed)
     - Yes
   * - Pre-notification + post-notification, without an action
     - \-
     - \-
     - | No
       | (error at registration/update time)
   * - Post-notification only (no pre-notification)
     - \-
     - \-
     - | No
       | (error at registration/update time — configuring an action is required whenever post-notification is configured)

| In the "pre-notification + post-notification, with an action" pattern above, when the pre-notification and post-notification destinations are configured as the same ServiceNow destination, the sys_id of the record registered by the pre-notification is carried over to the post-notification, and `_servicenow_sys_ids` described in :ref:`variables_available_templates` becomes available.


.. _notification_template_sample_servicenow_update:

ServiceNow incident registration/update setting example
---------------------------------------------------------

| In addition to registering new records (POST), notifications to ServiceNow also support updating existing records (PATCH).
| This section shows a setting example that registers an incident with a rule's pre-notification, and then updates and closes that same incident with the same rule's post-notification (the result of the action's execution).

.. tip:: | For a setting example that registers a new record each time, such as upon event reception, see :ref:`notification_template_sample_servicenow_register` in :doc:`oase_management`.

.. note:: | Using the setting example in this section requires the following prerequisites.
   | - In the rule settings, the same ServiceNow destination must be configured for both pre-notification and post-notification.
   | - For the rule settings (pre-notification, post-notification, and action), see :ref:`variables_available_templates` and :ref:`notification_pattern_matrix` on this page.
   | - For the ServiceNow destination settings and the registration (POST) / update (PATCH) behavior, see :doc:`../organization_management/notification`.

.. include:: ../../include/oase_servicenow_template_title_body_tip.rst

Pre-notification template example (incident registration)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| This is a template example that newly registers (POST) an incident in ServiceNow as soon as the rule matches.

.. code-block:: jinja

   [TITLE]
   Pre-notification template (incident registration)
   [BODY]
   {
     "short_description": "[Email Service] Incident automatically detected",
     "description": "before{% for event in events %} event_id={{ event.labels._id }}{% endfor %}{% if conclusion_event.labels._id %} conclusion_event_id={{ conclusion_event.labels._id }}{% endif %} description",
     "caller_id": "{{ conclusion_event.labels.label_act }}",
     "impact": "2",
     "urgency": "2",
     "category": "Software",
     "contact_type": "Phone",
     "subcategory": "Email",
     "priority": "3",
     "service": "Email Service",
     "state": "2"
   }

Post-notification template example (incident update/close)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| This is a template example that updates (PATCH) the incident registered by the pre-notification, depending on the result of the action's execution.
| It branches on the values of `conductor.status` and `action_log.status` to decide whether to close the incident or hold off on closing it.

.. code-block:: jinja

   [TITLE]
   Post-notification template (incident update/close)
   [BODY]
   {
   {% if conductor is defined and conductor.status == "Completed" %}
     "state": "7",
     "close_code": "Resolved - Permanent Fix Applied",
     "close_notes": "Closing because the automated remediation has completed. conductor.status={{ conductor.status }} / conductor_instance_id={{ action_log.conductor_instance_id }}"
   {% elif action_log is defined and action_log.status == "Launch failed" %}
     "work_notes": "The action-based remediation was not performed. Please check the situation. Closing is being held off.{% for event in events %} event_id={{ event.labels._id }}{% endfor %}"
   {% else %}
     "work_notes": "An error occurred during the action-based remediation. Please check the situation. Closing is being held off.{% for event in events %} event_id={{ event.labels._id }}{% endfor %} / conductor.status={{ conductor.status }} / conductor_instance_id={{ action_log.conductor_instance_id }}"
   {% endif %}
   }

| The cases in which each branch of the `{% if %}` to `{% endif %}` in the template above is executed are as follows.

.. list-table:: Use cases for each branch of the post-notification template
   :widths: 25 35 40
   :header-rows: 1
   :align: left

   * - Branch
     - Case
     - Template behavior
   * - | if conductor is defined and
       | conductor.status == "Completed"
     - The action was launched and the Conductor ended normally.
     - Closes the incident, setting `state`, `close_code`, and `close_notes`.
   * - | elif action_log is defined and
       | action_log.status == "Launch failed"
     - | The action could not be launched (launch failed).
       | This happens when the Conductor itself never launched, due to a defect in the information passed from the event to the action (e.g. parameter sheet linkage or the target host).
     - Holds off on closing, appending a message to `work_notes` asking to check the situation.
   * - else (any case not covered above)
     - | All other cases. The action was launched, but the Conductor ended abnormally, ended with a warning, was emergency-stopped, had its reservation cancelled, or ended with an unexpected error,
       | or the status was forced to Completed (abnormal) due to a data-link inconsistency between the Conductor and the rule.
     - Holds off on closing, appending a message to `work_notes` asking to check the situation, along with `conductor.status` and `conductor_instance_id` information.

| For the setting patterns of actions, pre-notification, and post-notification, and the detailed correspondence of statuses, see :ref:`notification_pattern_matrix` and "Result patterns when variables are used" in :ref:`variables_available_templates` on this page.

.. tip:: | How the PATCH destination is determined
   | The post-notification template above contains no description that specifies the PATCH destination (the incident to update).
   | When the pre-notification and post-notification destinations are configured as the same ServiceNow destination, the Platform side automatically carries over the sys_id and determines the PATCH destination.
   | For details on this mechanism, see the description of `_servicenow_sys_ids` in :ref:`variables_available_templates`.

.. note:: | Screen captures and notification result examples for this section will be added separately.
