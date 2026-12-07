=============================================
Requesting a Survey of the Actual Environment
=============================================

Overview
--------

To match the design document to the actual environment, you need the actual values of device OS and specifications. This time, the AI Assistant feature investigated the state of the devices and wrote the results into the design document. The investigation showed that the specifications of 04 were small for its role, so the environment team was asked to upgrade it.
This section introduces the flow of having the state of the environment investigated.

Procedure
---------

The person who writes the design document proceeds in the following order.

1. Decide the items to investigate. This time: OS, CPU, memory, disk, and address
2. Have the AI Assistant feature investigate. It can investigate the devices that can be connected from ITA
3. The AI Assistant feature writes the results into the design document. The person who writes the design document checks the content. This time, the OS (RHEL 9.4, AlmaLinux 9.7), specifications, and addresses were written
4. Check whether the specifications are sufficient for the roles in the design document. This time, the specifications of 04 (the integration gateway, the device where the ITA agent is placed) were small
5. If they are insufficient, make a request to the environment team. This time, 04 was upgraded

The specifications of 04 changed as follows.

.. list-table::
   :header-rows: 1

   * - Item
     - Before upgrade
     - After upgrade
   * - CPU
     - 1 core
     - 4 cores
   * - Memory
     - About 1.9 GB
     - About 7.5 GB (8 GB was requested)
   * - Disk
     - About 19 GB
     - 100 GB (about 99 GB as seen from the OS)

..

Points to Note
--------------

-  The AI Assistant feature can investigate only the devices that can be connected from ITA. For matters that only the environment team knows, such as rules and the usage of other systems, check with the environment team (see ":doc:`/kb/ai_assistant/design/03_constraints`").
-  Have the investigation results written into the design document. If they turn out to differ from the actual devices, have the description in the design document corrected.
-  Write the requested values and the actually confirmed values separately. This time, 8 GB of memory was requested, but the actually confirmed value was about 7.5 GB.

