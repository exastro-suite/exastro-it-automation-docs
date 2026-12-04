
.. list-table:: Values list for ita-by-ansible-execute
   :widths: 25 25 10 20
   :header-rows: 1
   :align: left
   :class: filter-table

   * - Parameters
     - Description
     - Change
     - Default Value / Available Options
   * - exastro-it-automation.ita-by-ansible-execute.replicaCount
     - Number of Pod replicas
     - Disabled
     - 1
   * - exastro-it-automation.ita-by-ansible-execute.image.repository
     - Container image repository name
     - Disabled
     - docker.io/exastro/exastro-it-automation-by-ansible-execute
   * - exastro-it-automation.ita-by-ansible-execute.image.tag
     - Container image tag
     - Disabled
     - ""
   * - exastro-it-automation.ita-by-ansible-execute.image.pullPolicy
     - Image pull policy
     - Enabled
     - | :program:`IfNotPresent` (Default): Pull only if the container image does not exist
       | :program:`Always`: Always pull
       | :program:`None`: Do not pull
   * - exastro-it-automation.ita-by-ansible-execute.extraEnv.EXECUTE_INTERVAL
     - Wait time from the end of processing until the next execution
     - Disabled
     - 10
   * - exastro-it-automation.ita-by-ansible-execute.extraEnv.ANSIBLE_AGENT_IMAGE
     - Ansible Agent container image repository name
     - Disabled
     - exastro/exastro-it-automation-by-ansible-agent
   * - exastro-it-automation.ita-by-ansible-execute.extraEnv.ANSIBLE_AGENT_IMAGE_TAG
     - Ansible Agent container image tag
     - Disabled
     - 2.0.0
   * - exastro-it-automation.ita-by-ansible-execute.extraEnv.PLATFORM_API_HOST
     - Hostname used by the internal API endpoint published by Exastro Platform
     - Disabled
     - "platform-api"
   * - exastro-it-automation.ita-by-ansible-execute.extraEnv.PLATFORM_API_PORT
     - Port number (TCP) used by the internal API endpoint published by Exastro Platform
     - Disabled
     - "8000"
   * - exastro-it-automation.ita-by-ansible-execute.serviceAccount.create
     - Whether to create a service account for Ansible Agent
     - Enabled
     - | :program:`false` (Default): Do not create a service account
       | :program:`true`: Create a service account
   * - exastro-it-automation.ita-by-ansible-execute.serviceAccount.name
     - Name of the service account to create
     - Disabled
     - exastro-it-automation.ita-by-ansible-execute-sa
