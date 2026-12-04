==============
Host Group
==============


| This page is a learning resource for the basic operations and techniques of Exastro IT Automation, following a scenario.
| Using the host group function, you will learn about host groups through the example of specifying different parameters for multiple target hosts in a single Conductor execution.


Prerequisites
=============

| The conditions required to operate this scenario are as follows.

1. A total of four workable servers (RHEL8) are available.
2. The user must be able to log in via ssh and have full operation privileges as a sudoer.
3. A workspace for the work

Scenario flow
=============

| The flow of this scenario is as follows.

1. Parameter design
2. Registering the work procedure
3. Creating the job flow
4. Registering the target of work
5. Registering the operation
6. Host group settings
7. First work execution
8. Registering an additional operation
9. Additional host group settings
10. Second work execution

| First, to execute the work, perform "1. Parameter design", "2. Registering the work procedure", "3. Creating the job flow", and "4. Registering the target of work".
| Next, perform "5. Registering the operation", which is used in "7. First work execution".
| Then, register the host group, perform "6. Host group settings" to define which hosts are targeted by which operation, and perform "7. First work execution".
| Finally, to target only the added host, perform "8. Registering an additional operation" and "9. Additional host group settings", and then perform "10. Second work execution".

Scenario
========

.. .. raw:: html

..    </div>
..    <div id="multiColumnIndex">

.. toctree::
   :maxdepth: 2

   hostgroup

.. .. raw:: html

..    </div>
