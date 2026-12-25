=====================================================================
The Event TTL Problem When Multiple Conditions Are Set in a Rule
=====================================================================

Summary of the situation
========================

| As the Sorry page switch-back settings show, you can set multiple filters as the conditions of a rule.
| For the conditions to be satisfied, however, the events detected by each filter must be within their TTL.

| For example, in this scenario, the subsequent event in which the number of requests recovers to within the threshold must occur within the TTL of the preceding conclusion event of switching to the Sorry page.
| In many cases, however, you cannot know exactly when the subsequent event will occur.

| The following two methods are effective for dealing with such situations.

1. Make the TTL as long as possible

 | The TTL can be set up to 2147483647 seconds (about 68 years).
 | By setting it with a margin, you can avoid the event timing out before it is evaluated by the rule.

1. When the TTL has elapsed, generate a conclusion event with the same label again

  | To be detected by the filter used as a rule condition, it is enough that an event with the same label exists within its TTL.
  | Therefore, when the TTL of an event that has already occurred is about to expire, you can handle cases where the timing of the subsequent event is not known exactly by continuing to

  | "generate a new event with the same label until the required subsequent event occurs".

  | To keep generating events with the same label, you can set up a loop of event generation and detection by a filter.
  | Specifically, it works as follows.

  1. Create a filter that detects "Label A" and a rule that uses that filter as its condition. In that rule, configure the conclusion event to inherit the "Label A" assigned to the original event.
  2. An event with "Label A" occurs.
  3. It is detected by the filter created in step 1, and according to the rule, an event with "Label A" occurs  →  return to step 2.
  4. Steps 2 and 3 form a loop, and events with "Label A" continue to occur.

Creating labels
---------------
| Create the label used as the conclusion label for the looped events that are waiting for the subsequent event.

| Create the labels from :menuselection:`OASE --> Label --> Label Creation`.

| Click the :guilabel:`Register` button and add the following label settings.

.. figure:: /images/learn/quickstart/oase/OASE_advanced_sorry-switch-back/OASE_advanced_sorry-switch-back_ラベル作成詳細画面.png
   :width: 1200px
   :alt: Label creation screen

.. list-table:: Label creation setting values
   :widths: 10 10
   :header-rows: 1

   * - Label key
     - Color code
   * - :kbd:`event_status`
     -

| When you have finished entering the values, click the :guilabel:`Edit Confirm` button to register.

Rule settings
=============

| In the "Switch back from Sorry page" rule created in the previous scenario, the filter "sorry_switch" is part of the condition.
| Let's create a "Sorry page displayed" rule whose only condition is the filter "sorry_switch".

| Click the :guilabel:`Register` button and add the following rule settings.

.. figure:: /images/learn/quickstart/oase/OASE_advanced_sorry-switch-back/OASE_advanced_sorry-switch-back_ルール設定詳細画面.png
   :width: 1200px
   :alt: Rule

.. list-table:: Rule setting values
   :widths: 10 10 10 10 10 10 20 10 20 10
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
     - :kbd:`Sorry page displayed`
     - :kbd:`Sorry page displayed`
     - :kbd:`1`
     - :kbd:`sorry_switch`
     -
     - :kbd:`True`
     - :kbd:`True`
     - :kbd:`["event_status", "progress"]`
     - :kbd:`3600`

| When you have finished entering the values, click the :guilabel:`Edit Confirm` button to register.

.. tip::
   | The rule name and the rule label name can be set arbitrarily. Choose names that are easy to understand.
   | This rule exists to generate the required conclusion event, so no action is selected.

   | By setting "Event" under "Label Inheritance" to "true", the conclusion label can inherit the labels of the original event detected by the filter "sorry_switch".
   | Setting a label that indicates the nature of the conclusion event as the conclusion label makes it easier to distinguish events.

| When the same filter is part of the conditions of another rule, OASE waits until the TTL of the related event to see which rule's conditions are matched.
| When it is uniquely determined which rule matches, the matching rule is applied.

| As a result, when a conclusion event with the labels [["page", "==", "sorry"], ["_exastro_type", "==", "conclusion"]] that match the filter "sorry_switch" occurs, the following happens.

.. note::
   |  The label ["_exastro_type", "==", "conclusion"] is a default label that the system assigns to conclusion events.

1. Until the TTL of that event elapses, OASE waits to evaluate whether it follows the "Switch back from Sorry page" rule or the "Sorry page displayed" rule.

 | If the conditions of "Switch back from Sorry page" are met, it operates according to the "Switch back from Sorry page" rule.

 | The conditions of the "Switch back from Sorry page" rule are met = an event that matches the other condition, the filter "request_range_max", occurs

2. If the conditions of the "Switch back from Sorry page" rule are not met by the time the TTL elapses, the event becomes subject to evaluation by the "Sorry page displayed" rule, and a conclusion event is generated again according to that rule.

.. warning::
   | If the TTL is made shorter than necessary, as in the following image, the number of times events are generated in the loop becomes larger than necessary.
   | Set an appropriate TTL that matches the expected period until the subsequent event that breaks the loop occurs.

.. figure:: /images/learn/quickstart/oase/OASE_advanced_sorry-switch-back/OASE_advanced_sorry-switch-back_結果確認.gif
   :width: 1200px
   :alt: Event flow - Conclusion event
