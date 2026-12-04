===================
Comparison Function
===================

Comparison Function Overview
============================

| This document explains the ITA comparison function and how to operate it.

About the Comparison Function
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| The comparison function compares the parameter sheets created with the ITA parameter sheet creation function and outputs the differences.
|
| This function targets :menuselection:`Parameter Sheet(Host/Operation)`.
| For details on parameter sheets, see ":doc:`../create_param/menu_creation`".


Overall Overview Diagram of the Comparison Function
***************************************************


| The following is an overall overview diagram up to the execution of the comparison function.

.. figure:: /images/ja/menu_creation/comparison_function/overview_all.drawio.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Collection function overview diagram

   Collection function overview diagram


Comparison Function Processing Overview Diagram
***********************************************

| The following is an overview diagram of the comparison function processing.
| The comparison result is output according to :menuselection:`Compare list`, :menuselection:`Compare detail`, and the conditions specified at execution.

.. figure:: /images/ja/menu_creation/comparison_function/overview_process.drawio.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Comparison function processing overview diagram

   Comparison function processing overview diagram


Comparison Function Definition Overview Diagram
***********************************************

| The following is an overview diagram of the parameter sheet association and the comparison result.
| For the :menuselection:`Compare list`, :menuselection:`Compare detail`, and each setting, see ":ref:`about_how_to_use_compare`".
|
| - Parameter sheet association (when the items of the parameter sheets to be compared match)

.. figure:: /images/ja/menu_creation/comparison_function/example_parameter_sheet_match.drawio.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: When the items of the parameter sheets to be compared match

   When the items of the parameter sheets to be compared match

|
| - Parameter sheet association (when the items of the parameter sheets to be compared do not match)

.. figure:: /images/ja/menu_creation/comparison_function/example_parameter_sheet_unmatch.drawio.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: When the items of the parameter sheets to be compared do not match

   When the items of the parameter sheets to be compared do not match


.. _about_base_datetime:

About the Base Date/Time
^^^^^^^^^^^^^^^^^^^^^^^^
| The base date/time is the "Last run date" if the relevant operation has been executed at least once in the past, or the "Scheduled date for execution" if it has never been executed.
| For the base date/time, see ":doc:`../create_param/menu_creation`".

.. figure:: /images/ja/menu_creation/comparison_function/basedate.drawio.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Base date/time overview diagram

   Base date/time overview diagram

.. tip::
        | These are examples of search results when searching in the "Reference" menu group with the dates/times (1) to (3) as the base date/time.
        | (1) As of 1/1, no value has been set, so there is no search result. "None"
        | (2) As of 3/15, the value set for Operation 1 is displayed in the search result. "Parameter A: 100"
        | (3) As of 5/15, the value set for Operation 4 is displayed in the search result. "Parameter A: 200"




About Parameter Sheet Comparison
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| The comparison function compares values based on the item information of the target parameter sheets associated in :menuselection:`Compare list` and :menuselection:`Compare detail`.
|

Requirements for Executing the Comparison Function
**************************************************

| The following settings must be configured in ITA.

- | A parameter Sheet(Host/Operation) has been created in :menuselection:`Parameter sheet definition and creation`.
- | The association between the parameter sheets to be compared has been configured in :menuselection:`Compare list`.
- | The association between the items to be compared has been configured in :menuselection:`Compare detail`.

.. note::
          | :menuselection:`Compare detail` can be configured only when :menuselection:`Detail Settings Flag` is set to "True" in :menuselection:`Compare list`.
          | If the number of items and the item names of the parameter sheets to be compared match (:menuselection:`Detail Settings Flag` is "False"), no :menuselection:`Compare detail` are required.


Comparison Execution Parameters
*******************************

| You can execute a comparison by setting the following parameters.
| For :menuselection:`Compare list`, see ":ref:`about_compare_list`" described later.

.. figure:: /images/ja/menu_creation/comparison_function/compare_execute.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Submenu screen (Compare Execution)

   Submenu screen \(Compare Execution\)

.. list-table:: Comparison execution parameters
   :header-rows: 1
   :align: left

   * - | Parameter
     - | Description
     - | Required
     - | Input method
     - | Constraints
   * - | Comparison settings selection
     - | Select a comparison setting.
     - | ○
     - | List selection
     - |
   * - | Base date/time 1
     - | Enter the base date/time of the parameter sheet selected as
       | Target Parameter Sheet 1 in the comparison settings.
     - |
     - | Manual input
     - | If not entered, the latest base date/time is applied.
   * - | Base date/time 2
     - | Enter the base date/time of the parameter sheet selected as
       | Target Parameter Sheet 2 in the comparison settings.
     - |
     - | Manual input
     - | If not entered, the latest base date/time is applied.
   * - | Host selection
     - | Select the target host.
       | Default: no narrowing down of targets (all comparison targets are displayed).
     - |
     - | List selection
     - |


Target Items of the Comparison Function
=======================================

Comparison Target Items
^^^^^^^^^^^^^^^^^^^^^^^

Parameter Sheet Items to Be Compared
************************************

| The following are the parameter sheet items that can be used with the comparison function.

.. list-table:: Comparison target items of parameter sheets
   :header-rows: 1
   :align: left

   * - | Item type
     - | Constraints
   * - | String \(single line\)
     - |
   * - | String \(multiple lines\)
     - |
   * - | Integer
     - |
   * - | Decimal
     - |
   * - | Date/time
     - |
   * - | Date
     - |
   * - | Pulldown selection
     - | The comparison is performed using the values of the selected list.
       | If the referenced record has been discarded, it is displayed as ID conversion failure \(X\).
   * - | File upload
     - | When comparing file uploads with each other, the comparison is performed
       | using the file name and the file content.
   * - | Link
     - |
   * - | Parameter sheet reference
     - | The comparison is performed using the values of the referenced parameter sheet.
       | If the referenced record has been discarded, it is displayed as ID conversion failure \(X\).

Combinations of Comparable Target Items
***************************************

| The following is a list of combinations of parameter sheet items that can be compared.

.. list-table:: Comparison pattern combinations of comparison target items
   :widths: 13 10 10 10 10 10 10 10 10 10 15
   :header-rows: 1
   :stub-columns: 1
   :align: left

   * - |
     - | String
       | \(single line\)
     - | String
       | \(multiple lines\)
     - | Integer
     - | Decimal
     - | Date/time
     - | Date
     - | Pull-down
       | selection
     - | File
       | upload
     - | Link
     - | Parameter sheet
       | reference
   * - | String
       | \(single line\)
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○※1
     - | ○
     - | ○
   * - | String
       | \(multiple lines\)
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○※1
     - | ○
     - | ○
   * - | Integer
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○※1
     - | ○
     - | ○
   * - | Decimal
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○※1
     - | ○
     - | ○
   * - | Pull-down
       | selection
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○※1
     - | ○
     - | ○
   * - | File
       | upload
     - | ○※1
     - | ○※1
     - | ○※1
     - | ○※1
     - | ○※1
     - | ○※1
     - | ○※1
     - | ○
     - | ○※1
     - | ○※1
   * - | Link
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○※1
     - | ○
     - | ○
   * - | Parameter sheet
       | reference
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○
     - | ○※1
     - | ○
     - | ○

.. note::
          | ※1 If there is a difference in either the file name or the file content, it is treated as a difference. For items other than file upload, the file content is treated as empty when comparing.


Comparison Function Menu Structure
==================================

| This chapter explains the menu structure of the comparison function.

Menu/Screen List
^^^^^^^^^^^^^^^^

| The following describes the list of comparison menus.

.. figure:: /images/ja/menu_creation/comparison_function/compare_menu_list.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Comparison menu list

   Comparison menu list

.. list-table:: Comparison screen list
   :header-rows: 1
   :align: left

   * - | No
     - | Menu group
     - | Menu/screen
     - | Description
   * - | 1
     - | Comparison
     - | Compare list
     - | Creates the name of the setting used to execute a comparison.
       | Associates the parameter sheets to be compared.
       | When the Detail Settings Flag is set to "True", Compare detail can be configured.
   * - | 2
     - | Comparison
     - | Compare detail
     - | For the items of the parameter sheets to be compared,
       | configures the association on a per-item basis.
   * - | 3
     - | Comparison
     - | Compare Execution
     - | Executes the comparison based on the settings
       | configured in Compare list and Compare detail.


How to Use the Comparison Function
==================================

| This section explains how to use the comparison function.

Work Flow
^^^^^^^^^

| The standard flow for using the comparison function is as follows.

Comparison Function Execution Flow
**********************************

| The following is the flow up to executing a parameter sheet comparison.

- Work flow details and references

  #. | Create a parameter sheet
     | Create a parameter sheet from the :menuselection:`Parameter Sheet Creation\ --> Parameter sheet definition and creation` screen.
     | For details, see ":doc:`../create_param/menu_creation`".
  #. | Register data in the parameter sheet
     | Register data in the parameter sheet created in "Create a parameter sheet".
     | For details, see ":doc:`../create_param/menu_creation`".
  #. | Create comparison settings
     | Configure the comparison settings from the :menuselection:`Comparison\ --> Compare list` screen.
     | For details, see ":ref:`about_compare_list`".
  #. | Configure comparison detail settings
     | Configure the comparison detail settings from the :menuselection:`Comparison\ --> Compare detail` screen.
     | For details, see ":ref:`about_compare_detail`".
  #. | Execute the comparison
     | Compare the parameter sheets from the :menuselection:`Comparison\ --> Compare Execute` screen.
     | For details, see ":ref:`about_compare_execute`".


.. _about_how_to_use_compare:

Comparison Function and Operation Instructions
==============================================

| This chapter explains each menu used in the comparison function.

Comparison
^^^^^^^^^^

.. _about_compare_list:

Compare list
************

#. |  In :menuselection:`Compare list`, you register and update the setting information (association of the target parameter sheets) used when executing a comparison.

   .. figure:: /images/ja/menu_creation/comparison_function/submenu_compare_list.png
      :width: 6.67391in
      :height: 3.20028in
      :align: left
      :alt: Submenu screen (Compare list)

      Submenu screen \(Compare list\)

#. | Register the :menuselection:`Compare list` from :menuselection:`List --> Register or Edit`.

   .. figure:: /images/ja/menu_creation/comparison_function/edit_compare_list.png
      :width: 6.67391in
      :height: 3.20028in
      :align: left
      :alt: Register/Edit screen (Compare list)

      Register/Edit screen \(Compare list\)


|  The items on the :menuselection:`Compare list` screen are as follows.

.. list-table:: Comparison settings item list
   :widths: 10 25 5 5 10
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Required
     - | Input method
     - | Constraints
   * - | Comparison name
     - | Enter the comparison name.
     - | ○
     - | Manual input
     - | Maximum length is 255 bytes.
   * - | Target parameter sheet 1
     - | Select the target parameter sheet.
     - | ○
     - | List selection
     - |
   * - | Target parameter sheet 2
     - | Select the target parameter sheet.
     - | ○
     - | List selection
     - |
   * - | Detail settings flag
     - | Select this when the item names and the number of items of
       | target parameter sheet 1 and target parameter sheet 2 match.
       | \ False: Comparison detail settings are not required.
       | \ True: Comparison detail settings are required.
     - | -
     - | Selection
     - | ※1
   * - | Remarks
     - | Free-form field.
     - | -
     - | Manual input
     - |

.. note::
          | ※1  When :menuselection:`Detail Settings Flag` is "False", the :menuselection:`Compare detail` are not required. The number of items and the item names of the selected parameter sheets must match exactly.


.. _about_compare_detail:

Compare detail
**************

#. |  In :menuselection:`Compare detail`, you configure the association between the names of the items to be compared and the items of the parameter sheets.

   .. figure:: /images/ja/menu_creation/comparison_function/submenu_compare_detail.png
      :width: 6.67391in
      :height: 3.20028in
      :align: left
      :alt: Submenu screen\(Compare detail\)

      Submenu screen \(Compare detail\)


#. | Register the comparison items from :menuselection:`List --> Register or Edit`.

   .. figure:: /images/ja/menu_creation/comparison_function/edit_compare_detail.png
      :width: 6.67391in
      :height: 3.20028in
      :align: left
      :alt: Register/Edit screen\(Compare detail\)

      Register/Edit screen \(Compare detail\)


|  The items on the :menuselection:`Comparison Item Value Management` screen are as follows.

.. list-table:: Registration screen item list (Compare list)
   :widths: 10 25 5 6 7
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Required
     - | Input method
     - | Constraints
   * - | Comparison name
     - | Select a comparison setting.
     - | ○
     - | List selection
     - | ※1
   * - | Comparison item name
     - | Enter the item name to be displayed.
       | This becomes the item name output in the comparison result.
     - | ○
     - | Manual input
     - | Maximum length is 255 bytes.
   * - | Target item 1
     - | Select the target item.
     - | ○
     - | List selection
     - | ※2
   * - | Target item 2
     - | Select the target item.
     - | ○
     - | List selection
     - | ※3
   * - | Display order
     - | Enter the display order.
       | Items are displayed in ascending order in the comparison result.
     - | ○
     - |
     - | The input range is 0 to 2,147,483,647.
   * - | Remarks
     - | Free-form field.
     - | -
     - |
     - |

.. note::
          | ※1  The comparison settings whose :menuselection:`Detail Settings Flag` is set to "True" in :menuselection:`Compare list` are displayed in the list.
          | ※2  Select an item in :menuselection:`Target Parameter Sheet 1` registered in :menuselection:`Compare list`.
          | ※3  Select an item in :menuselection:`Target Parameter Sheet 2` registered in :menuselection:`Compare list`.

.. _about_compare_execute:

Compare Execute
***************

|  In :menuselection:`Compare Execute`, parameter sheets are compared based on the definition information configured in :menuselection:`Compare list` and :menuselection:`Compare detail`.
| - A list of the :menuselection:`Comparison Name` values registered in :menuselection:`Compare list` is displayed.
| - When you click the Compare button, the comparison is executed on the target parameter sheets and items based on the entered parameters.
| - When parameter sheets using bundles are compared, items with the same item name, or items associated in :menuselection:`Compare detail` with the same substitution order, are compared with each other.


.. figure:: /images/ja/menu_creation/comparison_function/compare_execute.gif
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Compare Execute screen

   Compare Execute screen


.. list-table:: Comparison execution conditions
   :header-rows: 1
   :align: left

   * - | Parameter
     - | Description
     - | Required
     - | Input method
     - | Constraints
   * - | Comparison settings selection
     - | Select a comparison setting.
     - | ○
     - | List selection
     - |
   * - | Base date/time 1
     - | Enter the base date/time of the parameter sheet selected as
       | Target Parameter Sheet 1 in the comparison settings. ※1
     - |
     - | Manual input
     - | If not entered, the latest base date/time is applied.
   * - | Base date/time 2
     - | Enter the base date/time of the parameter sheet selected as
       | Target Parameter Sheet 2 in the comparison settings. ※1
     - |
     - | Manual input
     - | If not entered, the latest base date/time is applied.
   * - | Host selection
     - | Select the target host.
       | Default: no narrowing down of targets. ※2
     - | -
     - | List selection
     - | -

.. note::
          | ※1 If you enter a base date/time, the comparison is executed with the latest data as of the entered date/time. If not entered, the comparison is executed with the data of the latest base date/time.
          | ※2 In the initial state, hosts are not narrowed down. The comparison results of all hosts in the target parameter sheets associated in the comparison settings are output.


| About the comparison execution results

- | Comparison of parameter sheets

.. figure:: /images/ja/menu_creation/comparison_function/result_compare_execute.drawio.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Compare Execute screen\(comparison result\)

   Compare Execute screen (comparison result)

- | Comparison of parameter sheets (when using bundles)

.. figure:: /images/ja/menu_creation/comparison_function/result_compare_execute_bundle.drawio.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Compare Execute screen\(comparison result: bundle used\)

   Compare Execute screen (comparison result: bundle used)

- | Comparison of parameter sheets (file upload items)

.. figure:: /images/ja/menu_creation/comparison_function/result_compare_execute_file.png
   :width: 6.67391in
   :height: 3.20028in
   :align: left
   :alt: Compare Execute screen\(comparison result: file upload item\)

   Compare Execute screen (comparison result: file upload item)

.. tip:: | About file difference details

         - | You can view the content differences between text-based files.
         - | You cannot view the content differences between files that contain binary data.

| About the comparison results

- | Target host
  | Displays a list of comparison results for each host.
  | When you select a target, the details of the comparison result are displayed.

.. list-table:: Target host output list
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Constraints
   * - | Target host
     - | Displays the target host name.
     - |
   * - | Difference
     - | Displays the comparison execution result. If there is a difference, "✓" is displayed.
     - |

- | Comparison result
  | The selected host name is displayed below the comparison result, followed by the details of the comparison result.

.. list-table:: Comparison result display contents
   :header-rows: 1
   :align: left

   * - | Item
     - | Description
     - | Constraints
   * - | Item
     - | Displays the item name.
     -
   * - | Difference
     - | Displays the comparison result of the item.
     - | If there is a difference, "✓" is displayed.
   * - | Comparison target parameter sheet 1
     - | Displays the value of comparison target parameter sheet 1.
     - | The parameter sheet name is displayed in the header.
   * - | Comparison target parameter sheet 2
     - | Displays the value of comparison target parameter sheet 2.
     - | The parameter sheet name is displayed in the header.
   * - | Remarks
     - | Displayed when there is other information from comparing each item.
     - | File upload: A button for displaying the file content comparison result is displayed.

.. tip:: | About comparison when using bundles

         - | Comparison items are displayed in the format item name[substitution order].
         - | Items with the same item name, or items associated in :menuselection:`Compare detail` with the same substitution order, are compared with each other.
         - | :menuselection:`Item No.`, :menuselection:`Hostname`, :menuselection:`Operation Name`, and :menuselection:`Base Date/Time` are not displayed.
