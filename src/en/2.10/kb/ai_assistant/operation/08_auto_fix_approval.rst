====================================================================
Anomalies Fixed Automatically and Anomalies Requiring Human Approval
====================================================================

Overview
--------

Anomalies were divided into those fixed automatically, those fixed with a person's permission, and those not fixed. What is fixed automatically is a verifiable operation such as a reinstall, up to once per execution. Matters involving cost, policy, or permissions are decided by a person.
This section introduces the classification used this time and the procedure for adding a new anomaly to the targets fixed automatically.

Prerequisites
-------------

-  The rules and the Conductor are in place (see ":doc:`/kb/ai_assistant/operation/01_flow`")

Procedure
---------

The classification used this time is as follows.

.. list-table::
   :header-rows: 1

   * - Anomaly
     - Handling
     - Details
   * - Anomalies in nginx and the Web application
     - Fixed automatically
     - Reinstall and verify. If the verification does not pass, end abnormally
   * - EC2 stopped
     - Fixed with a person's permission
     - Not fixed automatically; ends abnormally. The AI Assistant proposes starting it, and a person gives permission and starts it
   * - ALB anomalies
     - Not fixed
     - No procedure for operating the ALB has been created
   * - The business API stopped
     - Fixed automatically
     - Reinstall and verify
   * - The integration stopped
     - Fixed automatically
     - Re-enable cron and verify (ends with a warning even when fixed)
   * - RDS automatic startup
     - Stopped again automatically
     - The scheduled execution stops it
   * - Integration anomalies, items requiring action, inspection NG
     - Not fixed
     - Write to the AI request, and a person investigates
   * - Items near expiry or past expiry
     - Not fixed
     - Write to the AI request. Recreating an access key requires a request to the environment team and a person's input (see ":doc:`/kb/ai_assistant/build/12_aws_integration`" in the :doc:`/kb/ai_assistant/build/index` part)

..

The procedure for making an unknown anomaly a target of automatic fixing after handling it manually is as follows. Steps marked (AI Assistant) are performed by the AI Assistant, and steps without a tag are performed by a person.

1.  Instruct the AI Assistant to make the manually handled anomaly a target of automatic fixing
2.  (AI Assistant) From what was done manually, create a proposal for detection, classification, response, and linkage
3.  Review the proposal and decide whether it is acceptable to fix automatically (side effects, cost, permissions; up to once per execution)
4.  (AI Assistant) Detection: make the status list or the inspection return that anomaly as an event (raise the code version, run plan, have a person review it, and then apply)
5.  (AI Assistant) Classification: in the label assignment, add a condition that determines the work number from the event type. When making a new AWS-side type a dedicated task, remove it from the condition "Other AWS-side inspection NG"
6.  (AI Assistant) Response: turn the operation done manually into a Movement. First look for whether existing components are sufficient, and if not, create a new Playbook, parameter sheet, Movement, and operation
7.  Create the Conductor on screen (active flag check, response, conditional branch)
8.  (AI Assistant) Register the action and the rule (the filters are the work number and the active flag)
9.  (AI Assistant) Deliberately cause the anomaly, and confirm that it is fixed automatically, that it is written to the AI request if it is not fixed, and that nothing runs when the active flag is off (see ":doc:`/kb/ai_assistant/operation/09_failure_injection_test`")
10. (AI Assistant) Record it in the procedure document and the handover documents

Points to Note
--------------

-  When fixing with a person's permission, a person reviews the AI Assistant's proposal and gives permission. Changes are applied after the plan is reviewed.
-  We have not built a mechanism by which the AI Assistant automatically turns an unknown anomaly into a known one. Rules are added only when a person instructs it.
-  Types that are not classified remain "Unknown" in the event history. They are not written to the AI request.
-  The Playbooks and procedures that the AI Assistant created when handling an anomaly manually can be used as-is as response components.

