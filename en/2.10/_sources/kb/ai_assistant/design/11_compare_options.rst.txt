===============================
Comparing Design Change Options
===============================

Overview
--------

When an alternative option appears, a standard for comparing its pros and cons is needed. This time, 'what was given up' was put into a table, and a person decided whether to accept it. The table is created by the AI Assistant feature.
This section introduces how to create the table of what is given up, and the tables from this project.

Procedure
---------

The person who writes the design document proceeds in the following order.

1. Line up the plan to be withdrawn and the alternative plan
2. Ask the AI Assistant to put what is given up with the alternative into a table. The columns are 'What was withdrawn or changed', 'What was given up', and 'How it was mitigated'
3. A person checks the table and decides whether to accept it
4. The AI Assistant leaves the table in the design document. The person who writes the design document checks the content

The table from this project is as follows.

.. list-table::
   :header-rows: 1

   * - Design Change
     - What Was Withdrawn or Changed
     - What Was Given Up
     - How It Was Mitigated
   * - Example 1 (ver3)
     - The plan to place agents inside AWS
     - 'AWS keys do not leak even if ITA is breached'. The possibility that AWS privileges could be taken if 04 is breached
     - (As of ver3) Separate IAM permissions by purpose (monitoring is read-only, separate from build), key rotation, and CloudTrail. Later, in ver5, keys were made 3 sets by purpose, but in ver8 they became one set of keys of a shared IAM user, and splitting by purpose was no longer possible (see `Example 3`_)
   * - Example 2 (ver6)
     - The strong network configuration
     - The use of external services such as Secrets Manager. The RDS password is held as a Lambda environment variable (no customer-managed KMS key is specified. A user with permission to view the Lambda configuration can see the value)
     - Measures (ver6): disable public access for RDS, and limit connection sources to Web/AP and Lambda with Security Groups. Lambda is placed in the VPC. Remaining risk: holding the password in an environment variable was accepted. Measures added later (ver10 onward): separate DB users into an administrative user and a business user, and require TLS for communication
   * - _`Example 3` (ver8)
     - Splitting keys by purpose
     - Separating the credentials of the shared IAM user by purpose. Narrowing the permissions of the shared user itself. Identifying the individual who operated the shared user
     - Keys are recreated every 180 days. Tracking of workers is done with ITA's execution history (CloudTrail records operations by the shared user, but it cannot identify the individual). The rules for not exposing resources publicly are fixed in the templates. In the build, a permissions boundary (Permissions boundary) was attached to IAM roles (this does not split the shared user's permissions by purpose)
   * - Example 4 (ver10)
     - Reuse of the existing internal-only SG
     - The form in which ITA does not hold the allowed addresses
     - The allowed addresses are carried over and a new SG is created

..

In Example 2, keeping RDS from being exposed externally was given priority. Even without real data, it would become a path for intrusion and financial damage.

Points to Note
--------------

-  Have 'How it was mitigated' written in the table as well. After writing the risks, decide how to mitigate them, and accept them. Have the measures and the remaining risks written separately.
-  This approach was also usable in the build. When the shared IAM user's permissions turned out to be insufficient, we had permissions added and changed to a form where a permissions boundary (Permissions boundary) is attached to IAM roles.
-  Have the plans that were not adopted, and the reasons, left in the design document as well.

