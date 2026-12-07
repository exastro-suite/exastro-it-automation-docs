==============================================
Preparing the OASE Agent and Collecting Events
==============================================

Overview
--------

To collect the anomalies returned by the status list on 04 into ITA's OASE, the OASE agent was run on 04. The agent reads the status list every 60 seconds and sends it to ITA as events.
This section introduces the order in which to install the agent and the points where we got stuck.

Prerequisites
-------------

-  The status list on 04 is in place (see ":doc:`/kb/ai_assistant/operation/01_flow`")
-  04 connects to ITA through a proxy
-  Agent installation is shared with the environment team (the environment team handles the settings, and the person advancing the build handles the token and startup)

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are performed by the AI Assistant, steps marked (environment team) are performed by the environment team, and steps without a tag are performed by a person.

1.  Instruct the AI Assistant to install the OASE agent
2.  (AI Assistant) Create the request text for the environment team and a draft of the configuration file (10 items)
3.  Send the request to the environment team
4.  (environment team) Configure everything except the token (folders, container settings, host network, destinations that bypass the proxy)
5.  Register the event collection on the ITA screen (it could not be registered with the MCP operations available in this environment). Set the acquisition interval to 60 seconds, the event ID item to id, and the validity period to 1 hour. Do not use duplicate elimination
6.  Issue the token on the ITA screen
7.  On 04, write the token to the configuration file without showing it on screen (permission 600). The AI Assistant guides you through the commands one at a time
8.  Start the agent. Confirm that the log shows the retrieval of settings and the collection of events, and that there are no errors
9.  Check the event history on screen, and confirm that events have arrived and that labels have been assigned (type, target, message, ID, first detected time, active flag, and work number (a number that indicates which response an event is linked to; it is determined from the event type by label assignment))
10. (AI Assistant) Read the evaluation results and confirm whether a rule matched

Points to Note
--------------

-  The officially published agent image was up to 2.9.0, one version older than the ITA itself. Before installing, check whether the image is published. This time, it worked with 2.9.0.
-  If the user inside the container and the owner of the host folder do not match, writing fails (rootless podman). Change the folder owner to match the container user, and then restart.
-  Because there was no dedicated account, the token was issued with the same account as the AI Assistant. If you delete a token of this account, all tokens of the same user become invalid, so do not delete it. We have not switched to a dedicated account. When you switch, rewrite the configuration file and restart. In the meantime, the agent's operations and the AI Assistant's operations cannot be distinguished by user name.
-  Do not write the token value in documents or records. The command that checks the settings displays the token, so do not run it without filtering.
-  The operation commands are status check, log check, stop, start, and restart.
-  The first event had the active flag off, so it did not match a rule and was "Unknown". This is correct behavior (see ":doc:`/kb/ai_assistant/operation/07_event_not_matched`").

