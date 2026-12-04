==============================================
Switching Back from the Sorry Page (Exercise)
==============================================

| In this scenario, you will automate switching back from the Sorry page, to which the system was switched in the :doc:`previous scenario <OASE_scenario_sorry-switch>`, triggered by the event that the number of requests has recovered to within the threshold.

Problem
=======

| Configure OASE so that the action of switching back from the Sorry page is executed when an event occurs indicating that the number of requests has recovered to within the threshold, as shown below.
| As an advanced exercise, try setting two conditions for executing the switch-back action: the event that the number of requests has recovered to within the threshold, and the fact that the system is currently switched to the Sorry page.

.. list-table:: Notification email list
   :widths: 5 10
   :header-rows: 1

   * - Notification content
     - When the number of requests recovers to within the threshold while switched to the Sorry page
   * - :kbd:`Subject`
     - :kbd:`[info] Requests: Threshold recovery`
   * - :kbd:`Body`
     - | :kbd:`The number of requests has recovered to within the threshold.`
       | :kbd:`RequestCount < 150`

.. danger::
  | Whether the system has been switched to the Sorry page can be determined from the label assigned to the conclusion event of the action that switched to the Sorry page.
  | If the TTL of the conclusion event from switching to the Sorry page has expired, follow :doc:`OASE_scenario_sorry-switch` again to generate the conclusion event of the action that switched to the Sorry page.

Answer
======

| :doc:`OASE_answer_sorry-switch-back`
