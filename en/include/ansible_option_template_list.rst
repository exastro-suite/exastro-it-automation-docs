:orphan:

.. tip:: | **Notes on variable definitions**
   | The notes on variable definitions are as follows.

   .. table:: Notes on variable definitions
      :widths: 10 30
      :align: left

      +----------------------------+------------------------------------------------------------------------------+
      | Type                       | Notes                                                                        |
      +============================+==============================================================================+
      | Normal variable            | The specific value can be omitted.                                           |
      |                            |                                                                              |
      |                            | e.g.)                                                                        |
      |                            |                                                                              |
      |                            | .. code-block:: yaml                                                         |
      |                            |                                                                              |
      |                            |    VAR_sample_1: none                                                        |
      |                            |    VAR_sample_2:                                                             |
      |                            |                                                                              |
      +----------------------------+------------------------------------------------------------------------------+
      | Multiple-value variable    | The specific value can be omitted.                                           |
      |                            |                                                                              |
      |                            | e.g.)                                                                        |
      |                            |                                                                              |
      |                            | .. code-block:: yaml                                                         |
      |                            |                                                                              |
      |                            |    VAR_sample_1:                                                             |
      |                            |      - none                                                                  |
      |                            |    VAR_sample_2: []                                                          |
      |                            |                                                                              |
      +----------------------------+------------------------------------------------------------------------------+
      | Nested variable            | A hierarchical variable structure can be defined.                            |
      |                            |                                                                              |
      |                            | e.g.)                                                                        |
      |                            |                                                                              |
      |                            | .. code-block:: yaml                                                         |
      |                            |                                                                              |
      |                            |    VAR_sample_1:                                                             |
      |                            |      - item1: none                                                           |
      |                            |        item2:                                                                |
      |                            |    VAR_sample_2:                                                             |
      |                            |      - array:                                                                |
      |                            |          - item1: none                                                       |
      |                            |            item2:                                                            |
      |                            |                                                                              |
      |                            | If a variable with the same name is defined in a default variable            |
      |                            | definition file or similar, the variable definitions must match.             |
      |                            | If the variable definitions do not match, registration results in an error.  |
      +----------------------------+------------------------------------------------------------------------------+
      | Global variable            | The specific value can be omitted.                                           |
      |                            |                                                                              |
      |                            | e.g.)                                                                        |
      |                            |                                                                              |
      |                            | .. code-block:: yaml                                                         |
      |                            |                                                                              |
      |                            |    GBL_sample_1: none                                                        |
      |                            |    GBL_sample_2:                                                             |
      |                            |                                                                              |
      +----------------------------+------------------------------------------------------------------------------+
      | ITA proprietary variable   | No variable definition is required.                                          |
      +----------------------------+------------------------------------------------------------------------------+



.. note:: | **Example of using template embedded variables**

   | When describing a template registered in Template Management in a Playbook, write the template embedded variable name in the relevant parameter. If the template embedded variable name is not used, write the variable registered in the Substitution Value Auto-Registration Settings or the path of the relevant file.

   | * If a file name contains spaces or the like and is not properly enclosed in quotation marks, an error may occur during job execution.

   | e.g.) When placing the hosts file registered in Template Management under /etc/ on the target server by using a template embedded variable

   #. | Register the hosts file from the Template Management menu as shown below.

      .. list-table:: Registered content in Template Management
         :widths: 30 40
         :header-rows: 1
         :align: left

         * - Template embedded variable name
           - Template material
         * - TPF_hosts
           - hosts


   #. | Write the Playbook as shown below.
      | * Also specify the file name in dest. If no file name is specified, the file is processed with a name in which the ITA management number is prefixed to the file name of the registered template material.
      |   For example, if dest=/etc/ is specified, the file name becomes /etc/<10-digit number>_hosts.

      | **Playbook description**


      .. code-block:: yaml

         - template: src='{{ TPF_hosts }}' dest=/etc/hosts
