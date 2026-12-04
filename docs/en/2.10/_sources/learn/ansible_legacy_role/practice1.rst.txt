=======================================
User Management (Exercise)
=======================================

| In this scenario, let's make it possible to manage users on the web server built up to the :doc:`previous scenario <scenario3>`.
| The following two Ansible Role packages are used.

- `User settings <https://github.com/exastro-playbook-collection/OS-RHEL8/tree/master/RH_user/OS_build>`_
- `Group settings <https://github.com/exastro-playbook-collection/OS-RHEL8/tree/master/RH_group/OS_build>`_

Problem
=======

| Use Exastro IT Automation to manage the users shown below.
| In doing so, make it possible to perform not only user management but also hostname configuration and package management together.

.. list-table:: User information
  :widths: 10 10 10 10
  :header-rows: 1

  * - User name
    - User ID
    - Group name
    - Login password
  * - wwwuser01
    - 10001
    - www
    - password01
  * - wwwuser01
    - 10002
    - www
    - password02
  * - appuser01
    - 20001
    - app
    - password01
  * - appuser01
    - 20002
    - app
    - password02


Answer
======

| :doc:`answer1`
