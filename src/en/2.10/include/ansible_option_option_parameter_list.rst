
| This section describes :menuselection:`Option Parameters` in :menuselection:`Ansible Common --> Interface Information` and :menuselection:`Each Mode --> Movement List`.
| ITA sets the option parameters in the following order of priority. If a parameter that accepts only a single value is defined more than once, the :menuselection:`Option Parameters` in :menuselection:`Each Mode --> Movement List` take effect.

#. | :menuselection:`Option Parameters` in :menuselection:`Each Mode --> Movement List`
#. | :menuselection:`Option Parameters` in :menuselection:`Ansible Common --> Interface Information`

| ▼ When :menuselection:`Execution Engine` in :menuselection:`Ansible Common --> Interface Information` is "Ansible Core" or "Ansible Execution Agent"
|   Enter the option parameters of the ansible-playbook command.
|   For the specifications of the option parameters of the ansible-playbook command, run the following command and refer to the displayed help.

.. code-block:: bash

   ansible-playbook -h

|
| ▼ When :menuselection:`Execution Engine` in :menuselection:`Ansible Common --> Interface Information` is "Ansible Automation Controller" or "Ansible Automation Platform(Cloud)",
|   the option parameters that can be entered are as follows.
|

.. list-table:: List of option parameters that can be specified for Ansible Automation Controller and Ansible Automation Platform(Cloud)
   :widths: 20 30 40 50
   :header-rows: 1
   :align: left

   * - Option parameter
     - How to specify
     - | Setting location in Ansible Automation Controller/
       | Ansible Automation Platform(Cloud)
     - Remarks
   * - | -v
       | --verbose
     - | -v
       | -vv
       | -vvv
       | -vvvv
       | -vvvvv
       | --verbose
     - :menuselection:`Verbosity` in the :menuselection:`Template` is set to the number of v.
     - | - The total number of v is applied
       | - --verbose is the same as -v
       | e.g.: --verbose -vvv is the same as -vvvv
       | - If 6 or more v are specified, it is treated as 5 v
   * - | -f
       | --forks
     - | -f FORKS
       | --forks=FORKS
     - :menuselection:`Forks` in the :menuselection:`Template` is set to the value of FORKS.
     - | - Specify a number for FORKS
       | - If defined more than once, the last defined parameter takes effect
       | e.g.: For -f 1 --forks=10, --forks=10 takes effect
       | - If a value other than a number is specified, an error occurs
   * - | -l
       | --limit
     - | -l SUBSET
       | --limit=SUBSET
     - :menuselection:`Limit` in the :menuselection:`Template` is set to the value of SUBSET.
     - | - SUBSET: A host name in the device list
       | - If defined more than once, the last defined parameter takes effect
   * - | -e
       | --extra-vars
     - | -e EXTRA_VARS
       | --extra-vars=EXTRA_VARS
     - :menuselection:`Extra Variables` in the :menuselection:`Template` is set to the value of EXTRA_VARS.
     - | - EXTRA_VARS: Variable names and specific values in JSON or YAML format
       | e.g.) In JSON format
       |   -extra-vars={"VAR_1":"directory"}
       | e.g.) In YAML format
       |   -extra-vars=VAR_1:directory
       | - If defined more than once, the last defined parameter takes effect
   * - | -t
       | --tags
     - | -t TAGS
       | --tags=TAGS
     - :menuselection:`Job Tags` in the :menuselection:`Template` is set to the value of TAGS.
     - | - TAGS: Tag names
       | - Multiple parameters are allowed
   * - | -b
       | --become
     - | -b
       | --become
     - :menuselection:`Privilege Escalation` in the :menuselection:`Template` is checked.
     - - The parameter takes effect if at least one is specified
   * - | -D
       | --diff
     - | -D
       | --diff
     - :menuselection:`Show Changes` in the :menuselection:`Template` is enabled.
     - - The parameter takes effect if at least one is specified
   * - --skip-tags
     - --skip-tags=SKIP_TAGS
     - :menuselection:`Skip Tags` in the :menuselection:`Template` is set to the value of SKIP_TAGS.
     - | - SKIP_TAGS: Skip tag names
       | - Multiple parameters are allowed
   * - --start-at-task
     - --start-at-task=START_AT_TASK
     - | * --start-at-task is not displayed in the Ansible Automation Controller WebUI.
       | It is handled in the same way as --start-at-task of the ansible-playbook command.
     - - If defined more than once, the last defined parameter takes effect
   * - | -ufc
       | --use _fact_cache
     - | -ufc
       | --use_fact_cache
     - :menuselection:`Enable Fact Storage` in the :menuselection:`Template` is checked.
     - - The parameter takes effect if at least one is specified
   * - | -as
       | --allow_simultaneous
     - | -as
       | --allow_simultaneous
     - :menuselection:`Concurrent Jobs` in the :menuselection:`Template` is checked.
     - - The parameter takes effect if at least one is specified
   * - | -jsc
       | --jobslice_count
     - | -jsc <number of job slices>
       | --job_slice_count=<number of job slices>
     - :menuselection:`Job Slicing` in the :menuselection:`Template` is set to the number of job slices.
     - | - Specify a number for the number of job slices
       | - If defined more than once, the last defined parameter takes effect



| * For the specifications of the option parameters of Ansible Automation Controller, see Job Templates in the User Guide of the official Ansible Automation Controller manual.

