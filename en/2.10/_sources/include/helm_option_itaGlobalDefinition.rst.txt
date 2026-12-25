
.. list-table:: Common settings (Exastro IT Automation) optional parameters
   :widths: 25 25 10 20
   :header-rows: 1
   :align: left
   :class: filter-table

   * - Parameters
     - Description
     - Change
     - Default Value / Available Options
   * - global.itaGlobalDefinition.name
     - Definition name of Exastro IT Automation
     - Disabled
     - ita-global
   * - global.itaGlobalDefinition.enabled
     - Whether to use the Exastro IT Automation definition
     - Disabled
     - true
   * - global.itaGlobalDefinition.image.registry
     - Default image registry used by Exastro IT Automation
     - Disabled
     - docker.io
   * - global.itaGlobalDefinition.image.organization
     - Organization name of the default image registry used by Exastro IT Automation
     - Disabled
     - exastro
   * - global.itaGlobalDefinition.image.package
     - Package name of the default image registry used by Exastro IT Automation
     - Disabled
     - exastro-it-automation
   * - global.itaGlobalDefinition.config.DEFAULT_LANGUAGE
     - Default language used by Exastro IT Automation
     - Disabled
     - "ja"
   * - global.itaGlobalDefinition.config.LANGUAGE
     - Language used by Exastro IT Automation
     - Disabled
     - en
   * - global.itaGlobalDefinition.config.CONTAINER_BASE
     - Target container environment for deployment
     - Disabled
     - kubernetes
   * - global.itaGlobalDefinition.config.TZ
     - Time zone used by Exastro IT Automation
     - Disabled
     - Asia/Tokyo
   * - global.itaGlobalDefinition.config.STORAGEPATH
     - Mount point of the shared directory
     - Disabled
     - /storage/
   * - global.itaGlobalDefinition.secret.ENCRYPT_KEY
     - | AES key for encrypting and decrypting data stored in Exastro Platform.
       | A BASE64-encoded value of an arbitrary 32-byte ASCII string
     - Enabled
     - | A BASE64-encoded value of a random 32-byte ASCII string
   * - global.itaGlobalDefinition.persistence.enabled
     - | Whether to persist data in Exastro IT Automation
     - Enabled
     - | :program:`true` (Default): Persist data.
       | :program:`false`: Do not persist data.
   * - global.itaGlobalDefinition.persistence.accessMode
     - | Access mode of the Persistent Volume Claim in Exastro IT Automation
     - Enabled (When data persistence is enabled)
     - | :program:`ReadWriteMany` (Default): The volume is mounted as read-write by many Nodes.
       | :program:`ReadWriteOnce`: The volume is mounted as read-write by a single Node.
   * - global.itaGlobalDefinition.persistence.size
     - | Size (Bytes) requested for the volume of the Persistent Volume Claim in Exastro IT Automation
     - Enabled (When data persistence is enabled)
     - "10Gi"
   * - global.itaGlobalDefinition.persistence.volumeType
     - | Volume type of the Persistent Volume in Exastro IT Automation
       | Not required when using a Storage Class.
     - Enabled (When data persistence is enabled)
     - "hostPath"
   * - global.itaGlobalDefinition.persistence.storageClass
     - | Storage Class used for data persistence in Exastro IT Automation
       | Not required when using a Persistent Volume.
     - Enabled (When data persistence is enabled)
     - | :program:`"-"` (Default): Do not specify a storage class.
       | :program:`Storage class name`: Specify the storage class name provided by the cloud provider, etc.
