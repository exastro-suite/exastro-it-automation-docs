=====================================================
Upfront Design When Configuring OASE
=====================================================

Organizing the conditions for executing actions
===============================================

| Now let's think about the specific settings.

| Looking at the situations in which actions are executed, you can see that they are conditioned as follows.

 | What kind of notification arrived while how many instances were running

| In other words, the filters used as the conditions when setting up rules only need to be

- a filter that filters by how many instances are running
- a filter that filters by what kind of notification arrived

Organizing the situations in which each pattern is established
--------------------------------------------------------------

| However, some of the patterns combine two kinds of situations:

 | the case established by the situation when the notification arrived and the content of the notification
 | the case established as a result of an action executed due to the arrival of a notification

| For example, consider the case where the situation of

- Pattern 2: With 2 instances, request count exceeded notification: 100/150

| is established.

| First, there is the case where

 | a request count exceeded notification of 100/150 arrives while 2 instances are running.

| But that is not all. There is also the case where

 | a request count exceeded notification of 100/150 arrives while 1 instance is running, and a scale-out action has been executed once.

| In the latter case, the behavior is as follows.

| If a request count exceeded notification saying that the threshold of 100 requests/min was exceeded arrives while one instance is running,

  | 1 instance running + threshold of 100 requests/min exceeded  ⇒  scale out to 2 instances
  | 2 instances running + threshold of 100 requests/min exceeded  ⇒  scale out to 3 instances

| In this way, after the situation of

- Pattern 1: With 1 instance, request count exceeded notification: 50/100/150

| is established and its action is executed, the situation of Pattern 2 is established,
| and the scale-out action is executed twice.

| As described above, depending on the pattern, you need to set conditions that can filter both of the following two situations.

 | (1)  Notification content  +  the situation before the notification arrived
 | (2)  Notification content  +  the situation after the action of the previous pattern was executed

| So which patterns actually require such conditioning?

| They are

 - Pattern 2: With 2 instances, request count exceeded notification: 100/150
 - Pattern 3: With 3 instances, request count exceeded notification: 150
 - Pattern 5: With 3 instances, request count recovered notification: 50/100
 - Pattern 6: With 2 instances, request count recovered notification: 50

| In each of these, an action in the next pattern is required depending on the threshold of the notification in the previous pattern.


How to implement the conditions and points to note
==================================================

| (1) can be achieved by filtering from the notification email event and the conclusion event, as configured in :doc:`OASE_answer_sorry-switch-back`.

| Now, let's think about how to filter

 | (2)  Notification content  +  the situation after the action of the previous pattern was executed

How to filter on the notification content
-----------------------------------------

| In (2), the notification email event has already been filtered when the previous pattern was established.

| An event that has been filtered once by a filter cannot be filtered again as a condition of another rule.

| Therefore, to refer to the notification content in (2), you need to configure "Label Inheritance", which was used in :doc:`OASE_advanced_sorry-switch-back`.

| With this setting, the conclusion event of the previous pattern inherits the labels from the notification email event that it originated from.

| Since the inherited labels that indicate the notification content can be filtered in (2), the condition can be satisfied from the labels of the conclusion event of the previous pattern.

How to filter on the situation after the action of the previous pattern was executed
------------------------------------------------------------------------------------

| For this, you use a filter that filters by how many instances are running.

| When a scale-out or scale-in action is executed, the number of running instances changes.

| Therefore, in both (1) and (2), "how many instances are currently running" is filtered from the immediately preceding conclusion event.

| It might therefore seem sufficient to set the number of running instances after the scale-out or scale-in action as the value of the conclusion label.

Points to note about "How to filter on the situation after the action of the previous pattern was executed"
-----------------------------------------------------------------------------------------------------------

| However, looking at the number of instances used as conditions in each pattern, there are patterns whose instance counts overlap, such as

- Pattern 2: With 2 instances, request count exceeded notification: 100/150
- Pattern 6: With 2 instances, request count recovered notification: 50

| As a result, the "filter that filters the situation in which 2 instances are running" would be used in each of these rules.

| In that case, because of the specification confirmed in :doc:`OASE_advanced_sorry-switch-back`, OASE would wait until the TTL of the related event elapses before deciding which rule is applied.

| Because the event is filtered in the next step, the TTL of the conclusion event needs to be set long.

| The action would then be executed only after waiting for that long TTL of the conclusion event to elapse.

| This time, a rule must be applied and its action executed as soon as its conditions are met, so you need to set the filters used as conditions so that they do not overlap with those of other rules.

| By assigning a label that indicates each pattern to the conclusion event, and filtering on the label that indicates the number of instances and on everything other than the pattern itself,
| the conditions of each pattern become unique to that pattern, and the action is executed as soon as those conditions are met.

| However, when you configure "Label Inheritance", in

- Pattern 3: With 3 instances, request count exceeded notification: 150

| the number of running instances after the action does not change, unlike actions such as scale-out and scale-in.

| As a result, the labels assigned to the conclusion event are those that were assigned to the original event,

 | the label indicating that the number of running instances is 3
 | the label indicating the notification content: request count exceeded notification: 150

| plus the newly added

 | label indicating "Switch to Sorry page"
 | label indicating that this is a conclusion event of "Pattern 3"

| If left as is, both of the conditions

- Pattern 4: Number of instances: 3, other than Pattern 4
- Pattern 5: Number of instances: 3, other than Pattern 5

| of

- Pattern 4: With 3 instances, request count recovered notification: 50/100/150
- Pattern 5: With 3 instances, request count recovered notification: 50/100

| would be satisfied.

| When a recovery notification arrives after Pattern 3, the Pattern 4 rule must be executed and the system switched back from the Sorry page.

| Therefore, set the Pattern 4 condition as follows so that it does not overlap with the Pattern 5 condition.

- Pattern 4: When switched to the Sorry page, request count recovered notification: 50/100/150

| Also, so that the Pattern 5 condition is not satisfied after Pattern 3, set "Label Inheritance" to "false" in the Pattern 3 rule.

Points to note about "How to filter on the notification content"
----------------------------------------------------------------

| We have now confirmed how to filter on the notification content and the situation.
| You may proceed with the specific settings based on the design so far.

| Related to this, we also explain here a point to note when configuring "Label Inheritance".

| As seen in :doc:`OASE_advanced_sorry-switch-back`, configuring "Label Inheritance" can cause a loop to occur.

| Among the six patterns here, there was a possibility that a loop would occur if "Label Inheritance" was configured in the rule for

- Pattern 3: With 3 instances, request count exceeded notification: 150

| In this pattern, the number of running instances after the action does not change, unlike actions such as scale-out and scale-in.

| Therefore, if no label indicating the pattern is assigned,

| the labels assigned to the conclusion event are those that were assigned to the original event,

 | the label indicating that the number of running instances is 3
 | the label indicating the notification content: request count exceeded notification: 150

| plus the newly added

 | label indicating "Switch to Sorry page"

| As a result, the Pattern 3 condition, "With 3 instances, request count exceeded notification: 150", would be filtered again from the labels inherited from the original event,

| causing an unintended infinite loop.

| This time, no loop occurs because the filters use not only the label indicating the number of instances but also the label indicating the pattern, but please keep in mind that such a possibility exists when thinking about your settings.


Summary
-------

| That concludes our look at OASE design based on this example.

| To summarize, what is important when considering OASE settings is first to organize in advance what situations are possible.
| This makes the conditions for executing actions clear.

| Once you know under what conditions an action is executed, you know how to set labels so that those conditions can be identified.

| Then, by considering how to filter on those labels, the way to configure the rules becomes clear.
| This time, it was necessary to configure "Label Inheritance".

| There were also points to note when making such a setting.
| Checking those points in advance and designing how to avoid them is also important at the design stage.

| Once you have organized things this far, let's look at the specific OASE settings in :doc:`OASE_master_setting`.
