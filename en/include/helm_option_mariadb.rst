
.. list-table:: MariaDB container optional parameters
   :widths: 25 25 10 20
   :header-rows: 1
   :align: left
   :class: filter-table

   * - Parameters
     - Description
     - Change
     - Default Value / Available Options
   * - exastro-platform.mariadb.enabled
     - Whether to deploy the MariaDB container
     - Enabled
     - | :program:`true` (Default): Deploy the MariaDB container.
       | :program:`false` : Do not deploy the MariaDB container.
   * - exastro-platform.mariadb.image.repository
     - Container image repository name
     - Disabled
     - "docker.io/mariadb"
   * - exastro-platform.mariadb.image.tag
     - Container image tag
     - Disabled
     - "10.11"
   * - exastro-platform.mariadb.image.pullPolicy
     - Image pull policy
     - Enabled
     - | :program:`IfNotPresent` (Default): Pull only if the container image does not exist
       | :program:`Always`: Always pull
       | :program:`None`: Do not pull
   * - exastro-platform.mariadb.persistence.enabled
     - Enable flag of data persistence for the Exastro shared database
     - Enabled
     - | :program:`"true"` (Default): Persist data
       | :program:`"false"`: Do not persist data
   * - exastro-platform.mariadb.persistence.reinstall
     - Whether to initialize the data area at reinstallation
     - Disabled
     - | :program:`"true"`: Initialize (delete) the data
       | :program:`"false"` (Default): Do not initialize (delete) the data
   * - exastro-platform.mariadb.persistence.accessMode
     - Specifies the access mode of the persistent volume.
     - Enabled (When data persistence is enabled)
     - "ReadWriteOnce"
   * - exastro-platform.mariadb.persistence.size
     - Disk capacity of the persistent volume
     - Enabled (When data persistence is enabled)
     - "20Gi"
   * - exastro-platform.mariadb.persistence.storageClass
     - Specifies the class when using a storage class for the persistent volume
     - Enabled (When data persistence is enabled)
     - | :program:`"-"` (Default): Do not specify a storage class.
       | :program:`Storage class name`: Specify the storage class name provided by the cloud provider, etc.
   * - exastro-platform.mariadb.persistence.matchLabels.name
     - Specifies the name of the persistent volume to use
     - Enabled (When data persistence is enabled)
     - "pv-database"
   * - exastro-platform.mariadb.resources.requests.memory
     - Memory request
     - Enabled
     - "256Mi"
   * - exastro-platform.mariadb.resources.requests.cpu
     - CPU request
     - Enabled
     - "1m"
   * - exastro-platform.mariadb.resources.limits.memory
     - Memory limit
     - Enabled
     - "2Gi"
   * - exastro-platform.mariadb.resources.limits.cpu
     - CPU limit
     - Enabled
     - "4"
