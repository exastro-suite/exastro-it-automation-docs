=============================
AWS Environment Configuration
=============================

.. _aws_environment_configuration:

AWS Environment Configuration
=============================

-  Perform the following settings (1) to (3), which are required to build the auto-scaling web system, in the AWS Management Console.
-  Perform settings (1) to (3) in the region where the auto-scaling web system will be built.
-  Make a note of the obtained setting information, as it will be registered in ITA.


AWS Environment Settings for Building the Auto-Scaling Web System
-----------------------------------------------------------------

(1) Registering an AMI (Amazon Machine Image)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- | Register the AMI image to be used in EC2 > Images > AMIs and obtain the "AMI ID".
  | (Reference) AMI (https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/AMIs.html)

(2) Creating a key pair
^^^^^^^^^^^^^^^^^^^^^^^

- | Create a key from "Create key pair" in EC2 > Network & Security > Key Pairs, and
  | obtain the "key pair file (.pem)" and the "key pair name" used by the "bastion server" and the "web server".
  | (Reference) Key pairs (https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-key-pairs.html)

(3) Registering an SSL certificate for ELB
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- | Register a certificate in Certificate Manager and obtain the "ARN (Amazon Resource Name)".
  | (Reference) Certificate Manager (https://aws.amazon.com/certificate-manager/)




