=============================
Notes on Values Passed to AWS
=============================

Overview
--------

Creation was rejected because the strings passed to AWS contained characters that cannot be used, or because empty values were copied incorrectly. A new creation may not be caught by plan and may be rejected for the first time at apply.
This section describes the examples rejected this time and what to check beforehand.

Prerequisites
-------------

-  Tags and descriptions are written in the CloudFormation template

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are performed by the AI Assistant, and steps without a tag are performed by a person.

1. Instruct the AI Assistant to check the strings and empty values passed to AWS before apply
2. (AI Assistant) Check the usable characters for each resource and item. The problem this time was the value of the tag (Purpose) attached to the CloudFormation stack. The usable characters were letters (including Japanese), digits, spaces, and \_ . : / = + - @, and "・" was rejected by CreateStack. To be on the safer side, the Playbook checks this value by limiting it to alphanumeric characters and the symbols above. This is what happened in this environment. Depending on whether the rejection was caused by an AWS service, the environment's rules (such as policies), or a tool, the result may differ in other environments. Check in the environment you use
3. (AI Assistant) For security group descriptions (GroupDescription and the rule Description), do not use Japanese, and limit them to alphanumeric characters, spaces, and hyphens. The Playbook checks this before apply
4. (AI Assistant) For empty values, distinguish null from an empty string (""), and copy them by comparing with the actual item
5. (AI Assistant) Check the strings to be passed inside the Playbook before apply. For a new creation, plan sends only a syntax check of the template to AWS. The value of a stack tag cannot be checked, so it is rejected for the first time at apply
6. (AI Assistant) When a request is rejected, change where to check according to the type of error. When a resource in the stack fails, look at the CloudFormation stack events (the Playbook displays the failure events when a new creation fails). When the result cannot be seen in a no_log task, look at errorMessage in the CloudTrail event history. This time, the cause of the tag rejection was found in CloudTrail

Points to Note
--------------

-  This time, the first apply of the network foundation was rejected because of "・" in a tag, and succeeded when it was run again. It was not found by plan.
-  null was copied incorrectly as an empty string, and plan failed. The AI Assistant guessed the cause wrongly twice. A person compared the actual items and found the cause. Do not decide the cause by guessing, but check it against the actual items.
-  Account IDs (12-digit numbers) may appear in the execution log. Add processing to mask the output (see ":doc:`/kb/ai_assistant/build/20_secret_protection`").

