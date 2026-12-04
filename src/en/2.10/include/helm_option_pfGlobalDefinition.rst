
.. list-table:: Common settings (Exastro Platform) optional parameters
   :widths: 25 25 10 20
   :header-rows: 1
   :align: left
   :class: filter-table

   * - Parameters
     - Description
     - Change
     - Default Value / Available Options
   * - global.pfGlobalDefinition.name
     - Definition name of Exastro Platform
     - Disabled
     - pf-global
   * - global.pfGlobalDefinition.enabled
     - Enable flag of the Exastro Platform definition
     - Disabled
     - true
   * - global.pfGlobalDefinition.image.registry
     - Default image registry used by Exastro Platform
     - Disabled
     - "docker.io"
   * - global.pfGlobalDefinition.image.organization
     - Organization name of the default image registry used by Exastro Platform
     - Disabled
     - exastro
   * - global.pfGlobalDefinition.image.package
     - Package name of the default image registry used by Exastro Platform
     - Disabled
     - exastro-platform
   * - global.pfGlobalDefinition.config.DEFAULT_LANGUAGE
     - Default language used by Exastro Platform
     - Disabled
     - "ja"
   * - global.pfGlobalDefinition.config.LANGUAGE
     - Language used by Exastro Platform
     - Disabled
     - "en"
   * - global.pfGlobalDefinition.config.TZ
     - Time zone used by Exastro Platform
     - Disabled
     - "Asia/Tokyo"
   * - global.pfGlobalDefinition.config.PYTHONIOENCODING
     - Character encoding of Python files used by Exastro Platform
     - Disabled
     - utf-8
   * - global.pfGlobalDefinition.config.PLATFORM_API_PROTOCOL
     - Protocol used by the internal API endpoint published by Exastro Platform
     - Disabled
     - "http"
   * - global.pfGlobalDefinition.config.PLATFORM_API_HOST
     - Hostname used by the internal API endpoint published by Exastro Platform
     - Disabled
     - "platform-api"
   * - global.pfGlobalDefinition.config.PLATFORM_API_PORT
     - Port number (TCP) used by the internal API endpoint published by Exastro Platform
     - Disabled
     - "8000"
   * - global.pfGlobalDefinition.config.PLATFORM_WEB_PROTOCOL
     - Protocol used by the internal Web endpoint published by Exastro Platform
     - Disabled
     - "http"
   * - global.pfGlobalDefinition.config.PLATFORM_WEB_HOST
     - Hostname used by the internal Web endpoint published by Exastro Platform
     - Disabled
     - "platform-web"
   * - global.pfGlobalDefinition.config.PLATFORM_WEB_PORT
     - Port number (TCP) used by the internal Web endpoint published by Exastro Platform
     - Disabled
     - "8000"
   * - global.pfGlobalDefinition.config.EXTERNAL_URL
     - | Public URL of the Exastro Platform endpoint.
       | This setting is required if a service connection fails because the Exastro endpoint differs from the published URL due to a reverse proxy or PAT (Port Address Translation).
     - Enabled
     - | URL of the public endpoint
       | (http[s]://your-exastro.domain:port)
   * - global.pfGlobalDefinition.config.EXTERNAL_URL_MNG
     - | Public URL of the Exastro Platform Management Console endpoint.
       | This setting is required if a service connection fails because the Exastro endpoint differs from the published URL due to a reverse proxy or PAT (Port Address Translation).
     - Enabled
     - | URL of the public endpoint
       | (http[s]://your-exastro.domain:port)
   * - global.pfGlobalDefinition.secret.ENCRYPT_KEY
     - | AES key for encrypting and decrypting data stored in Exastro Platform.
       | A BASE64-encoded value of an arbitrary 32-byte ASCII string
     - Enabled
     - | A BASE64-encoded value of a random 32-byte ASCII string
   * - global.pfGlobalDefinition.persistence.enabled
     - | Whether to persist data in Exastro Platform
       | ※Removed in 2.3.
     - Removed
     - | :program:`true` (Default): Persist data.
       | :program:`false`: Do not persist data.
   * - global.pfGlobalDefinition.persistence.accessMode
     - | Access mode of the Persistent Volume Claim in Exastro Platform
       | ※Removed in 2.3.
     - Removed
     - | :program:`ReadWriteMany` (Default): The volume is mounted as read-write by many Nodes.
       | :program:`ReadWriteOnce`: The volume is mounted as read-write by a single Node.
   * - global.pfGlobalDefinition.persistence.size
     - | Size (Bytes) requested for the volume of the Persistent Volume Claim in Exastro Platform
       | ※Removed in 2.3.
     - Removed
     - "10Gi"
   * - global.pfGlobalDefinition.persistence.volumeType
     - | Volume type of the Persistent Volume in Exastro Platform
       | Not required when using a Storage Class.
       | ※Removed in 2.3.
     - Removed
     - "hostPath"
   * - global.pfGlobalDefinition.persistence.storageClass
     - | Storage Class used for data persistence in Exastro Platform
       | Not required when using a Persistent Volume.
       | ※Removed in 2.3.
     - Removed
     - Disabled
