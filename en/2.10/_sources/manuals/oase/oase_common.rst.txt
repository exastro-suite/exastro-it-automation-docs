========
Overview
========

Introduction
============
| This document gives an overview of OASE (Operation Autonomy Support Engine).

.. _oase_common:

Feature overview
================
| OASE is a feature that analyzes event information obtained from external sources and supports automating the response to those events.


.. figure:: /images/ja/oase/oase_common/oase_overview_v2-4.png
   :width: 800px
   :alt: OASE feature overview

| The OASE feature flow is as follows.
| Terms are explained in the next section.

#. | **Event collection**
   | Collects events from external services.
   | Events are collected by the Exastro OASE Agent and sent to ITA itself through the API.
   | For details on the Exastro OASE Agent, see :ref:`agent_about`.

#. | **Labeling**
   | Attaches the configured labels to events received by ITA.
   | The purpose is to handle event information from various different applications in a uniform way within OASE.
   | For details on the settings related to labeling, see :ref:`label_creation` and :ref:`labeling`.

#. | **Evaluation**
   | Using the attached labels, events are extracted (filtered) and judged as to whether they match the configured rules.
   | For details on the settings related to rule evaluation, see :ref:`filter` and :ref:`rule`.

#. | **Action execution and notification**
   | When a rule is matched, the configured action (Conductor and Operation settings) can be executed.
   | Notifications before and after an action is executed can also be configured in the Rule menu.
   | For details on action settings, see :ref:`action`.


.. _oase_definition of terms:

Definition of terms
===================

| The following terms are used in this document.

.. _oase_definition:

.. list-table:: Description of terms
   :widths: 1 5
   :header-rows: 1
   :align: left

   * - Term
     - Description
   * - Monitoring system
     - | A general term for software and services used to collect changes in the state of a system.
       | Detects changes in the state of a system and creates and sends events to Exastro OASE.
       | 
   * - OASE
     - | Exastro OASE is software that supports system monitoring and operations automation.
       | It collects events created by monitoring systems and executes appropriate actions based on defined conditions.
       | 
   * - Event
     - | Information on the occurrence of a change in the state of a system, obtained from a configured target (monitoring system). *
   * - TTL (Time To Live)
     - | The period (in seconds) during which an event obtained by the agent is treated as a target of rule evaluation. It is used for the following two purposes.
       | ▼ Selecting the judgment closest to the user's intent
       | When an event occurs and that event is defined as a condition of multiple rules, Exastro OASE tries to apply the rule with the higher priority.
       | On the other hand, OASE waits for events to occur until the complete conditions are met, and the final judgment is made by the time the period specified by TTL has elapsed from the date and time the event occurred.
       | ▼ Preventing unintended action execution caused by events that are too old
       | An event for which a period of at least twice the TTL has elapsed since it occurred may be an event the user does not intend, so it immediately gets the "Timed out" status and is excluded from rule evaluation.
       | The minimum value is 10 (seconds), the maximum value is 2147483647 (seconds), and the default value is 3600 (seconds).
   * - Label
     - | A property of an event that is attached in a form easy to use within OASE (key and value format) based on the label creation and labeling settings.
       | It is used to organize and classify events so that they are easy to use in subsequent filters and rule evaluation.
       | Labels make it possible to handle events from different applications as uniform information.
   * - Deduplication
     - | You can configure OASE so that, even if multiple pieces of event information with essentially identical content are obtained, only the first event is taken in.
       | This is a feature for avoiding the handling of duplicate data when the event collection system or the OASE agent is made redundant.
   * - Filter
     - | Extracting a unique event from label conditions, or the target of that extraction. It narrows down which events become targets of rule evaluation, as a stage prior to rule evaluation.
   * - Rule
     - | A condition for executing an arbitrary action or generating a conclusion event, created by combining filters.
   * - Action
     - | A specific response process executed on an event when a defined rule is matched.
   * - Evaluation
     - | The series of processes in which a collected event is extracted by a filter, judged as to whether it matches the conditions of a rule,
       | and, when it matches, the next operation (action or conclusion event) is determined.
   * - Conclusion event
     - | An event that occurs when a rule is matched.
       | It inherits information from the original event and can include processing results and judgment results.
       | Because a conclusion event itself can be evaluated by another rule, chained automation is possible.

| * Details of events are as follows.

.. list-table:: Event types
   :widths: 1 5
   :header-rows: 1
   :align: left

   * - Type
     - Description
   * - New
     - | The state in which an event has been collected but has not yet been detected by the evaluation function.
       | After the judgment time passes, it changes to one of Known (evaluated), Unknown, or Timed out.
   * - Known
     - The state of, or the target that has been, detected by the evaluation function.
   * - Known (evaluated)
     - The state of, or the target that has, matched a rule.
   * - Timed out
     - | A target that was removed from rule evaluation for one of the following reasons.
       | - A period of at least twice the TTL has elapsed, so it is too old to be an evaluation target
       | - It could not be matched by the evaluation timing immediately after the TTL elapsed (the final timing at which it can be matched to a rule)
   * - Unknown
     - | The state of, or the target that was not extracted by a filter (not detected by the evaluation function).
       | Because it is an unknown phenomenon, it may need to be considered as an evaluation target in the future.

.. _oase_event_category:

.. list-table:: Event categories
   :widths: 1 3
   :header-rows: 1
   :align: left

   * - Item name
     - Description
   * - New event (on receipt)
     - | Notified at the time the event is received.
       | However, if deduplication is configured, events judged to be identical are not notified.
   * - New event (to be consolidated)
     - | In a redundancy group with deduplication configured, a consolidated notification is sent when the first event is received.
       | Subsequent events are consolidated by deduplication, but no new notification is sent.
   * - New event (before evaluation)
     - | Notified for events that have become targets of rule evaluation.
   * - Known event (on evaluation)
     - | Notified when an event matches any rule.
   * - Known event (TTL expired)
     - | Notified for events whose TTL has expired.
   * - Unknown event
     - | Notified for events that matched no rule or condition.
