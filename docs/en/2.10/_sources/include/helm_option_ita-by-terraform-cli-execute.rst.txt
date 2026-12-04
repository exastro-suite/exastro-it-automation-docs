
.. list-table:: Values list for ita-by-terraform-cli-execute
   :widths: 25 25 10 20
   :header-rows: 1
   :align: left
   :class: filter-table

   * - Parameters
     - Description
     - Change
     - Default Value / Available Options
   * - exastro-it-automation.ita-by-terraform-cli-execute.replicaCount
     - Number of Pod replicas
     - Disabled
     - 1
   * - exastro-it-automation.ita-by-terraform-cli-execute.extraEnv.EXECUTE_INTERVAL
     - Wait time from the end of processing until the next execution
     - Disabled
     - 10
   * - exastro-it-automation.ita-by-terraform-cli-execute.extraEnv.PLATFORM_API_HOST
     - Hostname used by the internal API endpoint published by Exastro Platform
     - Disabled
     - "platform-api"
   * - exastro-it-automation.ita-by-terraform-cli-execute.extraEnv.PLATFORM_API_PORT
     - Port number (TCP) used by the internal API endpoint published by Exastro Platform
     - Disabled
     - "8000"
   * - exastro-it-automation.ita-by-terraform-cli-execute.image.repository
     - Container image repository name
     - Disabled
     - docker.io/exastro/exastro-it-automation-by-terraform-cli-execute
   * - exastro-it-automation.ita-by-terraform-cli-execute.image.tag
     - Container image tag
     - Disabled
     - ""
   * - exastro-it-automation.ita-by-terraform-cli-execute.image.pullPolicy
     - Image pull policy
     - Enabled
     - | :program:`IfNotPresent` (Default): Pull only if the container image does not exist
       | :program:`Always`: Always pull
       | :program:`None`: Do not pull
