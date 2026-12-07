=============================
Checking Screens in a Browser
=============================

Overview
--------

The ALB screen could be opened from the ITA execution environment, but not from the browser of a PC in the company. The cause was that the internal proxy blocks sites with self-signed certificates. As a result of a meeting, it was decided to check the screens from inside the company over HTTP for the time being.
This section describes how to isolate the problem when a page cannot be opened in a browser, and what was changed to use HTTP. This handling is specific to this environment, and it does not recommend HTTP in general.

Prerequisites
-------------

-  The ALB receives HTTPS with a self-signed certificate (see ":doc:`/kb/ai_assistant/build/15_certificate`")
-  The PC in the company communicates with AWS through a proxy

Procedure
---------

Proceed in the following order. Steps marked "(AI Assistant)" are done by the AI Assistant feature, steps marked "(environment team)" are done by the environment team, and steps without a tag are done by a person.

1.  Tell that the page cannot be opened in the browser of the PC in the company, and give instructions to isolate the problem
2.  (AI Assistant) Isolate the problem. Call the ALB from the ITA execution environment through the proxy (200 was returned). Check whether the EC2 log has a request from the browser (it did not). AWS, the ALB, nginx, and the application had no problems
3.  Try opening it with the browser and curl on the PC in the company, and report the results. This time, the browser could not proceed after the certificate warning, and curl did not reach it either
4.  (AI Assistant) Narrow down the cause. It was assumed that the internal proxy blocks sites with self-signed certificates
5.  Consult the environment contact. The environment contact replied that they could not answer because it is managed on the environment side
6.  (AI Assistant) Draft the material for the consultation
7.  Review the material and consult the contact in the company
8.  In a meeting, decide 'open with HTTP for the time being'
9.  (AI Assistant) Draft the changes and the text of the request. (a) Ask the environment team to add a TCP 80 allow rule to their Security Group (keep 443). (b) Add an HTTP listener to the ALB (keep the HTTPS listener. The ITA tests and screen saving stay on 443). (c) Make it possible to remove the cookie Secure attribute in the web application settings. (d) Add 80 to the expected values of the inspection
10. Review the draft and the request text and decide, then send the request to the environment team
11. (environment team) Add a TCP 80 allow rule to the Security Group
12. (AI Assistant) Apply (b) to (d)
13. After the allow rule is in effect, open it in the browser and check. This time, it opened over HTTP on day 28 from the start

Points to Note
--------------

-  Browser checks tend to remain until the end of the build. Because of the company network, there are cases that cannot be fixed on the AWS side.
-  The Security Group of the environment team cannot be fixed by yourselves. Have the request text drafted, and have a person send it.
-  The ALB name changes every time the application layer is recreated. An exception request that specifies the name cannot be made.
-  Over HTTP, the browser does not save cookies with Secure, and even after identifying oneself, the user is returned to the entrance. When switching to HTTP, change the cookie settings as well.
-  Port 80 was allowed only from the same range of the internal proxy exit as HTTPS (443). 0.0.0.0/0 and SSH were not allowed. In the inspection, it was confirmed that 443 and 80 are in the same range.
-  Over HTTP, the contents of communication and the session information (cookies) cannot be protected. Therefore, only test data is handled. Real business data is not handled.
-  The cookie Secure attribute was built to be set only for HTTPS. While opening over HTTP, cookies flow unencrypted.
-  HTTP is a handling due to the circumstances of this environment, and is not used for production business.

