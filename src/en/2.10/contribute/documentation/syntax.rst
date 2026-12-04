======
Syntax
======

Headings
========

H1 (Heading 1, Title)
---------------------

| This is the syntax for expressing an H1-level heading.

How to Write
^^^^^^^^^^^^

| Write :kbd:`=` (equal signs) of the same width as the number of characters in the title above and below the title.

Example
^^^^^^^
.. code-block::

   =====
   Title
   =====

Result
^^^^^^

See the title of this page.


H2 (Heading 2)
--------------

| This is the syntax for expressing an H2-level heading.

How to Write
^^^^^^^^^^^^

| Write :kbd:`=` (equal signs) of the same width as the number of characters in the heading below the heading.

Example
^^^^^^^

.. code-block::

   Heading 2
   =========


H3 (Heading 3)
--------------

| This is the syntax for expressing an H3-level heading.

How to Write
^^^^^^^^^^^^

| Write :kbd:`-` (hyphens) of the same width as the number of characters in the heading below the heading.

Example
^^^^^^^

.. code-block::

   Heading 3
   ---------


H4 (Heading 4)
--------------

| This is the syntax for expressing an H4-level heading.

How to Write
^^^^^^^^^^^^

| Write :kbd:`^` (carets) of the same width as the number of characters in the heading below the heading.

Example
^^^^^^^

.. code-block::

   Heading 4
   ^^^^^^^^^


H5 (Heading 5)
--------------

| This is the syntax for expressing an H5-level heading.

How to Write
^^^^^^^^^^^^

| Write :kbd:`*` (asterisks) of the same width as the number of characters in the heading below the heading.

Example
^^^^^^^

.. code-block::

   Heading 5
   *********


H6 (Heading 6) and Above
------------------------

| Headings of H6 level or above (including H6) must not be used.

.. danger::
   | Normally, if headings of H6 level or above are needed, the structure of the text is too complicated.
   | You must avoid using H6 level or above by devising how to write the text.


Display Examples of Heading 2 to Heading 5
==========================================

Heading 3
---------

Heading 4
^^^^^^^^^

Heading 5
*********

Heading 6
~~~~~~~~~

Paragraphs
==========

| All text must be written in paragraphs.

Description
-----------

How to Write
^^^^^^^^^^^^

| Write :kbd:`|\ ` (pipe + space) at the beginning of the text.

Example
^^^^^^^

.. code-block:: bash

   | Start of paragraph
   | Continuation of paragraph

   | Second paragraph

   Term
     | Content 1
     | Content 2


Result
^^^^^^

| First line of paragraph 1.
| Second line of paragraph 1.

| First line of paragraph 2.
| Second line of paragraph 2.

Term
  | Content 1
  | Content 2

Tabs
====

| Use these when there are choices to present in an explanation.

Description
-----------

How to Write
^^^^^^^^^^^^

| Define the directive with :kbd:`.. tabs::` as shown below.

Example
^^^^^^^

.. code-block:: bash

   A program that outputs Hello world

   .. tabs::

      .. tab:: C language

         Use :kbd:`printf`.

         .. code-block:: c
            :caption: helloworld.c
            :linenos:

            #include <stdio.h>

            main()
            {
               printf("Hello World\n");
            }

      .. tab:: Shell script

         Use :kbd:`echo`.

         .. code-block:: shell
            :caption: helloworld.sh
            :linenos:

            #!/bin/bash
            echo "Hello World"
            exit 0

      .. tab:: Python

         Use :kbd:`print`.

         .. code-block:: python
            :caption: helloworld.py
            :linenos:

            print("Hello World")

Result
^^^^^^

A program that outputs Hello world

.. tabs::

   .. tab:: C language

      Use :kbd:`printf`.

      .. code-block:: c
         :caption: helloworld.c
         :linenos:

         #include <stdio.h>

         main()
         {
            printf("Hello World\n");
         }

   .. tab:: Shell script

      Use :kbd:`echo`.

      .. code-block:: shell
         :caption: helloworld.sh
         :linenos:

         #!/bin/bash
         echo "Hello World"
         exit 0

   .. tab:: Python

      Use :kbd:`printf`.

      .. code-block:: python
         :caption: helloworld.py
         :linenos:

         print("Hello World")


.. _manual_syntax_word:

Code
====

Description
-----------

| Use this to represent source code in files, commands, and so on.

How to Write
^^^^^^^^^^^^
| Define the directive with :kbd:`.. code-block:: [code language]` as shown below.

| The options are as follows.


.. list-table:: Options of code-block
   :widths: 20, 40, 30
   :header-rows: 1
   :align: left

   * - Option
     - Description
     - Value
   * - name
     - Definition of a reference
     - exastro_yaml
   * - caption
     - File name
     - (e.g.) exastro.yaml
   * - linenos
     - Whether to display line numbers
     - (not required)
   * - lineno-start
     - Starting line number for the line number display
     - 5 (number)
   * - emphasize-lines
     - Emphasizes specific lines in the code
     - 12,13 (range of lines)


.. note::
   | Leave one blank line between the code-block definition and the actual code.
   | The indentation must be 3 half-width spaces.

Example
^^^^^^^

.. code-block:: yaml

   .. code-block:: yaml
      :name: exastro_yaml
      :caption: exastro.yaml
      :linenos:
      :lineno-start: 5
      :emphasize-lines: 12,13

      # Default values for Exastro.
      # This is a YAML-formatted file.
      # Declare variables to be passed into your templates.
      global:
        itaGlobalDefinition:
          name: ita-global
          enabled: true
          image:
            registry: "docker.io"
            organization: exastro
            package: exastro-it-automation
          config:
            DEFAULT_LANGUAGE: "ja"
            LANGUAGE: "en"

Result
^^^^^^

.. code-block:: yaml
   :name: exastro_yaml
   :caption: exastro.yaml
   :linenos:
   :lineno-start: 5
   :emphasize-lines: 12,13

   # Default values for Exastro.
   # This is a YAML-formatted file.
   # Declare variables to be passed into your templates.
   global:
     itaGlobalDefinition:
       name: ita-global
       enabled: true
       image:
         registry: "docker.io"
         organization: exastro
         package: exastro-it-automation
       config:
         DEFAULT_LANGUAGE: "ja"
         LANGUAGE: "en"

Word Expressions
================

| In this manual, the following expressions are used depending on the content.

.. list-table:: Word expressions
   :widths: 20, 20, 40, 30
   :header-rows: 1
   :align: left

   * - Name
     - Expression example
     - Syntax
     - Actual notation (input example)
   * - menuselection
     - Menus, screens, and items within screens
     - | ``:menuselection:`Menu --> Submenu```
       | ``:menuselection:`Screen name```
       | ``:menuselection:`Item```
     - | :menuselection:`Menu --> Submenu`
       | :menuselection:`Screen name`
       | :menuselection:`Item`
   * - guilabel
     - Buttons
     - ``:guilabel:`Button```
     - :guilabel:`Button`
   * - kbd
     - Keyboard input
     - | ``:kbd:`Ctrl + Z```
       | ``:kbd:`Input string```
     - | :kbd:`Ctrl + Z`
       | :kbd:`Input string`
   * - program
     - Setting items and setting values in the GUI
     - | ``:program:`Item```
       | ``:program:`Input data```
     - | :program:`Item`
       | :program:`Input data`
   * - file
     - Paths of files and directories
     - ``:file:`/path/to/file```
     - :file:`/path/to/file`
   * - dfn
     - Term definition
     - ``:dfn:`Term```
     - :dfn:`Term`

.. danger::
   | Do not use quotation marks, "", bold, or italics to emphasize words.
   | Choose the appropriate notation from the word expressions above.

Images
======

Images (Normal Use)
-------------------

| Use figure to insert an image into the body text.
| Images are basically displayed left-aligned.

How to Write
^^^^^^^^^^^^

| Write as shown below.

Example
^^^^^^^

.. code-block:: bash

   | It is displayed with a width of 100px.

   .. figure:: ../../../images/manual_design/charg.png
      :width: 100px
      :alt: role_of_index

      Image of "width 100px" <--- caption

Result
^^^^^^

| It is displayed with a width of 100px.

.. figure:: /images/manual_design/chart.png
   :width: 100px
   :alt: role_of_index

   Image of "width 100px"

.. note::
   | When updating an image file at the time of a version upgrade, prepare a new image file with the version added to the file name, as shown below.
   |
   | Original file name: sample.png
   | New file name: sample_v2-3.png

Images (Inline)
---------------

| Use image to insert an image within a line.

How to Write
^^^^^^^^^^^^

| Write as shown below.

Example
^^^^^^^

.. code-block:: bash

   An image can be inserted in a sentence |aa| like this.

   .. |aa| image:: ../../../images/manual_design/chart.png
      :width: 2.0em
      :alt: Sample image

Result
^^^^^^

An image can be inserted in a sentence |aa| like this.

.. |aa| image:: /images/manual_design/chart.png
   :width: 2.0em
   :alt: Sample image


Tables
======

List Table (Recommended)
------------------------

| This is a way of writing tables using a list format.
| As a basic policy when writing a table, you should consider whether it can be expressed in list table format instead of grid table format.

.. danger::
   | In principle, use list tables to write tables for readability and ease of writing.
   | Although the grid tables described later offer a high degree of freedom,

How to Write
^^^^^^^^^^^^

| Write the table header and each record in list format.

Example
^^^^^^^

.. code-block:: bash

   .. list-table:: List table sample
      :widths: 10 10 20
      :header-rows: 1
      :align: left

      * - Column 1
        - Column 2
        - | Column 3
          | (multiple lines)
      * - Record 1
        - | Field (1,2)
        - | Field (1,3)
          | With a list table,
          | it is easy to put
          | multiple lines
          | in one cell.
      * - Record 2
        - Field (2,2)
        - Field (2,3)

Result
^^^^^^

.. list-table:: List table sample
   :widths: 10 10 20
   :header-rows: 1
   :align: left

   * - Column 1
     - Column 2
     - | Column 3
       | (multiple lines)
   * - Record 1
     - | Field (1,2)
     - | Field (1,3)
       | With a list table,
       | it is easy to put
       | multiple lines
       | in one cell.
   * - Record 2
     - Field (2,2)
     - Field (2,3)

List Table with Filters
-----------------------

| This is a way of writing a table in list format with filters on the columns.

How to Write
^^^^^^^^^^^^

| Write the table header and each record in list format.
| Specify :kbd:`filter-table` for the class.

Example
^^^^^^^

.. code-block:: bash
   :emphasize-lines: 5

   .. list-table:: List table sample
      :widths: 10 10 20
      :header-rows: 1
      :align: left
      :class: filter-table

      * - Column 1
        - Column 2
        - | Column 3
          | (multiple lines)
      * - Record 1
        - | Field (1,2)
        - | Field (1,3)
          | With a list table,
          | it is easy to put
          | multiple lines
          | in one cell.
      * - Record 2
        - Field (2,2)
        - Field (2,3)

Result
^^^^^^

.. list-table:: List table sample
   :widths: 10 10 20
   :header-rows: 1
   :align: left
   :class: filter-table

   * - Column 1
     - Column 2
     - | Column 3
       | (multiple lines)
   * - Record 1
     - | Field (1,2)
     - | Field (1,3)
       | With a list table,
       | it is easy to put
       | multiple lines
       | in one cell.
   * - Record 2
     - Field (2,2)
     - Field (2,3)



Grid Table (Not Recommended)
----------------------------

| This is a way of writing a table using ASCII characters.
| Use it only when a complex expression is needed, such as writing code in a table.

.. danger::
   | In principle, use list tables to write tables for readability and ease of writing.
   | Although the grid tables described later offer a high degree of freedom,

Example
^^^^^^^
.. code-block:: bash

   .. table:: Grid table sample

      +-----------+-----------+-----------+
      | Heading 1 | Heading 2 | Heading 3 |
      |           |           |           |
      +===========+===========+===========+
      | Content 1 | Content 2 | Content 3 |
      +-----------+-----------+-----------+

Result
^^^^^^

.. table:: Grid table sample

   +-----------+-----------+-----------+
   | Heading 1 | Heading 2 | Heading 3 |
   |           |           |           |
   +===========+===========+===========+
   | Content 1 | Content 2 | Content 3 |
   +-----------+-----------+-----------+


Notes on Notation in Grid Tables
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Handling Display Corruption When Breaking a Line Within a Single Line
*********************************************************************

| If you want to express one line within a field but need to break it because it is too long, write :kbd:`\\` (backslash) to display it without a gap from the next line.

- Correct example

  .. code-block:: bash

     +-------
     | Commun\    --> Output joined as "Communication".
     | ication

  | When breaking a line within a field and inserting a space at the same time, write :kbd:`\ \\` (space + backslash).

  .. code-block:: bash

     | Access to \                 | --> "Access to Exastro ITA web content"
     | Exastro ITA web \           |
     | content                     |
     |                             |
    -+-----------------------------+

- Incorrect example

  .. code-block:: bash

     +-------
     | Commun    --> Output as "Commun ication".
     | ication

  .. code-block:: bash

     | Access to\                  | --> The string is corrupted. (A space comes at the beginning of a line.)
     |  Exastro ITA web content\   |
     | access                      |
     |                             |
    -+-----------------------------+

Listing Within a Table
^^^^^^^^^^^^^^^^^^^^^^

Example
*******

.. code-block:: bash

   .. table:: Table example 1

      +-----------------+---------+
      | About new fea\  | Item B  |
      | tures           |         |   --> Enumerate items using "*" or "#.".
      |                 |         |   --> A blank line is required before the list.
      | * Item 1        |         |
      | * Item 2        |         |
      +-----------------+---------+


CSV Table (Prohibited)
^^^^^^^^^^^^^^^^^^^^^^

| This is a way of writing a table in CSV format.
| Its use is prohibited because it is harder to read than the two methods above, for example when line breaks within fields are used.

Example
^^^^^^^
.. code-block:: bash

   .. csv-table:: CSV table sample
      :header: Item name 1, Item name 2, Item name 3
      :widths: 10, 30, 30

      Content 1, Content 2, Content 3

Result
^^^^^^

.. csv-table:: CSV table sample
   :header: Item name 1, Item name 2, Item name 3
   :widths: 10, 30, 30

   Content 1, Content 2, Content 3


.. _manual_syntax_note:

Notes
=====

| In several places, notes divided into levels according to what the user should check are provided.
| Skipping Notes and Tips has little impact on operation, but Warnings and Dangers are items that require attention in operation, so users are recommended to check them.
| The callout-style notes have the following meanings.

Description
-----------

How to Write
^^^^^^^^^^^^

| Select the appropriate level according to the importance of the information.
| There are four levels in total, from :kbd:`Note` to :kbd:`Danger`.
| See below for a description of each level.

Example
^^^^^^^

.. code-block::

   # Note
   .. note::
      | Indicates supplementary information.
      | There would be no problem skipping the content written in a Note.

   # Tip
   .. tip::
      | Indicates know-how for operations and tasks.
      | If you skip the content written in a Tip, the user may become confused.

   # Warning
   .. warning::
      | Indicates precautions for operations.
      | It is appropriate for users to be aware of the content written in a Warning.

   # Danger
   .. danger::
      | Indicates the danger of operations that may affect the normal service.
      | If you are unaware of the content written in a Danger, it may cause a serious problem.

Result
^^^^^^

.. note::
   | Indicates supplementary information.
   | There would be no problem skipping the content written in a Note.

.. tip::
   | Indicates know-how for operations and tasks.
   | If you skip the content written in a Tip, the user may become confused.

.. warning::
   | Indicates precautions for operations.
   | It is appropriate for users to be aware of the content written in a Warning.

.. danger::
   | Indicates the danger of operations that may affect the normal service.
   | If you are unaware of the content written in a Danger, it may cause a serious problem.


Lists and Bullet Points
=======================

Bulleted List
-------------

| Creates a simple bulleted list.

How to Write
^^^^^^^^^^^^

| Writing :kbd:`-\ ` (hyphen + space) at the beginning of a line creates a bulleted list.

.. warning::
   | A blank line is required between a parent list and a child list.

Example
^^^^^^^
.. code-block:: bash

   - Item 1
   - Item 2

     - Item 2-1
     - Item 2-2
   - | Item 3
     | (multiple lines)

     - | Item 3-1
     - | Item 3-2
       | Multiple lines can also be written.

Result
^^^^^^

- Item 1
- Item 2

  - Item 2-1
  - Item 2-2
- | Item 3
  | (multiple lines)

  - | Item 3-1
  - | Item 3-2
    | Multiple lines can also be written.


Numbered List
-------------

| Creates a numbered list.

How to Write
^^^^^^^^^^^^

| Writing :kbd:`#.\ ` (hash or number + period + space) at the beginning of a line creates a numbered list.
| When there is a parent-child relationship, everything other than the lowest-level children must be written with numbers.

.. warning::
   | A blank line is required between a parent list and a child list.

Example
^^^^^^^
.. code-block:: bash

   1. Item 1
   2. Item 2

      #. Item 2-1
      #. Item 2-2
   3. | Item 3
      | (multiple lines)

      # | Item 3-1
      # | Item 3-2
        | Multiple lines can also be written.

Result
^^^^^^

1. Item 1
2. Item 2

   #. Item 2-1
   #. Item 2-2
3. | Item 3
   | (multiple lines)

   #. | Item 3-1
   #. | Item 3-2
      | Multiple lines can also be written.


Lists and Bullet Points (Special)
=================================

| The following explains how to write lists and bullet points with decoration.

Bulleted List (Special)
-----------------------

| Creates a simple bulleted list (special).

How to Write
^^^^^^^^^^^^

| Writing :kbd:`-\ ` (hyphen + space) at the beginning of a line creates a bulleted list.
| If an item is written on multiple lines or indented on the next line, it becomes a normal bulleted list.

Example
^^^^^^^
.. code-block:: bash

   - Item 1

   | Paragraph 1

   - Item 2

   | Paragraph 2

   - | Item 3
     | Writing multiple lines makes it a normal bulleted list.

   - Item 4

     If the next line is indented, it becomes a normal bulleted list.

Result
^^^^^^

- Item 1

| Paragraph 1

- Item 2

| Paragraph 2

- | Item 3
  | Writing multiple lines makes it a normal bulleted list.

- Item 4

  If the next line is indented, it becomes a normal bulleted list.



Numbered List (Special)
-----------------------

| Creates a numbered list (special).

How to Write
^^^^^^^^^^^^

| Writing :kbd:`N.\ ` (number + period + space) at the beginning of a line creates a numbered list (special).
| If an item is written on multiple lines or indented on the next line, it becomes a normal bulleted list.

Example
^^^^^^^
.. code-block:: bash

   1. Item 1

   | Paragraph 1

   2. Item 2

   | Paragraph 2

   3. | Item 3
      | Writing multiple lines makes it a normal numbered list.

   4. Item 4

      If the next line is indented, it becomes a normal numbered list.

Result
^^^^^^

1. Item 1

| Paragraph 1

2. Item 2

| Paragraph 2

3. | Item 3
   | Writing multiple lines makes it a normal numbered list.

4. Item 4

   If the next line is indented, it becomes a normal numbered list.


Link Expressions to Reference Targets
-------------------------------------

| From an operational viewpoint, such as the corrections needed when the title of a reference target changes, specifying a title is basically prohibited.

.. code-block:: bash
   :name: prohibited_example_of_links_and_references_with_title

   OK: :doc:`reference target`
   OK: :ref:`reference target`
   NG: :doc:`title<reference target>`
   NG: :ref:`title<reference target>`


.. note::
         | OK: "\ :doc:`../../manuals/ansible-driver/index`\ "
         | NG: "\ :doc:`Click here for the Ansible driver manual <../../manuals/ansible-driver/index>`\ "

         | OK: "\ :ref:`manual_syntax_word`\ "
         | NG: "\ :ref:`Click here for the reference on code.<manual_syntax_word>`\ "

| As an exception, it may be used when referencing links to external pages.

.. code-block:: bash
   :name: exception_to_links_and_references_with_title

   reference target
   `title <reference target>`
   # Example
   OK: The Sphinx documentation is at https://www.sphinx-doc.org/en/master/.
   OK: `Sphinx documentation <https://www.sphinx-doc.org/en/master/>`_
   OK: The Sphinx documentation is `here <https://www.sphinx-doc.org/en/master/>`_.

.. note::
         | OK: The Sphinx documentation is at https://www.sphinx-doc.org/en/master/.
         | OK: `Sphinx documentation <https://www.sphinx-doc.org/en/master/>`_
         | OK: The Sphinx documentation is `here <https://www.sphinx-doc.org/en/master/>`_.



Prohibited Expressions
======================

H6 (Heading 6) and Above
------------------------

| This is the syntax for expressing an H6-level heading.
| Headings of H6 level or above (including H6) must not be used.

| Normally, if headings of H6 level or above are needed, the structure of the text is too complicated.
| You must avoid using H6 level or above by devising how to write the text.


Emphasis (Italic, Bold)
^^^^^^^^^^^^^^^^^^^^^^^

| Bold and italics, described below, must not be used.
| Select the appropriate :ref:`manual_syntax_word`.

.. code-block:: bash

   *Prohibited (italic)*
   **Prohibited (bold)**

*Prohibited (italic)*
**Prohibited (bold)**

CSV Table
^^^^^^^^^

| This is a way of writing a table in CSV format.
| Its use is prohibited because it is harder to read than the two methods above, for example when line breaks within fields are used.
