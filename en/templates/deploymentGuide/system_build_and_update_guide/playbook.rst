=======================================
Running the Playbook on the Web Servers
=======================================

Changing the Key Pairs in File list
=========================================

1. Log in to ITA as the "Infra administrator".

   .. tip::
      | Executor: Infra administrator
      | User name: infra-admin
      | Password: password

2. Click the "Ansible Common" icon in the main menu.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/playbook/playbook_file_keypair_01.png
      :width: 4.72721in
      :height: 4.6604in

3. Go to "File list" and click the "Filter" button.

4. Check the records whose "File embedded variable name" is "CPF_KEY_PAIR_BASTION" and "CPF_KEY_PAIR_WEB" and click the "Edit" button.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/playbook/playbook_file_keypair_02.png
      :width: 4.72721in
      :height: 4.6604in

5. Click "Files" of the record whose "File embedded variable name" is "CPF_KEY_PAIR_BASTION".

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/playbook/playbook_file_keypair_03.png
      :width: 4.72721in
      :height: 4.6604in

6. In the file selection dialog, select the key pair file for the "bastion server" obtained in (2) of ":ref:`1st Model Deployment Procedure/AWS Environment Configuration<aws_environment_configuration>`" and click the "Open" button.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/playbook/playbook_file_keypair_04.png
      :width: 4.72721in
      :height: 4.6604in

7. Click "Files" of the record whose "File embedded variable name" is "CPF_KEY_PAIR_WEB".

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/playbook/playbook_file_keypair_05.png
      :width: 4.72721in
      :height: 4.6604in

8. In the file selection dialog, select the key pair file for the "web server" obtained in (2) of ":ref:`1st Model Deployment Procedure/AWS Environment Configuration<aws_environment_configuration>`" and click the "Open" button.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/playbook/playbook_file_keypair_06.png
      :width: 4.72721in
      :height: 4.6604in

9. Click the "Edit confirmation" button.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/playbook/playbook_file_keypair_07.png
      :width: 4.72721in
      :height: 4.6604in

10. Click the "Apply edit" button in the "Edit confirmation" popup screen.

    .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/playbook/playbook_file_keypair_07.png
       :width: 4.72721in
       :height: 4.6604in


Executing the Conductor
=======================

1. Log in to ITA as the "Infra administrator".

   .. tip::
      | Executor: Infra administrator
      | User name: infra-admin
      | Password: password

2. Click the "Conductor" icon in the main menu.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/playbook/playbook_conductor_01.png
      :width: 4.72721in
      :height: 4.6604in

3. | On the "Conductor class list" screen, click the "Details" button of the record whose "Conductor name" is "Run Playbook on web servers".
   | Searching by "Conductor name" in the filter helps avoid mistakes.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/playbook/playbook_conductor_02.png
      :width: 4.72721in
      :height: 4.6604in

4. Click the "Execute work" button on the "Conductor class edit/execute" screen.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/playbook/playbook_conductor_03.png
      :width: 4.72721in
      :height: 4.6604in

5. Click the "Select operation" button on the "Work execution settings" popup screen.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/playbook/playbook_conductor_04.png
      :width: 4.72721in
      :height: 4.6604in

6. On the "Select operation" popup screen, select the "Environment A (1st model)" record and click the "Confirm selection" button.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/playbook/playbook_conductor_05.png
      :width: 4.72721in
      :height: 4.6604in

7. Click the "Execute work" button on the "Work execution settings" popup screen.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/playbook/playbook_conductor_06.png
      :width: 4.72721in
      :height: 4.6604in

8. Confirm that "Completed normally" is displayed in the status.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/playbook/playbook_conductor_07.png
      :width: 4.72721in
      :height: 4.6604in


Checking the Web Page
=====================

1. Paste the ELB DNS name noted in (\*3) of ":ref:`auto_scaling_aws_resource_check_after_conductor`" into the address bar of the browser and press the Enter key.

2. Confirm that an image is displayed on the screen shown below.

   .. figure:: /images/ja/templates/deploymentGuide/system_build_and_update_guide/playbook/playbook_web_page.png
      :width: 4.72721in
      :height: 4.6604in


