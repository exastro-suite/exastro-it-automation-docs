====================================================================
Checking the Execution Environment Specifications and Agent Settings
====================================================================

Overview
--------

The ITA execution environment (container) was fixed to Python 3.9, and the modules available were limited. The agent also needed proxy and service settings.
This section introduces what to check about the execution environment and the agent before the build.

Prerequisites
-------------

-  The ITA execution environment was registered from the definition for AWS
-  All outbound communication goes through a proxy

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are done by the AI Assistant, and steps without a tag are done by a person.

1. Give instructions to check the execution environment version and the agent settings
2. (AI Assistant) Check the Python version of the execution environment and the versions of the available collections. This time: Python 3.9, ansible-core 2.15, amazon.aws 9.5.2, and community.aws 9.3.0. community.general is not installed
3. (AI Assistant) Cover the missing modules (such as SSM Run Command, CloudFormation drift detection, and CloudWatch metrics) with boto3 scripts
4. (AI Assistant) Set up the agent service. Pass the settings, including no_proxy, in the drop-in configuration. Enable lingering so that it runs as a user service
5. (AI Assistant) After aligning the versions again, redo the connection check (see ":doc:`/kb/ai_assistant/build/03_register_onprem`")

Points to Note
--------------

-  When ITA was replaced with the official release of 2.10.0, the tool names, the extensions of files that can be registered (.sql and others are not allowed), and the behavior right after linking changed. When the version changes, check again.
-  ITA and the agent did not cut off a 60-minute execution (this was tried at the start of the build). Therefore, a single procedure sent through SSM was designed to fit within a total of 3300 seconds (55 minutes), which is shorter than 60 minutes. Calculate by adding the execution limit of each step and the wait until delivery. Split long processing into separate steps. The longest process this time, loading the test data, took about 80 seconds.
-  Some of the versions available in the execution environment could not be fully confirmed by the AI Assistant alone, and a person confirmed them by checking public information.
-  The versions of the execution environment (Python 3.9 and each collection) are the ones used in this case. When reusing them, check again the versions and support status of the execution environment and the libraries you use. This time as well, boto3 gave a warning that it would end support for Python 3.9 (see ":doc:`/kb/ai_assistant/build/12_aws_integration`").
-  When aligning versions, first check what can be done in the execution environment (see ":doc:`/kb/ai_assistant/design/14_pre_build_check`" in the :doc:`/kb/ai_assistant/design/index` part).

