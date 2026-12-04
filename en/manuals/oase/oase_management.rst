===============
OASE Management
===============

Introduction
============
| This document describes the features and operations of OASE Management.


.. _agent_about:

Agent overview
==============

| This chapter describes the agent (Exastro OASE Agent).

About the agent
---------------

| The agent is independent of Exastro IT Automation (hereinafter, ITA) and acts as an intermediary between ITA OASE and external services.
| The agent obtains the event collection settings of the target external service from ITA and uses those settings to obtain events from the external service. Through this process, the obtained events are sent to ITA.

.. figure:: /images/ja/oase/oase_management/agent_overview_v2-4.png
   :width: 800px
   :alt: OASE agent overview


Procedure for using the agent
=============================

| This chapter describes the procedure for using the agent (Exastro OASE Agent).

Work flow
---------

| The OASE work flow, including the work needed to use the agent, is as follows.
| Details of the work for using the agent are described in the next section.

.. figure:: /images/ja/oase/oase_management/oase_process_v2-7.png
   :width: 700px
   :alt: OASE work flow

-  **Work flow details and references**

   #. | **Event collection settings**
      | Register the settings for the service targeted for event collection from the Event Collection menu screen of OASE Management.
      | For details, see :ref:`agent`.

   #. | **Label settings**
      | Configure the settings for attaching labels from the Label Creation / Labeling menu screens of OASE.
      | In a redundant configuration, deduplication can also be performed.
      | For details, see :ref:`label_creation`, :ref:`labeling`, and :ref:`deduplication`.

   #. | **Installing and starting the agent**
      | Start the agent and begin event collection.
      | For details, see :ref:`Installation Guide (Docker Compose)<oase_agent_docker compose install>`.
      | For details, see :ref:`Installation Guide (Kubernetes)<oase_agent_kubernetes_install>`.


Notification template (common) overview
=======================================

| The following figure shows an overview of the OASE notification feature.

.. figure:: /images/ja/oase/oase_management/notification_template_overview.png
   :width: 800px
   :alt: Notification template (common) overview

   Notification template (common) overview

| The following figure shows an overview of the event categories of the OASE notification feature and their operation specifications.

.. figure:: /images/ja/oase/oase_management/notification_template_overview_template.drawio.png
   :width: 800px
   :alt: Event categories of the notification template

   Event categories of the notification template

| For event categories, see :ref:`here<oase_event_category>`.

Procedure for using the notification template (common)
======================================================

| The work flow required to use the OASE notification feature is as follows.
| Details of each task are described in the next section.

.. figure:: /images/ja/oase/oase_management/notification_template_process_v2-7.png
   :width: 700px
   :alt: Notification template (common) work flow

   Notification template (common) work flow

-  **Work flow details and references**

   #. | **Maintaining the notification template (common) (view/update)**
      | From the Notification Template (Common) menu screen of OASE Management, you can maintain (view/update) the templates used for OASE notifications.
      | For details, see :ref:`notification_template_common`.

   #. | **Registering notification destination settings**
      | Log in to the Exastro system as an Organization administrator and register them from :menuselection:`Notification Management` in the menu.
      | For details, see :ref:`notification_management`.

   #. | **(Only when the notification destination is e-mail) Configuring the mail sending server**
      | Log in to the Exastro system as an Organization administrator and register it from :menuselection:`Mail Server Settings` in the menu.
      | For details, see :ref:`email_sending_server_settings`.

.. note::
   | The notification template (common) can be used without being changed.


Menu structure
==============

| This chapter describes the menu structure used in OASE Management.

List of menus and screens
-------------------------

| The menus of OASE Management are listed below.

.. table:: OASE Management menus and screens
   :widths: 1 2 2 5
   :align: left

   +--------+----------------------+--------------------------------+----------------------------------------------------+
   | **No** | **Menu group**       | **Menu / screen**              | **Description**                                    |
   +========+======================+================================+====================================================+
   | 1      | OASE Management      | Event Collection               | Manages information on event collection targets.   |
   +--------+                      +--------------------------------+----------------------------------------------------+
   | 2      |                      | Notification Template (Common) | Manages information used for OASE notifications.   |
   +--------+----------------------+--------------------------------+----------------------------------------------------+


Functional menu operation description
=====================================

| This chapter describes the menu operations of the OASE Management feature.

About the menus
---------------

| This section describes the operation of the menus displayed when OASE Management is installed.

.. _agent:

Event Collection
----------------

1. | In :menuselection:`OASE Management --> Event Collection`, you can maintain (view/register/update/discard) the connection method, authentication method, TTL, and so on of the event collection target (set in the agent).

.. figure:: /images/ja/oase/oase_management/agent_menu.png
   :width: 800px
   :alt: Submenu screen (Event Collection)

   Submenu screen (Event Collection)

1. | The input items of the Event Collection (\*1) screen are as follows.

   .. table:: List of input items on the Event Collection screen
      :widths: 10 15 60 10 10 20
      :align: left

      +-------------------------------------+--------------------------------------------------------------+--------------+------------------+----------------------------+
      | **Item**                            | **Description**                                              | **Required** | **Input method** | **Constraints**            |
      +=====================================+==============================================================+==============+==================+============================+
      | Event collection setting name       | Enter any name for the event collection setting.             | Yes          | Automatic input  | Maximum length 255 bytes   |
      +-------------------------------------+--------------------------------------------------------------+--------------+------------------+----------------------------+
      | Connection method                   | Select the method for connecting to the event collection     | Yes          | Select from list | \*2                        |
      |                                     | target.                                                      |              |                  |                            |
      |                                     |                                                              |              |                  |                            |
      |                                     | - Bearer authentication                                      |              |                  |                            |
      |                                     |                                                              |              |                  |                            |
      |                                     | - Password authentication                                    |              |                  |                            |
      |                                     |                                                              |              |                  |                            |
      |                                     | - Arbitrary authentication                                   |              |                  |                            |
      |                                     |                                                              |              |                  |                            |
      |                                     | - IMAP password authentication                               |              |                  |                            |
      |                                     |                                                              |              |                  |                            |
      |                                     | - Agent not used                                             |              |                  |                            |
      +-------------------------------------+--------------------------------------------------------------+--------------+------------------+----------------------------+
      | Request method                      | Select the request method for the event collection target.   | \-           | Select from list | \*2                        |
      |                                     |                                                              |              |                  |                            |
      |                                     | - If the connection method is Bearer authentication,         |              |                  |                            |
      |                                     |   password authentication, or arbitrary authentication       |              |                  |                            |
      |                                     |                                                              |              |                  |                            |
      |                                     |   - GET                                                      |              |                  |                            |
      |                                     |                                                              |              |                  |                            |
      |                                     |   - POST                                                     |              |                  |                            |
      |                                     |                                                              |              |                  |                            |
      |                                     | - If the connection method is IMAP password authentication   |              |                  |                            |
      |                                     |                                                              |              |                  |                            |
      |                                     |   - IMAP: Plaintext                                          |              |                  |                            |
      +-------------------------------------+--------------------------------------------------------------+--------------+------------------+----------------------------+
      | Connection destination              | Enter the connection destination of the event collection     | Yes          | Manual input     | Maximum length 1024 bytes  |
      |                                     | target.                                                      |              |                  |                            |
      |                                     |                                                              |              |                  |                            |
      |                                     | - For a mail server, enter the host name.                    |              |                  |                            |
      |                                     |                                                              |              |                  |                            |
      |                                     | - For an API, enter the URL.                                 |              |                  |                            |
      |                                     |                                                              |              |                  |                            |
      |                                     | - Reserved variables can be used in Jinja2 format.           |              |                  |                            |
      |                                     |                                                              |              |                  |                            |
      |                                     |   For details of the available reserved variables, see       |              |                  |                            |
      |                                     |   :ref:`reserved-variables`.                                 |              |                  |                            |
      +-------------------------------------+--------------------------------------------------------------+--------------+------------------+----------------------------+
      | Port                                | Enter the port of the event collection target.               | \-           | Manual input     | 0 to 65535                 |
      +------------------+------------------+--------------------------------------------------------------+--------------+------------------+----------------------------+
      | Authentication   | Request header   | Enter the request headers.                                   | \-           | Manual input     | Maximum length 4000 bytes  |
      | information      |                  |                                                              |              |                  |                            |
      |                  |                  | - Enter in JSON format.                                      |              |                  |                            |
      |                  |                  |                                                              |              |                  |                            |
      |                  |                  | - Reserved variables can be used in Jinja2 format.           |              |                  |                            |
      |                  |                  |                                                              |              |                  |                            |
      |                  |                  |   For details of the available reserved variables, see       |              |                  |                            |
      |                  |                  |   :ref:`reserved-variables`.                                 |              |                  |                            |
      |                  +------------------+--------------------------------------------------------------+--------------+------------------+----------------------------+
      |                  | Proxy            | Enter the proxy URI of the event collection target.          | \-           | Manual input     | Maximum length 255 bytes   |
      |                  +------------------+--------------------------------------------------------------+--------------+------------------+----------------------------+
      |                  | Authentication   | Enter the authentication token for Bearer authentication.    | \-           | Manual input     | Maximum length 1024 bytes  |
      |                  | token            |                                                              |              |                  |                            |
      |                  +------------------+--------------------------------------------------------------+--------------+------------------+----------------------------+
      |                  | User name        | Enter the user name used to log in to the event collection   | \-           | Manual input     | Maximum length 255 bytes   |
      |                  |                  | target.                                                      |              |                  |                            |
      |                  +------------------+--------------------------------------------------------------+--------------+------------------+----------------------------+
      |                  | Password         | Enter the password of the user used to log in to the event   | \-           | Manual input     | Maximum length 4000 bytes  |
      |                  |                  | collection target.                                           |              |                  |                            |
      |                  +------------------+--------------------------------------------------------------+--------------+------------------+----------------------------+
      |                  | Mailbox name     | Enter the mailbox name of the event collection target.       | \-           | Manual input     | Maximum length 255 bytes   |
      |                  |                  |                                                              |              |                  |                            |
      |                  |                  | INBOX is referenced by default.                              |              |                  |                            |
      +------------------+------------------+--------------------------------------------------------------+--------------+------------------+----------------------------+
      | Parameter                           | - Enter in JSON format.                                      | \-           | Manual input     | Maximum length 255 bytes   |
      |                                     |                                                              |              |                  |                            |
      |                                     | - Reserved variables can be used in Jinja2 format.           |              |                  |                            |
      |                                     |                                                              |              |                  |                            |
      |                                     | - If the request method is GET, it is used as query          |              |                  |                            |
      |                                     |   parameters (the values after "?" that are appended to the  |              |                  |                            |
      |                                     |   connection destination).                                   |              |                  |                            |
      |                                     |                                                              |              |                  |                            |
      |                                     | - If the request method is POST, it is used as the request   |              |                  |                            |
      |                                     |   payload.                                                   |              |                  |                            |
      |                                     |                                                              |              |                  |                            |
      |                                     | - For details of the available reserved variables, see       |              |                  |                            |
      |                                     |   :ref:`reserved-variables`.                                 |              |                  |                            |
      +-------------------------------------+--------------------------------------------------------------+--------------+------------------+----------------------------+
      | Response key                        | Specify the parent key of the properties received as OASE    | \-           | Manual input     | Maximum length 255 bytes   |
      |                                     | events from the response payload.                            |              |                  |                            |
      |                                     |                                                              |              |                  | \*3                        |
      |                                     | Specify the hierarchy of the response payload with the JSON  |              |                  |                            |
      |                                     | query language (JMESPath).                                   |              |                  |                            |
      +-------------------------------------+--------------------------------------------------------------+--------------+------------------+----------------------------+
      | Response list flag                  | Select whether the value obtained with the response key is   | \-           | Select from list | \*3                        |
      |                                     | an array.                                                    |              |                  |                            |
      |                                     |                                                              |              |                  |                            |
      |                                     | - If True, the value obtained with the response key is split |              |                  |                            |
      |                                     |   into an array, and each element is processed as an event.  |              |                  |                            |
      +-------------------------------------+--------------------------------------------------------------+--------------+------------------+----------------------------+
      | Event ID key                        | Enter this if there is a key that serves as an ID that       | \-           | Manual input     | Maximum length 255 bytes   |
      |                                     | uniquely identifies the received event.                      |              |                  |                            |
      |                                     |                                                              |              |                  | \*3                        |
      |                                     | - Specify the hierarchy of the response payload with the     |              |                  |                            |
      |                                     |   JSON query language (JMESPath).                            |              |                  |                            |
      |                                     |                                                              |              |                  |                            |
      |                                     | - Specify the hierarchy below the response key, taking into  |              |                  |                            |
      |                                     |   account the response key and response list flag settings.  |              |                  |                            |
      +-------------------------------------+--------------------------------------------------------------+--------------+------------------+----------------------------+
      | TTL                                 | TTL (Time To Live) is the period (in seconds) during which   | Yes          | Manual input     | Minimum value 10 (seconds) |
      |                                     | an event obtained by the agent is treated as a target of     |              |                  |                            |
      |                                     | rule evaluation.                                             |              |                  | Maximum value 2147483647   |
      |                                     |                                                              |              |                  | (seconds)                  |
      |                                     |                                                              |              |                  |                            |
      |                                     |                                                              |              |                  | Default value: 3600        |
      |                                     |                                                              |              |                  | (seconds)                  |
      +-------------------------------------+--------------------------------------------------------------+--------------+------------------+----------------------------+
      | Remarks                             | Free-form field.                                             | \-           | Manual input     | Maximum length 4000 bytes  |
      +-------------------------------------+--------------------------------------------------------------+--------------+------------------+----------------------------+

| \*1 These are settings for the event collection target.

| \*2 The required combinations of connection method, authentication information, and request method are as follows.


.. list-table::
   :widths: 1 1 1
   :header-rows: 1
   :align: left

   * - Connection method
     - Request method
     - Authentication information
   * - IMAP password authentication
     - - IMAP: Plaintext
     - | - User name
       | - Password
   * - Bearer authentication
     - | - GET
       | - POST
     - - Authentication token
   * - Password authentication
     - | - GET
       | - POST
     - | - User name
       | - Password
   * - Arbitrary authentication
     - | - GET
       | - POST
     - - Described in the parameters

| \*3 For the response key, response list flag, and event ID key, see :ref:`Response key and event ID key<oase_agent_respons_key_enevnt_id_key>`.

.. warning::
   | When the collection source is e-mail, characters that cannot be decoded depending on the character encoding may be omitted when the collected event is saved.
   | For details, see :ref:`about_decode`.


.. _notification_template_common:

Notification template (common)
------------------------------

1. | In :menuselection:`OASE Management --> Notification Template (Common)`, you can maintain (view/register/update/discard) the templates used by the OASE notification feature.

.. tip:: | Changing the notification template
   | Change the contents of the default notification template, or add items, according to the notification method used (:ref:`notification_entry`).
   | When using a notification method other than e-mail, you must adjust the format of the notification template.


.. figure:: /images/ja/oase/oase_management/notification_template_menu.png
   :width: 800px
   :alt: Submenu screen (Notification Template (Common))

   Submenu screen (Notification Template (Common))

1. | The input items of the Notification Template (Common) screen are as follows.

.. list-table::
   :widths: 10 60 10 10 20
   :header-rows: 1
   :align: left

   * - Item
     - Description
     - Required
     - Input method
     - Constraints
   * - Event category
     - | Select the event category for which the template is used.
       | - 1. New event (on receipt)
       | - 2. New event (to be consolidated)
       | - 3. New event (before evaluation)
       | - 4. Known event (on evaluation)
       | - 5. Known event (TTL expired)
       | - 6. Unknown event (on evaluation)
     - Yes
     - Select from list
     - \-
   * - Template file
     - | You can edit the template used for notifications.
       | The following six are the templates used by default.
       | - New(received).j2
       | - New(consolidated).j2
       | - New.j2
       | - Known(evaluated).j2
       | - Known(timeout).j2
       | - Undetected.j2
     - Yes
     - Manual input
     - Maximum size 2 MB
   * - Notification destination
     - | Select the notification destination for which the template is used.
       | A notification destination cannot be set for the default templates.
       | For templates other than the default, you must select a notification destination that is unique within the event category.
     - \-
     - Select from list
     - \-
   * - Default
     - For an event category, the default template is used when sending to a notification destination that has no record.
     - \-
     - \-
     - \-
   * - Remarks
     - Free-form field.
     - \-
     - Manual input
     - Maximum length 4000 bytes

.. tip::
   | For the default templates, only the template and remarks can be updated; other items cannot be updated.
   | Also, the records of the default templates cannot be discarded.

| The initial values of the templates are as follows.

.. code-block:: none
   :name: New(received).j2
   :caption: New(received).j2
   :lineno-start: 1

    [TITLE]
    Event Received;

    [BODY]
    Event Received;
    Detailed information
      Event Factor             : {% if exastro_edit_count == 1 %}Primary Event{% else %}Consolidated Event{% endif %} ({{ exastro_edit_count }})
      Event collection settings: {{ labels._exastro_event_collection_settings_id }}
      Event fetch time         : {{ labels._exastro_fetched_time }}
      Event end time           : {{ labels._exastro_end_time }}
      Event type               : {{ labels._exastro_type }}

      Re-evaluation
        Event                  : {{ exastro_events }}

      Label:
        {% for key, value in labels.items() %}
        ・{{ key }}: {{ value }}
        {% endfor %}

      Agent:
        {% for key, value in exastro_agents.items() %}
        ・{{ key }}: {{ value }}
        {% endfor %}

.. code-block:: none
   :name: New(consolidated).j2
   :caption: New(consolidated).j2
   :lineno-start: 1

    [TITLE]
    Event Consolidated by Deduplication {% if labels._exastro_timeout == 1 %} (ttl expired) {% endif %};

    [BODY]
    Event Consolidated by Deduplication {% if labels._exastro_timeout == 1 %} (ttl expired) {% endif %};
    Detailed information
      Event Factor             : {% if exastro_edit_count == 1 %}Primary Event{% else %}Consolidated Event{% endif %} ({{ exastro_edit_count }})
      Event collection settings: {{ labels._exastro_event_collection_settings_id }}
      Event fetch time         : {{ labels._exastro_fetched_time }}
      Event end time           : {{ labels._exastro_end_time }}
      Event type               : {{ labels._exastro_type }}

      Re-evaluation
        Event                  : {{ exastro_events }}

      Label:
        {% for key, value in labels.items() %}
        ・{{ key }}: {{ value }}
        {% endfor %}

      Agent:
        {% for key, value in exastro_agents.items() %}
        ・{{ key }}: {{ value }}
        {% endfor %}


.. code-block:: none
   :name: New.j2
   :caption: New.j2
   :lineno-start: 1

    [TITLE]
    A new event has occured.

    [BODY]
    Detailed information
      Event ID                 : {{ _id }}
      Event collection settings: {{ labels._exastro_event_collection_settings_id }}
      Event fetch time         : {{ labels._exastro_fetched_time }}
      Event end time           : {{ labels._exastro_end_time }}
      Event type               : {{ labels._exastro_type }}

      Re-evaluation
        Evaluation rule name   : {{ labels._exastro_rule_name }}
        Event                  : {{ exastro_events }}

      Label:
        {% for key, value in labels.items() %}
        ・{{ key }}: {{ value }}
        {% endfor %}


.. code-block:: none
   :name: Known(evaluated).j2
   :caption: Known(evaluated).j2
   :lineno-start: 1

    [TITLE]
    A known(evaluated) event has occured.

    [BODY]
    Detailed information
      Event ID                 : {{ _id }}
      Event collection settings: {{ labels._exastro_event_collection_settings_id }}
      Event fetch time         : {{ labels._exastro_fetched_time }}
      Event end time           : {{ labels._exastro_end_time }}
      Event type               : {{ labels._exastro_type }}

      Re-evaluation
        Evaluation rule name   : {{ labels._exastro_rule_name }}
        Event                  : {{ exastro_events }}

      Label:
        {% for key, value in labels.items() %}
        ・{{ key }}: {{ value }}
        {% endfor %}


.. code-block:: none
   :name: Known(timeout).j2
   :caption: Known(timeout).j2
   :lineno-start: 1

    [TITLE]
    A known(timeout) event has occured.

    [BODY]
    Detailed information
      Event ID                 : {{ _id }}
      Event collection settings: {{ labels._exastro_event_collection_settings_id }}
      Event fetch time         : {{ labels._exastro_fetched_time }}
      Event end time           : {{ labels._exastro_end_time }}
      Event type               : {{ labels._exastro_type }}

      Re-evaluation
        Evaluation rule name   : {{ labels._exastro_rule_name }}
        Event                  : {{ exastro_events }}

      Label:
        {% for key, value in labels.items() %}
        ・{{ key }}: {{ value }}
        {% endfor %}


.. code-block:: none
   :name: Undetected.j2
   :caption: Undetected.j2
   :lineno-start: 1

    [TITLE]
    An unknown event has occured.

    [BODY]
    Detailed information
      Event ID                 : {{ _id }}
      Event collection settings: {{ labels._exastro_event_collection_settings_id }}
      Event fetch time         : {{ labels._exastro_fetched_time }}
      Event end time           : {{ labels._exastro_end_time }}
      Event type               : {{ labels._exastro_type }}

      Re-evaluation
        Evaluation rule name   : {{ labels._exastro_rule_name }}
        Event                  : {{ exastro_events }}

      Label:
        {% for key, value in labels.items() %}
        ・{{ key }}: {{ value }}
        {% endfor %}


.. tip:: Notes on using Jinja2 templates

    Note the following points when configuring notifications using Jinja2 templates.

    - Definition of required elements: The template **must** contain the **[TITLE]** and **[BODY]** elements, which define the title and body of the notification.

    - Notification failure due to missing syntax: If a required element ([TITLE] or [BODY]) is missing, or if an element is written incorrectly, the notification **fails**.

    - Where to edit: To change the output, edit **only inside the [TITLE] and [BODY] elements**. Do not delete or change these elements themselves.

    - Jinja2 syntax reference: For details on the variables and control syntax that can be used in templates, see the official Jinja2 documentation.

Appendix
========

.. _oase_agent_flow:

OASE Agent processing flow and .env settings
--------------------------------------------

| This section describes the following.
| - The processing flow of the OASE Agent
| - Some of the values set in .env when the OASE Agent is installed

.. figure:: /images/ja/oase/oase_management/agent_detailed_flow_v2-4.png
   :width: 1000px
   :alt: OASE Agent flow diagram

   OASE Agent processing flow diagram

.. list-table::
 :widths: 5, 7
 :header-rows: 1

 * - Parameter
   - Description
 * - AGENT_NAME
   - Used as the name of the OASE agent to start and as the file name of the internal database.
 * - EXASTRO_URL
   - Used as the request destination when making API requests to ITA.
 * - EXASTRO_ORGANIZATION_ID
   - Used to identify the Organization when making API requests to ITA.
 * - EXASTRO_WORKSPACE_ID
   - | Used to identify the Workspace when making API requests to ITA.
     | It must be a Workspace associated with the Organization set in EXASTRO_ORGANIZATION_ID.
 * - EXASTRO_REFRESH_TOKEN
   - | Used as the Bearer authentication token when making API requests to ITA.
     | \*The user's role must be able to maintain the OASE - Event - Event History menu.
 * - EXASTRO_USERNAME
   - | Used as the user name for Basic authentication when making API requests to ITA.
     | \*The user's role must be able to maintain the OASE - Event - Event History menu.
     | \*When EXASTRO_REFRESH_TOKEN is not used (not recommended)
 * - EXASTRO_PASSWORD
   - | Used as the password for Basic authentication when making API requests to ITA.
     | \*When EXASTRO_REFRESH_TOKEN is not used (not recommended)
 * - EVENT_COLLECTION_SETTINGS_NAMES
   - The event collection settings are obtained from ITA based on the values set in this parameter, and the configuration file is generated.
 * - ITERATION
   - The loop process indicated by the green arrow in the flow diagram above is performed as many times as the number set in this parameter.
 * - EXECUTE_INTERVAL
   - The execution interval of the loop process indicated by the green arrow in the flow diagram above.


Immediately applying event collection settings
----------------------------------------------
| This section describes how to immediately apply changes to the event collection settings to the OASE Agent.

1. | Start a bash shell in the OASE Agent.

   .. code-block:: shell

      docker exec -it <OASE Agent container name> bash

2. | Delete the configuration file "event_collection_settings.json".

   .. code-block:: shell

      rm /tmp/<EXASTRO_ORGANIZATION_ID>/<EXASTRO_WORKSPACE_ID>/<AGENT_NAME>/event_collection_settings.json

.. tip::
   | When the configuration file "event_collection_settings.json" does not exist, the OASE Agent obtains the event collection settings from ITA and creates the configuration file.
   | Deleting the configuration file allows the latest settings to be applied.
   | \*If you do not perform this operation, the changed settings are not applied until the loop process, which repeats the number of times set in "ITERATION" described in the :ref:`previous section<oase_agent_flow>`, finishes.

.. _about_decode:

About the agent's decoding process
----------------------------------
| When the collection source is e-mail, the agent's decoding process for collected events is as follows.

Verified character encodings
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. table:: Verified character encodings
 :widths: 1 1 2 3
 :align: left

 +--------------------------+---------------------------------------------------------------------------+
 | **Sending method**       | **Mail header**                                                           |
 +-----------+--------------+-------------------------------+-------------------------------------------+
 | **Format**| **Language** | **Content-Transfer-Encoding** | **Content-Type**                          |
 +===========+==============+===============================+===========================================+
 | plaintext | English      | 7bit                          | text/plain; charset=US-ASCII              |
 +-----------+--------------+-------------------------------+-------------------------------------------+
 | plaintext | Japanese     | 8bit                          | text/plain; charset=UTF-8                 |
 +-----------+--------------+-------------------------------+-------------------------------------------+
 | plaintext | English      | 8bit                          | text/plain; charset="ANSI_X3.4-1968"      |
 +-----------+--------------+-------------------------------+-------------------------------------------+
 | html      | English      | - plaintext: 7bit             | multipart/alternative                     |
 |           |              |                               |                                           |
 |           |              | - html: quoted-printable      | - plaintext: text/plain; charset=US-ASCII |
 |           |              |                               |                                           |
 |           |              |                               | - html: text/html; charset=UTF-8          |
 +-----------+--------------+-------------------------------+-------------------------------------------+
 | html      | Japanese     | - plaintext: 8bit             | multipart/alternative                     |
 |           |              |                               |                                           |
 |           |              | - html: quoted-printable      | - plaintext: text/plain; charset=UTF-8    |
 |           |              |                               |                                           |
 |           |              |                               | - html: text/html; charset=UTF-8          |
 +-----------+--------------+-------------------------------+-------------------------------------------+

| The following is an example of processing when the collected event is saved with characters that cannot be decoded omitted.

Mail to send
  | Format: plaintext
  | Content-Transfer-Encoding: 8bit
  | Content-Type: text/plain; charset="ANSI_X3.4-1968"
  | Subject: Failure
  | Body: Failure: Server01\\r\\n

When viewed on the ITA screen
  | Subject: Failure
  | Body: Server01\\r\\n

.. figure:: /images/ja/oase/oase_management/decode_failed.png
 :width: 800px
 :alt: Example and result of collecting an event with undecodable characters omitted (event flow)

 Example and result of collecting an event with undecodable characters omitted (event flow)

 .. _oase_agent_respons_key_enevnt_id_key:

Response key and event ID key
-----------------------------
| This section describes the following.

| - :dfn:`Response key`
| - :dfn:`JMESPath`
| - :dfn:`Response list flag`
| - :dfn:`Event ID key`


Response key
^^^^^^^^^^^^
| The key for extracting events from the response payload is called the :dfn:`response key`.

.. note::
   | - Monitoring software has a function to obtain alerts and metrics (status) issued on monitored machines through an HTTP API,
   | - and the agent uses that HTTP API to obtain the alerts and metrics.
   | - However, the agent only processes responses from the monitoring software whose payload is in JSON format.

|  The items that can be specified as the :dfn:`response key` are those where

|   - the items handled as events are stored in child elements of the response payload, and
|   - if there are multiple items handled as events, the child elements are stored as an array.

| The :dfn:`response key` is specified in :dfn:`JMESPath format`.
| For :dfn:`JMESPath format`, see the next section.

JMESPath
^^^^^^^^
| :dfn:`JMESPath` is a query language for JSON.
| It extracts from JSON the values that correspond to the specified :dfn:`JMESPath`.
| The syntax specifies a path in which JSON keys are joined with "." (dots).
| If the value of a JSON key is an array, add "[]" after the JSON key.
|   Example) When the value of :program:`parent` is an array and you want to extract the value of the key :program:`children` of the array's child elements,

.. code-block::

   parent[].children

|   specify it as follows.

| To explain how to specify JMESPath,
| part of the Sample Response of the Azure REST API `Get Metric for data <https://learn.microsoft.com/en-us/rest/api/monitor/metrics/list?view=rest-monitor-2023-10-01&tabs=HTTP>`_ is used.

.. code-block:: json
   :linenos:
   :lineno-start: 1

   {
     "cost": 598,
     "timespan": "2021-04-20T09:00:00Z/2021-04-20T14:00:00Z",
     "interval": "PT1H",
     "value": [
       {
         "id": "/subscriptions/1f3...c38/.../metrics/BlobCount",
         "type": "Microsoft.Insights/metrics",
         "name": {
           "value": "BlobCount",
           "localizedValue": "Blob Count"
         },
         "displayDescription": "The number of blob objects stored in the storage account.",
         "unit": "Count",
         "timeseries": [
           {
             "metadatavalues": [
               {
                 "name": {
                   "value": "tier",
                   "localizedValue": "tier"
                 },
                 "value": "Hot"
               }
             ]
           },
           {
             "metadatavalues": [
               {
                 "name": {
                   "value": "tier",
                   "localizedValue": "tier"
                 },
                 "value": "Standard"
               }
             ]
           },
           {
             "metadatavalues": [
               {
                 "name": {
                   "value": "tier",
                   "localizedValue": "tier"
                 },
                 "value": "Cool"
               }
             ]
           }
         ],
         "errorCode": "Success"
       }
     ],
     "namespace": "microsoft.storage/storageaccounts/blobservices",
     "resourceregion": "westus2"
   }

.. note::
  | For details on :dfn:`JMESPath`, see JMESPath Tutorial https://JMESPath.org/tutorial.html.
  | You can also try the above JSON in JMESPath Try it Out! https://JMESPath.org/, where you can test :dfn:`JMESPath`.

1. | JMESPath to obtain the value of an array

| With the above JSON, if you specify the :dfn:`JMESPath` that obtains the value (array) of :program:`value` on line 5 as

.. code-block::

   value

| the following result is obtained.
| (:program:`"//" : "...Lines 14 to 49 of the Sample Response are omitted..."` in the code is a comment. It is not included in the actual result.)

.. code-block:: json

   [
     {
       "id": "/subscriptions/1f3...c38/.../metrics/BlobCount",
       "type": "Microsoft.Insights/metrics",
       "name": {
         "value": "BlobCount",
         "localizedValue": "Blob Count"
       },
       "displayDescription": "The number of blob objects stored in the storage account.",
       "//" : "...Lines 14 to 49 of the Sample Response are omitted...",
       "errorCode": "Success"
     }
   ]

1. | JMESPath to obtain an object

| With the above JSON, if you specify the :dfn:`JMESPath` that obtains the value of :program:`name` of :program:`value` (array) on line 9 as

.. code-block::

   value[].name

| the following result is obtained.

.. code-block:: json

  [
    {
      "value": "BlobCount",
      "localizedValue": "Blob Count"
    }
  ]

1. | JMESPath to obtain multiple values at a deep level

| If you specify the :dfn:`JMESPath` that obtains :program:`name` of :program:`metadatavalues` (array) of :program:`timeseries` (array) of :program:`value` (array) as

.. code-block::

   value[].timeseries[].metadatavalues[].name

| the following result is obtained.
| (:program:`"//" : "metadatavalues.name on line xx"` in the code is a comment. It is not included in the actual result.)

.. code-block:: json

   [
     "//" : "metadatavalues.name on line 19"
     {
       "value": "tier",
       "localizedValue": "tier"
     },
     "//" : "metadatavalues.name on line 30"
     {
       "value": "tier",
       "localizedValue": "tier"
     },
     "//" : "metadatavalues.name on line 41"
     {
       "value": "tier",
       "localizedValue": "tier"
     }
   ]

Response list flag
^^^^^^^^^^^^^^^^^^
| The :dfn:`response list flag` specifies whether the events extracted by the :dfn:`response key` are stored as an array.

| - :program:`True`  : When the events extracted by the :dfn:`response key` are stored as an array
|             Such as 1. JMESPath to obtain the value of an array and 3. JMESPath to obtain multiple values at a deep level above
| - :program:`False` : When the events extracted by the :dfn:`response key` are stored as something other than an array (a value or an object having child elements)
|             Such as 2. JMESPath to obtain an object above


Event ID key
^^^^^^^^^^^^
|  For events extracted using the :dfn:`response key`, the key that obtains the value that uniquely identifies the event is specified with the :dfn:`event ID key`.
|  Specify for the :dfn:`event ID key` a key that exists in the result extracted by the :dfn:`response key`.

| The :dfn:`event ID key` is also specified in :dfn:`JMESPath format`.
| For the JSON of the Azure REST API above, if the :dfn:`response key` and :dfn:`response list flag` are specified as follows,

.. list-table::
 :widths: 1, 1
 :header-rows: 1

 * - Item name
   - Setting value
 * - Response key
   - :program:`value`
 * - Response list flag
   - :program:`True`

| the value extracted by the :dfn:`response key` is as follows.

.. code-block:: json
   :linenos:
   :lineno-start: 1

   [
     {
       "id": "/subscriptions/1f3...c38/.../metrics/BlobCount",
       "type": "Microsoft.Insights/metrics",
       "name": {
         "value": "BlobCount",
         "localizedValue": "Blob Count"
       },
       "displayDescription": "The number of blob objects stored in the storage account.",
       "unit": "Count",
       "timeseries": [
         {
           "metadatavalues": [
             {
               "name": {
                 "value": "tier",
                 "localizedValue": "tier"
               },
               "value": "Hot"
             }
           ]
         },
         "//": "...(omitted because the metadatavalues are repeated)..."
       ],
       "errorCode": "Success"
     }
   ]

| From this result, the value of :program:`id` is suitable as the value that identifies an event,
|  so the following settings are appropriate as the setting values in :menuselection:`OASE Management --> Event Collection`.

.. list-table::
 :widths: 10, 20
 :header-rows: 1

 * - Item name
   - Setting value
 * - Response key
   - :program:`value`
 * - Response list flag
   - :program:`True`
 * - Event ID key
   - :program:`id`

.. warning::
   | If you specify a key that does not exist in the value extracted by the :dfn:`response key`, an empty value is obtained and it does not work correctly.
   | For example, if you specify :program:`value`, a key that does not exist in the value extracted by the :dfn:`response key` above, it does not work correctly.

   .. list-table:: Incorrect event ID key setting
      :widths: 10, 20
      :header-rows: 1

      * - Item name
        - Setting value
      * - Response key
        - :program:`value`
      * - Response list flag
        - :program:`True`
      * - Event ID key
        - :program:`value[].id`

.. _oase_agent_settings:

Event collection setting examples for each monitoring software
--------------------------------------------------------------
| This section describes setting examples in :menuselection:`OASE Management --> Event Collection` when using the representative monitoring software :dfn:`Zabbix` and :dfn:`Grafana` for event collection.

| This section first shows an example of obtaining the alerts of each monitoring software with a cURL command,
| and then describes the cURL parameters in the order in which they are set in :menuselection:`OASE Management --> Event Collection`.

.. warning::
   | The HTTP API specifications may differ depending on the version of the monitoring software.
   | Check the HTTP API specifications of the version you use and configure :menuselection:`OASE Management --> Event Collection`.


Zabbix
^^^^^^
| This section describes a setting example in :menuselection:`OASE Management --> Event Collection` for obtaining events from :dfn:`Zabbix`.

| The :dfn:`Zabbix` used in the following description is
| - zabbix 6.4.12

1. | Obtain events from :dfn:`Zabbix` with a cURL command

| The following is an example of a cURL command that obtains problems from :dfn:`Zabbix`.

.. code-block:: shell

   curl --request POST \
   --url http://<Zabbix IP address or domain>/zabbix/api_jsonrpc.php \
   --header 'content-type: application/json-rpc' \
   --data "{\"jsonrpc\": \"2.0\",\"method\": \"problem.get\",\"id\": 1,\"params\": {},\"auth\": \"<Zabbix API token>"}"

| (Details of <Zabbix API token> in the command and parameters are described later.)

| The above cURL command returns a response like the following.

.. _oase_agent_zabbix_responss:

.. code-block:: json
   :linenos:
   :lineno-start: 1

   {
      "jsonrpc": "2.0",
      "result": [
          {
              "eventid": "89",
              "source": "0",
              "object": "0",
              "objectid": "16046",
              "clock": "1709636653",
              "ns": "906955445",
              "r_eventid": "0",
              "r_clock": "0",
              "r_ns": "0",
              "correlationid": "0",
              "userid": "0",
              "name": "High CPU utilization (over 90% for 5m)",
              "acknowledged": "0",
              "severity": "2",
              "opdata": "Current utilization: 100 %",
              "suppressed": "0",
              "urls": []
          }
      ],
      "id": 1
   }

.. note::
  | For details on :dfn:`Zabbix` problems, see the following URL.
  |  https://www.zabbix.com/documentation/current/jp/manual/api/reference/problem/get

1. | Event collection setting example for obtaining events from :dfn:`Zabbix`

| Referring to the above cURL command, set the following values in :menuselection:`OASE Management --> Event Collection` to perform an equivalent retrieval.

.. list-table:: Zabbix setting example
   :widths: 5 15
   :header-rows: 1
   :align: left

   * - Item name
     - Setting value
   * - Event collection name
     - <A name that indicates it retrieves Zabbix problems>
   * - Connection method
     - Arbitrary authentication
   * - Request method
     - POST
   * - Connection destination
     - | http://<Zabbix IP address or domain>/zabbix/api_jsonrpc.php
   * - Request header
     - .. code-block:: json

         { "content-type" : "application/json-rpc" }

   * - Parameter
     - .. code-block:: json

         {
           "jsonrpc":"2.0",
           "method":"problem.get",
           "id":1,
           "params":{
               "time_from": "{{ EXASTRO_LAST_FETCHED_TIMESTAMP }}"
           },
           "auth":"<Zabbix API token>"
         }

   * - Response key
     - result
   * - Response list flag
     - True
   * - Event ID key
     - eventid

.. note::
  | The <Zabbix API token> set in :menuselection:`Parameter` is the authentication information of a Zabbix user,
  | and can be obtained by specifying user information with the following command.
  | However, running the following command may make the <Zabbix API token> already created for an existing user unusable.
  | As a countermeasure, we recommend creating a new user and creating the <Zabbix API token> with the new user.

  | To create a new user,

  1. | Sign in to :dfn:`Zabbix` as an administrator in a browser
     |   The login information of the administrator in the initial state is
     |     - User name: Admin
     |     - Password: zabbix
  2. | Select Side menu > Users > Users
  3. | Click :guilabel:`Create user` at the top right of Users
  4. | Enter the user name, password, and so on
  5. | Click the :guilabel:`Permissions` tab
  6. | For User role, click :guilabel:`Select`,
     | and select "User role" or a higher role that has API access enabled
  7. | Enter the other required items
  8. | Click :guilabel:`Add`

  | A user can be created by the above operations.

  | The following is an example of a command that creates an <API token>.
  | This is an example for the following login information for :dfn:`Zabbix`.
  |   - User name : the <user name> of the user created by the above operations
  |   - Password : the <password> of the user created by the above operations

  .. code-block:: shell

     curl --request POST \
     --url http://<Zabbix IP address or domain>/zabbix/api_jsonrpc.php \
     --header "Content-Type: application/json-rpc" \
     --data "{\"auth\":null,\"method\":\"user.login\",\"id\":1,\"params\":{\"user\":\"<user name>\",\"password\":\"<password>\"},\"jsonrpc\":\"2.0\"}" \

  | The above cURL command returns a response like the following.

  .. code-block:: json
     :linenos:
     :lineno-start: 1

     {
         "jsonrpc": "2.0",
          "result": "<Zabbix API token>",
          "id": 1
     }

  | Paste the <Zabbix API token> into the <Zabbix API token> part of :menuselection:`Parameter` in :menuselection:`OASE Management --> Event Collection`.
  | \*The <Zabbix API token> can also be created in a browser.
  | After logging in with the browser, you can create it with :guilabel:`Create API token` under Side menu > User settings > API tokens.

Grafana
^^^^^^^
| This section describes a setting example in :menuselection:`OASE Management --> Event Collection` for obtaining events with :dfn:`Grafana`.

| The :dfn:`Grafana` used in the following description is
| - Grafana 10.3
| - Prometheus 2.49 as the data source

1. | Obtain events from :dfn:`Grafana` with a cURL command

| The following is an example of a cURL command that obtains alerts from :dfn:`Grafana`.

.. code-block:: shell

   curl --request GET \
   --url 'http://<Grafana IP address or domain>:3000/api/prometheus/grafana/api/v1/alerts' \
   --header 'authorization: Bearer <authentication token>' \
   --header 'Content-Type: application/json'

| (Details of <authentication token> in the command and parameters are described later.)

| The above cURL command returns a response like the following.

.. code-block:: json
   :linenos:
   :lineno-start: 1

   {
       "data": {
           "alerts": [
               {
                   "activeAt": "2018-07-04T20:27:12.60602144+02:00",
                   "annotations": {},
                   "labels": {
                       "alertname": "my-alert"
                   },
                   "state": "firing",
                   "value": "1e+00"
               }
           ]
       },
       "status": "success"
   }

.. note::
  | For details on Grafana alerts, see the following URL.
  |  https://prometheus.io/docs/prometheus/latest/querying/api/#alerts

1. | Event collection setting example for obtaining events from :dfn:`Grafana`

| Referring to the above cURL command, set the following values in :menuselection:`OASE Management --> Event Collection` to perform an equivalent retrieval.

.. list-table:: Grafana setting example
   :widths: 5 15
   :header-rows: 1
   :align: left

   * - Item name
     - Setting value
   * - Event collection name
     - <A name that indicates it retrieves Grafana alerts>
   * - Connection method
     - Bearer authentication
   * - Request method
     - GET
   * - Connection destination
     - | http://<Grafana IP address or domain>:3000/api/prometheus/grafana/api/v1/rules
   * - Request header
     - .. code-block:: json

         { "Content-Type": "application/json" }

   * - Authentication token
     - <authentication token>
   * - Response key
     - data.alerts
   * - Response list flag
     - True
   * - Event ID key
     - activeAt

.. note::
  | The <authentication token> is the authentication information of Grafana.
  | It can be obtained with the following procedure.

  1. | Sign in to :dfn:`Grafana` in a browser.
     |   By default,
     |   - username: admin
     |   - Password: admin (However, it may have been changed if someone has already logged in)

  2. | Select Home > Administration > Service accounts

  3. | Click :guilabel:`service account` to create a service account.

  4. | Enter the service name in lowercase alphanumeric characters.

  5. | Click :guilabel:`Add service account token` to create an authentication token.

  6. | For Expiration,
     |   select "No expiation" (no expiration; \*recommended) or
     |   "Set expiation" (with expiration).

  7. | Click :guilabel:`Generate token`.

  8. | Click :guilabel:`Copy to clipboard and close`,
     | and the authentication token is copied to the clipboard.

  9. | Paste the authentication token from the clipboard into :menuselection:`Authentication token` in :menuselection:`OASE Management --> Event Collection`.



.. _reserved-variables:


List of available reserved variables
------------------------------------
| In :menuselection:`OASE Management --> Event Collection`, reserved variables can be used in the following items.

- :dfn:`Connection destination`
- :dfn:`Request header`
- :dfn:`Parameter`


Reserved variables
^^^^^^^^^^^^^^^^^^

.. list-table::
   :widths: 40 30 30
   :class: colwidths-given
   :header-rows: 1

   * - Variable name
     - Description
     - Output example
   * - EXASTRO_LAST_FETCHED_TIMESTAMP
     - Date and time of the previous retrieval (UNIX timestamp)
     - 1704817434
   * - EXASTRO_LAST_FETCHED_DD_MM_YY
     - Date and time of the previous retrieval (DD/MM/YY HH:MM:SS format)
     - 10/01/24 01:23:45
   * - EXASTRO_LAST_FETCHED_YY_MM_DD
     - Date and time of the previous retrieval (YYYY/MM/DD HH:MM:SS format)
     - 2024/01/10 01:23:45
   * - EXASTRO_LAST_FETCHED_EVENT_IS_EXIST
     - Existence flag of the previously retrieved event
     - True, False
   * - EXASTRO_LAST_FETCHED_EVENT
     - Object of the raw data of the previously retrieved event
     - | (Example: for Zabbix)
       | {"eventid": "xxx", "souce": "xxx", "object": ...}
       | For how to use it, see :ref:`oase_last_fetched_event`
   * - EXASTRO_EVENT_COLLECTION_SETTING
     - Object of the items of the event collection settings
     - See :ref:`oase_collectiong_setting`
   * - EXASTRO_LAST_FETCHED_TIME
     - | Date and time of the previous retrieval (YYYY-MM-DD HH:MM:SS format)
       | \*String or object
     - 2025-09-19 10:45:34
   * - EXASTRO_CURRENT_TIME
     - | Current time (YYYY-MM-DD HH:MM:SS format)
       | \*String or object
     - 2025-09-19 10:45:34

.. _oase_last_fetched_event:

Items that can be referenced with EXASTRO_LAST_FETCHED_EVENT
""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
| You can dynamically reference content from the previously retrieved event information.
| It can be specified in JMESPath format.

**Usage example**

| The following is an example of previously retrieved event data.

.. code-block:: json

   {
       "eventid": "12345",
       "clock": "1704817434",
       "source": "0",
       "object": "0",
       "objectid": "10001",
       "value": "1"
   }

| The following shows an example of obtaining the clock item from this data and setting it as a parameter of the event.get method of the Zabbix API.

.. code-block:: jinja

  {
      "jsonrpc": "2.0",
      "method": "event.get",
      "params": {
          "output": "extend",
          "time_from": "{{ EXASTRO_LAST_FETCHED_EVENT.clock }}",
      },
      "id": 1
  }

.. _oase_collectiong_setting:

List of items that can be referenced with EXASTRO_EVENT_COLLECTION_SETTING
""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
| You can reference the information registered in :ref:`agent` as reserved variables.
| The following is a list of the available items and the corresponding variable names.

.. list-table::
   :widths: 30 40
   :header-rows: 1

   * - Item name
     - Variable name.attribute
   * - Event collection setting name
     - EXASTRO_EVENT_COLLECTION_SETTING.EVENT_COLLECTION_SETTINGS_NAME
   * - Connection destination
     - EXASTRO_EVENT_COLLECTION_SETTING.URL
   * - Port
     - EXASTRO_EVENT_COLLECTION_SETTING.PORT
   * - Request header
     - EXASTRO_EVENT_COLLECTION_SETTING.REQUEST_HEADER
   * - Proxy
     - EXASTRO_EVENT_COLLECTION_SETTING.PROXY
   * - Authentication token
     - EXASTRO_EVENT_COLLECTION_SETTING.AUTH_TOKEN
   * - User name
     - EXASTRO_EVENT_COLLECTION_SETTING.USERNAME
   * - Password
     - EXASTRO_EVENT_COLLECTION_SETTING.PASSWORD
   * - Mailbox name
     - EXASTRO_EVENT_COLLECTION_SETTING.MAILBOXNAME
   * - Parameter
     - EXASTRO_EVENT_COLLECTION_SETTING.PARAMETER
   * - Response key
     - EXASTRO_EVENT_COLLECTION_SETTING.RESPONSE_KEY
   * - Response list flag
     - EXASTRO_EVENT_COLLECTION_SETTING.RESPONSE_LIST_FLAG
   * - Event ID key
     - EXASTRO_EVENT_COLLECTION_SETTING.EVENT_ID_KEY
   * - TTL
     - EXASTRO_EVENT_COLLECTION_SETTING.TTL

Setting examples
^^^^^^^^^^^^^^^^

| Examples of using reserved variables in each setting are shown below.

Usage example in the connection destination
"""""""""""""""""""""""""""""""""""""""""""
| Embed the authentication token in the connection destination URL and pass it as a URL parameter.

.. figure:: /images/ja/oase/oase_management/oase_connectexample_v2-7.png
   :width: 800px
   :alt: OASE connection destination example

.. code-block:: jinja

    http://monitor.example.com/api/org_name/workspaces/ws_name/ita/menu/event_collection/filter?token={{ EXASTRO_EVENT_COLLECTION_SETTING.AUTH_TOKEN | urlencode() }}

Usage example in the request header
"""""""""""""""""""""""""""""""""""
| Authenticate by including a Bearer token in the API request header.

.. figure:: /images/ja/oase/oase_management/oase_requestexample_v2-7.png
   :width: 800px
   :alt: OASE request header example

.. code-block:: jinja

    {
        "Content-Type": "application/json",
        "Authorization": "Bearer {{ EXASTRO_EVENT_COLLECTION_SETTING.AUTH_TOKEN }}"
    }

Usage example in the parameter
""""""""""""""""""""""""""""""
#. | **Specifying the current date and time or the previous retrieval date and time as a filter condition during event collection**

   | Specifying the current date and time

   .. figure:: /images/ja/oase/oase_management/oase_paramexample1_v2-7.png
      :width: 800px
      :alt: OASE parameter example 1


   .. code-block:: jinja

      {
        "discard": { "NORMAL": "0" },
        "last_update_date_time": {
          "RANGE": {
            "START": "{{ EXASTRO_CURRENT_TIME }}"
          }
        }
      }

   | Specifying the previous retrieval date and time (YYYY/MM/DD format)

   .. figure:: /images/ja/oase/oase_management/oase_paramexample2_v2-7.png
      :width: 800px
      :alt: OASE parameter example 2

   .. code-block:: jinja

      {
        "discard": { "NORMAL": "0" },
        "last_update_date_time": {
          "RANGE": {
            "START": "{{ EXASTRO_LAST_FETCHED_YY_MM_DD }}"
          }
        }
      }


#. | **Use with Zabbix integration**
   | Conditional branching when retrieving events (switching the processing depending on whether there is a previously retrieved event)

   - If a previously retrieved event exists    : retrieve from the event following the previously retrieved event ID
   - If no previously retrieved event exists: retrieve events after the previous retrieval time

   .. figure:: /images/ja/oase/oase_management/oase_paramexample3_v2-7.png
      :width: 800px
      :alt: OASE parameter example 3

   .. code-block:: jinja

       {
           "jsonrpc": "2.0",
           "method": "problem.get",
           "params": {
               "output": "extend",
               {% if EXASTRO_LAST_FETCHED_EVENT_IS_EXIST %}
                 "eventid_from": "{{ EXASTRO_LAST_FETCHED_EVENT.eventid|int + 1 }}",
               {% else %}
                 "time_from": "{{ EXASTRO_LAST_FETCHED_TIMESTAMP }}",
               {% endif %}
           },
           "auth": "{{ EXASTRO_EVENT_COLLECTION_SETTING.AUTH_TOKEN }}",
           "id": 1
       }


.. _notification_template_sample:

Setting examples of the notification template (common)
------------------------------------------------------

Setting items (for ServiceNow (record registration))
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

This section describes TITLE and BODY when ServiceNow (record registration) is selected as the notification method in the notification template (common).

About TITLE
"""""""""""

| When ServiceNow (record registration) is selected as the notification method, what is written in TITLE is not used.

About BODY
""""""""""

| When ServiceNow (record registration) is selected as the notification method, BODY must be written in the format of the request body used when registering a record with the ServiceNow REST API.

- The template example is only an example. Customize it as appropriate for your actual operation.

- | For the parameters to use, see the manuals and the REST API reference for the ServiceNow application you use.

  - See the `ServiceNow Table API manual <https://www.servicenow.com/docs/en-US/bundle/washingtondc-api-reference/page/integrate/inbound-rest/concept/c_TableAPI.html>`_.

  - REST API Explorer

    - `https://<instance-name>.service-now.com/$restapi.do`

    -  For how to use the REST API Explorer, see the `ServiceNow manual <https://www.servicenow.com/docs/en-US/bundle/washingtondc-api-reference/page/integrate/inbound-rest/task/t_GetStartedAccessExplorer.html>`_.

.. tip::
   | If the embedded data contains double quotation marks (") or backslashes (\\), an error occurs when notifying ServiceNow.
   | You can avoid the error by putting the following filter in the notification template.
   
   .. code-block:: none

      {
         "data_field": "{{ data_variable | replace('\\', '\\\\') | replace('"', '\\\"')}}"
      }

.. tip::
   | If the embedded data contains ASCII control codes (\\x01 to \\x1f) other than TAB (\\x09), LF (\\x0a), and CR (\\x0d), an error occurs in Exastro IT Automation. (The error is output to the log of the platform-job service.)
   | You can avoid the error by putting the following filter in the notification template.
   | The following is an example that converts \\x01 to an empty string. Convert other control codes that cause errors in the same way.

   .. code-block:: none

      {
         "data_field": "{{ data_variable | replace('\x01', '') }}"
      }

.. _notification_template_sample_servicenow_register:

Setting example for ServiceNow (record registration)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| The following shows a setting example of the notification template (common) that performs ServiceNow (record registration).

Setting example for registering a record in the ServiceNow incident table
"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""

| This shows an example in which, starting from the contents of the default template, the contents of TITLE are set in the short_description of ServiceNow, and the contents of the event RAW data and the agent are set in BODY as the description of ServiceNow.
| The contents of the event RAW data (raw_event_data) and the agent (exastro_agents) are set dynamically using the loop processing of the Jinja template.


- | Template example for 1. New event (on receipt): New(received).j2

.. code-block:: jinja

   [TITLE]
   Event Received. {% if exastro_edit_count == 1 %}Primary Event{% else %}Consolidated Event{% endif %} ({{ exastro_edit_count }})

   [BODY]
   {
       "short_description": "Event Received. {% if exastro_edit_count == 1 %}Primary Event{% else %}Consolidated Event{% endif %} ({{ exastro_edit_count }}) ",
       "description": "RAW Event Data: {% for key, value in raw_event_data | default({}) | items() %}\n  {{ key }}:{{ value }}{% if not loop.last %},{% endif %}{% endfor %},\n Agent: {% for key, value in exastro_agents | default({}) | items() %}\n  {{ key }}:{{ value }}{% if not loop.last %},{% endif %}{% endfor %}",
       "caller_id": "",
       "impact": "2",
       "urgency": "2",
       "category": "Software",
       "contact_type": "Phone",
       "state": "1",
       "subcategory": "Email",
       "priority": "3",
       "service": "Email Service"
   }


- | Notification example for 1. New event (on receipt)

.. figure:: /images/ja/oase/oase_management/snow_incident_sample_01_received.drawio.png
  :width: 800px
  :alt: New event (on receipt): ServiceNow (incident)


- | Template example for 2. New event (to be consolidated): New(consolidated).j2

.. code-block:: jinja

   [TITLE]
   Event Consolidated by Deduplication {% if exastro_dup_notification_queue | default('0') == '1' %} (ttl expired) {% endif %}

   [BODY]
   {
       "short_description": "Event Consolidated by Deduplication {% if exastro_dup_notification_queue | default('0') == '1' %}(ttl expired){% else %} {% endif %}",
       "description": "RAW Event Data: {% for key, value in raw_event_data | default({}) | items() %}\n  {{ key }}:{{ value }}{% if not loop.last %},{% endif %}{% endfor %},\n Agent: {% for key, value in exastro_agents | default({}) | items() %}\n  {{ key }}:{{ value }}{% if not loop.last %},{% endif %}{% endfor %}",
       "caller_id": "",
       "impact": "2",
       "urgency": "2",
       "category": "Software",
       "contact_type": "Phone",
       "state": "1",
       "subcategory": "Email",
       "priority": "3",
       "service": "Email Service"
   }

- | Notification example for 2. New event (to be consolidated)

.. figure:: /images/ja/oase/oase_management/snow_incident_sample_02_merged.drawio.png
  :width: 800px
  :alt: New event (to be consolidated): ServiceNow (incident)

.. tip:: | About TITLE
   | When ServiceNow (record registration) is selected as the notification method, what is written in TITLE is not used.

.. tip:: | About BODY

   | When ServiceNow (record registration) is selected as the notification method, what is written in BODY is used as the request body.

   | Therefore, BODY must be written in the format of the request body used when registering a record with the ServiceNow REST API.

   - The template example is only an example. Customize it as appropriate for your actual operation.

   - For the parameters to use, see the manuals and the REST API reference for the ServiceNow application you use.

     - See the `ServiceNow Table API manual <https://www.servicenow.com/docs/en-US/bundle/washingtondc-api-reference/page/integrate/inbound-rest/concept/c_TableAPI.html>`_.

     - REST API Explorer

       - `https://<instance-name>.service-now.com/$restapi.do`

       -  For how to use the REST API Explorer, see the `ServiceNow manual <https://www.servicenow.com/docs/en-US/bundle/washingtondc-api-reference/page/integrate/inbound-rest/task/t_GetStartedAccessExplorer.html>`_.

