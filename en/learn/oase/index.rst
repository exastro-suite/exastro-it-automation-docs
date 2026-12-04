=====================================
Event Integration - OASE
=====================================

| In this scenario, as a simple example, you will learn the basic operations of OASE through operation and maintenance based on the number of requests, as described below.
| Operation and maintenance according to the number of requests is used as the example, but you can also perform operation and maintenance based on various other events. Please understand that this scenario is just one of many possible operation and maintenance patterns.

| This scenario assumes the following situation.

.. figure:: /images/learn/quickstart/oase/index/OASE_構成図.png
   :width: 1200px
   :alt: OASE configuration diagram

1. The threshold is 50 requests/min per instance.
2. Normally, one instance is running.
3. The load balancer (LB) in front of the web servers is monitored, and the total number of requests to the web servers is notified by email.
4. When the number of requests reaches the threshold, scale out.
5. The upper limit for scale-out is three instances. If the number of requests exceeds that, switch to the Sorry page.
6. When the number of requests recovers to within the threshold, switch back.

| Configure OASE so that the maintenance work in items 4, 5, and 6 is performed in response to events, using the email notifications about the number of requests as events.

| OASE achieves automation through the following flow.

1. Collect events from an external service
2. Assign labels according to the attributes of the collected events
3. Automatically execute maintenance work when the labels match the conditions

| The emails that notify the number of requests are assumed to have the following content.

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

| First, learn how to respond when the number of requests exceeds the threshold, and then, in the exercises, try configuring the response to the number of requests recovering to within the threshold by yourself.

Prerequisites
=============

| The conditions required to operate this scenario are as follows.

1. OASE is installed
2. A workspace for the work
3. An email account
4. Various Conductors and operations

.. tip::
   As the scenario progresses, Conductors and operations with the following names are required.

.. list-table:: Conductor names and operation names
   :widths: 150
   :header-rows: 0

   * - Instance scale-out
   * - Instance scale-in
   * - Switch to Sorry page
   * - Switch back from Sorry page

About the work to be automated
==============================

| In this scenario, the following maintenance work is executed automatically.

- Work A: Scale out the instances
- Work B: Switch to the Sorry page
- Work C: Scale in the instances
- Work D: Switch back from the Sorry page

Scenario flow
=============

| OASE is configured through the following flow.

1. Event collection settings

   | - Configure which external service to collect events from

2. Label settings

   | - Settings for the labels assigned to identify the collected events

3. OASE Agent settings

   | - Settings for the OASE Agent that collects events from the external service

4. Rule settings

   | - Settings for executing maintenance work based on the collected events

| Now, let's configure OASE concretely for each piece of work.

Scenario
========

.. .. raw:: html

..    </div>
..    <div id="multiColumnIndex">

.. toctree::
   :maxdepth: 3
   :numbered: 4

   OASE_scenario1_index
   OASE_scenario2_index

.. .. raw:: html

..    </div>
