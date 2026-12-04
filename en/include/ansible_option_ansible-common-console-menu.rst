
| The list of Ansible Common menus is shown below.

.. list-table::  Ansible Common Menu/Screen List
   :widths: 2 6 20
   :header-rows: 1
   :align: left

   * - No
     - Menu/Screen
     - Description
   * - 1
     - Device List
     - Manages information on the devices targeted by jobs.
   * - 2
     - Interface Information
     - | Selects which execution engine to use among Ansible Core, Ansible Automation Controller, and Ansible Execution Agent, and \
         manages the connection interface information to the server of the execution engine.
   * - 3
     - Ansible Automation Controller Host List
     - Manages the information required to execute the RestAPI of Ansible Automation Controller and the information required to transfer build materials to Ansible Automation Controller.
   * - 4
     - Global variable list
     - Manages the variables and specific values commonly used in the Playbooks and dialog files of each mode.
   * - 4
     - Global variable list (sensitiv)
     - | Manages the variables and specific values commonly used in the Playbooks and dialog files of each mode.
       | Global variables registered here are stored encrypted and are used through ansible-vault when Ansible is executed.
   * - 5
     - File list
     - Manages the material files and embedded variables commonly used in the Playbooks and dialog files of each mode.
   * - 6
     - Template Management
     - Manages the template files and embedded variables commonly used in the Playbooks and dialog files of each mode.
   * - 7
     - Execution environment definition template list
     - Manages the template file of the execution environment definition file (execution-environment.yml) used when building an execution environment (container) with ansible-builder in Ansible Execution Agent.
   * - 8
     - Execution environment list
     - Manages the association between the template file of the execution environment definition file (execution-environment.yml) used when building an execution environment (container) with ansible-builder in Ansible Execution Agent and the parameter sheet in which the parameters to be embedded in the template are defined.
   * - 9
     - Agent list
     - You can view the agent name and version information of Ansible Execution Agents connected to ITA.
   * - 10
     - Not managed variable list
     - Manages variables extracted from the "variable extraction target materials" that you do not want to be displayed in :menuselection:`Movement name:Variable name` of :menuselection:`Each Mode --> Substitution Value Auto-Registration Settings`.
   * - 11
     - Common variable use list (\*1)
     - You can view which materials ( :menuselection:`Ansible-Legacy --> Playbook files` , :menuselection:`Ansible-Pioneer --> Dialog File Library` , :menuselection:`Ansible-LegacyRole --> Role package list` ) use the variables registered in :menuselection:`Ansible Common --> Global variable list` , :menuselection:`Ansible Common --> Global variable list (sensitiv)` , :menuselection:`Ansible Common --> File list` , and :menuselection:`Ansible Common --> Template Management` .
   * - 12
     - Materials for Ansible Automation Platform (Cloud) Integration
     - An internal processing menu used during job execution when Ansible Automation Platform (Cloud) is specified as the execution engine. It automatically registers and manages resources.



