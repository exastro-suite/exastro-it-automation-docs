
.. list-table:: Values list for ita-web-server
   :widths: 25 25 10 20
   :header-rows: 1
   :align: left
   :class: filter-table

   * - Parameters
     - Description
     - Change
     - Default Value / Available Options
   * - exastro-it-automation.ita-web-server.replicaCount
     - Number of Pod replicas
     - Disabled
     - 1
   * - exastro-it-automation.ita-web-server.image.repository
     - Container image repository name
     - Disabled
     - docker.io/exastro/exastro-it-automation-web-server
   * - exastro-it-automation.ita-web-server.image.tag
     - Container image tag
     - Disabled
     - ""
   * - exastro-it-automation.ita-web-server.image.pullPolicy
     - Image pull policy
     - Enabled
     - | :program:`IfNotPresent` (Default): Pull only if the container image does not exist
       | :program:`Always`: Always pull
       | :program:`None`: Do not pull
