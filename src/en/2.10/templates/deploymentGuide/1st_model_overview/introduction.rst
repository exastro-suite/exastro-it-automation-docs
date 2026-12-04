============
Introduction
============

What Is the CloudSystem Template 1st Model
==========================================

| This is one of the CloudSystem template (hereafter, CS template) series.
| CS template is a general term for Exastro IT Automation packages. By introducing a CS template into ITA, it is created so that each system can easily be built automatically from ITA.
| The 1st model automatically builds and manages an auto-scaling web server with additional security functions on the AWS cloud.

Features of the 1st Model
=========================

| The auto-scaling web system is equipped with functions such as a bastion server, log collection, notification, and monitoring.
| By additionally building the additional security functions, you can use AWS account change management (AWS Config), visualization of security matters (AWS Security Hub), and so on.
| Applications are managed by running Ansible Playbooks from Exastro ITA on the built web servers.
| By running Conductor (V. Conductor) from Exastro ITA, the necessary users are automatically created and managed.

AWS Service Relationship Diagram
================================

| The next chapter shows a diagram listing the AWS services built for the "auto-scaling web system" and the "additional security functions". (IAM users and IAM roles are not included.)
