==========================================================
Customizing Probe Settings for Backyard Containers
==========================================================

Overview
========

| Backyard containers are configured with a Liveness Probe and a Startup Probe by default.
| The default value (24 hours: 86,400 seconds) assumes general-purpose operation, but it can be customized in the manifest file to suit your operational requirements.
| This document introduces the procedure for checking the backyard processing cycle and customizing the Probe settings.

.. warning::
  | If the Probe thresholds are set too short, the Probe will be judged as failed even for a temporary processing delay, resulting in more unnecessary restarts.
  | As a result, backyard processing that should proceed may no longer be able to complete, so set the thresholds with sufficient margin relative to the processing cycle.


Prerequisites
=============

- ITA version: 2.8.0
- Platform version: 1.12.0
- Installation environment: Kubernetes


Scenario
========

In this scenario, the Liveness Probe and Startup Probe are configured in the following steps.

1. Check the actual operating cycle of the backyard processing from the logs
2. Determine the setting values based on the cycle
3. Apply the configuration changes

The goal is not to "operate with the default settings" but to "detect stoppages and hang-ups earlier."


Obtaining the Backyard Cycle
============================

| To determine the Probe setting thresholds, check the actual operating cycle of the backyard processing from the logs.
| The backyard container outputs the log message ``Backyard job has started`` for each loop.
| The execution cycle of the backyard processing can be determined from the interval between the timestamps in the log.
|

.. note::
  | The larger the amount of data to be processed, the longer the backyard processing cycle tends to become.
  | Therefore, take measurements with the amount of data expected in actual operation accumulated.

Log acquisition procedure (for ita-by-ansible-execute)
-------------------------------------------------------

Using ``ita-by-ansible-execute`` as an example, the following shows how to check the actual backyard cycle from the kubectl logs.

**1. Check the Pod name**

.. code-block:: bash

   kubectl get pods -n exastro | grep ita-by-ansible-execute

Execution example (output image):

.. code-block:: text

   ita-by-ansible-execute-xxxxxxxxxx-xxxxx   1/1   Running   0   10m

**2. Obtain the timestamps of "Backyard job has started" from the logs**

.. code-block:: bash

   kubectl logs <pod name> -n exastro | grep "Backyard job has started"

Execution example (output image):

.. code-block:: text

   2025-06-01 10:00:00,123 INFO  Backyard job has started
   2025-06-01 10:00:07,456 INFO  Backyard job has started
   2025-06-01 10:00:13,523 INFO  Backyard job has started
   2025-06-01 10:00:21,889 INFO  Backyard job has started
   2025-06-01 10:00:28,456 INFO  Backyard job has started
   2025-06-01 10:00:34,123 INFO  Backyard job has started

**3. Check the differences between timestamps**

| In the above example, the interval between consecutive log entries is about 5 to 8 seconds.

| The cycle may not be constant depending on the container.
| Therefore, adopt the maximum of the measured log intervals as the cycle, and consider the thresholds based on that value.
| The backyard processing cycle of ``ita-by-ansible-execute`` used in the example was about 8 seconds at maximum.

.. code-block:: text

   2025-06-01 10:00:00,123 INFO  Backyard job has started
   2025-06-01 10:00:07,456 INFO  Backyard job has started (difference: 7.333 seconds)
   2025-06-01 10:00:13,523 INFO  Backyard job has started (difference: 6.067 seconds)
   2025-06-01 10:00:21,889 INFO  Backyard job has started (difference: 8.366 seconds)
   2025-06-01 10:00:28,456 INFO  Backyard job has started (difference: 6.567 seconds)
   2025-06-01 10:00:34,123 INFO  Backyard job has started (difference: 5.667 seconds)


Configuration Policy
--------------------
| This scenario assumes a customer requirement to "operate so that failures can be detected within 15 minutes."
| Based on this requirement, the maximum backyard processing cycle was measured, and the measured value was about 8 seconds.
| Therefore, it was determined that even if the Probe threshold is set to 15 minutes (900 seconds), backyard processing that is running normally will not be mistakenly judged as a Probe failure, and the customer requirement can be met.
| 
| Based on the above, this scenario changes the Probe settings as follows.
| By default, the threshold in ``exec.command`` is set to 86,400 seconds (24 hours), ``periodSeconds`` to 10 seconds, and ``timeoutSeconds`` to 30 seconds.
| In this scenario, these are changed to 900 seconds, 5 seconds, and 10 seconds, respectively.
| 
| Note that ``startupProbe`` is a Probe for checking whether ``/tmp/liveness`` has been written at least once after startup.
| Therefore, the three items changed this time (the threshold in ``exec.command``, ``periodSeconds``, and ``timeoutSeconds``) are set to the same values as ``livenessProbe``.
| 
| ``/tmp/liveness`` is updated periodically while the backyard processing is operating normally.
| The Probe refers to this last update time, and judges the Probe as failed if 900 seconds or more have elapsed since the last update (that is, the updates have stopped).
| In addition, a container restart is determined by the number of consecutive failures set in ``failureThreshold``.
| With this configuration, ``livenessProbe`` runs at 5-second intervals, so the container is restarted about 900 seconds after the updates stop, plus up to about 15 more seconds (5 seconds x 3 consecutive failures).



Customization Example
=====================

| Based on the configuration policy, change the manifest file as follows.

.. code-block:: diff

   startupProbe:
     exec:
       command:
         - sh
         - -c
   -     - test "$(cat /tmp/liveness 2>/dev/null || echo 0)" -gt "$(($(date +%s) - 86400))"
   +     - test "$(cat /tmp/liveness 2>/dev/null || echo 0)" -gt "$(($(date +%s) - 900))"
   - timeoutSeconds: 30
   + timeoutSeconds: 10
   - periodSeconds: 10
   + periodSeconds: 5
     successThreshold: 1
     failureThreshold: 30

   livenessProbe:
     exec:
       command:
         - sh
         - -c
   -     - test "$(cat /tmp/liveness 2>/dev/null || echo 0)" -gt "$(($(date +%s) - 86400))"
   +     - test "$(cat /tmp/liveness 2>/dev/null || echo 0)" -gt "$(($(date +%s) - 900))"
   - timeoutSeconds: 30
   + timeoutSeconds: 10
   - periodSeconds: 10
   + periodSeconds: 5
     successThreshold: 1
     failureThreshold: 3


| The flow of abnormality determination with the above settings is as follows.
|
| ``startupProbe`` determines an abnormality after 30 consecutive failures (about 150 seconds) following the 900-second threshold being exceeded,
| and ``livenessProbe`` determines an abnormality after 3 consecutive failures (about 15 seconds) following the 900-second threshold being exceeded.



Parameters (Default Values)
===========================

| The following are the default values set for backyard containers.

.. list-table::
   :header-rows: 1
   :widths: 32 14 54
   :align: left

   * - Parameter
     - Default value
     - Description
   * - Threshold seconds in ``exec.command``
     - 86,400
     - Allowed seconds since the last update of ``/tmp/liveness`` (24 hours)
   * - ``timeoutSeconds``
     - 30
     - Timeout in seconds for each Probe run
   * - ``periodSeconds``
     - 10
     - Probe execution interval (seconds)
   * - ``successThreshold``
     - 1
     - Minimum number of consecutive successes to be considered successful
   * - ``failureThreshold`` (startupProbe)
     - 30
     - Number of failures tolerated at startup (guideline for the default startup grace period: 10 x 30 = about 300 seconds)
   * - ``failureThreshold`` (livenessProbe)
     - 3
     - Number of failures tolerated during operation (guideline for the default restart decision: 10 x 3 = about 30 seconds)


Expected Effects (Varies Depending on Operating Conditions)
============================================================

- **Clearer abnormality detection**

  Using the stoppage of ``/tmp/liveness`` updates as the criterion makes it easier to determine stoppages and hang-ups.

- **Automatic recovery**

  ``livenessProbe`` makes it easier to lead to an automatic restart when an abnormality occurs.


Notes for Operation
===================

- The values after customization are for reference only. The optimal values differ for each environment.
- If the threshold is too long, failure detection will be delayed.
