=========
Conductor
=========

Introduction
============

This document describes the functions of Conductor in Exastro IT Automation and how to operate it.

Overview of Conductor
=====================

| This chapter describes the functions and operating procedures of Conductor.
| Conductor provides the following functions, which are commonly required when working with Exastro IT Automation.

Conductor Menus and Screen Layout
=================================

| This chapter describes the menus and screen layout of Conductor.


Conductor Menu List
-------------------

| The menus of the :menuselection:`Conductor menu group` are shown below.

.. table:: Exastro IT Automation Conductor menu list
   :align: left

   +--------+----------------+-----------------------------------------------+--------------------------------------------------------------------------------------------------------------+
   | **No** | **Menu group** | **Menu**                                      | **Description**                                                                                              |
   +========+================+===============================================+==============================================================================================================+
   | 1      | Conductor      | Conductor Interface Information               | Maintain (view/update) the Conductor interface information.                                                  |
   |        |                |                                               |                                                                                                              |
   |        |                |                                               | This menu must always contain exactly one record.                                                            |
   +--------+                +-----------------------------------------------+--------------------------------------------------------------------------------------------------------------+
   | 2      |                | Conductor notice definition                   | Maintain (view/register/update) the definitions related to the notifications executed during Conductor work. |
   +--------+                +-----------------------------------------------+--------------------------------------------------------------------------------------------------------------+
   | 3      |                | Conductor class list                          | Maintain (view/discard) Conductors.                                                                          |
   |        |                |                                               |                                                                                                              |
   |        |                |                                               | Click :guilabel:`Details` to go to the Conductor class edit/execute menu.                                    |
   +--------+                +-----------------------------------------------+--------------------------------------------------------------------------------------------------------------+
   | 4      |                | Conductor class edit/execute                  | Edit and execute work with a Conductor.                                                                      |
   +--------+                +-----------------------------------------------+--------------------------------------------------------------------------------------------------------------+
   | 5      |                | Conductor history                             | View the Conductor class list (execution history).                                                           |
   |        |                |                                               |                                                                                                              |
   |        |                |                                               | Click :guilabel:`Details` to go to Conductor confirmation.                                                   |
   +--------+                +-----------------------------------------------+--------------------------------------------------------------------------------------------------------------+
   | 6      |                | Conductor confirmation                        | Check the execution results of Conductor work.                                                               |
   +--------+                +-----------------------------------------------+--------------------------------------------------------------------------------------------------------------+
   | 7      |                | Conductor regularly execution                 | Maintain (view/register/update) Conductor work that is executed regularly according to a schedule.           |
   |        |                |                                               |                                                                                                              |
   |        |                |                                               | Click :guilabel:`Work history` to go to the Conductor history.                                               |
   +--------+----------------+-----------------------------------------------+--------------------------------------------------------------------------------------------------------------+

Conductor Usage Procedure
=========================

Work Flow
---------

| The standard work flow in ITA Conductor is as follows.

#. | Register/check device information (Ansible Common)
#. | Register/check operations (Basic Console)
#. | Register Movements from each ITA driver
#. | Check Movements (Basic Console)
#. | Register the Conductor interface information
#. | Register a Conductor
#. | Check the Conductor
#. | Execute the Conductor
#. | Check the Conductor execution results
#. | Check the Conductor execution history

- | For how to register "Device information", see "Ansible Common :ref:`ansible_common_device_list` ".
- | For how to register "Operations", see "Basic Console - :ref:`basic_console_operation` ".
- | For how to register Movements, see the usage manual of each driver.
- | A directory path shared by the Movements can be used when a Conductor is executed.
  | When information needs to be passed between Movements, it can be handed over by using the shared directory path.
  | The sharing target is the "Ansible driver".
  | For details about the "Ansible driver", see ":doc:`../ansible-driver/index`".

  .. | The sharing targets are the "Ansible driver" and the "Terraform driver".
  .. | For details about the "Ansible driver", see the separate "Usage Manual: Ansible-driver".
  .. | For details about the "Terraform driver", see the separate "Usage Manual: Terraform-driver".

- | Each work flow executed by a "Conductor call" has its own shared directory path.
  | (Movements that span work flows are not subject to sharing.)


Functions and Operating Procedures
==================================

Conductor Interface Information
-------------------------------

1. In the :menuselection:`"Conductor Interface Information" menu`, you set the refresh interval of the :menuselection:`"Conductor confirmation" menu`.

   .. figure:: /images/ja/conductor/conductor_interface/conductor_interface.png
      :width: 800px
      :alt: Conductor interface information

      Conductor interface information

2. The details of the :menuselection:`"Conductor Interface Information" menu --> "List" submenu` are as follows.

   .. table:: "List" submenu
      :widths: 10 30 8 8 8
      :align: left

      +----------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------+----------+--------------+----------------------------------+
      | Item                                         | Description                                                                                                                           | Required | Input format | Constraints                      |
      +==============================================+=======================================================================================================================================+==========+==============+==================================+
      | Conductor interface ID                       | Automatically numbered by the system, so it cannot be edited.                                                                         |          | Auto-filled  |                                  |
      +----------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------+----------+--------------+----------------------------------+
      | Status monitoring interval (in milliseconds) | Enter the interval at which the display of "Conductor work execution" is refreshed. Normally, about 1000 milliseconds is recommended. | ○        | Manual input | Minimum value: 1000 milliseconds |
      +----------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------+----------+--------------+----------------------------------+
      | Remarks                                      | Free-text field.                                                                                                                      | \-       | Manual input | \-                               |
      +----------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------+----------+--------------+----------------------------------+

.. _conductor_notice:


Conductor notice definition
---------------------------------------------

1. In the :menuselection:`"Conductor notice definition"` menu, you can set the definitions related to the notifications executed during Conductor work.

   .. figure:: /images/ja/conductor/conductor_notice/conductor_notice.png
      :width: 800px
      :alt: Conductor notice definition

      Conductor notice definition

2. The details of the :menuselection:`"Conductor notice definition" menu --> "List" submenu` are as follows.

   .. list-table:: "List" submenu
      :header-rows: 1
      :align: left

      * - Item
        - Description
        - Required
        - Input format
      * - Conductor notice ID
        - Automatically numbered by the system, so it cannot be edited.
        -
        - Auto-filled
      * - Notification name
        - Enter the notification name.
        - ○
        - Manual input
      * - Notice URL
        - Enter the URL of the notification destination.
        - ○
        - Manual input
      * - Header
        - Enter the HTTP header fields in JSON format.
        - ○
        - Manual input
      * - Message
        - Enter the message content in accordance with the specifications of the notification destination service.
        - ○
        - Manual input
      * - PROXY URL
        - If a PROXY setting is required, enter the URL.
        - ○
        - Manual input
      * - PROXY PORT
        - If a PROXY setting is required, enter the PORT.
        - ○
        - Manual input
      * - Work confirmation URL
        - Enter the FQDN used in the reserved variable for the work confirmation URL.
        - ○
        - Manual input
      * - Suppress Start
        - Enter this if you want to suppress notifications.
        - ○
        - Manual input
      * - Suppress End
        - Enter this if you want to suppress notifications.
        - ○
        - Manual input
      * - Remarks
        - Free-text field.
        - \-
        - Manual input

   Note: For the ITA-specific variables that can be used in the message, see the following table.

   .. list-table:: Conductor notice definition: ITA-specific variables
      :header-rows: 1
      :align: left

      * - ITA-specific variable
        - Variable content
      * - __CONDUCTOR_INSTANCE_ID__
        - Conductor instance ID
      * - __CONDUCTOR_NAME__
        - Conductor instance name
      * - __STATUS_ID__
        - Status ID
      * - __OPERATION_ID__
        - Operation ID
      * - __OPERATION_NAME__
        - Operation name at execution
      * - __EXECUTION_USER__
        - Work execution user
      * - __PARENT_CONDUCTOR_INSTANCE_ID__
        - Parent Conductor instance ID
      * - __PARENT_CONDUCTOR_NAME__
        - Parent Conductor name
      * - __TOP_CONDUCTOR_INSTANCE_ID__
        - Top-level Conductor instance ID
      * - __TOP_CONDUCTOR_NAME__
        - Top-level Conductor name
      * - __ABORT_EXECUTE_FLAG__
        - Emergency stop flag
      * - __REGISTER_TIME__
        - Register time
      * - __TIME_BOOK__
        - Time book
      * - __TIME_START__
        - Start date and time
      * - __TIME_END__
        - End date and time
      * - __NOTICE_NAME__
        - Notification log
      * - __NOTE__
        - Remarks
      * - __JUMP_URL__
        - URL of the Conductor confirmation screen (uses the work confirmation URL)

   | Note: The status names corresponding to the status IDs are as follows.

   .. list-table:: Status list
      :header-rows: 1
      :align: left

      * - Status ID
        - Status name
      * - 3
        - Running
      * - 4
        - Running (delayed)
      * - 5
        - Paused
      * - 6
        - Completed
      * - 7
        - Failed
      * - 8
        - Completed with warnings
      * - 9
        - Emergency stop
      * - 10
        - Reservation canceled
      * - 11
        - Unexpected error

   | Note: The work confirmation URL is output in the following form, using the value entered in "Work confirmation URL (FQDN)".

    Example: If the value of the work confirmation URL (FQDN) is "http://localhost:38000"
    http://localhost:38000/org002/workspaces/workspace1/ita/?menu=conductor_confirmation&conductor_instance_id=X

.. _conductor_list:


Conductor class list
--------------------

#. | In the :menuselection:`"Conductor class list"` menu, you can view and discard registered Conductors.

   | Click :guilabel:`Details` in the :menuselection:`"List" submenu` to go to the :ref:`conductor_editandexcute` screen.

.. figure:: /images/ja/conductor/conductor_class_list/conductor-list.gif
   :width: 800px
   :alt: "Conductor class list" menu

   "Conductor class list" menu

.. _conductor_editandexcute:


Conductor class edit/execute
----------------------------

.. table:: Mode list
   :widths: 15,30
   :align: left

   +-------------+----------------------------------------------------------------------------------------------+
   | **Mode**    | **Description**                                                                              |
   +=============+==============================================================================================+
   | Edit mode   | - | A mode in which a new Conductor can be created                                           |
   |             |                                                                                              |
   |             | - | The default mode of the "Conductor class edit/execute" menu                              |
   |             |                                                                                              |
   |             | - | From edit mode, click :guilabel:`Select` and select any Conductor to switch to view mode |
   +-------------+----------------------------------------------------------------------------------------------+
   | View mode   | - | A mode in which a Conductor can only be viewed                                           |
   |             |                                                                                              |
   |             | - | The mode after navigating from :guilabel:`Details` in the "Conductor class list" menu    |
   |             |                                                                                              |
   |             | - | From view mode, click :guilabel:`Edit` to switch to update mode                          |
   +-------------+----------------------------------------------------------------------------------------------+
   | Update mode | - | A mode in which an existing Conductor can be edited                                      |
   |             |                                                                                              |
   |             | - | From update mode, click :guilabel:`Update` to switch to view mode                        |
   +-------------+----------------------------------------------------------------------------------------------+


| Note: For the operations available in each mode, see ":ref:`conductor_editandexcute_list`".


About "Edit" Mode
~~~~~~~~~~~~~~~~~

* | Register the Conductor name and the parts that make up the work flow (hereinafter, "Nodes").
* | The content displayed at the upper right of the screen (detailed information) changes depending on the selected Node.

.. figure:: /images/ja/conductor/condudtor_edit_and_excute/conductor_edit_mode.png
   :width: 800px
   :alt: Conductor class edit/execute menu screen (edit mode)

   Conductor class edit/execute menu screen (edit mode)


.. _node_list:

Node List
^^^^^^^^^

* | The available Nodes are displayed in the area at the lower right of the screen.
* | It consists of the following tabs.

  * | Movement tab

    * | List of registered Movement names

  * | Function tab

    * | Conductor end
    * | Conductor pause
    * | Conductor call
    * | Conditional branch
    * | Parallel branch
    * | Parallel merge
    * | Status File branch

* | The behavior of each Node is as follows.

.. table:: Behavior of each Node
   :widths: 10 10 30
   :align: left

   +-----------+--------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | **Image** | **Name**           | **Description**                                                                                                                                                         |
   +===========+====================+=========================================================================================================================================================================+
   | |image1|  | Conductor start    | Starts the Conductor.                                                                                                                                                   |
   +-----------+--------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | |image2|  | Conductor end      | Ends the Conductor.                                                                                                                                                     |
   |           |                    |                                                                                                                                                                         |
   |           |                    | Note: If there are multiple Conductor end nodes, the Conductor waits for all of them to finish.                                                                         |
   +-----------+--------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | |image3|  | Conductor pause    | Pauses the work flow.                                                                                                                                                   |
   |           |                    |                                                                                                                                                                         |
   |           |                    | When the pause is released, processing proceeds to the next step.                                                                                                       |
   +-----------+--------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | |image4|  | Conductor call     | Calls and executes another registered Conductor.                                                                                                                        |
   |           |                    |                                                                                                                                                                         |
   |           |                    | Note: If the called Conductor ends with a warning, subsequent processing is executed in the same way as for a normal end, and the status of the caller is not affected. |
   +-----------+--------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | |image6|  | Conditional branch | Branches subsequent processing according to the result of the connected "Movement" or "Conductor call".                                                                 |
   |           |                    |                                                                                                                                                                         |
   |           |                    | The statuses that can be specified are as follows.                                                                                                                      |
   |           |                    |                                                                                                                                                                         |
   |           |                    | - Completed                                                                                                                                                             |
   |           |                    |                                                                                                                                                                         |
   |           |                    | - Failed                                                                                                                                                                |
   |           |                    |                                                                                                                                                                         |
   |           |                    | - Emergency stop                                                                                                                                                        |
   |           |                    |                                                                                                                                                                         |
   |           |                    | - Preparation error                                                                                                                                                     |
   |           |                    |                                                                                                                                                                         |
   |           |                    | - Unexpected error                                                                                                                                                      |
   |           |                    |                                                                                                                                                                         |
   |           |                    | - Skip completed                                                                                                                                                        |
   |           |                    |                                                                                                                                                                         |
   |           |                    | - Completed with warnings                                                                                                                                               |
   +-----------+--------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | |image7|  | Parallel branch    | Executes "Movements" and "Conductor calls" in parallel.                                                                                                                 |
   |           |                    |                                                                                                                                                                         |
   |           |                    | Note: The number of parallel executions possible depends on the ITA configuration and server specifications.                                                            |
   +-----------+--------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | |image8|  | Parallel merge     | After the processing of all connected nodes is completed, executes the next processing.                                                                                 |
   +-----------+--------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | |image9|  | Status file branch | Branches subsequent processing according to the contents of the status file in the work result directory of the connected "Movement".                                   |
   +-----------+--------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | |image10| | Various Movements  | Executes a Movement.                                                                                                                                                    |
   +-----------+--------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+



.. |image1| image:: /images/ja/conductor/condudtor_edit_and_excute/conductor_start.png
   :width: 1.1811in
   :height: 0.4086in
.. |image2| image:: /images/ja/conductor/condudtor_edit_and_excute/conductor_end.png
   :width: 1.1811in
   :height: 0.4086in
.. |image3| image:: /images/ja/conductor/condudtor_edit_and_excute/conductor_pause.png
   :width: 1.1811in
   :height: 0.31287in
.. |image4| image:: /images/ja/conductor/condudtor_edit_and_excute/node_conductor_call.png
   :width: 1.22047in
   :height: 0.34259in
.. |image6| image:: /images/ja/conductor/condudtor_edit_and_excute/conductor_branch.png
   :width: 1.1811in
   :height: 0.67068in
.. |image7| image:: /images/ja/conductor/condudtor_edit_and_excute/parallel_branch.png
   :width: 1.1811in
   :height: 0.9765in
.. |image8| image:: /images/ja/conductor/condudtor_edit_and_excute/parallel_merge.png
   :width: 1.1811in
   :height: 0.67667in
.. |image9| image:: /images/ja/conductor/condudtor_edit_and_excute/status_file_branch.png
   :width: 1.12963in
   :height: 0.59834in
.. |image10| image:: /images/ja/conductor/condudtor_edit_and_excute/node_movement_alr.png
   :width: 1.1811in
   :height: 1.49864in


* | The constraints on Nodes are as follows.

  * | To register or update, the IN/OUT of all Nodes must be connected.

  .. figure:: /images/ja/conductor/condudtor_edit_and_excute/Node制約事項正常例Parallel_branch.png
      :width: 600px
      :alt: Node constraints (valid example: Parallel branch)

      Node constraints (valid example: Parallel branch)

  * | To use Parallel merge, Parallel branch must be used.

  .. figure:: /images/ja/conductor/condudtor_edit_and_excute/Node制約事項NG例Parallel_branch.png
     :width: 600px
     :alt: Node constraints (invalid example: Parallel branch)

     Node constraints (invalid example: Parallel branch)

  * | A flow branched by Conditional branch cannot be merged by Parallel merge.

  .. figure:: /images/ja/conductor/condudtor_edit_and_excute/Node制約事項NG例Conditional_branch.png
     :width: 600px
     :alt: Node constraints (invalid example: Conditional branch)

     Node constraints (invalid example: Conditional branch)

  * | Nodes of the same type cannot be connected consecutively for Parallel branch, Conditional branch, Parallel merge, and Conductor pause.

  .. figure:: /images/ja/conductor/condudtor_edit_and_excute/Node制約事項NG例連続使用.png
     :width: 600px
     :alt: Node constraints (invalid example: consecutive use)

     Node constraints (invalid example: consecutive use)

  * | A Conductor that is being updated cannot be specified in a Conductor call and updated.

  * | You can add each Node by dragging and dropping it from the Node list.

  * | When a Node is selected, you can write notes about the processing or comments in the "Remarks" field displayed at the upper right of the screen (detailed information).

  * | The description in the "Remarks" field does not affect processing execution. It is a memo field that can be referenced only on the web.

  * | After setting the Nodes, click :guilabel:`+ Register` to register the Conductor.

Detailed Information of Each Node
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* | The detailed information of the selected Node is displayed in the area at the upper right of the screen.
* | The tab name changes depending on the selected Node.


  #. | When no Node is selected (Conductor tab)

     * | Displayed when no Node is selected.

     * | The items in the tab are as follows.

     * | Click the :guilabel:`Notice info` button to display the "Notice info" pop-up.

     .. figure:: /images/ja/conductor/condudtor_edit_and_excute/conductor_notice_popup.png
        :width: 600px
        :alt: Conductor Notice info pop-up

        Conductor Notice info pop-up

     .. list-table:: "Conductor" tab
        :widths: 8 25 5 5 5
        :header-rows: 1
        :align: left

        * - **Item**
          - **Description**
          - **Required**
          - **Input format**
          - **Constraints**
        * - ID
          - A unique ID corresponding to the Conductor is entered automatically.
          - \-
          - Auto-filled
          - \-
        * - Name
          - Enter any Conductor name.
          - ○
          - Manual input
          - \-
        * - Update date and time
          - The date and time when the selected Conductor was updated is entered automatically.
          - \-
          - Auto-filled
          - \-
        * - Notification
          - | Select the notifications to execute.
            | You can select multiple notifications to execute for each status.
            | The notifications that can be selected are those registered in ":ref:`conductor_notice`".
          - \-
          - Check box
          - \-
        * - Common Movement display settings
          - Select the settings related to the display of Movement nodes (node width and display format of the Movement name).
          - \-
          - List selection
          - \-
        * - Remarks
          - Enter a description or comment for the Conductor.
          - \-
          - Manual input
          - \-

  #. | When a Movement is selected

     * |  Displayed when a Node in the "Movement" tab of ":ref:`node_list`" is selected.
     * | The tab name shows the orchestrator name of the selected Movement (example: Ansible Legacy Role).

     .. (Orchestrator names: Ansible Legacy, Ansible Pioneer, Ansible Legacy Role, Terraform)

     * | The items in the tab are as follows.

     .. list-table:: Orchestrator name (Ansible Legacy Role) tab
        :widths: 10 30 5 5 5
        :header-rows: 1
        :align: left

        * - **Item**
          - **Description**
          - **Required**
          - **Input format**
          - **Constraints**
        * - Movement ID
          - The ID of the selected Movement is displayed.
          - \-
          - Auto-filled
          - \-
        * - Name
          - The name of the selected Movement is displayed.
          - \-
          - Auto-filled
          - \-
        * - Skip
          - Check this to skip the target work. This parameter can be changed in the "Conductor Work Execution" menu.
          - \-
          - Manual input
          - \-
        * - Individual operation
          - | You can select any value from the list displayed by clicking :guilabel:`Select operation`.
            | The name of the selected operation is displayed.
          - \-
          - Select
          - \-
        * - Remarks
          - You can enter a description or comment for the Node.
          - \-
          - Manual input
          - \-


  #. "Remarks" field when each Node is selected

     * | Displayed when each Node in the "Movement" tab and the "Function" tab of ":ref:`node_list`" is selected.
     * | The items in the tab are as follows.

     .. list-table:: Tab when each Node is selected
        :widths: 10 30 5 5 5
        :header-rows: 1
        :align: left

        * - **Item**
          - **Description**
          - **Required**
          - **Input format**
          - **Constraints**
        * - Remarks
          - You can enter a description or comment for the Node.
          - \-
          - Manual input
          - \-


  #. When Conductor call is selected

     * | Displayed when "Conductor call" in the "Function" tab of ":ref:`node_list`" is selected.
     * | The items in the tab are as follows.

     .. list-table:: "Conductor call" tab
        :widths: 10 30 5 5 5
        :header-rows: 1
        :align: left

        * - **Item**
          - **Description**
          - **Required**
          - **Input format**
          - **Constraints**
        * - Skip
          - | Check this to skip the target work.
            | This parameter can be changed on the Conductor work execution screen.
          - \-
          - Radio button
          - \-
        * - Called Conductor
          - | You can select a Conductor from the list displayed by clicking :guilabel:`Select Conductor`.
            | The name of the specified Conductor is displayed.
          - \-
          - Select
          - \-
        * - Individual operation
          - | You can select any operation from the list displayed by clicking :guilabel:`Select operation`.
            | The name of the specified operation is displayed.
          - \-
          - Select
          - \-

  #. When Conditional branch is selected

     * | Displayed when "Conditional branch" in the "Function" tab of ":ref:`node_list`" is selected.
     * | The items in the tab are as follows.


     .. table:: "Conditional branch" tab
        :align: left

        +-----------------------------+----------------------------------------------------------------------------------------------------------------------+--------------+------------------+-----------------+
        | **Item**                    | **Description**                                                                                                      | **Required** | **Input format** | **Constraints** |
        +=============================+======================================================================================================================+==============+==================+=================+
        | Conditional branch settings | Sets the number of branches.                                                                                         |  \-          |  Select          |  \-             |
        |                             | Click :guilabel:`Add branch` / :guilabel:`Delete branch` to increase or decrease the branches.                       |              |                  |                 |
        |                             | Up to 6 cases can be added.                                                                                          |              |                  |                 |
        +-----------------------------+----------------------------------------------------------------------------------------------------------------------+--------------+------------------+-----------------+
        | case                        | Sets conditional branching according to the execution result of a Movement or Conductor call.                        |  \-          |  Select          |  \-             |
        |                             |                                                                                                                      |              |                  |                 |
        |                             | You can change the settings by drag and drop.                                                                        |              |                  |                 |
        |                             |                                                                                                                      |              |                  |                 |
        |                             | The defaults are as follows.                                                                                         |              |                  |                 |
        |                             |                                                                                                                      |              |                  |                 |
        |                             | +-----------+------------------------------------------------------------------------------------------------------+ |              |                  |                 |
        |                             | | **case1** | Completed                                                                                            | |              |                  |                 |
        |                             | +-----------+------------------------------------------------------------------------------------------------------+ |              |                  |                 |
        |                             | | **Other** | Failed, Emergency stop, Preparation error, Unexpected error, Skip completed, Completed with warnings | |              |                  |                 |
        |                             | +-----------+------------------------------------------------------------------------------------------------------+ |              |                  |                 |
        +-----------------------------+----------------------------------------------------------------------------------------------------------------------+--------------+------------------+-----------------+


  #. When Parallel branch is selected

     * | Displayed when "Parallelbranch" in the "Function" tab of ":ref:`node_list`" is selected.
     * | The items in the tab are as follows.

     .. list-table:: "Parallel branch" tab
        :widths: 10 30 5 5 5
        :header-rows: 1
        :align: left

        * - **Item**
          - **Description**
          - **Required**
          - **Input format**
          - **Constraints**
        * - Parallel branch settings
          - | Sets the number of branches. Click :guilabel:`Add branch` / :guilabel:`Delete branch` to increase or decrease the branches.
            | The default number of branches is 2. A value of 2 or less cannot be set.
          - \-
          - Select
          - \-


  #. When Parallel Merge is selected

     * | Displayed when "Parallel merge" in the "Function" tab of ":ref:`node_list`" is selected.
     * | The items in the tab are as follows.

     .. list-table:: "Parallel Merge" tab
        :widths: 10 30 5 5 5
        :header-rows: 1
        :align: left

        * - **Item**
          - **Description**
          - **Required**
          - **Input format**
          - **Constraints**
        * - case
          - | Sets the number of branches. Click :guilabel:`Add merge` / :guilabel:`Delete merge` to increase or decrease the branches.
            | The default number of branches is 2. A value of 2 or less cannot be set.
          - \-
          - Select
          - \-


  #. When Conductor end is selected

     * | Displayed when "Conductor end" in the "Function" tab of ":ref:`node_list`" is selected.
     * | The items in the tab are as follows.

     .. list-table:: "End" tab
        :widths: 10 30 5 5 5
        :header-rows: 1
        :align: left

        * - **Item**
          - **Description**
          - **Required**
          - **Input format**
          - **Constraints**
        * - End status
          - | When processing reaches End, the selected status is reflected in the status of the Conductor.
            | - Normal (default value)
            | - Warning
            | - Error
            |
            | When processing reaches multiple End nodes, the priority of the reflected status is as follows.
            |  Priority: Normal < Warning < Error
          - \-
          - Select
          - \-

  #. When Status file branch is selected (Status file branch tab)

     * | Displayed when "Status file branch" in the "Function" tab of ":ref:`node_list`" is selected.
     * | The items in the tab are as follows.

     .. list-table:: "Status file branch" tab
        :widths: 10 30 5 5 5
        :header-rows: 1
        :align: left

        * - **Item**
          - **Description**
          - **Required**
          - **Input format**
          - **Constraints**
        * - Status file branch settings
          - | Sets conditional branching based on the status file of the Movement.
            |  Click :guilabel:`Add condition`  /  :guilabel:`Delete condition` to increase or decrease the branches.
            | The default branches are "if" and "else".
          - \-
          - Select
          - \-
        * - Remarks
          - You can enter a description or comment for the Node.
          - \-
          - Manual input
          - \-

     .. note:: | **About the status file that is referenced**

      * | The status file that is referenced is "MOVEMENT_STATUS_FILE" under the work result directory of each Movement.
      * | If the status file does not exist, the "else" processing is performed.
      * | If the content of the status file spans multiple lines (including line feed codes), the value excluding everything after the line feed code is evaluated.

      | Example: Content of a status file that includes line feeds

      .. code-block::

         1

         23

         4

      | The content of the status file is evaluated as "1".

      .. list-table:: Status file: ITA-specific variable
         :widths: 15 25 5
         :header-rows: 1
         :align: left

         * - **ITA-specific variable**
           - **Variable content**
           - **Constraints**
         * - __movement_status_filepath__
           - Path of "MOVEMENT_STATUS_FILE" under the work result directory
           - Note

      .. | Note: Supported in ":ref:`ansible_legacyrole_work_flow`".

  #. "Node" tab

     *  Displayed when multiple Nodes in the "Movement" tab and the "Function" tab of ":ref:`node_list`" are selected.
     * You can align Nodes within the grid.
     * To select multiple Nodes, you can use range selection by drag and drop, or click while holding the "shift" key.
     * The items in the tab are as follows.

     .. figure:: /images/ja/conductor/condudtor_edit_and_excute/conductor_align_nodes.gif
        :width: 800px
        :alt: Aligning Nodes

        Aligning Nodes

     .. list-table:: "Node" tab
        :widths: 10 30 5 5 5
        :header-rows: 1
        :align: left

        * - **Item**
          - **Description**
          - **Required**
          - **Input format**
          - **Constraints**
        * - |image11|
          - Aligns the multiple selected Nodes to the left.
          - \-
          - Select
          - \-
        * - |image12|
          - Aligns the multiple selected Nodes to the horizontal center.
          - \-
          - Select
          - \-
        * - |image13|
          - Aligns the multiple selected Nodes to the right.
          - \-
          - Select
          - \-
        * - |image14|
          - Aligns the multiple selected Nodes to the top.
          - \-
          - Select
          - \-
        * - |image15|
          - Aligns the multiple selected Nodes to the vertical center.
          - \-
          - Select
          - \-
        * - |image16|
          - Aligns the multiple selected Nodes to the bottom.
          - \-
          - Select
          - \-
        * - |image17|
          - Distributes the multiple selected Nodes at equal horizontal intervals.
          - \-
          - Select
          - \-
        * - |image18|
          - Distributes the multiple selected Nodes at equal vertical intervals.
          - \-
          - Select
          - \-

.. |image11| image:: /images/ja/conductor/condudtor_edit_and_excute/left_align.png
   :width: 0.3937in
   :height: 0.3937in
.. |image12| image:: /images/ja/conductor/condudtor_edit_and_excute/LR_Center_align.png
   :width: 0.3937in
   :height: 0.43032in
.. |image13| image:: /images/ja/conductor/condudtor_edit_and_excute/right_align.png
   :width: 0.3937in
   :height: 0.41045in
.. |image14| image:: /images/ja/conductor/condudtor_edit_and_excute/top_align.png
   :width: 0.3937in
   :height: 0.38532in
.. |image15| image:: /images/ja/conductor/condudtor_edit_and_excute/TB_Center_align.png
   :width: 0.3937in
   :height: 0.41082in
.. |image16| image:: /images/ja/conductor/condudtor_edit_and_excute/bottom_align.png
   :width: 0.3937in
   :height: 0.40276in
.. |image17| image:: /images/ja/conductor/condudtor_edit_and_excute/LR_Equal_space.png
   :width: 0.37391in
   :height: 0.39758in
.. |image18| image:: /images/ja/conductor/condudtor_edit_and_excute/TB_Equal_space.png
   :width: 0.3937in
   :height: 0.40298in



* | The operations that can be executed in the "Conductor class edit/execute" menu are as follows.

.. _conductor_editandexcute_list:
.. table:: List of operations in the "Conductor class edit/execute" menu
   :align: left

   +------------------------+--------------------------------------------------------------------------------------------+----------+-------------------+--------------+
   | **Item**               | **Description**                                                                            | **New**  | **Update**        | **Remarks**  |
   |                        |                                                                                            +----------+---------+---------+              |
   |                        |                                                                                            | **EDIT** | **VIEW**| **EDIT**|              |
   +========================+============================================================================================+==========+=========+=========+==============+
   | Save JSON              | Outputs the configuration information (JSON format) of the Conductor currently displayed.  | ○        |         |         |              |
   +------------------------+--------------------------------------------------------------------------------------------+----------+---------+---------+--------------+
   | Load JSON              | Loads and displays the configuration information (JSON format) of a Conductor.             | ○        |         |         |              |
   +------------------------+--------------------------------------------------------------------------------------------+----------+---------+---------+--------------+
   | Undo                   | Cancels the previous operation.                                                            | ○        |         | ○       |              |
   +------------------------+--------------------------------------------------------------------------------------------+----------+---------+---------+--------------+
   | Redo                   | Redoes the previous canceled operation.                                                    | ○        |         | ○       |              |
   +------------------------+--------------------------------------------------------------------------------------------+----------+---------+---------+--------------+
   | Delete selected node   | Deletes the selected Node.                                                                 | ○        |         | ○       |              |
   +------------------------+--------------------------------------------------------------------------------------------+----------+---------+---------+--------------+
   | Register               | Performs registration.                                                                     | ○        |         | ○       |              |
   +------------------------+--------------------------------------------------------------------------------------------+----------+---------+---------+--------------+
   | Reset                  | Returns to the initial state.                                                              | ○        |         |         |              |
   +------------------------+--------------------------------------------------------------------------------------------+----------+---------+---------+--------------+
   | Edit                   | Switches to EDIT mode and edits the Conductor.                                             |          | ○       | ○       |              |
   +------------------------+--------------------------------------------------------------------------------------------+----------+---------+---------+--------------+
   | Reuse as new           | Creates a new Conductor by reusing a registered Conductor.                                 |          | ○       | ○       |              |
   +------------------------+--------------------------------------------------------------------------------------------+----------+---------+---------+--------------+
   | Update                 | Updates the edited content.                                                                |          |         | ○       |              |
   +------------------------+--------------------------------------------------------------------------------------------+----------+---------+---------+--------------+
   | Reload                 | Cancels the changes and returns to the state before the changes.                           |          |         | ○       |              |
   +------------------------+--------------------------------------------------------------------------------------------+----------+---------+---------+--------------+
   | Cancel                 | Cancels the changes and switches to VIEW mode.                                             |          |         | ○       |              |
   +------------------------+--------------------------------------------------------------------------------------------+----------+---------+---------+--------------+
   | Snap to grid           | When checked, nodes move aligned to the grid lines.                                        | ○        |         | ○       |              |
   +------------------------+--------------------------------------------------------------------------------------------+----------+---------+---------+--------------+

About "View" Mode
~~~~~~~~~~~~~~~~~

| The following screen is displayed when you navigate from the "Conductor class list" menu or when registration is completed.

.. figure:: /images/ja/conductor/condudtor_edit_and_excute/conductor_view_mode.png
   :width: 800px
   :alt: "Conductor class edit/execute" menu ("View" mode)

   "Conductor class edit/execute" menu ("View" mode)

.. list-table:: "View" mode
   :widths: 10 30
   :header-rows: 1
   :align: left

   * - **Item**
     - **Description**
   * - :guilabel:`Select`
     - You can select and view a registered Conductor.
   * - :guilabel:`Edit`
     - You can edit a registered Conductor.
   * - :guilabel:`Execute work`
     - Executes work with the selected Conductor.
   * - :guilabel:`Reuse as new`
     - You can create a new Conductor by copying a registered Conductor.
   * - :guilabel:`New`
     - You can create a new Conductor.

About "Update" Mode
~~~~~~~~~~~~~~~~~~~

| The following screen is displayed when you click :guilabel:`Edit` in view mode.

.. figure:: /images/ja/conductor/condudtor_edit_and_excute/conductor_update_mode.png
   :width: 800px
   :alt: "Conductor class edit/execute" menu ("Update" mode)

   "Conductor class edit/execute" menu ("Update" mode)

.. list-table:: "Update" mode
   :widths: 10 30
   :header-rows: 1
   :align: left

   * - **Item**
     - **Description**
   * - :guilabel:`Update`
     - The edited content is saved.
   * - :guilabel:`Reload`
     - The edited content is discarded and the state returns to the registered content.
   * - :guilabel:`Cancel`
     - Returns to the state before :guilabel:`Edit` was clicked.
   * - :guilabel:`Full screen`
     - | The browser display switches to full screen.
       | Note: In full screen, this changes to :guilabel:`Exit full screen`.
   * - :guilabel:`Show all`
     - The display is scaled so that all Nodes are displayed.


About Conductor Work Execution
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| In view mode, click :guilabel:`Execute work` to display the work execution settings screen.

* | Click :guilabel:`Select operation` to display the operations registered in the :menuselection:`"Basic Console" menu group --> "Operation List" menu`.
  | Note: See "Basic Console - :ref:`basic_console_operation`".
* After selecting an operation, click :guilabel:`Execute` to go to the :menuselection:`"Conductor confirmation" menu`, and tracing of the work starts.
* | Enter a reservation date and time in "Schedule" and click :guilabel:`Execute` to create a work reservation. You can check the registered information in ":ref:`conductor_conductor_job_list`".
  | Note: You cannot enter a date and time earlier than the current time.
* | Only the operation and skip settings of Movements and Conductor calls can be changed.
  | Note: The changes are not reflected in the data registered in Conductor editing. They are reflected only in the work execution.
* The access permissions set for the executed Conductor inherit the roles common to the access permissions set for the Conductor and operation selected at execution. If there is no common role, work cannot be executed.

* The common items of "Work execution settings" are as follows.

.. list-table:: "Work execution settings" common item list
   :widths: 10 25 5 5 5
   :header-rows: 1
   :align: left

   * - **Item**
     - **Description**
     - **Required**
     - **Input format**
     - **Constraints**
   * - Conductor for work execution
     - The selected Conductor is displayed.
     - \-
     - Auto-filled
     -
   * - Operation
     - Click :guilabel:`Select operation` and select an operation.
     - ○
     - Select
     -
   * - Schedule
     - Specify the scheduled execution date and time of the Conductor.
     - \-
     - Manual input
     - A date and time earlier than the current time cannot be entered.
   * - Execute work
     - Executes the registered Conductor.
     - ○
     - Button
     -

.. figure:: /images/ja/conductor/condudtor_edit_and_excute/conductor_execute.gif
   :width: 800px
   :alt: Work execution

   Work execution

.. tip:: | **About specifying an operation**
   | When you select a "Movement" Node in the grid and click :guilabel:`Select operation`, a list of operations is displayed.
   | You can specify an operation different from the operation specified with the radio button on the work execution settings screen.
   | This allows you to execute with the "specific values" registered under another operation ID in the ":ref:`ansible_legacy_substitution_value_list`" menu of the orchestrator to which the Movement belongs.
   | The operation ID individually specified on the Conductor edit screen is saved by Conductor :guilabel:`Register` / :guilabel:`Update`.
   | You can also specify it individually before execution on the Conductor execution screen, and you can further change an operation ID that has already been individually specified and saved in ":ref:`conductor_editandexcute`" before executing the Conductor.
   | However, the operation ID individually specified on the Conductor execution screen is reflected only at execution and the setting is not saved.
   | Use this when you want to reuse the same Movement to operate on a different server, for example.
   |
   | **About skip**
   | You can change the skip check.
   | In edit/update mode, the skip setting is saved by :guilabel:`Register` / :guilabel:`Update`.
   | You can also specify it individually before execution in view mode, and you can change a skip that has already been saved in Conductor editing before executing the Conductor.
   | However, in view mode it is reflected only at execution and the setting is not saved.
   | Use this when you want to temporarily skip or perform processing when executing work, for example.

.. _conductor_conductor_job_list:

Conductor history
----------------------

#. | The [Conductor history] screen manages the work of executed Conductors.
   | Specify the conditions and click the :guilabel:`Filter` button to display the work history table.
   | Click the :guilabel:`Details` button in the work display field to go to the :ref:`conductor_check_conductor_job` screen.
   | Click :guilabel:`Input data set (zip)` to download the execution files and so on of the Movements (*) under all executed Conductors together.
   | Click :guilabel:`Result data set (zip)` to download the execution logs, error logs, and so on of the Movements (*) under all executed Conductors together.

   | Note: If the Conductor has a hierarchical structure, the Movements at the end of the hierarchy are also included.


.. _conductor_check_conductor_job:

Conductor confirmation
---------------------------

| The :menuselection:`"Conductor confirmation" menu` displays the execution status of a Conductor.

*  | Click an execution status circle whose status is running or later to go to the "Check operation status" menu of each driver, where you can check the details of the work execution status.
*  | Click :guilabel:`Details` in ":ref:`conductor_conductor_job_list`" to monitor the processing status of the selected Conductor work. Depending on the status, you can submit "Cancel reservation", "Release pause", or "Emergency stop".
   | Note: For "Movement" and "Conductor Call" Nodes, after selecting the Node, you can also go to the "Check operation status" menu from :guilabel:`Check work information` displayed on the right side of the screen.

.. figure:: /images/ja/conductor/condudtor_edit_and_excute/conductor_job_detail.gif
   :width: 800px
   :alt: Conductor work execution

   Conductor work execution


.. tip:: | If you edit a Conductor that has already been executed in the :menuselection:`"Conductor Work Execution" menu` by using the ":ref:`conductor_editandexcute`" menu, its state differs from the Conductor at the time of work execution, so the processing status may not be displayed even if you click the :guilabel:`Details` button.
   | To edit and re-execute a Conductor that has already been executed, we recommend creating a separate Conductor with :guilabel:`Reuse as new` in the :menuselection:`"Conductor class edit/execute" menu`.

* | If a reservation date and time is set for the selected Conductor work and it has not yet been executed, :guilabel:`Cancel reservation` is displayed.
* | When you click :guilabel:`Cancel reservation`, the status shown in ":ref:`conductor_conductor_job_list`" becomes "Reservation canceled" and the work is no longer executed.
* | The common items of the :menuselection:`"Conductor confirmation" menu` are as follows.

.. list-table:: "Conductor confirmation" common item list
      :widths: 4 15 5 5 10
      :header-rows: 1
      :align: left

      * - **Item**
        - **Description**
        - **Required**
        - **Input format**
        - **Constraints**
      * - Release pause
        - Release the pause by clicking the triangle icon of the "Conductor pause" Node.
        - \-
        - Button
        -
      * - Emergency stop
        - Stops the execution of the Conductor.
        - \-
        - Button
        -
      * - Cancel reservation
        - Cancels the execution reservation of the Conductor.
        - \-
        - Button
        - Displayed when a reservation date and time is set and the work has not yet been executed.

.. figure:: /images/ja/conductor/conductor_verification/conductor_pause_status.png
   :width: 800px
   :alt: Conductor running / Conductor Pause status screen

   Conductor running / Conductor Pause status screen

.. figure:: /images/ja/conductor/conductor_verification/conductor_reserved.png
   :width: 800px
   :alt: Conductor execution screen with a reserved date and time (not executed)

   Conductor execution screen with a reserved date and time (not executed)

* The detailed information of the Conductor is displayed in the area at the upper right of the screen.
* When you select a Node, the detailed information of the selected Node is displayed.

  #. "Conductor" tab

     * Displayed when no Node is selected.
     * The items in the tab are as follows.

     .. table:: "Conductor" tab
        :align: left

        +------------------------------------------------------------+---------------------------------------------------------------------------------------------------+
        | **Item**                                                   | **Description**                                                                                   |
        +================================+===========================+===================================================================================================+
        | Conductor instance information | ID                        | A unique ID corresponding to the Conductor instance is numbered automatically.                    |
        +                                +---------------------------+---------------------------------------------------------------------------------------------------+
        |                                | Name                      | Displays the name of the running Conductor.                                                       |
        +                                +---------------------------+---------------------------------------------------------------------------------------------------+
        |                                | Status                    | Displays the status of the running Conductor. The following statuses exist.                       |
        |                                |                           |                                                                                                   |
        |                                |                           | - Not executed                                                                                    |
        |                                |                           |                                                                                                   |
        |                                |                           | - Not executed (reserved)                                                                         |
        |                                |                           |                                                                                                   |
        |                                |                           | - Running                                                                                         |
        |                                |                           |                                                                                                   |
        |                                |                           | - Running (delayed)                                                                               |
        |                                |                           |                                                                                                   |
        |                                |                           | - Paused                                                                                          |
        |                                |                           |                                                                                                   |
        |                                |                           | - Completed                                                                                       |
        |                                |                           |                                                                                                   |
        |                                |                           | - Failed                                                                                          |
        |                                |                           |                                                                                                   |
        |                                |                           | - Completed with warnings                                                                         |
        |                                |                           |                                                                                                   |
        |                                |                           | - Emergency stop                                                                                  |
        |                                |                           |                                                                                                   |
        |                                |                           | - Reservation canceled                                                                            |
        |                                |                           |                                                                                                   |
        |                                |                           | - Unexpected error                                                                                |
        +                                +---------------------------+---------------------------------------------------------------------------------------------------+
        |                                | Start time                | Displays the execution start date and time.                                                       |
        +                                +---------------------------+---------------------------------------------------------------------------------------------------+
        |                                | End time                  | Displays the execution end date and time.                                                         |
        +                                +---------------------------+---------------------------------------------------------------------------------------------------+
        |                                | Execution user            | Displays the user who executed the Conductor.                                                     |
        +                                +---------------------------+---------------------------------------------------------------------------------------------------+
        |                                | Time book                 | Displays the execution date and time of the reserved Conductor.                                   |
        +                                +---------------------------+---------------------------------------------------------------------------------------------------+
        |                                | Emergency stop            | Displays "True" if the running Conductor was stopped by an emergency stop, and "False" otherwise. |
        +--------------------------------+---------------------------+---------------------------------------------------------------------------------------------------+
        | Operation                                                  | Displays the operation name.                                                                      |
        +------------------------------------------------------------+---------------------------------------------------------------------------------------------------+
        | Remarks                                                    | Displays the description or comments for the Conductor.                                           |
        +------------------------------------------------------------+---------------------------------------------------------------------------------------------------+

  #. "Node" tab

     *  Displayed when a Node is selected.
     *  The items in the tab are as follows.

     .. table:: "Node" tab
        :align: left

        +-------------------------------------------------+---------------------------------------------------------------------------------------+
        | **Item**                                        | **Description**                                                                       |
        +===========================+=====================+=======================================================================================+
        | Node instance information | ID                  | A unique ID corresponding to the Node instance is numbered automatically.             |
        +                           +---------------------+---------------------------------------------------------------------------------------+
        |                           | Type                | Displays the type of the Node.                                                        |
        +                           +---------------------+---------------------------------------------------------------------------------------+
        |                           | Node ID             | Displays the ID of the Node in the Conductor configuration information (JSON format). |
        +                           +---------------------+---------------------------------------------------------------------------------------+
        |                           | Status              | Displays the status of the running Conductor. The following statuses exist.           |
        |                           |                     |                                                                                       |
        |                           |                     | - Not executed                                                                        |
        |                           |                     |                                                                                       |
        |                           |                     | - Preparing                                                                           |
        |                           |                     |                                                                                       |
        |                           |                     | - Running                                                                             |
        |                           |                     |                                                                                       |
        |                           |                     | - Running (delayed)                                                                   |
        |                           |                     |                                                                                       |
        |                           |                     | - Completed                                                                           |
        |                           |                     |                                                                                       |
        |                           |                     | - Failed                                                                              |
        |                           |                     |                                                                                       |
        |                           |                     | - Unexpected error                                                                    |
        |                           |                     |                                                                                       |
        |                           |                     | - Emergency stop                                                                      |
        |                           |                     |                                                                                       |
        |                           |                     | - Paused                                                                              |
        |                           |                     |                                                                                       |
        |                           |                     | - Preparation error                                                                   |
        |                           |                     |                                                                                       |
        |                           |                     | - Skip completed                                                                      |
        |                           |                     |                                                                                       |
        |                           |                     | - Completed with warnings                                                             |
        +                           +---------------------+---------------------------------------------------------------------------------------+
        |                           | St file             | If the selected Node is a Movement, displays the value of the Status file.            |
        +                           +---------------------+---------------------------------------------------------------------------------------+
        |                           | Start date and time | Displays the execution start date and time.                                           |
        +                           +---------------------+---------------------------------------------------------------------------------------+
        |                           | End date and time   | Displays the execution end date and time.                                             |
        +---------------------------+---------------------+---------------------------------------------------------------------------------------+
        | Individual operation                            | If an operation was specified for each Movement, displays the name of that operation. |
        +-------------------------------------------------+---------------------------------------------------------------------------------------+
        | Remarks                                         | Displays the description or comments for the Node.                                    |
        +-------------------------------------------------+---------------------------------------------------------------------------------------+

Conductor regularly execution
--------------------------------

1. The :menuselection:`"Conductor regularly execution" menu` manages Conductor work that is executed regularly according to a schedule.
2. | Click the :guilabel:`Work history` button in the :menuselection:`"Conductor regularly execution" menu --> "List" submenu` to go to the :ref:`conductor_conductor_job_list` screen
   | with the targets executed by that regular work filtered.

3. Use the :guilabel:`Register` button to register a regular work execution.

.. figure:: /images/ja/conductor/conductor_scheduled_execution/conductor_scheduled_execution_register.gif
   :width: 800px
   :alt: Registering a Conductor regularly execution

   Registering a Conductor regularly execution

   The detailed schedule can be set only from the window displayed by clicking the :guilabel:`Schedule settings` button.

.. figure:: /images/ja/conductor/conductor_scheduled_execution/conductor_scheduled_execution.png
   :width: 600px
   :alt: Conductor regularly execution: schedule settings

   Conductor regularly execution: schedule settings

.. table:: Conductor regularly execution: list of registration items
   :widths: 5 5 30 5 5 5
   :align: left

   +----------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+--------------+------------------+-------------------------------------------------+
   | **Item**                                     | **Description**                                                                                                                                 | **Required** | **Input format** | **Constraints**                                 |
   +==============================================+=================================================================================================================================================+==============+==================+=================================================+
   | Regular work execution ID                    | A unique ID corresponding to the regular work execution is numbered automatically.                                                              | \-           | Auto-filled      |                                                 |
   +----------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+--------------+------------------+-------------------------------------------------+
   | Conductor name                               | The Conductors registered in ":ref:`conductor_list`" are displayed in the list.                                                                 | ○            | List selection   | \-                                              |
   +----------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+--------------+------------------+-------------------------------------------------+
   | Operation name                               | The operations registered in "Basic Console - :ref:`basic_console_operation`" are displayed in the list.                                        | ○            | List selection   | \-                                              |
   +----------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+--------------+------------------+-------------------------------------------------+
   | Status                                       | See ":ref:`status_list`" below.                                                                                                                 | \-           | Auto-filled      |                                                 |
   +----------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+--------------+------------------+-------------------------------------------------+
   | Execution user                               | The user who performs "Register" or "Update" is registered as the user who executes the Conductor.                                              | \-           | Auto-filled      |                                                 |
   |                                              | When the regular work execution registers work in ":ref:`conductor_list`", the "Execution user" is inherited and registered.                    |              |                  |                                                 |
   +----------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+--------------+------------------+-------------------------------------------------+
   | Schedule settings                            | A button that opens the window for setting a detailed schedule.                                                                                 | \-           | \-               | \-                                              |
   +------------------------+---------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+--------------+------------------+-------------------------------------------------+
   | Schedule               | Next execution date | After registration is completed, the date on which the work is executed next is updated automatically based on the schedule settings.           | \-           | Auto-filled      | \-                                              |
   +                        +---------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+--------------+------------------+-------------------------------------------------+
   |                        | Start date          | Enter the date on which the regular work execution starts.                                                                                      | ○            | Manual input     | Can be entered only from the scheduler settings |
   |                        |                     | The "Next execution date" is always updated to a date on or after the "Start date".                                                             |              |                  |                                                 |
   +                        +---------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+--------------+------------------+-------------------------------------------------+
   |                        | End date            | Enter the date on which the regular work execution ends.                                                                                        | \-           | Manual input     | Can be entered only from the scheduler settings |
   |                        |                     | When the "Next execution date" exceeds the "End date", the status becomes "Completed".                                                          |              |                  |                                                 |
   +                        +---------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+--------------+------------------+-------------------------------------------------+
   |                        | Cycle               | Select the cycle at which the work is executed regularly.                                                                                       | ○            | Radio button     | Can be entered only from the scheduler settings |
   |                        |                     | The options are "Hour", "Day", "Week", "Month (specify date)", "Month (specify day of week)", and "End of month".                               |              |                  |                                                 |
   +                        +---------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+--------------+------------------+-------------------------------------------------+
   |                        | Interval            | Enter the interval at which the work is executed regularly, based on the set cycle.                                                             | ○            | Manual input     | Can be entered only from the scheduler settings |
   +                        +---------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+--------------+------------------+-------------------------------------------------+
   |                        | Week number         | Select the week number at which the work is executed regularly. Used when "Month (specify day of week)" is selected as the cycle.               | Note 1       | List selection   | Can be entered only from the scheduler settings |
   +                        +---------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+--------------+------------------+-------------------------------------------------+
   |                        | Day of week         | Select the day of the week on which the work is executed regularly. Used when "Week" or "Month (specify day of week)" is selected as the cycle. | Note 2       | List selection   | Can be entered only from the scheduler settings |
   +                        +---------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+--------------+------------------+-------------------------------------------------+
   |                        | Day                 | Enter the day of the month on which the work is executed regularly. Used when "Month (specify date)" is selected as the cycle.                  | Note 3       | Manual input     | Can be entered only from the scheduler settings |
   +                        +---------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+--------------+------------------+-------------------------------------------------+
   |                        | Time                | Enter the time at which the work is executed regularly.                                                                                         | Note 4       | Manual input     | Can be entered only from the scheduler settings |
   +------------------------+---------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+--------------+------------------+-------------------------------------------------+
   | Work suspension period | Start               | Enter the start date of the work suspension period.                                                                                             | Note 5       | Manual input     | Can be entered only from the scheduler settings |
   |                        |                     | From the start date through the end date, Conductor work registration is not executed.                                                          |              |                  |                                                 |
   +                        +---------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+--------------+------------------+-------------------------------------------------+
   |                        | End                 | Enter the end date of the work suspension period.                                                                                               | Note 5       | Manual input     | Can be entered only from the scheduler settings |
   |                        |                     | From the start date through the end date, Conductor work registration is not executed.                                                          |              |                  |                                                 |
   +------------------------+---------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+--------------+------------------+-------------------------------------------------+
   | Remarks                                      | Free-text field.                                                                                                                                | \-           | Manual input     | \-                                              |
   +----------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+--------------+------------------+-------------------------------------------------+

| Note 1: The week number is required when "Month (specify day of week)" is selected as the cycle.
| Note 2: The day of the week is required when "Month (specify day of week)" is selected as the cycle.
| Note 3: The day is required when "Month (specify date)" is selected as the cycle.
| Note 4: The time is required when "Day", "Week", "Month (specify date)", "Month (specify day of week)", or "End of month" is selected as the cycle.
| Note 5: When setting a work suspension period, both "Start" and "End" must be entered.

.. _status_list:

.. table:: Status list
   :align: left

   +---------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | **Status name**     | **Description**                                                                                                                                                                                                                    |
   +=====================+====================================================================================================================================================================================================================================+
   | Preparing           | The status immediately after registration.                                                                                                                                                                                         |
   |                     | It changes to "Running" when the backyard automatically updates the "Next execution date".                                                                                                                                         |
   +---------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Running             | The status during normal operation.                                                                                                                                                                                                |
   |                     | Work registration to ":ref:`conductor_list`" is executed the time registered in "Conductor interval time setting" before the "Next execution date", and the "Next execution date" is updated again based on the schedule settings. |
   +---------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Completed           | The status when the "Next execution date" exceeds the "End date".                                                                                                                                                                  |
   |                     | After that, Conductor work registration is not performed.                                                                                                                                                                          |
   +---------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Inconsistency error | The status when the schedule setting values are invalid.                                                                                                                                                                           |
   +---------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Linkage error       | The status when work registration to ":ref:`conductor_list`" fails.                                                                                                                                                                |
   |                     | As with the status "Running", work registration to ":ref:`conductor_list`" is executed and the "Next execution date" is updated again based on the schedule settings.                                                              |
   |                     | If work registration fails again at that time, the status "Linkage error" continues.                                                                                                                                               |
   +---------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Unexpected error    | The status when a problem other than the statuses "Inconsistency error" and "Linkage error" occurs.                                                                                                                                |
   +---------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Conductor discarded | The status when the registered Conductor is discarded.                                                                                                                                                                             |
   |                     | If the discarded Conductor is restored, the status is updated to "Preparing".                                                                                                                                                      |
   +---------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Operation discarded | The status when the registered operation is discarded.                                                                                                                                                                             |
   |                     | If the discarded operation is restored, the status is updated to "Preparing".                                                                                                                                                      |
   +---------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

1. | Immediately after being registered in the regular work execution, the status is "Preparing". After that, the backyard updates the "Next execution date" based on the schedule settings, and at that point the status becomes "Running".
   | For work whose status is "Running" or "Linkage error", work registration to ":ref:`conductor_list`" is executed the time registered in "Conductor interval time setting" before the "Next execution date", and the "Next execution date" is updated again based on the schedule settings.

2. | In "Conductor interval time setting", you can set how many minutes before the "Next execution date" the work registration is executed, from "Management Console - :ref:`system_setting`".
   |

.. tip::
  | When menus are imported between different organizations by using ":ref:`menu_export_import`", the execution user of the regular work execution at the import destination becomes an ID conversion failure, and if the regular work execution is performed in that state, the status of the regular work execution becomes "Linkage error".
  | In that case, you need to update the record so that the execution user is no longer in the ID conversion failure state.


Appendix
========

About the Conductor notice definition
-------------------------------------------------------

Conductor notice definition Setting Examples
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
.. note::
   | The Incoming Webhook of Teams has been discontinued.
   | To send notifications to Teams, set the Webhook URL issued by a Teams workflow as the Notice URL.
   | The workflow Webhook accepts messages in MessageCard format or AdaptiveCard format.

.. table:: Teams setting example
   :align: left

   +---------------------------------+--------------------------------------+
   | Item                            | Setting value                        |
   +=================================+======================================+
   | Notification name               | test                                 |
   +---------------------------------+--------------------------------------+
   | Notice URL                      | Enter the Webhook URL                |
   | (CURLOPT_URL)                   | issued by the Teams workflow.        |
   +---------------------------------+--------------------------------------+
   | Header (CURLOPT_HTTPHEADER)     | {"Content-Type": "application/json"} |
   +---------------------------------+--------------------------------------+
   | Message (CURLOPT_POSTFIELDS)    | See :ref:`conductor_message_card` or |
   |                                 | :ref:`conductor_adaptive_card`.      |
   +---------------------------------+--------------------------------------+
   | PROXY / URL                     |                                      |
   | (CURLOPT_PROXY)                 |                                      |
   +---------------------------------+--------------------------------------+
   | PROXY / PORT                    |                                      |
   | (CURLOPT_PROXYPORT)             |                                      |
   +---------------------------------+--------------------------------------+
   | Work confirmation URL (FQDN)    | http://localhost:38000               |
   +---------------------------------+--------------------------------------+
   | Suppress Start                  |                                      |
   +---------------------------------+--------------------------------------+
   | Suppress End                    |                                      |
   +---------------------------------+--------------------------------------+

.. _conductor_message_card:

.. code-block:: json
   :caption: Message example (MessageCard format)

   {
     "@type": "MessageCard",
     "@context": "http://schema.org/extensions",
     "themeColor": "0076D7",
     "summary": "ITA Conductor status notification",
     "title": "ITA Conductor status notification (MessageCard version)",
     "sections": [
       {
         "activityTitle": "Execution status information",
         "activitySubtitle": "This is an automatic notification from Exastro IT Automation.",
         "facts": [
           {
             "name": "Conductor name:",
             "value": "__CONDUCTOR_NAME__"
           },
           {
             "name": "Status:",
             "value": "__STATUS_ID__"
           },
           {
             "name": "ID:",
             "value": "__CONDUCTOR_INSTANCE_ID__"
           },
           {
             "name": "Start time:",
             "value": "__TIME_START__"
           },
           {
             "name": "Execution user:",
             "value": "__EXECUTION_USER__"
           },
           {
             "name": "Work URL:",
             "value": "__JUMP_URL__"
           }
         ],
         "markdown": true
       }
     ]
   }

.. figure:: /images/ja/conductor/conductor_notice/conductor_teams_notice_message_card.png
   :alt: Example of a Teams notification display (MessageCard format)

   Example of a Teams notification display (MessageCard format)

.. _conductor_adaptive_card:

.. code-block:: json
   :caption: Message example (AdaptiveCard format)

   {
     "type": "message",
     "attachments": [
       {
         "contentType": "application/vnd.microsoft.card.adaptive",
         "content": {
           "type": "AdaptiveCard",
           "body": [
             {
               "type": "TextBlock",
               "text": "Conductor status notification",
               "size": "Large",
               "weight": "Bolder",
               "color": "Accent"
             },
             {
               "type": "FactSet",
               "facts": [
                 {
                   "title": "Conductor name:",
                   "value": "__CONDUCTOR_NAME__"
                 },
                 {
                   "title": "Status:",
                   "value": "__STATUS_ID__"
                 },
                 {
                   "title": "ID:",
                   "value": "__CONDUCTOR_INSTANCE_ID__"
                 },
                 {
                   "title": "Start time:",
                   "value": "__TIME_START__"
                 },
                 {
                   "title": "Execution user:",
                   "value": "__EXECUTION_USER__"
                 },
                 {
                   "title": "Work URL:",
                   "value": "__JUMP_URL__"
                 }
               ]
             }
           ],
           "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
           "version": "1.4"
         }
       }
     ]
   }

.. figure:: /images/ja/conductor/conductor_notice/conductor_teams_notice_adaptive_card.png
   :alt: Example of a Teams notification display (AdaptiveCard format)

   Example of a Teams notification display (AdaptiveCard format)


.. table:: Slack setting example
   :align: left

   +---------------------------------+--------------------------------------------------------------+
   | Item                            | Setting value                                                |
   +=================================+==============================================================+
   | Notification name               | test2                                                        |
   +---------------------------------+--------------------------------------------------------------+
   | Notice URL                      | Enter the Slack Webhook URL of the notification destination. |
   | (CURLOPT_URL)                   |                                                              |
   +---------------------------------+--------------------------------------------------------------+
   | Header (CURLOPT_HTTPHEADER)     | {"Content-Type": "application/json"}                         |
   +---------------------------------+--------------------------------------------------------------+
   | Message (CURLOPT_POSTFIELDS)    | {"text": "Notification name: __NOTICE_NAME__, <br>           |
   |                                 | Conductor name: \__CONDUCTOR_NAME__, <br>                    |
   |                                 | Conductor instance ID: \                                     |
   |                                 | \__CONDUCTOR_INSTANCE_ID__,                                  |
   |                                 | <br>Status ID: \__STATUS_ID__,                               |
   |                                 | Work URL: \__JUMP_URL__, <br> "}                             |
   +---------------------------------+--------------------------------------------------------------+
   | PROXY / URL                     |                                                              |
   | (CURLOPT_PROXY)                 |                                                              |
   +---------------------------------+--------------------------------------------------------------+
   | PROXY / PORT                    |                                                              |
   | (CURLOPT_PROXYPORT)             |                                                              |
   +---------------------------------+--------------------------------------------------------------+
   | Work confirmation URL (FQDN)    | http://localhost:38000                                       |
   +---------------------------------+--------------------------------------------------------------+
   | Suppress Start                  |                                                              |
   +---------------------------------+--------------------------------------------------------------+
   | Suppress End                    |                                                              |
   +---------------------------------+--------------------------------------------------------------+

.. figure:: /images/ja/conductor/conductor_notice/conductor_slack_notice.png
   :alt: Example of a Slack notification display

   Example of a Slack notification display

.. table:: Setting sample (with Proxy settings and notification suppression settings)
   :align: left

   +---------------------------------+-----------------------------------------+
   | Notification name               | Notification sample                     |
   +=================================+=========================================+
   | Notice URL                      | https://sample.webhook.xxx.com/yyyyyyyy |
   | (CURLOPT_URL)                   |                                         |
   +---------------------------------+-----------------------------------------+
   | Header (CURLOPT_HTTPHEADER)     | {"Content-Type": "application/json"}    |
   +---------------------------------+-----------------------------------------+
   | Message (CURLOPT_POSTFIELDS)    | {"text": "Notification content"}        |
   +---------------------------------+-----------------------------------------+
   | PROXY / URL                     | http://proxy.co.jp                      |
   | (CURLOPT_PROXY)                 |                                         |
   +---------------------------------+-----------------------------------------+
   | PROXY / PORT                    | 8080                                    |
   | (CURLOPT_PROXYPORT)             |                                         |
   +---------------------------------+-----------------------------------------+
   | Work confirmation URL (FQDN)    | http://exastro-it-automation.local      |
   +---------------------------------+-----------------------------------------+
   | Suppress Start                  | 2020/01/01 00:00:00                     |
   +---------------------------------+-----------------------------------------+
   | Suppress End                    | 2020/01/01 00:00:00                     |
   +---------------------------------+-----------------------------------------+
   | Remarks                         | Free-text field                         |
   +---------------------------------+-----------------------------------------+

.. _conductor_notification_log:

Notification Log Output Examples
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Structure of the Notification Log
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block::

   [
    {
        "conductor_status_id": "XXX",
        "exec_time": "YYYY/MM/dd HH:ii:ss",
        "result": [
            {
                "notice_name": "XXX",
                "notice_info": [
                    XXX
                ],
                "status_code": "XXX",
                "response.headers": {
                      "XXX": "XXX"
                  },
                "response.text": "XXX"
            }
        ]
     }
   ]

Example: Notification Execution Log (Success)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.. code-block::

  [
      {
          "conductor_status_id": "3",
          "exec_time": "2023/07/05 16:29:50",
          "result": [
              {
                  "notice_name": "test",
                  "notice_info": [
                      "3",
                      "4",
                      "5",
                      "6",
                      "7",
                      "8",
                      "9",
                      "10",
                      "11"
                  ],
                  "status_code": 200,
                  "response.headers": {
                      "XXX": "XXX"
                  },
                  "response.text": "1"
              }
          ]
      }
  ]


Example: Notification Execution Log (Failure)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block::

  [
      {
          "conductor_status_id": "3",
          "exec_time": "2023/07/05 19:46:06",
          "result": [
              {
                  "notice_name": "test",
                  "notice_info": [
                      "3",
                      "6"
                  ],
                  "status_code": 400,
                  "response.headers": {
                      "XXX": "XXX"
                  },
                  "response.text": "Invalid webhook URL",
                  "err_type": "HTTPError"
              }
          ]
      }
  ]
