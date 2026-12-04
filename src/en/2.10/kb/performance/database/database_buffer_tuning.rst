==========================================================
Tuning the MariaDB Buffer Pool Size
==========================================================

Overview
========

| The Buffer Pool is an area for keeping frequently accessed data in memory, and a sufficient size must be secured to maintain stable performance.
| In this case, the analysis of statistics showed that the capacity of this Buffer Pool was insufficient.
| This document therefore introduces the investigation that led to the judgment that the capacity was insufficient, and a case in which the Buffer Pool size was reviewed based on the memory usage.

.. warning::
 | The optimal Buffer Pool size differs for each system depending on the data size and the access characteristics of the application.
 | In addition, tuning the Buffer Pool is not completed with a single adjustment.
 | It is important to repeat the cycle of "change the size -> run the processing -> check the statistics," and to keep checking the statistics after the adjustment to maintain an appropriate size.

Prerequisites
=============
- ITA version: 2.8.0
- Platform version: 1.12.0
- Installation environment: Kubernetes
- DB: MariaDB
- Storage engine: InnoDB
- MariaDB memory size: 16GB
- Buffer Pool size: 2GB

Checking the Buffer Pool Status
===============================

| To understand how the Buffer Pool is used, the following two statistics were analyzed this time.


.. list-table::
   :header-rows: 1
   :widths: 32 54
   :align: left

   * - | Statistic
     - | Description
   * - | ``Innodb_buffer_pool_pages_free``
     - | Number of free pages in the Buffer Pool. A value close to 0 indicates that there is little free space in the Buffer Pool.
   * - | ``Innodb_buffer_pool_wait_free``
     - | Number of times the system tried to secure a free page to read new data, but there was none and it had to wait for one to be freed.
       | If this value keeps increasing, it means the Buffer Pool is insufficient.

.. note::
 | Obtain the statistics while the expected processing load is applied, such as during normal operation.


| To check these values, the following command was executed four times in total during normal operation.

.. code-block:: 

   SHOW GLOBAL STATUS;


Execution example (output image):

.. code-block:: text

   +--------------------------------+-------+
   | Variable_name                  | Value |
   +--------------------------------+-------+
   |  Innodb_buffer_pool_pages_free |  0    |
   |  Innodb_buffer_pool_wait_free  |  1987 |
   +--------------------------------+-------+


| Results

- ``Innodb_buffer_pool_pages_free`` changed as 1, 0, 0, 702. In three of the four measurements the number of free pages was 1 or less, which means there were extremely few free pages.
- ``Innodb_buffer_pool_wait_free`` kept increasing as 1859, 1886, 1987, 2205, which means waits for securing free pages were occurring.

| From the above, it was judged that the free space in the Buffer Pool was exhausted.
| When waits for securing free pages occur, page reads are delayed, which causes query execution speed to decrease.


Checking Memory Usage
=====================

| To check whether there is enough spare memory to expand the Buffer Pool, the memory usage of the MariaDB Pod was investigated.
| 
| In a Kubernetes environment, the memory usage of a Pod cannot be obtained by default, so Metrics Server was installed and the following command was executed.

.. code-block:: 

   kubectl top pod -n <namespace>

| From the list of Pods displayed by the above command, check the usage of the MariaDB Pod.
| 16GB is allocated to the MariaDB Pod, but the actual memory usage was confirmed to be 3 to 4GB (there is sufficient spare memory to expand the Buffer Pool).

Approach to Setting the Size
============================

| The Buffer Pool size is set with ``innodb_buffer_pool_size``.
| The current memory size is 16GB and the recent memory usage is 3 to 4GB, so it is considered that there is about 12GB of free memory.
| Based on this surplus memory, the policy was to expand the size step by step from the current 2GB.

First stage (4GB)
-----------------

| The total data size in MariaDB (the sum of all table sizes) was about 8.5GB (*), so about half of it, 4GB, was set as the initial expansion size.
| (In this case, DB access was distributed across many tables and the access pattern was not biased toward specific data, so about half of all data was used as one guideline.)

| \*The total data size was calculated from the sum of the table sizes obtained with the following SQL.
| Note that ``t_audit_log`` is huge and puts a load on the system during measurement, so it was excluded in this case.

.. code-block:: sql

   SELECT
       table_schema AS 'Database name',
       table_name   AS 'Table name',
       table_rows   AS 'Number of records',
       ROUND((data_length + index_length) / 1024 / 1024, 2) AS 'Size (MB)'
   FROM
       information_schema.TABLES
   WHERE
       table_schema NOT IN ('information_schema', 'mysql', 'performance_schema', 'sys')
       AND table_name != 't_audit_log'
   ORDER BY
       table_schema, table_name;

| Based on the approximately 8.5GB obtained above, about half of it was set as the initial expansion size.

::

   8.5GB × about 50% ≒ 4GB

| After changing the size in the first stage, obtain the statistics shown in the ``Checking the Buffer Pool Status`` section again, and repeat the same cycle until waits no longer occur, proceeding with the tuning step by step.


Summary
=======

| In this case, a Buffer Pool shortage was confirmed through the statistics, and the policy was to expand the Buffer Pool size step by step, given that there was spare memory.
| The Buffer Pool size is not something to set once and finish. It is necessary to keep obtaining statistics and consider tuning in response to changes in usage.
