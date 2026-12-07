===============================================================
Registering On-Premises Devices and Checking the AWS Connection
===============================================================

Overview
--------

At the start of the build, we checked whether ITA could connect to the 5 on-premises devices, localhost, and AWS. The AWS build starts after confirming that the connections work.
This section introduces how to register the devices and how to proceed with the connection check.

Prerequisites
-------------

-  5 on-premises devices and the shared IAM user for AWS
-  The ITA agent is already installed on 04 (the installation is handled by someone else)

Procedure
---------

Proceed in the following order. Steps marked (AI Assistant) are done by the AI Assistant, and steps without a tag are done by a person.

1. Give instructions to check whether ITA can connect to the on-premises devices and AWS
2. (AI Assistant) Register the devices in the device list. Register them with the authentication method left blank
3. Enter the authentication method and password from the ITA screen
4. (AI Assistant) Create and run a connection check Movement for each device (5 sets this time)
5. (AI Assistant) If a connection fails, isolate the cause in the order of localhost, 04, and all devices
6. (AI Assistant) Check the connection to AWS in the same way
7. (AI Assistant) Reflect the results in the work plan. This time, this stage was substantially completed on the first day

Points to Note
--------------

-  If the authentication method is set to 'password authentication', a password becomes required. When registering from the AI Assistant, register with the authentication method left blank, and enter the authentication method and the password together on the screen.
-  Whether a proxy was configured differed by device (configured on 01 to 03, not configured on 04 and 05). If a connection fails, suspect differences in the settings of each device.
-  Try a doubtful assumption on a small scale with a check Movement.

