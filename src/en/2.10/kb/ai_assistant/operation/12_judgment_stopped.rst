====================================
Checking When Evaluation Has Stopped
====================================

Overview
--------

Even when an anomaly occurs, an event may remain 'under review' and evaluation may not proceed. This section introduces how to tell when the evaluation process is not progressing, what to save before restarting it, and what to check after restarting it. It includes operations on the server on which ITA runs.
This time, on day 36, we deliberately caused an anomaly as a test, noticed that an event stayed 'under review' and did not progress, restarted the evaluation process, and resumed. Only the evaluation process container was restarted.

Prerequisites
-------------

-  ITA runs in containers (Docker this time)
-  There is a person who can run commands on the ITA server (the ITA administrator; the person proceeding with the build may also take this role)
-  Evaluation results and the Conductor execution history can be read with the MCP operations available in this environment. The event history cannot be read, so view it on the screen

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are performed by the AI Assistant, and steps without a tag are performed by a person.

1.  When you notice that an event stays 'under review' and does not progress, tell the AI Assistant which event it is, and instruct it to investigate
2.  (AI Assistant) Read the evaluation results and the Conductor execution history, and check whether the records are increasing. Also look for scheduled executions whose next scheduled time has passed but whose execution history has not increased
3.  View the event history on the screen, and report the time of any event whose status remains 'under review' and does not change
4.  (AI Assistant) Compare against the following table, narrow down the processes suspected of having stopped, and draft a request to the ITA administrator for confirmation
5.  Check the request, and ask the ITA administrator for confirmation (if the ITA administrator is the person proceeding with the build, go straight to the next step)
6.  On the ITA server, check whether the containers are running (docker ps) and the last time in the log (the end of docker logs)
7.  Before restarting, save the state of the stuck process (the list of running processes and what they are waiting for) and the whole log from before and after the stop. They are lost when restarted
8.  Only when the stopped process is the evaluation process, decide whether it is acceptable to restart it, and restart it (docker restart). Restart only the evaluation process container
9.  After restarting the evaluation process, view the event history on the screen, and check whether the events that were 'under review' have been evaluated. This time, events past their validity period were also evaluated
10. (AI Assistant) Read the evaluation results, and check that the records of rule matches have increased and that the Conductor has run

If a process other than the evaluation process (such as the scheduled execution process) has stopped, do not perform the restart in step 8. Hand what was saved up to step 7 to the ITA administrator, and the administrator decides the response.

.. list-table::
   :header-rows: 1

   * - Symptom
     - Process suspected of having stopped
     - Response
   * - An event stays 'under review' and does not change. Evaluation results do not increase
     - Evaluation process
     - As in steps 7 and 8. Save the state and logs, and then restart the evaluation process container
   * - The Conductor execution history does not increase even after the next scheduled time of scheduled execution has passed
     - Scheduled execution process
     - Do not restart. Save the state and logs, and confirm with the ITA administrator
   * - The last time in the container log is old (in this environment, the evaluation process wrote to its log about every 11 seconds)
     - The process that writes that log
     - If it is the evaluation process, as in steps 7 and 8. If it is not the evaluation process, do not restart, and confirm with the ITA administrator

..

Points to Note
--------------

-  Restarting is limited to the evaluation process. This time, only the evaluation process container was restarted. No procedure has been created for restarting other processes, such as the scheduled execution process.
-  Before restarting, save the state and logs. When restarted, the state of the stuck process is lost.
-  Logs are lost when a container is recreated. Before replacing the ITA version, export the logs. During the replacement, set a work stop period on scheduled executions (in this replacement, it was set on the scheduled executions for restarting RDS and for the AWS-side check).
-  Before handing over the saved files, a person checks that they contain no password, token, or access key values. Do not collect the list of environment variables or container settings.
-  The ITA administrator decides whether it is acceptable to restart. The AI Assistant cannot access the ITA server.
-  There is no notification, so a person goes to check whether 'under review' continues in the event history (see ":doc:`/kb/ai_assistant/operation/01_flow`").

