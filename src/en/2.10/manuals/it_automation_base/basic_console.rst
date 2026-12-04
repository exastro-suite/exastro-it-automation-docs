=============
Basic Console
=============

Introduction
============

| This document describes the functions and operating procedures of the ITA Basic Console.

Overview of the ITA Basic Console
=================================

| This chapter describes the functions and operating procedures of the Basic Console menus.
| The Basic Console provides the following functions, which are commonly required when working with ITA.

ITA Basic Console Menus and Screen Layout
=========================================

| This chapter describes the menus and screen layout of the ITA Basic Console.


ITA Basic Console Menu List
---------------------------

| The menus of the ITA Common / Basic Console are shown below.

.. table:: ITA screen list
   :align: left

   +----------+---------------------------------+----------------------------+-----------------------------------------+
   | **No**   | **Menu group**                  | **Menu screen**            | **Description**                         |
   +==========+=================================+============================+=========================================+
   | 1        | ITA Basic Console               | Operation list             | Maintain (view/register/update/\        |
   |          |                                 |                            | discard) the list of input operations.  |
   +----------+                                 +----------------------------+-----------------------------------------+
   | 2        |                                 | Movement list              | View the list of registered Movements.  |
   +----------+---------------------------------+----------------------------+-----------------------------------------+


Functions and Operating Procedures
==================================

ITA Basic Console
-----------------

.. _basic_console_operation:

Operation list
~~~~~~~~~~~~~~

#. The [Operation list] screen manages the operations on target hosts that are executed by the orchestrators.

   | Example: "Service addition work"

#. Click :guilabel:`+ Register` to register operation information.

   .. figure:: /images/ja/basic_console/operation/operation.gif
      :width: 800px
      :alt: Registration screen (Operation list)

      Registration screen (Operation list)

#. The items on the registration screen are as follows.

   .. table:: Registration screen items (Operation list)
      :align: left

      +-----------------+--------------------------------+------------------+-------------------+----------------------------+
      | **Item**        | **Description**                | **Required**     | **Input format**  | **Constraints**            |
      +=================+================================+==================+===================+============================+
      | Operation ID    | A unique ID that identifies    | \-               | Auto-filled       |                            |
      |                 | the operation is entered       |                  |                   |                            |
      |                 | automatically.                 |                  |                   |                            |
      +-----------------+--------------------------------+------------------+-------------------+----------------------------+
      | Operation name  | Register any operation name.   | ○                | Manual input      | Maximum length:            |
      |                 |                                |                  |                   | 256 bytes                  |
      +-----------------+--------------------------------+------------------+-------------------+----------------------------+
      | Scheduled       | Enter the scheduled date and   | ○                | Manual input      |                            |
      | execution date  | time of the operation.         |                  |                   |                            |
      | and time        |                                |                  |                   |                            |
      |                 | Note: The process is not       |                  |                   |                            |
      |                 | actually executed on the date  |                  |                   |                            |
      |                 | specified here.                |                  |                   |                            |
      |                 |                                |                  |                   |                            |
      |                 | Note: Work history linked to   |                  |                   |                            |
      |                 | an operation for which a       |                  |                   |                            |
      |                 | scheduled execution date and   |                  |                   |                            |
      |                 | time is set is deleted         |                  |                   |                            |
      |                 | automatically after the        |                  |                   |                            |
      |                 | specified retention period.    |                  |                   |                            |
      |                 | The date and time of the       |                  |                   |                            |
      |                 | record of executing this       |                  |                   |                            |
      |                 | operation, selected in a       |                  |                   |                            |
      |                 | Conductor execution or in the  |                  |                   |                            |
      |                 | work execution of each driver, |                  |                   |                            |
      |                 | is displayed.                  |                  |                   |                            |
      +-----------------+--------------------------------+------------------+-------------------+----------------------------+
      | Last execution  | The date and time when the     | \-               | Display item      | For an operation that has  |
      | date and time   | operation was most recently    |                  |                   | not been executed, this    |
      |                 | executed is displayed.         |                  |                   | field is blank.            |
      +-----------------+--------------------------------+------------------+-------------------+----------------------------+
      | Environment     | The environment registered     | \-               | Auto-filled       |                            |
      |                 | when the workspace was created |                  |                   |                            |
      |                 | is registered.                 |                  |                   |                            |
      |                 |                                |                  |                   |                            |
      |                 | Used when integrating with     |                  |                   |                            |
      |                 | Exastro OASE or Exastro EPOCH. |                  |                   |                            |
      +-----------------+--------------------------------+------------------+-------------------+----------------------------+
      | Remarks         | Free-text field.               | \-               | Manual input      |                            |
      +-----------------+--------------------------------+------------------+-------------------+----------------------------+

Movement list
~~~~~~~~~~~~~

| The [Movement list] screen lets you check the association between Movements and orchestrators when using orchestrators (view only).

.. note:: | To actually register a Movement, refer to the usage manual of each driver and register it from the console menu of the ITA driver for each orchestrator.

.. figure:: /images/ja/basic_console/movement/movement.png
   :width: 800px
   :alt: Submenu screen (Movement list)

   Submenu screen (Movement list)
