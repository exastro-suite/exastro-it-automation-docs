==========================================================
Performing Instance Scale-In (Exercise)
==========================================================

| In this scenario, you will automate the scale-in of the instances that were scaled out in the :doc:`previous scenario <OASE_scenario_scale-out>`, triggered by the event that the number of requests has recovered to within the threshold.

Problem
=======

| Configure OASE so that the scale-in action is executed when an event occurs indicating that the number of requests has recovered to within the threshold, as shown below.

.. list-table:: Notification email list
   :widths: 5 10 10
   :header-rows: 1

   * - Notification content
     - When the number of requests recovers to within the threshold with 2 instances running
     - When the number of requests recovers to within the threshold with 3 instances running
   * - :kbd:`Subject`
     - :kbd:`[info] Requests: Threshold recovery`
     - :kbd:`[info] Requests: Threshold recovery`
   * - :kbd:`Body`
     - | :kbd:`The number of requests has recovered to within the threshold.`
       | :kbd:`RequestCount < 50`
     - | :kbd:`The number of requests has recovered to within the threshold.`
       | :kbd:`RequestCount < 100`

Answer
======

| :doc:`OASE_answer_scale-in`
