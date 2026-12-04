
.. list-table:: Values list for ita-migration
   :widths: 25 25 10 20
   :header-rows: 1
   :align: left
   :class: filter-table

   * - Parameters
     - Description
     - Change
     - Default Value / Available Options
   * - exastro-it-automation.ita-migration.extraEnv.PLATFORM_API_HOST
     - Hostname used by the internal API endpoint published by Exastro Platform
     - Disabled
     - "platform-api"
   * - exastro-it-automation.ita-migration.extraEnv.PLATFORM_API_PORT
     - Port number (TCP) used by the internal API endpoint published by Exastro Platform
     - Disabled
     - "8000"
   * - exastro-it-automation.ita-migration.extraEnv.SYSTEM_ANSIBLE_EXECUTION_LIMIT
     - Initial value for the resource default of Exastro Platform (default system-wide maximum number of Movement executions of the Ansible driver)
     - Disabled
     - "25"
   * - exastro-it-automation.ita-migration.extraEnv.ORG_ANSIBLE_EXECUTION_LIMIT_DEFAULT
     - Initial value for the resource default of Exastro Platform (default maximum number of Movement executions of the Ansible driver)
     - Disabled
     - "25"
   * - exastro-it-automation.ita-migration.extraEnv.ORG_ANSIBLE_EXECUTION_LIMIT_MAX
     - Initial value for the resource maximum of Exastro Platform (maximum of the maximum number of Movement executions of the Ansible driver)
     - Disabled
     - "100"
   * - exastro-it-automation.ita-migration.extraEnvORG_ANSIBLE_EXECUTION_LIMIT_DESCRIPTION
     - Initial value for the resource description of Exastro Platform (description of the maximum number of Movement executions of the Ansible driver)
     - Disabled
     - "Maximum number of movement executions for organization default"
   * - exastro-it-automation.ita-migration.extraEnv.ORG_COMMON_UPLOAD_FILE_LIMIT_DEFAULT
     - Initial value for the resource default of Exastro Platform (default uploadable file size)
     - Disabled
     - "104857600"
   * - exastro-it-automation.ita-migration.extraEnv.ORG_COMMON_UPLOAD_FILE_LIMIT_MAX
     - Initial value for the resource maximum of Exastro Platform (maximum uploadable file size)
     - Disabled
     - "107374182400"
   * - exastro-it-automation.ita-migration.extraEnv.ORG_COMMON_UPLOAD_FILE_LIMIT_DESCRIPTION
     - Initial value for the resource description of Exastro Platform (description of the uploadable file size)
     - Disabled
     - "Maximum byte size of upload file for organization default"
   * - exastro-it-automation.ita-migration.extraEnv.SYSTEM_MENU_EXPORT_IMPORT_BUFFER_SIZE
     - Initial value for the resource default of Exastro Platform (default system-wide menu export/import buffer size)
     - Disabled
     - "10000"
   * - exastro-it-automation.ita-migration.extraEnv.SYSTEM_MENU_EXPORT_IMPORT_BUFFER_SIZE_DESCRIPTION
     - Initial value for the resource description of Exastro Platform (description of the system-wide menu export/import buffer size)
     - Disabled
     - "Maximum buffer size of menu Export/import for System default (Used for DB fetch size, file stream read size)"
   * - exastro-it-automation.ita-migration.extraEnv.ORG_MENU_EXPORT_IMPORT_BUFFER_SIZE_DEFAULT
     - Initial value for the resource default of Exastro Platform (default menu export/import buffer size)
     - Disabled
     - "1000"
   * - exastro-it-automation.ita-migration.extraEnv.ORG_MENU_EXPORT_IMPORT_BUFFER_SIZE_MAX
     - Initial value for the resource maximum of Exastro Platform (maximum menu export/import buffer size)
     - Disabled
     - "10000"
   * - exastro-it-automation.ita-migration.extraEnv.ORG_MENU_EXPORT_IMPORT_BUFFER_SIZE_DESCRIPTION
     - Initial value for the resource description of Exastro Platform (description of the menu export/import buffer size)
     - Disabled
     - "Maximum buffer size of menu Export/import for Organization default (Used for DB fetch size, file stream read size)"
   * - exastro-it-automation.ita-migration.extraEnv.ORG_COMMON_MAINTENANCE_RECORDS_LIMIT_DEFAULT
     - Initial value for the resource default of Exastro Platform (default number of records processed during maintenance)
     - Disabled
     - "10000"
   * - exastro-it-automation.ita-migration.extraEnv.ORG_COMMON_MAINTENANCE_RECORDS_LIMIT_MAX
     - Initial value for the resource maximum of Exastro Platform (maximum number of records processed during maintenance)
     - Disabled
     - "100000"
   * - exastro-it-automation.ita-migration.extraEnv.ORG_COMMON_MAINTENANCE_RECORDS_LIMIT_DESCRIPTION
     - Initial value for the resource description of Exastro Platform (description of the item during maintenance)
     - Disabled
     - "Maximum number of maintenance records processing for organization default"
   * - exastro-it-automation.ita-migration.image.repository
     - Container image repository name
     - Disabled
     - docker.io/exastro/exastro-it-automation-migration
   * - exastro-it-automation.ita-migration.image.tag
     - Container image tag
     - Disabled
     - ""
   * - exastro-it-automation.ita-migration.image.pullPolicy
     - Image pull policy
     - Enabled
     - | :program:`IfNotPresent` (Default): Pull only if the container image does not exist
       | :program:`Always`: Always pull
       | :program:`None`: Do not pull

