=============================================================
The Need for Upfront Design When Configuring OASE
=============================================================

Summary of the current state
============================

| So far, we have gone through the basic way of configuring OASE.
| Here, let's consider why design is needed in advance when configuring OASE.

| First, let's review the underlying configuration.

1. The threshold is 50 requests/min per instance.
2. Normally, one instance is running.
3. The load balancer (LB) in front of the web servers is monitored, and the total number of requests to the web servers is notified by email.
4. When the number of requests reaches the threshold, scale out.
5. The upper limit for scale-out is three instances. If the number of requests exceeds that, switch to the Sorry page.
6. When the number of requests recovers to within the threshold, switch back.

| Configure OASE so that the maintenance work in items 4, 5, and 6 is performed in response to events, using the email notifications about the number of requests as events.

| The emails that notify the number of requests were assumed to have the following content.

.. list-table:: Notification email list
   :widths: 5 10 10
   :header-rows: 1

   * - Notification content
     - Request count exceeded
     - Request count recovered to within threshold
   * - :kbd:`Subject`
     - :kbd:`[alert] Requests: Threshold reached`
     - :kbd:`[info] Requests: Threshold recovery`
   * - :kbd:`Body`
     - | :kbd:`The number of requests has exceeded the threshold.`
       | :kbd:`RequestCount > 150`
     - | :kbd:`The number of requests has recovered to within the threshold.`
       | :kbd:`RequestCount < 150`
   * - :kbd:`Remarks`
     - :kbd:`The value is one of 50, 100, or 150`
     - :kbd:`The value is one of 50, 100, or 150`

| In this kind of configuration, the work to be performed may differ depending on which threshold the notification of a request count exceeded or recovered refers to, and on the situation at the time the notification arrives.
| For example, consider the case where the request count falls to within 50 requests/min from a situation in which the threshold of 150 requests/min was exceeded.
| In that case, you first need to switch back from the Sorry page and then scale in twice.

| The following table summarizes the situations in which notifications occur and the actions to be executed accordingly.

.. list-table:: List of notification emails and the actions executed accordingly
   :widths: 10 10 10 10 10
   :header-rows: 1

   * - Number of instances before notification
     - Notification content
     - Threshold
     - Action
     - Number of actions
   * - :kbd:`1`
     - :kbd:`Request count exceeded notification`
     - :kbd:`50`
     - :kbd:`scale-out`
     - :kbd:`1`
   * -
     -
     - :kbd:`100`
     -
     - :kbd:`2`
   * -
     -
     - :kbd:`100`
     -
     - :kbd:`2`
   * -
     -
     - :kbd:`150`
     - :kbd:`scale-out`
     - :kbd:`2`
   * -
     -
     -
     - :kbd:`Switch to Sorry page`
     - :kbd:`1`
   * - :kbd:`2`
     -
     - :kbd:`100`
     - :kbd:`scale-out`
     - :kbd:`1`
   * -
     -
     - :kbd:`150`
     - :kbd:`scale-out`
     - :kbd:`1`
   * -
     -
     -
     - :kbd:`Switch to Sorry page`
     - :kbd:`1`
   * -
     - :kbd:`Request count recovered notification`
     - :kbd:`50`
     - :kbd:`scale-in`
     - :kbd:`2`
   * -
     -
     - :kbd:`100`
     - :kbd:`scale-in`
     - :kbd:`1`
   * - :kbd:`3`
     - :kbd:`Request count exceeded notification`
     - :kbd:`150`
     - :kbd:`Switch to Sorry page`
     - :kbd:`1`
   * -
     - :kbd:`Request count recovered notification`
     - :kbd:`150`
     - :kbd:`Switch back from Sorry page`
     - :kbd:`1`
   * -
     -
     - :kbd:`100`
     - :kbd:`Switch back from Sorry page`
     - :kbd:`1`
   * -
     -
     -
     - :kbd:`scale-in`
     - :kbd:`1`
   * -
     -
     - :kbd:`50`
     - :kbd:`Switch back from Sorry page`
     - :kbd:`1`
   * -
     -
     -
     - :kbd:`scale-in`
     - :kbd:`2`

| Only one action can be executed per rule.
| Therefore, if you create rules to match the situations above, you need to create a rule for each action that needs to be executed.

| In other words, if you create a rule for each situation every time an event occurs, you would need to create as many as 19 rules in total.

Organizing the situations based on actions
==========================================

| However, there are only the following four actions performed in the various situations.

| Scale out by one instance
| Scale in by one instance
| Switch to the Sorry page
| Switch back from the Sorry page

| If you can group the situations in which the same action is executed as much as possible and create a rule for each group, you can reduce the number of rules and make them easier to manage.

| So let's organize the above situations again by action.

| Situations in which scale-out is executed

- Pattern 1: With 1 instance, request count exceeded notification: 50/100/150
- Pattern 2: With 2 instances, request count exceeded notification: 100/150

| Situation in which switching to the Sorry page is executed

- Pattern 3: With 3 instances, request count exceeded notification: 150

| Situation in which switching back from the Sorry page is executed

- Pattern 4: With 3 instances, request count recovered notification: 50/100/150

| Situations in which scale-in is executed

- Pattern 5: With 3 instances, request count recovered notification: 50/100
- Pattern 6: With 2 instances, request count recovered notification: 50

| The situations can be summarized into the six patterns above.
| If you can create rules that match these six patterns, you can greatly reduce the number of rules.

| This is the reason why, when configuring OASE, upfront design and configuration are needed not only for filters but also for rules.

| Now, let's consider how to achieve this, looking at the specific settings in :doc:`OASE_master_design`.

.. note::
   | In practice, you could also devise the Conductor side to prepare actions that better fit the situation.
   | This scenario merely proposes how to handle it through OASE settings, on the premise of the four actions.
