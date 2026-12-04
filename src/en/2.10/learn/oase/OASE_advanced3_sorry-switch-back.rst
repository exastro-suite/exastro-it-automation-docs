==========================================
About Events That Are No Longer Needed (2)
==========================================

Summary of the situation
========================

| In the previous section, :doc:`OASE_advanced2_sorry-switch-back`, a solution using an existing filter was proposed.
| Here, let's consider a solution using a filter that corresponds to the events that are no longer needed.

| For example, in this scenario, a setting was made to assign the label ["event_status", "progress"] to events that are waiting for the occurrence of a subsequent event.
| If you know this setting in advance, you can handle the situation by creating in advance a filter that detects the label ["event_status", "progress"].

| Also, when there are multiple unnecessary events, you can set things up so that a single rule using this filter handles all of them.
| For example, in this scenario, the preceding conclusion event was referenced when switching back from the Sorry page, but suppose the scale-in is also set up to reference the preceding conclusion event of the scale-out.
| In that case, if the situation is handled manually through to the scale-in without going through OASE, not only the Sorry page switch event but also the scale-out event becomes unnecessary.
| This setting is useful in cases like this, where multiple events need to be made to expire.

Rule settings
=============

| Now, let's actually configure the filter and the rule.

Configuring the filter
----------------------

| Configure the :menuselection:`Filter` from :menuselection:`OASE --> Rule --> Filter`.

| Click the :guilabel:`Register` button and add the following filter settings.

.. figure:: /images/learn/quickstart/oase/OASE_advanced3_sorry-switch-back/OASE_advanced3_sorry_switch-back_フィルター設定詳細画面.png
   :width: 1200px
   :alt: Filter

.. list-table:: Filter setting values
   :widths: 10 10 10 10
   :header-rows: 1

   * - Enabled
     - Filter name
     - Filter condition
     - Search method
   * - :kbd:`True`
     - :kbd:`kill_event`
     - :kbd:`["event_status", "progress"]`
     - :kbd:`Queuing`

| When you have finished entering the values, click the :guilabel:`Edit Confirm` button to register.

.. tip::
   | The filter name can be set arbitrarily. Choose a name that is easy to understand.
   | Setting the search method to "Queuing" makes it possible to handle multiple unnecessary events.

Creating the rule
-----------------

| Let's create a rule that uses the filter "kill_event" as its condition and sets the TTL to the minimum value.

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
     - :kbd:`kill_event`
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
| Confirm that, starting from the oldest, the events with ["event_status", "progress"] are replaced by events with ["event_status", "==", "termination"].

.. figure:: /images/learn/quickstart/oase/OASE_advanced3_sorry-switch-back/OASE_advanced3_sorry-switch-back_結果確認.gif
   :width: 1200px
   :alt: Event flow - Conclusion event
