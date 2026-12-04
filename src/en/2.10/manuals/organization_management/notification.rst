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

     .. figure:: /images/ja/manuals/platform/notification/新規通知先設定画面_共通_v2-8.png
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

     .. figure:: /images/ja/manuals/platform/notification/新規通知先設定画面_Mail_v2-8.png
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

     .. figure:: /images/ja/manuals/platform/notification/新規通知先設定画面_TeamsWF_v2-8.png 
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

     .. figure:: /images/ja/manuals/platform/notification/新規通知先設定画面_Webhook_v2-8.png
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

   - Screen when the notification method is ServiceNow (record registration)

     .. figure:: /images/ja/manuals/platform/notification/新規通知先設定画面_ServiceNow_v2-8.png
        :width: 600px
        :align: left

     .. list-table:: New notification destination registration - ServiceNow (record registration)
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

   .. tip:: | About notification templates
      | When using the ServiceNow (record registration) notification method, you must adjust the template format.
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

   .. figure:: /images/ja/manuals/platform/notification/通知先設定詳細画面_v2-8.png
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

   .. figure:: /images/ja/manuals/platform/notification/新規通知先設定画面_Mail_v2-8.png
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
