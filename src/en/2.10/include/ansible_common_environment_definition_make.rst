
| For an example of actual use with Ansible Execution Agent, see "`Customizing the Ansible Execution Environment <ansible_ee_custom.html>`_".

| When ITA is installed, a template file and parameter values that allow you to add Python modules and Ansible Galaxy collections are registered in :menuselection:`Execution environment definition template list` and the :menuselection:`Parameter Sheet "Execution Environment Parameter Definition"`.

#. | The specifications of the template file registered in :menuselection:`Ansible Common --> Execution environment definition template list` are as follows.

   - | The file format is "Jinja2".
   - | The file syntax conforms to the definition file "execution-environment.yml" used by ansible-builder. For details, see the manual of `ansible-builder <https://ansible.readthedocs.io/projects/builder/en/latest/usage/>`_.

#. | The list of items of the :menuselection:`Parameter Sheet "Execution Environment Parameter Definition"` registered when ITA is installed is as follows.

   .. figure:: /images/ja/ansible_common/ansible_common_environment_definition_parameter_sheet/ansible_common_environment_definition_parameter_sheet.png
      :width: 800px
      :alt: Parameter Sheet "Execution Environment Parameter Definition"


   .. table:: Parameter Sheet "Execution Environment Parameter Definition"
      :align: left

      +-------------------------------------+------------------------------------------------------------------------------------------------------+------------+----------------+------------------------------------------+
      | Item                                | Description                                                                                          | Required   | Input method   | Constraints                              |
      +=====================================+======================================================================================================+============+================+==========================================+
      | execution_environment_name          | Enter the name of the record.                                                                        | Yes        | Manual input   | Maximum length of 255 bytes              |
      +-------------------------------------+------------------------------------------------------------------------------------------------------+------------+----------------+------------------------------------------+
      | python_requirements_file            | Enter a file that lists the Python packages you want to additionally install in the execution        | Yes        | File selection | Maximum size of 100 MB.                  |
      |                                     | environment (container) with the pip command.                                                        |            |                | Do not input an empty file;              |
      |                                     |                                                                                                      |            |                | it causes an error when                  |
      |                                     |                                                                                                      |            |                | ansible-builder runs.                    |
      +-------------------------------------+------------------------------------------------------------------------------------------------------+------------+----------------+------------------------------------------+
      | galaxy_requirements_file            | Enter a file that lists the collections you want to additionally install in the execution            | \-         | File selection | Maximum size of 100 MB.                  |
      |                                     | environment (container) with ansible-galaxy.                                                         |            |                | Do not input an empty file;              |
      |                                     |                                                                                                      |            |                | it causes an error when                  |
      |                                     |                                                                                                      |            |                | ansible-builder runs.                    |
      +-------------------------------------+------------------------------------------------------------------------------------------------------+------------+----------------+------------------------------------------+
      | bindep_file                         | Enter a file that lists the Linux modules you want to additionally install in the execution          | Yes        | File selection | Maximum size of 100 MB.                  |
      |                                     | environment (container) with the dnf command.                                                        |            |                | Do not input an empty file;              |
      |                                     |                                                                                                      |            |                | it causes an error when                  |
      |                                     |                                                                                                      |            |                | ansible-builder runs.                    |
      +-------------------------------------+------------------------------------------------------------------------------------------------------+------------+----------------+------------------------------------------+
      | ansible_runner                      | Enter "ansible_runner".                                                                              | Yes        | Manual input   | Maximum length of 255 bytes              |
      +-------------------------------------+------------------------------------------------------------------------------------------------------+------------+----------------+------------------------------------------+
      | image                               | Enter the base image of the execution environment (container).                                       | Yes        | Manual input   | Maximum length of 255 bytes              |
      +-------------------------------------+------------------------------------------------------------------------------------------------------+------------+----------------+------------------------------------------+
      | package_manager_path                | Enter the path of the package management command.                                                    | Yes        | Manual input   | Maximum length of 255 bytes              |
      +-------------------------------------+------------------------------------------------------------------------------------------------------+------------+----------------+------------------------------------------+

#. | Notes when creating or updating the :menuselection:`Parameter Sheet "Execution Environment Parameter Definition"`
   | The notes when creating or updating the :menuselection:`Parameter Sheet "Execution Environment Parameter Definition"` are listed below.
   
   #. | Make the parameter sheet name (rest) a name that begins with "execution_environment_parameter_definition_sheet".
   #. | Select a data sheet as the creation target.
   #. | Include the following item in the items of the parameter sheet.

      .. list-table::
         :header-rows: 1
         :align: left

         * - Item
           - Description
         * - Item name for Rest API
           - execution_environment_name
         * - Input value
           - Record name
         * - Item type
           - String (single line)
         * - Maximum bytes
           - 255


   #. | Enter the parameter sheet name.

      .. tip:: | Supplementary information on what is displayed in :menuselection:`Execution Environment Definition Name` of :menuselection:`Ansible Common --> Execution environment list`
         | The following information is displayed in :menuselection:`Execution Environment Definition Name`.
         | (4) Parameter sheet name / (3) Record name "Item name for Rest API: execution_environment_name"


   #. | Prepare items with the same names as the variables in the template file registered in :menuselection:`Ansible Common --> Execution environment definition template list`.
      | The item names of the parameter sheet are embedded into the template file as variable names, and the set values as variable values.

      .. image:: /images/ja/diagram/ansible_common_environment_definition_make.png
         :width: 800px
         :align: center
         :alt: Relationship diagram between the template file used in Execution environment definition template list and the parameter sheet used in Execution Environment Parameter Definition

      | Relationship diagram between the template file used in Execution environment definition template list and the parameter sheet used in Execution Environment Parameter Definition


.. note:: | **Notes when changing Python in the execution environment definition file to python3.11 and running locally**
   | When updating Python in the template file to python3.11, also update the value of ``ansible_python_interpreter`` in
   | :menuselection:`Inventory File Additional Options` of the device "localhost" for local execution registered in :menuselection:`Ansible Common --> Device List`
   | from ``/usr/bin/python3`` to ``/usr/bin/python3.11``.

   e.g.) When "python3.11" is specified in the template file

   .. code-block:: yaml

      # Example of a template file registered in Execution environment definition template list (excerpt)
      # (omitted)
      dependencies:
        # (omitted)
        python_interpreter:
          package_system: "python3.11"
          python_path: "/usr/bin/python3.11"

      additional_build_steps:
        append_base:
          - RUN /usr/bin/python3.11 -m pip install --upgrade pip

      # (omitted)

   .. code-block:: yaml

      # Example of the inventory file additional options of the device "localhost" in the device list
      ansible_python_interpreter: /usr/bin/python3.11
      ansible_connection: local

