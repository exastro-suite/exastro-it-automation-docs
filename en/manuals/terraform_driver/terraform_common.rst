=======================
Terraform driver Common
=======================

Introduction
============

| This document describes the functions common to the :doc:`./terraform_cloud_ep` and the :doc:`./terraform_cli` (hereinafter, "Terraform driver").

Overview
========

| This chapter describes Terraform and the Terraform driver.

About Terraform
---------------

| Terraform is an orchestration tool provided by HashiCorp that streamlines infrastructure.
| For infrastructure configurations coded in a language called HCL (HashiCorp Configuration Language), it generates an execution plan and then executes the construction.
| In addition, Terraform Cloud and Terraform Enterprise can manage access policies as code by using Policy as Code.
| For detailed information about Terraform, refer to the Terraform product manual.

About the Terraform driver
--------------------------
| As a function of ITA, the Terraform driver can execute Terraform and retrieve execution logs.
| Module files used for work execution (Plan / Apply) and Policy files used for PolicyCheck can be made into components on ITA and managed so that they can be reused.
| The Terraform driver also allows you to set the variables in a Module from the screen.
| For details, see :ref:`terraform_common_variable_handling`.

.. figure:: /images/ja/diagram/overview.png
   :width: 800px
   :alt: ITA system overview

   ITA system overview

| There are two types of Terraform driver.

-  | **Terraform Cloud/EP driver**
   | For Terraform Cloud or Terraform Enterprise registered in ITA, you can create Organizations, create Workspaces, execute work (Plan / PolicyCheck / Apply), and retrieve work logs.
   | For operation methods, see :doc:`./terraform_cloud_ep`.

-  | **Terraform CLI driver**
   | For Terraform installed in the same environment as ITA, you can execute work (Plan / Apply) and retrieve work logs.
   | For operation methods, see :doc:`./terraform_cli`.

.. _terraform_common_variable_handling:

Handling of variables
=====================

Types of variables
------------------

| The Terraform driver lets you set specific values for the variables in a Module from the ITA configuration screens.

| \* For details on the setting method, see :doc:`./terraform_cloud_ep` -> :ref:`terraform_cloud_ep_substitution_value_auto_registration_setting` and :doc:`./terraform_cli` -> :ref:`terraform_cli_substitution_value_auto_registration_setting`.
| Items defined in a Variable block in a Module file are handled as variables.

+-----------------+-----------------------------------------------------------+
| Type            | Description                                               |
+=================+===========================================================+
| Normal variable | A variable for which a specific value can be defined for  |
|                 | the variable name.                                        |
|                 |                                                           |
|                 | Write variables in a Module in the following format,      |
|                 | following the rules of the HCL (HashiCorp Configuration   |
|                 | Language) Variable block.                                 |
|                 |                                                           |
|                 | In this case, "xxx" is extracted from the Module as a     |
|                 | variable.                                                 |
|                 |                                                           |
|                 | You can also set a type and a default value.              |
|                 |                                                           |
|                 | In this case, "<type>" is extracted as the type and       |
|                 | "<default>" is extracted as the default.                  |
|                 |                                                           |
|                 | Setting the type and default is optional.                 |
|                 |                                                           |
|                 | +-----------------------+                                 |
|                 | | variable "xxx" {      |                                 |
|                 | |                       |                                 |
|                 | |   type = <type>       |                                 |
|                 | |                       |                                 |
|                 | |   default = <default> |                                 |
|                 | |                       |                                 |
|                 | |   ~ omitted ~         |                                 |
|                 | |                       |                                 |
|                 | | }                     |                                 |
|                 | +-----------------------+                                 |
+-----------------+-----------------------------------------------------------+

Extracting variables and registering specific values
----------------------------------------------------

| Variables can be extracted from the Module materials uploaded to ITA, and specific values can be registered for them.
| The specific values of the extracted variables are registered by linking them with a parameter sheet in :doc:`./terraform_cloud_ep` -> :ref:`terraform_cloud_ep_substitution_value_auto_registration_setting` and :doc:`./terraform_cli` -> :ref:`terraform_cli_substitution_value_auto_registration_setting`.

| In the Terraform Cloud/EP driver, the registered variables and specific values are registered, at work execution, in the Variables managed by the linked Terraform Workspace, with the "variable name" as the "Key" and the "specific value" as the "Value".
| In the Terraform CLI driver, the registered variables and specific values are written to the terraform.tfvars file generated at work execution, with the "variable name" as the "Key" and the "specific value" as the "Value", and are used for work execution.

.. _terraform_common_variable_type:

About variable types
--------------------

| A type can be set within a variable.
| Write variables in a Module following the HCL (HashiCorp Configuration Language) variable rules.

| The variable types handled in ITA are as follows.

.. list-table:: Variable types
   :widths: 1 3 1 1 2 2
   :header-rows: 1
   :align: left

   * - type
     - Details
     - | Member variable target
       | \*1
     - | Substitution order target
       | \*2
     - Example type description
     - Example default description
   * - string
     - String type.
     - ×
     - ×
     - string
     - abc
   * - number
     - Number type.
     - ×
     - ×
     - number
     - 123
   * - bool
     - Boolean type (true or false).
     - ×
     - ×
     - bool
     - true
   * - list
     - Array type.
     - ×
     - ○
     - list(string)
     - ["a", "b", "c"]
   * - set
     - | Array type. Values are required to be unique.
       | ITA does not check whether the specific values are unique.
     - ×
     - ○
     - set(number)
     - [1, 2, 3]
   * - tuple
     - | Array type. The type for the n-th element must be decided in advance.
       | Because the number of values to enter is fixed, they are selected from a pull-down as member variables in ITA.
     - ○
     - ×
     - tuple([string, number])
     - ["abc", 2023]
   * - map
     - | Key-value (associative array) type. In ITA, if you set a type that contains one or more map types, the key values cannot be identified from the type information, so the HCL setting must be turned ON when configuring the substitution value auto-registration settings.
       | For the HCL setting, see :ref:`terraform_cloud_ep_substitution_value_auto_registration_setting`.
     - ×
     - ×
     - map(string)
     - {"test_key" = "test_value"}
   * - object
     - | Key-value (associative array) type. In ITA, key names are handled as member variables. Do not include Japanese characters in key names.
     - ○
     - ×
     - object({test_key = string})
     - {"test_key" = "test_value"}
   * - any
     - A type that matches everything, but it is handled the same as the string type in ITA.
     - ×
     - ×
     - any
     - abc
   * - Not specified
     - If no type is specified, it is handled the same as the string type in ITA.
     - ×
     - ×
     -
     - abc

.. _terraform_common_member_vars_description:

-  | **\*1 ... Member variable target**
   | The key name when the variable is of key-value type.
   | If the variable type is object, the <KEY> in <KEY> = <TYPE> is the member variable.
   | If the variable type is tuple, the variables defined in the tuple are numbered [0], [1], [2], ... from the beginning and become the member variables.

   | If the variable type is a target of registration in the Nested variable list menu, the member variables are numbered [0], [1], [2], ... based on the Maximum iteration count.
   | For variable nesting, see :doc:`./terraform_cloud_ep` -> :ref:`terraform_cloud_ep_nested_variable` and :doc:`./terraform_cli` -> :ref:`terraform_cli_nested_variable`.

      - | **Example: When the variable type is object**

      #. | tf file and registered values

         .. code-block:: hcl

           variable "VAR_hoge" {
               type = object({
                 NAME = string,
                 IP = string
               })
               default = {
                 "NAME" = "machine_01",
                 "IP" = "127.0.0.1"
              }
           }

      #. | Example substitution values (substitution value auto-registration settings)

         .. list-table::
            :widths: 5 10 10 5 10
            :header-rows: 1
            :align: left

            * - No.
              - Variable name
              - Member variable
              - Substitution order
              - Input value in parameter sheet
            * -  1
              -  VAR_hoge
              -  NAME
              -  Cannot be entered
              -  my_machine
            * - 2
              - VAR_hoge
              - IP
              - Cannot be entered
              - 192.168.100.1

      #. | Value sent to Terraform

         .. code-block:: bash

            {
                NAME = "my_machine"
                IP = "192.168.100.1"
            }

   |

      -  | **Example: When the variable type is tuple**

      #. | tf file and registered values

         .. code-block:: hcl

           variable "VAR_hoge" {
               type = tuple([string,number])
               default = ["abc",2023]
           }

      #. | Example substitution values (substitution value auto-registration settings)

         .. list-table::
            :widths: 5 10 10 5 10
            :header-rows: 1
            :align: left

            * - No.
              - Variable name
              - Member variable
              - Substitution order
              - Input value in parameter sheet
            * -  1
              -  VAR_hoge
              -  [0]
              -  Cannot be entered
              -  def
            * -  2
              -  VAR_hoge
              -  [1]
              -  Cannot be entered
              -  2024

      #. | Value sent to Terraform

         .. code-block:: bash

            ["def", 2024]

   |

      -  | **Example: When the variable type is a nest management target**

      #. | tf file and registered values

         .. code-block:: hcl

           variable "VAR_hoge" {
               type = list(set(string))
               default = [
                 ["aaa","bbb"]
                 ["ccc","ddd"]
               ]
           }

      #. | Example substitution values (substitution value auto-registration settings)

         .. list-table::
            :widths: 5 10 10 5 10
            :header-rows: 1
            :align: left

            * - No.
              - Variable name
              - Member variable
              - Substitution order
              - Input value in parameter sheet
            * -  1
              -  VAR_hoge
              -  [0]
              -  1
              -  aaa
            * -  2
              -  VAR_hoge
              -  [0]
              -  2
              -  bbb
            * - 3
              - VAR_hoge
              - [1]
              - 1
              - ccc
            * - 4
              - VAR_hoge
              - [1]
              - 2
              - ddd

      #. | Value sent to Terraform

         .. code-block:: bash

            [
               ["aaa", "bbb"],
               ["ccc", "ddd"]
            ]

.. _terraform_common_substitution_order_description:

-  | **\*2 ... Substitution order target**
   | The order, from the beginning, in which values are substituted when multiple specific values are set for a variable.
   | When the variable, or the lowest-level variable of a hierarchical variable, is of type list or set, it can be set in :doc:`./terraform_cloud_ep` -> :ref:`terraform_cloud_ep_substitution_value_auto_registration_setting` and :doc:`./terraform_cli` -> :ref:`terraform_cli_substitution_value_auto_registration_setting`.

      -  | **Example: When the variable type is list**

      #. | tf file and registered values

         .. code-block:: hcl

            variable "VAR_hoge" {
               type = list(string)
            }

      #. | Example substitution values (substitution value auto-registration settings)

         .. list-table::
            :widths: 5 10 10 5 10
            :header-rows: 1
            :align: left

            * - No.
              - Variable name
              - Member variable
              - Substitution order
              - Input value in parameter sheet
            * -  1
              -  VAR_hoge
              -  Not required
              -  1
              -  abc
            * - 2
              - VAR_hoge
              - Not required
              - 2
              - def

      #. | Value sent to Terraform

         .. code-block:: bash

            ["abc","def"]

   |

      -  | **Example: When the lowest-level variable of a hierarchical variable is of type set**

      #. | tf file and registered values

         .. code-block:: hcl

            variable "VAR_hoge" {
               type = object({
                  key = set(number)
               })
            }

      #. | Example substitution values (substitution value auto-registration settings)

         .. list-table::
            :widths: 5 10 10 5 10
            :header-rows: 1
            :align: left

            * - No.
              - Variable name
              - Member variable
              - Substitution order
              - Input value in parameter sheet
            * -  1
              -  VAR_hoge
              -  key
              -  1
              -  1
            * - 2
              - VAR_hoge
              - key
              - 2
              - 2

      #. | Value sent to Terraform

         .. code-block:: bash

            {
                key = [1,2]
            }


How to write construction code
==============================

| This section describes how to write Modules and Policies for the Terraform driver.
| Policy is a function available only in the Terraform Cloud/EP driver.

.. _terraform_common_module_description:

Writing a Module
----------------

| Module files are written in HCL (HashiCorp Configuration Language), a language developed by HashiCorp.
| For details on HCL, refer to the Terraform product manual.

.. _terraform_common_policy_description:

Writing a Policy
----------------

| Policy files are written in the Sentinel language, a language developed by HashiCorp.
| For details on the Sentinel language, refer to the Terraform product manual.


Appendix
========

.. _terraform_cloud_ep_module_example:

Entry and registration examples for the Module material "Variable block"
-------------------------------------------------------------------------

Entry examples for the "Variable block" of Module materials and registration examples for the substitution value auto-registration settings are given for each variable type.

#. | **Simple patterns**

   #. | string type

      .. figure:: /images/ja/terraform_common/variable_string.png
         :alt: string type
         :align: left
         :width: 600px

   #. | number type

      .. figure:: /images/ja/terraform_common/variable_number.png
         :alt: number type
         :align: left
         :width: 600px

   #. | bool type

      .. figure:: /images/ja/terraform_common/variable_bool.png
         :alt: bool type
         :align: left
         :width: 600px

   #. | list type

      .. figure:: /images/ja/terraform_common/variable_list.png
         :alt: list type
         :align: left
         :width: 600px

   #. | set type

      .. figure:: /images/ja/terraform_common/variable_set.png
         :alt: set type
         :align: left
         :width: 600px


   #. | tuple type

      .. figure:: /images/ja/terraform_common/variable_tuple.png
         :alt: tuple type
         :align: left
         :width: 600px

   #. | map type

      .. figure:: /images/ja/terraform_common/variable_map.png
         :alt: map type
         :align: left
         :width: 600px


   #. | object type

      .. figure:: /images/ja/terraform_common/variable_object.png
         :alt: object type
         :align: left
         :width: 600px

   #. | any type

      .. figure:: /images/ja/terraform_common/variable_any.png
         :alt: map type
         :align: left
         :width: 600px


   #. | No type specified

      .. figure:: /images/ja/terraform_common/variable_no_type.png
         :alt: No type specified
         :align: left
         :width: 600px

#. | **Complex patterns**

   #. | list type within list type

      .. figure:: /images/ja/terraform_common/variable_list_list.png
         :alt: list type within list type
         :align: left
         :width: 600px

   #. | list type containing object type

      .. figure:: /images/ja/terraform_common/variable_list_object.png
         :alt: list type containing object type
         :align: left
         :width: 600px


   #. | object type containing list type containing object type

      .. figure:: /images/ja/terraform_common/variable_object_list_object.png
         :alt: object type containing list type containing object type
         :align: left
         :width: 600px

#. | **Special patterns**

   #. | list type containing map type

      .. figure:: /images/ja/terraform_common/variable_list_map.png
         :alt: list type containing map type
         :align: left
         :width: 600px

.. _terraform_nested_example:

Nested variable list flow examples
----------------------------------

Operation examples of Nested variable list are given.

#. | **Increasing the Maximum iteration count**

   .. figure:: /images/ja/terraform_common/nested_gain.png
        :alt: Increasing the Maximum iteration count
        :align: left
        :width: 600px

#. | **Decreasing the Maximum iteration count**

   .. figure:: /images/ja/terraform_common/nested_decrease.png
        :alt: Decreasing the Maximum iteration count
        :align: left
        :width: 600px


