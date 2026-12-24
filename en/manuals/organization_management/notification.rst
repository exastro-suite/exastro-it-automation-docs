=======================
Notification Management
=======================

Introduction
============

| This document describes notification management in the Exastro system.

.. _notification_management:

Registering notification destination settings
=============================================

| In notification management, you can configure settings to receive notifications for each event used in IT Automation and OASE.

.. _notification_entry:

Procedure for registering notification destination settings
-----------------------------------------------------------

| Configure notification destination settings with the following procedure.

#. | Log in to the Exastro system as an Organization administrator.

#. | Click :menuselection:`Notification Management` from the menu.

   .. figure:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

   .. note:: | About the OASE feature
      | For details on the OASE feature, see :doc:`../oase/oase_common`.

#. | The :menuselection:`Notification Destination Workspace List` screen is displayed. Select the Workspace for which you want to configure notification destinations, or click :guilabel:`Notification destination settings`.

   .. figure:: /images/ja/manuals/platform/notification/通知先ワークスペース一覧画面.png
      :width: 600px
      :align: left

   .. note:: | Only Workspaces you have access permission for are displayed.


#. | The :menuselection:`Notification Destination Settings List` screen is displayed. Click :guilabel:`Create`.

   .. figure:: /images/ja/manuals/platform/notification/通知先設定一覧画面.png
      :width: 600px
      :align: left

#. | The :menuselection:`New Notification Destination Settings` screen is displayed. Enter the notification destination information and click :guilabel:`Register`.

   - New notification destination settings screen (common section, send settings)

     .. figure:: /images/ja/manuals/platform/notification/新規通知先設定画面_共通_v2-11.png
        :width: 600px
        :align: left

     .. list-table:: New notification destination registration - common section, send settings
        :widths: 30 70
        :header-rows: 1
        :align: left

        * - Item name
          - Description
        * - Notification destination ID
          - | Specify a unique ID to assign to the notification destination.
            | This ID is used for integration between systems.
            | An ID is automatically assigned as the initial value.
        * - Notification destination name
          - | Specify a name to assign to the notification destination.
        * - Notification method
          - | Specify the notification method.
            | The setting items below are displayed according to the selected notification method.
        * - Send settings
          - | Select whether to send notifications for each event type available in OASE.



   |

   - Screen when the notification method is Mail

     .. figure:: /images/ja/manuals/platform/notification/新規通知先設定画面_Mail_v2-11.png
        :width: 600px
        :align: left

     .. list-table:: New notification destination registration - Mail
        :widths: 20 80
        :header-rows: 1
        :align: left

        * - Item name
          - Description
        * - | Destination (to, cc, bcc)
          - | Specify the e-mail addresses to notify by Mail.

   |

   - Screen when the notification method is Teams (Workflows)

     .. figure:: /images/ja/manuals/platform/notification/新規通知先設定画面_TeamsWF_v2-11.png 
        :width: 600px
        :align: left

     .. list-table:: New notification destination registration - Teams (Workflows)
        :widths: 30 70
        :header-rows: 1
        :align: left

        * - Item name
          - Description
        * - Destination (URL)
          - | Specify the URL issued by "Post to a channel when a webhook request is received" in Teams Workflows.

   |

   - Screen when the notification method is Webhook

     .. figure:: /images/ja/manuals/platform/notification/新規通知先設定画面_Webhook_v2-11.png
        :width: 600px
        :align: left

     .. list-table:: New notification destination registration - Webhook
        :widths: 30 70
        :header-rows: 1
        :align: left

        * - Item name
          - Description
        * - Destination (URL)
          - | Specify the URL to which the webhook is sent.
        * - Destination (Header)
          - | Specify the HTTP headers used when sending the webhook, in JSON format.

   .. note::
      | You cannot specify a host that does not have a global IP address as the destination (URL).
      | To specify a host without a global IP address, the system administrator must add it to the allowed hosts for notification destinations in advance.
      | For details, see ":ref:`systemcommonsetting`".

   |

   - Screen when the notification method is ServiceNow

     .. figure:: /images/ja/manuals/platform/notification/新規通知先設定画面_ServiceNow_v2-11.png
        :width: 600px
        :align: left

     .. list-table:: New notification destination registration - ServiceNow
        :widths: 30 70
        :header-rows: 1
        :align: left

        * - Item name
          - Description
        * - Destination (ServiceNow API URL (for individual registration))
          - | Enter the URL of the ServiceNow Table API.
        * - Destination (ServiceNow user)
          - | Specify the user used when sending to ServiceNow.
        * - Destination (ServiceNow password)
          - | Specify the user password used when sending to ServiceNow.
        * - Destination (bulk registration)
          - | Select "Bulk registration" to register records in bulk using the Batch API.
        * - Destination (ServiceNow API URL (for bulk registration))
          - | Enter the URL of the ServiceNow Batch API.
        * - Destination (send interval (seconds))
          - | Specify the interval at which bulk registration is executed. The Batch API is called every specified number of seconds.
        * - Destination (maximum number of items sent at a time)
          - | Specify the maximum number of messages sent when executing bulk registration.

   |

   .. note:: | About notifications to ServiceNow (registration/update)
      | Notifications to ServiceNow support both registering a new record (POST) and updating an existing record (PATCH).
      | When a notification job is registered, if information that uniquely identifies the record to update (sys_id) has been passed along, the notification is sent as an update (PATCH); otherwise it is sent as a new registration (POST).
      | Example: when OASE opens an incident, takes remedial action on it, and then closes it, the incident is newly registered (POST) when it's opened, and if the same destination is used, the record opened earlier is updated (PATCH) when the action completes and the incident is closed.
      |
      | In the OASE rule settings, if the pre-notification and post-notification destinations are configured as the same ServiceNow destination, the sys_id of the record newly registered by the pre-notification is automatically carried over to the post-notification, and the post-notification is sent as an update (PATCH) to that record.
      | If the pre-notification and post-notification destinations differ, or if no pre-notification is sent, the sys_id is not carried over, and the post-notification is sent as a new registration (POST).
      | For the OASE rule settings (pre- and post-notification), see :doc:`../oase/oase`.
      | You can check the registration (POST) / update (PATCH) results of sent notifications from :ref:`notification_job_list`.

   |

   .. tip:: | About notification templates
      | When using the ServiceNow notification method, you must adjust the template format.
      | For notification templates, see :ref:`notification_template_common`.
      | For how to change settings and for configuration examples, see :ref:`notification_template_sample_servicenow_register`.

   | 
   | For the event types and timings that can be selected in the send settings, see :ref:`here<oase_event_category>`.

Checking notification destination settings in detail
----------------------------------------------------

| Check the details of notification destination settings with the following procedure.

#. | Log in to the Exastro system as an Organization administrator.

#. | Click :menuselection:`Notification Management` from the menu.

   .. figure:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | The :menuselection:`Notification Destination Workspace List` screen is displayed. Select the Workspace whose notification destination settings you want to check, or click :guilabel:`Notification destination settings`.

   .. figure:: /images/ja/manuals/platform/notification/通知先ワークスペース一覧画面.png
      :width: 600px
      :align: left

   .. tip:: | Only Workspaces you have access permission for are displayed.

#. | The :menuselection:`Notification Destination Settings List` screen is displayed. Click the notification destination setting you want to check.

   .. figure:: /images/ja/manuals/platform/notification/通知先設定一覧画面_edit_v2-8.png
      :width: 600px
      :align: left

#. | The :menuselection:`Notification Destination Settings Details` screen is displayed.
   | In addition to checking the details, you can edit, delete, and run a notification test.

   .. figure:: /images/ja/manuals/platform/notification/通知先設定詳細画面_v2-11.png
      :width: 600px
      :align: left

   .. tip::
      | About the notification test
      | To test a message notification using the contents of a registered notification destination setting, click the :guilabel:`Notification test` button to check the message notification.
      | After you click the :guilabel:`Notification test` button, a confirmation screen is displayed, and after you respond, the message is sent to the specified notification destination.
      | The title and body sent are "notification test".

   |


Editing notification destination settings
-----------------------------------------

| Edit notification destination settings with the following procedure.

#. | Log in to the Exastro system as an Organization administrator.
#. | Click :menuselection:`Notification Management` from the menu.

   .. figure:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | The :menuselection:`Notification Destination Workspace List` screen is displayed. Select the Workspace whose notification destination settings you want to edit, or click :guilabel:`Notification destination settings`.

   .. figure:: /images/ja/manuals/platform/notification/通知先ワークスペース一覧画面.png
      :width: 600px
      :align: left

   .. note:: | Only Workspaces you have access permission for are displayed.

#. | The :menuselection:`Notification Destination Settings List` screen is displayed. Click :guilabel:`Edit`.

   .. figure:: /images/ja/manuals/platform/notification/通知先設定一覧画面_edit_v2-8.png
      :width: 600px
      :align: left

#. | The :menuselection:`Edit Notification Destination Settings` screen is displayed. Edit the notification destination information and click :guilabel:`Register`.

   .. figure:: /images/ja/manuals/platform/notification/新規通知先設定画面_Mail_v2-11.png
      :width: 600px
      :align: left

   |
   
   .. list-table:: Editing notification destination settings
      :widths: 30 70
      :header-rows: 1
      :align: left

      * - Item name
        - Description
      * - | Notification destination ID
        - | The notification destination ID cannot be changed.
      * - | Notification destination name
        - | Specify a name to assign to the notification destination.
      * - | Notification method
        - | Specify the notification method.
      * - | Destination
        - | The settings differ depending on the specified notification method.
          | For details, see :ref:`notification_entry`.

   |

Deleting notification destination settings
------------------------------------------

#. | Log in to the Exastro system as an Organization administrator.
#. | Click :menuselection:`Notification Management` from the menu.

   .. figure:: /images/ja/manuals/platform/platform_menu.png
      :width: 200px
      :align: left

#. | The :menuselection:`Notification Destination Workspace List` screen is displayed. Select the Workspace whose notification destination settings you want to delete, or click :guilabel:`Notification destination settings`.

   .. figure:: /images/ja/manuals/platform/notification/通知先ワークスペース一覧画面.png
      :width: 600px
      :align: left

   .. note:: | Only Workspaces you have access permission for are displayed.

#. | The :menuselection:`Notification Destination Settings List` screen is displayed. Click :guilabel:`Delete`.

   .. figure:: /images/ja/manuals/platform/notification/通知先設定一覧画面_delete_v2-8.png
      :width: 600px
      :align: left

#. | A confirmation message is displayed. Enter :kbd:`Workspace ID/Notification destination ID` and click :guilabel:`Yes, delete`.

   .. figure:: /images/ja/manuals/platform/notification/通知先設定削除実行確認画面.png
      :width: 600px
      :align: left

   .. tip::
      | A notification destination setting that has been deleted cannot be restored.

.. _notification_job_list:

Checking notification jobs
===========================

| Notifications sent based on the notification management settings (including ServiceNow incident registration/update) are recorded as "notification jobs", and you can check their send results on the list and detail screens.

Checking the notification job list
-------------------------------------

| Check the notification job list with the following procedure.

#. | Log in to the Exastro system as an Organization administrator.

#. | Click :menuselection:`Job Management --> Notification Job List` from the menu.

#. | The :menuselection:`Notification Job Target Workspace List` screen is displayed. Select the Workspace you want to check, or click :guilabel:`Notification Job List`.

   .. figure:: /images/ja/manuals/platform/notification/通知ジョブ対象ワークスペース一覧画面_v2-11.png
      :width: 600px
      :align: left

   .. tip:: | Only Workspaces you have access permission for are displayed.

#. | The :menuselection:`Notification Job List` screen is displayed.

   .. figure:: /images/ja/manuals/platform/notification/通知ジョブ一覧画面_v2-11.png
      :width: 900px
      :align: left

   | On the list screen, you can filter and sort (ascending/descending) using the following search conditions.

   .. list-table:: Notification job list - search conditions
      :widths: 30 70
      :header-rows: 1
      :align: left

      * - Item name
        - Description
      * - Notification ID
        - Filters by specifying the notification job ID (exact match).
      * - Status
        - | Filters by selecting the notification send result status (Unsent / Successful / Failed / AbortedExpired) from a drop-down list.
      * - Notification method
        - | Filters by selecting Mail / Teams (Workflows) / Teams / Webhook / ServiceNow from a drop-down list.
      * - Destination name
        - Filters by specifying the notification destination name (partial match).
      * - Registration date/time (From/To)
        - Filters by the range of the date/time the notification job was registered.
      * - Send date/time (From/To)
        - Filters by the range of the date/time the notification was sent (successfully). Unsent or failed notification jobs are not included.
      * - HTTP response code
        - Filters by specifying the HTTP response code returned by the destination.
      * - Retry count
        - Filters by specifying the number of times the notification was retried.

   | If you specify multiple conditions, notification jobs are filtered by all of them (AND condition).

   | The list screen displays the following items.

   .. list-table:: Notification job list - displayed items
      :widths: 30 70
      :header-rows: 1
      :align: left

      * - Item name
        - Description
      * - Notification ID
        - Displays the ID that uniquely identifies the notification job.
      * - Destination name
        - Displays the notification destination name of the recipient.
      * - Notification method
        - Displays one of Mail / Teams (Workflows) / Teams / Webhook / ServiceNow.
      * - Status
        - | Displays the notification send result status.
          | Unsent: not yet sent, Successful: sent successfully, Failed: send failed, AbortedExpired: processing was cancelled due to expiration (when the send queue could not be processed within a certain amount of time).
      * - Registration date/time
        - Displays the date/time the notification job was registered.
      * - Send date/time
        - Displays the date/time the notification was sent (successfully).
      * - HTTP response
        - Displays the HTTP response code returned by the destination.
      * - ServiceNow send method
        - | Displayed only when the notification method is ServiceNow.
          | Displays whether the notification was sent as a new registration (POST) or an update (PATCH).
      * - Retry count
        - Displays the number of times the notification was retried.

   | You can also export the contents of the list in CSV format.

Checking notification job details
-------------------------------------

| Check notification job details with the following procedure.

#. | Following the procedure in :ref:`notification_job_list`, display the :menuselection:`Notification Job List` screen.

#. | Click the notification job whose details you want to check.

#. | The :menuselection:`Notification Job Details` screen is displayed.

   .. figure:: /images/ja/manuals/platform/notification/通知ジョブ詳細画面_v2-11.png
      :width: 900px
      :align: left

   | The detail screen lets you check the following items.

   .. list-table:: Notification job details - displayed items
      :widths: 30 70
      :header-rows: 1
      :align: left

      * - Item name
        - Description
      * - Notification ID
        - Displays the ID that uniquely identifies the notification job.
      * - Destination ID
        - Displays the notification destination ID of the recipient.
      * - Destination name
        - Displays the notification destination name of the recipient.
      * - Notification method
        - Displays one of Mail / Teams (Workflows) / Teams / Webhook / ServiceNow.
      * - Func ID
        - Displays the ID of the feature that triggered the notification.
      * - Status
        - | Displays the notification send result status.
          | Unsent: not yet sent, Successful: sent successfully, Failed: send failed, AbortedExpired: processing was cancelled due to expiration (when the send queue could not be processed within a certain amount of time).
      * - Send date/time
        - Displays the date/time the notification was sent (successfully).
      * - ServiceNow send method
        - | Displayed only when the notification method is ServiceNow.
          | Displays whether the notification was sent as a new registration (POST) or an update (PATCH).
      * - Func information
        - Displays additional information passed from the source of the notification.
      * - Notification message content
        - Displays the title and body content of the sent notification.
      * - HTTP response code
        - Displays the HTTP response code returned by the destination.
      * - HTTP response body
        - Displays the content of the HTTP response body returned by the destination.
      * - Retry enabled
        - Displays whether retry is enabled for send failures.
      * - Retry count
        - Displays the number of times the notification was actually retried.
      * - Retry limit
        - Displays the maximum number of retries for sending.
      * - Registration date/time
        - Displays the date/time the notification job was registered.
      * - Update date/time
        - Displays the date/time the notification job was last updated.
