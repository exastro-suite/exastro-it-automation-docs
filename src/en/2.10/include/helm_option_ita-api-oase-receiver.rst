
.. list-table:: Values list for ita-api-oase-receiver
   :widths: 25 25 10 20
   :header-rows: 1
   :align: left
   :class: filter-table

   * - Parameters
     - Description
     - Change
     - Default Value / Available Options
   * - exastro-it-automation.ita-api-oase-receiver.replicaCount
     - Number of Pod replicas
     - Disabled
     - 1
   * - exastro-it-automation.ita-api-oase-receiver.image.repository
     - Container image repository name
     - Disabled
     - docker.io/exastro/exastro-it-automation-api-oase-receiver
   * - exastro-it-automation.ita-api-oase-receiver.image.tag
     - Container image tag
     - Disabled
     - ""
   * - exastro-it-automation.ita-api-oase-receiver.image.pullPolicy
     - Image pull policy
     - Enabled
     - | :program:`IfNotPresent` (Default): Pull only if the container image does not exist
       | :program:`Always`: Always pull
       | :program:`None`: Do not pull
   * - exastro-it-automation.ita-api-oase-receiver.extraEnv.LISTEN_PORT
     - Port number (TCP) used by the internal API endpoint published by OASE
     - Disabled
     - "8000"
   * - exastro-it-automation.ita-api-oase-receiver.extraEnv.PLATFORM_API_HOST
     - Hostname used by the internal API endpoint published by Exastro Platform
     - Disabled
     - "platform-api"
   * - exastro-it-automation.ita-api-oase-receiver.extraEnv.PLATFORM_API_PORT
     - Port number (TCP) used by the internal API endpoint published by Exastro Platform
     - Disabled
     - "8000"
