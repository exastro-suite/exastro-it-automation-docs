=================================================================
Affinity / Resource Request and Limit Configuration
=================================================================

Overview
========

| In a Kubernetes environment, if the available memory of a Node runs short, OOMKill or Eviction may occur, which may cause service outages or processing delays.
| 
| This document introduces a case in which, for the purpose of stable operation of Exastro ITA and improved availability in the event of a Node failure,
| CPU and memory usage was measured from actual usage and Affinity and Resource Request/Limit were configured.
|
| Note that this case is an operating environment centered on OASE, and the resource design focuses on Pods whose processing load increases with OASE processing.

Prerequisites
=============
- ITA version: 2.8.0
- Platform version: 1.12.0
- Installation environment: Kubernetes
- Target environment: Kubernetes Cluster (Node1 to Node3)


Scenario
========
| The following was carried out.

- Measure the actual CPU and memory usage of each Pod
- Set Resource Request/Limit values based on the actual values
- Set Affinity rules for the specified Pods



Obtaining CPU and Memory Usage
------------------------------
| To set the Resource Request/Limit values for each Pod, the CPU and memory usage in the Kubernetes environment was obtained first.
| In a Kubernetes environment, the resource usage of Pods cannot be obtained by default, so Metrics Server was installed, and the following command was run over multiple days to collect the CPU and memory usage of each Pod.

.. code-block:: 

 kubectl top pod -n <namespace>

.. note::
 | Obtain the data while the expected processing load is applied, such as during normal operation.

Resource Request/Limit Configuration Policy
===========================================
| Actual values for multiple days were obtained, and for the Pods with a high processing load due to OASE processing,
| the maximum usage of each of CPU and memory was used as the reference value, and a value with a margin over the actual value was set as the Request. In this case, it was set to 1.3 times the actual value.
|
| Note that if the memory Requests value of MariaDB is set close to the actual value, the following problems may occur.

- | At scheduling time, the Pod may be placed on a Node with little spare resources
- | After placement, other Pods are scheduled and consume the Node's spare resources, so the Pod can no longer handle the increase in memory usage while the DB is running

| Therefore, the memory Requests value of MariaDB was set to about twice the actual value as a guideline, to prevent the Node's spare resources from being exhausted by the scheduling of other Pods.
| For the Limits value, to leave a sufficient margin over the actual value, the default value was used for CPU, and memory was set to about four times the actual value as a guideline.

.. figure:: /images/ja/knowledge/pod_place/pod_resource_limits.drawio.png
   :scale: 80%
   :alt: Pod actual usage and Resource Request/Limit settings

   Pod actual usage and Resource Request/Limit settings

| In addition, the Requests and Limits settings not only secure the amount of resources but also affect the Kubernetes QoS Class.
| When Node memory runs short, the QoS Class determines the priority of Pods to be evicted (Eviction),
| so Request/Limit was set according to the following policy to keep important Pods running stably.

- | ① **Set Requests and Limits to the same value**
  | Treated as Guaranteed QoS. Choose this when stable operation is the top priority.

- | ② **Set different values for Requests and Limits, or set only Requests**
  | Treated as Burstable QoS. It guarantees the minimum required resources, and can use additional resources if the Node has spare capacity.

- | ③ **Not set**
  | Treated as BestEffort QoS, and is evicted first when the Node runs short of resources.

| When Node memory runs short, Pods generally become more likely to be evicted in the order BestEffort, Burstable, Guaranteed.
| In this case, setting **②** was applied to the Pods with a high processing load due to OASE processing (the Pods indicated as ② in the figure above), and the other Pods were left as **③** with no Resource settings.

Resource Configuration Example (Excerpt)
----------------------------------------

Based on the above policy, ``resources.requests`` and ``resources.limits`` were set in the Helm values.yaml.


.. code-block:: yaml

   # MariaDB — Both Requests and Limits are set
   mariadb:
     resources:
       requests:
         memory: "8Gi"
         cpu: "1500m"
       limits:
         memory: "16Gi"
         cpu: "4000m"

   # Examples of OASE-related Pods (only Requests are set)
   ita-api-oase-receiver:
     resources:
       requests:
         memory: "1792Mi"
         cpu: "500m"

   ita-by-oase-conclusion:
     resources:
       requests:
         memory: "1408Mi"
         cpu: "300m"


Affinity Configuration Policy
=============================
| The CPU and memory usage measurements showed that both MariaDB and MongoDB consume a large amount of memory.
| Placing them on the same Node would increase the risk of memory exhaustion, so Affinity rules were set to distribute them.
| In addition, because operation in this case centers on the use of OASE, the customer also wanted Pods with a high processing load to be distributed rather than concentrated on a single Node.
| Based on the above, MariaDB, MongoDB, platform-auth, ita-api-oase-receiver, and ita-by-oase-conclusion were made targets of Affinity rules,
| and were configured to be distributed across the Nodes as shown in the figure below. The other Pods are placed automatically by the standard Kubernetes scheduling.


.. figure:: /images/ja/knowledge/pod_place/pod_placement_normal.drawio.png
   :scale: 90%
   :alt: Pod distribution across Node1 to Node3 (during normal operation)

   Pod distribution across Node1 to Node3 (during normal operation)


| To achieve this placement, the following two types of Affinity rules were used selectively according to the requirements of each Pod.

- | requiredDuringSchedulingIgnoredDuringExecution
  | A mandatory condition. If no Node satisfies the rule, the scheduler cannot schedule the Pod.

- | preferredDuringSchedulingIgnoredDuringExecution
  | A preferred condition. The scheduler gives priority to placing the Pod on a Node that satisfies the rule, but still schedules the Pod even if no Node satisfies the condition.

| In this case, requiredDuringSchedulingIgnoredDuringExecution is used for MongoDB to avoid co-locating it with MariaDB,
| while for the other Pods, preferredDuringSchedulingIgnoredDuringExecution is used so that distributed placement is prioritized to improve availability,
| but the Pods can still start in the event of a Node failure or when the number of Nodes is insufficient.

| By using preferredDuringSchedulingIgnoredDuringExecution, even if a failure occurs on Node3,
| the Pods on Node3 (ita-api-oase-receiver and ita-by-oase-conclusion) are rescheduled to the remaining Nodes and the service can continue, as shown in the figure below.

.. figure:: /images/ja/knowledge/pod_place/affinity_node_failure.drawio.png
   :scale: 90%
   :alt: Pod rescheduling when Node3 fails

   Pod rescheduling when Node3 fails


Affinity Configuration Example
------------------------------
| Based on the above policy, ``podAntiAffinity`` was set in the Helm values.yaml.
| In ``preferredDuringSchedulingIgnoredDuringExecution``, a value from 1 to 100 can be specified for ``weight``, and the larger the value, the higher the priority.

.. code-block:: yaml

   # MongoDB — Prohibit co-location with MariaDB (required)
   mongo:
     affinity:
       podAntiAffinity:
         requiredDuringSchedulingIgnoredDuringExecution:
           - labelSelector:
               matchExpressions:
                 - key: app.kubernetes.io/name
                   operator: In
                   values:
                     - mariadb
             topologyKey: kubernetes.io/hostname

   # MariaDB — Distribution from OASE-related Pods and MongoDB (preferred)
   mariadb:
     affinity:
       podAntiAffinity:
         preferredDuringSchedulingIgnoredDuringExecution:
           - weight: 60
             podAffinityTerm:
               labelSelector:
                 matchExpressions:
                   - key: app.kubernetes.io/name
                     operator: In
                     values:
                       - mongo
                       - platform-auth
                       - ita-api-oase-receiver
                       - ita-by-oase-conclusion
               topologyKey: kubernetes.io/hostname

   # platform-auth — Distribution from MariaDB and ita-api-oase-receiver (preferred)
   platform-auth:
     affinity:
       podAntiAffinity:
         preferredDuringSchedulingIgnoredDuringExecution:
           - weight: 95
             podAffinityTerm:
               labelSelector:
                 matchExpressions:
                   - key: app.kubernetes.io/name
                     operator: In
                     values:
                       - mariadb
               topologyKey: kubernetes.io/hostname
           - weight: 90
             podAffinityTerm:
               labelSelector:
                 matchExpressions:
                   - key: app.kubernetes.io/name
                     operator: In
                     values:
                       - ita-api-oase-receiver
               topologyKey: kubernetes.io/hostname

   # ita-api-oase-receiver — Distribution from MariaDB and MongoDB (preferred)
   ita-api-oase-receiver:
     affinity:
       podAntiAffinity:
         preferredDuringSchedulingIgnoredDuringExecution:
           - weight: 95
             podAffinityTerm:
               labelSelector:
                 matchExpressions:
                   - key: app.kubernetes.io/name
                     operator: In
                     values:
                       - mariadb
               topologyKey: kubernetes.io/hostname
           - weight: 90
             podAffinityTerm:
               labelSelector:
                 matchExpressions:
                   - key: app.kubernetes.io/name
                     operator: In
                     values:
                       - mongo
               topologyKey: kubernetes.io/hostname

   # ita-by-oase-conclusion — Distribution from MariaDB and MongoDB (preferred)
   ita-by-oase-conclusion:
     affinity:
       podAntiAffinity:
         preferredDuringSchedulingIgnoredDuringExecution:
           - weight: 95
             podAffinityTerm:
               labelSelector:
                 matchExpressions:
                   - key: app.kubernetes.io/name
                     operator: In
                     values:
                       - mariadb
               topologyKey: kubernetes.io/hostname
           - weight: 70
             podAffinityTerm:
               labelSelector:
                 matchExpressions:
                   - key: app.kubernetes.io/name
                     operator: In
                     values:
                       - mongo
               topologyKey: kubernetes.io/hostname


Summary
=======

| In this case, podAntiAffinity, resources.requests, and resources.limits were set in the Helm values.yaml.
| This is expected to maintain stable operation and improve availability when a Node failure occurs.
| The optimal setting values change with usage and fluctuations in data volume, so it is important to monitor CPU and memory usage regularly and review the settings continuously.
