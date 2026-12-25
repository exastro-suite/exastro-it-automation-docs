==========================================
About Events That Are No Longer Needed
==========================================

Summary of the situation
========================

| :doc:`OASE_advanced_sorry-switch-back` described the need for a sufficiently long TTL until the subsequent event occurs.
| Here, let's consider the case where an event with a long TTL is no longer needed.

| For example, in this scenario, if the problem is handled manually without going through OASE as needed and the system is switched back from the Sorry page, the conclusion event for displaying the Sorry page becomes unnecessary.
| In this case, even though it is actually no longer needed, the event remains in OASE as a target of rule evaluation until its TTL elapses.
| Depending on the rule settings, when a subsequent event occurs, there is a risk that this unnecessary event is also evaluated and an action that does not match the actual situation is executed.

| So how can you remove the unnecessary event from evaluation?
| In short, you can make the unnecessary event expire by replacing it with an event with a shorter TTL.

| To replace it with an event with a shorter TTL, set a new rule that uses the filter that detects the original event as its condition and sets the TTL to the minimum value.

Rule settings
=============

| Now, based on the scenario of :doc:`OASE_answer_sorry-switch-back`, let's create a rule that replaces the event with one that has a short TTL.
| In this scenario, the settings are made on the assumption that the conclusion event for displaying the Sorry page is no longer needed.

Creating the rule
-----------------

| The filter that detects the conclusion event for displaying the Sorry page is "sorry_switch".
| Create a rule that uses this filter as its condition and sets the TTL to the minimum value.

| :doc:`OASE_advanced_sorry-switch-back` presented the following two methods for preventing the TTL from expiring.

1. Make the TTL as long as possible

2. When the TTL has elapsed, generate a conclusion event with the same label again

| For method 2, a new rule called "Sorry page displayed" was set to keep generating the conclusion event for displaying the Sorry page, but there is no longer any need to keep generating that event.
| First, let's stop the generation of the event.
| You can stop the generation of the event by setting the rule to "false" or by discontinuing the rule itself.

| However, rule settings have a specification that a rule cannot be created with exactly the same conditions as another rule (including one set to "false").
| The rule to be created now would have the same conditions as the "Sorry page displayed" rule, so this time let's discontinue the "Sorry page displayed" rule.
| Discontinue the rule from :menuselection:`OASE --> Rule --> Rule` as follows.

.. figure:: /images/learn/quickstart/oase/OASE_advanced2_sorry-switch-back/OASE_advanced2_sorry-switch-back_ルール廃止.gif
   :width: 1200px
   :alt: Discontinuing a rule

| Also, so that the rule to be created now is applied immediately to the target event, set the "Switch back from Sorry page" rule to "false".

| This time, create the rule with the following settings.

.. list-table:: Rule setting values
   :widths: 10 10 10 10 10 10 20 10 25 5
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
     - :kbd:`kill_event`
     - :kbd:`kill_event`
     - :kbd:`1`
     - :kbd:`sorry_switch`
     -
     - :kbd:`True`
     - :kbd:`False`
     - :kbd:`["event_status", "==", "termination"]`
     - :kbd:`10`

.. tip::
   | The rule name and the rule label name can be set arbitrarily. Choose names that are easy to understand.
   | This rule exists to generate the required conclusion event, so no action is selected.
   | Set a conclusion label that makes the event easy to identify.

Checking the result
-------------------
| Now, let's check on the :menuselection:`Event Flow` screen the process from the rule settings to the occurrence of the conclusion event.

| On the :menuselection:`OASE --> Event --> Event Flow` screen, you can see the events occurring in chronological order.
| Also confirm that the label set in the :menuselection:`Rule` is assigned to the conclusion event with the short TTL.

.. figure:: /images/learn/quickstart/oase/OASE_advanced2_sorry-switch-back/OASE_advanced2_sorry-switch-back_結果確認.gif
   :width: 1200px
   :alt: Event flow - Conclusion event
