=======================================
Reflecting Your Own Ideas in the Design
=======================================

Overview
--------

During design, a person may think of a function that is needed to make the system practical. This time, an analysis function was added after the first exchange. When you consult the AI Assistant feature about an idea, it proposes what functions the system should have.
This section introduces, using the analysis function as an example, the flow of putting an idea into the design.

Procedure
---------

The person who writes the design document proceeds in the following order.

1. Communicate the idea as it is. This time, the person said they wanted to add an analysis function to make the system practical. They wanted to see sales trends and lost opportunities, and to use the results to plan which inventory to prepare, when, and how much
2. Have the AI Assistant feature propose the functions the system should have. The proposal this time had three parts: placement of the analysis, the indicators to provide, and what is outside the scope of the analysis (ver1)
3. Check the advantages and disadvantages of the proposal, and decide what to adopt
4. Check whether the adopted function affects other chapters. This time, for the analysis, a lost-opportunity table and a stockout history table were added to the data design (ver1)
5. Have the AI Assistant feature add a chapter for the function to the design document. Have it write the out-of-scope items as well

.. image:: /images/ja/knowledge/ai_assistant_design/06_idea_consultation_1.png
   :alt: Screen for consulting the AI Assistant feature about a function

The analysis design expanded over several versions.

.. list-table::
   :header-rows: 1

   * - Version
     - Sections of the analysis design
   * - ver1
     - Section 3: placement of the analysis, indicators to provide, out of scope of the analysis
   * - ver10
     - Section 8: sales trends, lost opportunities, inventory efficiency, order processing status, integration quality, use in management decisions, etc.

..

Points to Note
--------------

-  Have the out-of-scope items written in the design document as well. The analysis design this time had an 'out of scope of the analysis' section from the first version.
-  Adding a function also affects the data and integration design. Check the data (tables) the added function needs and how that data is loaded.
-  You do not need to adopt every proposal. The person who writes the design document checks the advantages and disadvantages and decides.

