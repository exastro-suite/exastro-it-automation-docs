
.. list-table:: Keycloak container optional parameters
   :widths: 25 25 10 20
   :header-rows: 1
   :align: left
   :class: filter-table

   * - Parameters
     - Description
     - Change
     - Default Value / Available Options
   * - exastro-platform.keycloak.enabled
     - Whether to deploy the Keycloak container
     - Enabled
     - | :program:`true` (Default): Deploy the Keycloak container.
       | :program:`false` : Do not deploy the Keycloak container.
   * - exastro-platform.keycloak.image.repository
     - Container image repository name
     - Disabled
     - "docker.io/exastro/keycloak"
   * - exastro-platform.keycloak.image.tag
     - Container image tag
     - Disabled
     - ""
   * - exastro-platform.keycloak.image.pullPolicy
     - Image pull policy
     - Enabled
     - | :program:`IfNotPresent` (Default): Pull only if the container image does not exist
       | :program:`Always`: Always pull
       | :program:`None`: Do not pull
   * - | exastro-platform.keycloak.extraEnv.KC_DB_URL_PROPERTIES
     - | Extended environment variables
       | When using Azure MySQL, add "?useSSL=false" to make it available
     - | Enabled
     - | None
   * - exastro-platform.keycloak.resources.requests.memory
     - Memory request
     - Enabled
     - "256Mi"
   * - exastro-platform.keycloak.resources.requests.cpu
     - CPU request
     - Enabled
     - "1m"
   * - exastro-platform.keycloak.resources.limits.memory
     - Memory limit
     - Enabled
     - "2Gi"
   * - exastro-platform.keycloak.resources.limits.cpu
     - CPU limit
     - Enabled
     - "4"
