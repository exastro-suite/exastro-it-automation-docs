=====================================
Creating and Configuring Certificates
=====================================

Overview
--------

A self-signed certificate was used for HTTPS on the ALB. The certificate was created inside the ITA execution environment container, imported into ACM, and attached to the ALB. The private key of the certificate is a confidential value, so the rules in ":doc:`/kb/ai_assistant/build/20_secret_protection`" were applied to the key as well.
This section describes the rules for putting a certificate into ACM, and the points where people tend to get stuck.

Prerequisites
-------------

-  The shared IAM user has permission for ACM operations (see ":doc:`/kb/ai_assistant/build/05_aws_permissions`")
-  In the design, the plan was to create the certificate on the host OS of 04 (see ":doc:`/kb/ai_assistant/design/14_pre_build_check`" in the :doc:`/kb/ai_assistant/design/index` part)

Procedure
---------

Proceed in the following order. Steps marked "(AI Assistant)" are done by the AI Assistant feature, and steps without a tag are done by a person.

1. Give instructions to create and configure the ALB certificate
2. (AI Assistant) Create a temporary folder in the execution environment container, and create a key (2048 bits) and a self-signed certificate in it
3. (AI Assistant) Import the key and certificate into ACM by passing them as contents (strings). Add no_log to the task that reads the key and the task that puts it into ACM. The name tag (name_tag) is required. Set the Name tag to the same value as name_tag
4. (AI Assistant) After the import, whether it succeeds or fails, delete the temporary folder together with the key (always delete it with always in the Playbook)
5. (AI Assistant) Display only the end of the certificate ID and the decided items (domain name, status, expiration, key type, tags). Do not display the certificate body or the key
6. Check that the contents of the key do not appear in the execution log
7. (AI Assistant) Specify the imported certificate in the HTTPS listener of the ALB
8. (AI Assistant) Running it again with the same name_tag changes nothing if the contents are the same. If the contents differ, the certificate with the same ARN is overwritten

Points to Note
--------------

-  This time, importing a 4096-bit key failed, so a 2048-bit key was used. Check the key length first in the descriptions of the services and tools to be used.
-  Do not keep the key outside the temporary folder of the container. Do not keep it in sheets or file items either.
-  If you specify tags, existing tags that you did not write are deleted (the default of purge_tags is true). Write all the tags.
-  If there are 2 or more certificates with the same Name, it fails.
-  If you set the state to absent and specify domain_name, the certificates of that domain name are deleted from everywhere in the region. Do not use this in a shared account.
-  A dry run does not return the ARN. The plan result does not show the ARN.
-  A search (_info) does not fail even if nothing is found. Check that the result is exactly 1 item before using it.
-  A self-signed certificate causes a warning in the browser. The internal proxy also blocked it in some cases (see ":doc:`/kb/ai_assistant/build/18_browser_check`").

