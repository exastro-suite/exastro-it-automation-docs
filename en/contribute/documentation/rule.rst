==================
Writing Guidelines
==================

Document Structure
==================

.. code-block:: text

    exastro-it-automation-docs
    |-- LICENSE
    |-- README.md
    |-- apple-touch-icon.png
    |-- asset                    # Stores material files
    |   |-- css                  # CSS files
    |   |-- img                  # Image materials
    |   `-- json                 # Content data
    |       `-- faq.json         # FAQ data
    |-- documentation
    |   |-- Makefile
    |   |-- _static
    |   |   |-- custom.css
    |   |   `-- favicon.ico
    |   |-- conf.py
    |   |-- exastro_documents
    |   |   |-- layout.html
    |   |   |-- static
    |   |   |   |-- exastro_documents.css
    |   |   |   |-- exastro_documents.js
    |   |   |   |-- fonts
    |   |   |   |-- img
    |   |   |   `-- option.css_t
    |   |   `-- theme.conf
    |   |-- html
    |   |   |-- _images
    |   |   |-- _sources
    |   |   |-- _static
    |   |   |-- genindex.html
    |   |   |-- index.html
    |   |   |-- objects.inv
    |   |   |-- search.html
    |   |   |-- searchindex.js
    |   |   `-- 2.0
    |   |       |-- index.html
    |   |       |-- ja
    |   |       `-- ja_manual_design
    |   |-- images
    |   |   |-- ja_manual_design
    |   |   |   |-- before_after_2_0.png
    |   |   |   |-- chart.png
    |   |   |   |-- image2.png
    |   |   |   |-- indexrst_syntax1_v2_0.png
    |   |   |   |-- role_of_index_rst_v2_0.png
    |   |   |   |-- sample_img_v2_0.png
    |   |   |   |-- title_in_index_rst_v_2_0.png
    |   |   |   |-- toctree2_v2_0.png
    |   |   |   |-- toctree_lvl1.png
    |   |   |   `-- toctree_lvl2.png
    |   |   `-- platform
    |   |       `-- administrator-console.png
    |   |-- index.rst
    |   |-- requirements.txt
    |   `-- 2.0
    |       |-- index.rst
    |       `-- ja
    |           |-- ansible-driver
    |           |-- appendix
    |           |-- create_param
    |           |-- index.rst
    |           |-- installation
    |           |-- installation_appendix
    |           |-- it_automation_base
    |           |-- manual_design
    |           |-- platform
    |           `-- rest_api
    |-- documents.html
    |-- documents_ja.html
    |-- downloads.html
    |-- downloads_ja.html
    |-- faq.html
    |-- faq_ja.html
    |-- favicon.ico
    |-- index.html
    |-- index_ja.html
    |-- learn.html
    |-- learn_ja.html
    |-- overview.html
    |-- overview_ja.html
    `-- webinar_ja.html


How to Write
============

Purpose
-------

| This section describes how to write text that is highly valuable to users.

Prerequisites
-------------

| This section is written for the following readers:

- Authors who do not know how to express things when creating documents
- Proofreaders who want to raise the level of documents even further


Overview
--------

| Text that is highly valuable to users is text that clearly and concisely describes the means of reaching the user's goal at minimum cost. To write such text, you need to share the purpose and goal of the text and make the means (process) to reach the goal clear. It is also necessary to set a premise (start) to prevent the process from diverging.

Details
-------

| Following a use case lets you write easy-to-understand text.
| If you keep in mind what the purpose is and what process achieves it, the above content will naturally be included.
| A cooking recipe is a good model: there is something you want to make (purpose), you prepare the necessary ingredients (prerequisites), cut the ingredients, cook them, and season them (overview and details), and the recipe summarizes this series of steps.
| When cooking, the length of the knife blade or the capacity of the pot is not a big concern; what the user is truly interested in is how to complete the desired dish.

| The specific structure of text that is highly valuable to users should be as follows.

1. Purpose
2. Prerequisites
3. Overview
4. Details
5. Examples
6. Appendix

| "1. Purpose" is content that should be written to align viewpoints with the reader (user).
| By clarifying why the operation is necessary and what the work is for, the user can start reading the text from the same viewpoint, which makes understanding smoother. It also serves as a criterion for judging whether the content the user is looking for is included in the text.

| "2. Prerequisites" are conditions that moderately limit the situation to prevent the means from diverging when putting the means into practice.
| Adding too many conditions limits the situation too much, so they should not be made too strict.

| "3. Overview" describes, in about one sentence, the purpose of a function and how it is used when explaining it.
| Because its aim is to help the reader understand the whole picture of the details described later, it should express the general idea as concisely and accurately as possible.

| "4. Details" explains, at the procedure level, the specific means that the user carries out.
| The specifications of the function may also be described, but information that is too detailed can actually hinder understanding, so put it in "6. Appendix". For the same reason, content that deviates from the original usage scenario (exceptions and incorrect operations) should be removed from the text by using :ref:`manual_syntax_note`, so that only normal-case operations are described in the text.

| "5. Examples" describes concrete methods to make it easier to understand how to use the function.

| "6. Appendix" mainly describes the most detailed level of information, such as function specifications.


Examples
--------

| Refer to the structure of this section.


Writing Style and Wording
=========================

Writing style:
  | Polite form (desu/masu style) (no noun-ending sentences)  (applies to the Japanese documents)

Long vowel mark:
  | In principle, write long vowels with the long vowel mark "ー".  (applies to the Japanese documents)
  | * Compliant with JIS (Japanese Industrial Standards) "Z8301"


Notation Variations
===================

| Avoid two or more expressions with the same meaning, and unify them into one.
|  e.g.
|  　"ビルド" and "生成" (build, generate)  --> Unify to "ビルド" (build).
|  　"できます" and "出来ます" (can do)  --> Unify to "できます".


Terminology
===========

| When using terminology (technical terms), always explain its meaning first before using it.


Grammar Errors
==============

| The output of the syntax checker attached to the editor or of the build must not contain Warnings or Errors.
| Resolve problems by an appropriate method and commit only when there are no grammar errors.
