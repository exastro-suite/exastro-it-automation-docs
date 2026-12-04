========
Overview
========

What is Exastro IT Automation?
------------------------------

| Exastro IT Automation is an open source framework for digitizing and centrally managing system settings.
| It can manage information about the system configuration, such as device information, setting values, and work history, and can output those values as Excel data.
| It also provides functions to manage or execute system construction and operation settings for each device as workflows, and can be integrated with various platform construction tools.

| In addition, it has an AI assistant function that, by integrating with AI, lets you operate Exastro in natural language without being aware of Exastro's various functions.


Features
--------

| These are the seven features of Exastro IT Automation.

:Multiple interfaces and RBAC:
  | Users can perform operations from three types of interfaces (Web, Spreadsheet, and REST API). Regardless of the interface used, "who did what and when" is recorded.
  |
  | With RBAC (Role-based access control), you can define roles such as developer, worker, and operator,
  | and control what each role can do (view only, update, execute).
:Grouping and version control of parameters:
  | System parameter information can be grouped and its history managed.
:Analyzing IaC and harvesting variables:
  | When Infrastructure as Code (IaC) is uploaded, it is first analyzed for errors. If there are no errors, variable names are harvested from the IaC description and managed.
  | Because variable names are selected from a list, human errors such as typos do not occur.
:Managing IaC as modules to improve reusability:
  | So that IaC (Playbooks, etc.) is not a one-off but can be reused continuously, it can be modularized and assembled at the time of work.
:Connecting and executing multiple automation software:
  | Multiple automation software can be connected to define a single work flow. The input data required for the automation software to run is also generated automatically.
  | Example (for Ansible): Collect and connect the required Playbooks, and create host_vars from the parameters for each node.
:Pioneer mode, the last resort that keeps automation going:
  | When automation is not possible with any Ansible module, inserting manual work halves the benefit of automation.
  | Pioneer mode is provided as the last resort to keep automation going.
  | It is an Ansible module dedicated to Exastro IT Automation. Interactive operation is possible as long as either ssh or telnet is available.
:Real-time monitoring of execution status:
  | We place importance on letting you grasp the execution status in real time, comparably to manual work.
  | Work records are also managed carefully; for example, execution results (work evidence) can be downloaded whenever you need them.


Functions
---------

.. figure:: /images/ja/overview/system_overall.png
   :width: 1200px
   :alt: Overview

:Management console function:
  | The management console controls the users who can use the system (register / update / delete) and the permissions for operation menus (register / update / delete).
  | It also imports and exports the various data managed by Exastro IT Automation.
:Construction material management function:
  | Manages the IaC used by automation software (OSS).
  | In the backend it works with Git, and in the frontend it provides status management for checkout / check-in.
:Basic console function:
  | The basic console provides the functions commonly required when working with Exastro IT Automation.
  | - Registration and management of device information (device list)
  | - Creation, management, and execution of Conductors (job flows)
:Parameter / host group function:
  | Provides functions to centrally manage the system configuration (parameters per host or per host group) and its history.
  | The parameters to be managed can be defined freely.
  | Parameter values can be linked to variables in IaC (Playbooks, etc.).
:Drivers for each automation software:
  | Supports multiple automation software.
  | Provides an interface to control IaC (Playbooks, etc.) for each automation software.
  | The behavior of automation software can be encapsulated in a Movement (unit of work) and linked together as a Conductor (job flow).

  - What is a Movement?

    - | A unit of work, such as construction or configuration of each device using a construction tool.

      .. figure:: /images/ja/overview/movement.png
         :width: 600px
         :alt: Movement

  - What is a Conductor?

    - | A unit of a series of work. It is executed in association with an Operation name.
      | By combining various parts called Nodes, you create a job flow and perform a series of construction and configuration tasks on multiple devices.

      .. figure:: /images/ja/overview/conductor.png
         :width: 600px
         :alt: Conductor

  - What is an Operation?

    - | A unit of work execution. Work schedules, execution history, and so on can be managed.

      .. figure:: /images/ja/overview/operation.png
         :width: 600px
         :alt: Operation

