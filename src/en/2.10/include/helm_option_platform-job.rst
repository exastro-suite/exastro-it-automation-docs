
.. list-table:: Exastro Platform JOB function optional parameters
   :widths: 25 25 10 20
   :header-rows: 1
   :align: left
   :class: filter-table

   * - Parameters
     - Description
     - Change
     - Default Value / Available Options
   * - exastro-platform.platform-job.image.repository
     - Container image repository name
     - Disabled
     - "docker.io/exastro/exastro-platform-job"
   * - exastro-platform.platform-job.image.tag
     - Container image tag
     - Disabled
     - ""
   * - exastro-platform.platform-job.extraEnv.SUB_PROCESS_TERMINATE_REQUEST_SECONDS
     - | Restart interval (seconds) of the processes that handle JOBs
       | Set a value longer than the maximum timeout of all JOBs
     - Enabled
     - "7200"
   * - exastro-platform.platform-job.extraEnv.SUB_PROCESS_ACCEPTABLE
     - | Number of processes that handle JOBs
       | Affects JOB processing performance and resource usage
     - Enabled
     - "2"
   * - exastro-platform.platform-job.extraEnv.SUB_PROCESS_MAX_JOBS
     - | Number of concurrent JOBs per process
       | Affects JOB processing performance and resource usage
     - Enabled
     - "10"
   * - exastro-platform.platform-job.extraEnv.SUB_PROCESS_WATCH_INTERVAL_SECONDS
     - Monitoring interval (seconds) of the processes that handle JOBs
     - Enabled
     - "1.0"
   * - exastro-platform.platform-job.extraEnv.SUB_PROCESS_DB_RECONNECT_INTERVAL_SECONDS
     - Time (seconds) to keep the DB connection for JOB QUEUE monitoring
     - Enabled
     - "60"
   * - exastro-platform.platform-job.extraEnv.SUB_PROCESS_DB_HEALTH_CHECK_INTERVAL_SECONDS
     - Time interval (seconds) for checking the health of the JOB DB connection
     - Enabled
     - "5"
   * - exastro-platform.platform-job.extraEnv.SUB_PROCESS_MAX_CANCEL_TIMEOUT
     - Number of JOB interruption processing timeouts that triggers a restart of the processes that handle JOBs
     - Enabled
     - "10"
   * - exastro-platform.platform-job.extraEnv.JOB_STATUS_WATCH_INTERVAL_SECONDS
     - | Interval (seconds) for monitoring the JOB QUEUE
       | Increase this parameter if you want to reduce CPU usage
     - Enabled
     - "1.0"
   * - exastro-platform.platform-job.extraEnv.JOB_CANCEL_TIMEOUT_SECONDS
     - | Timeout (seconds) of JOB interruption processing
       | Change this setting if JOB interruption processing timeouts occur frequently in your environment
     - Enabled
     - "5.0"
   * - exastro-platform.platform-job.extraEnv.KEYCLOAK_TOKEN_REFRESH_INTERVAL_SECONDS
     - | Reissue interval (seconds) of the Keycloak access token used by JOBs
       | Set this to match the validity period of the Keycloak access token
     - Enabled
     - "30"
   * - exastro-platform.platform-job.extraEnv.JOB_NOTIFICATION_TIMEOUT_SECONDS
     - | Timeout (seconds) of the notification JOB
       | Change this setting if notification JOB timeouts occur frequently in your environment
     - Enabled
     - "20"
   * - exastro-platform.platform-job.extraEnv.JOB_NOTIFICATION_MAX_JOB_PER_PROCESS
     - | Number of concurrent notification JOBs per process
       | Affects JOB processing performance and resource usage
     - Enabled
     - "10" ※Same value as SUB_PROCESS_MAX_JOBS
   * - exastro-platform.platform-job.extraEnv.JOB_NOTIFICATION_TEAMS_CONNECTION_TIMEOUT
     - | HTTP connection timeout (seconds) of Teams notifications (Webhook)
       | Change this setting if Teams notification timeouts occur frequently in your environment
     - Enabled
     - "3.0"
   * - exastro-platform.platform-job.extraEnv.JOB_NOTIFICATION_TEAMS_READ_TIMEOUT
     - | HTTP read timeout (seconds) of Teams notifications (Webhook)
       | Change this setting if Teams notification timeouts occur frequently in your environment
     - Enabled
     - "10.0"
   * - exastro-platform.platform-job.extraEnv.JOB_NOTIFICATION_SMTP_TIMEOUT
     - | SMTP timeout (seconds) of email notifications
       | Change this setting if email notification timeouts occur frequently in your environment
     - Enabled
     - "10.0"
   * - exastro-platform.platform-job.extraEnv.JOB_NOTIFICATION_SMTPS_SSL_VERIFY_ENABLED
     - | Enable/disable SSL VERIFY for SMTP encryption of email notifications
       | Normally, use TRUE
     - Enabled
     - | :program:`TRUE` (Default): Enable SSL VERIFY for SMTP encryption
       | :program:`FALSE` : Disable SSL VERIFY for SMTP encryption
   * - exastro-platform.platform-job.extraEnv.JOB_USER_IMPORT_TIMEOUT_SECONDS
     - | Timeout (seconds) of the user import JOB
       | Change this setting if JOB timeouts occur frequently in your environment
     - Enabled
     - "3600"
   * - exastro-platform.platform-job.extraEnv.JOB_USER_IMPORT_MAX_JOB_PER_PROCESS
     - | Number of concurrent user import JOBs per process
       | Affects JOB processing performance and resource usage
     - Enabled
     - "2"
   * - exastro-platform.platform-job.extraEnv.JOB_USER_IMPORT_MAX_ROWS_ALLOWD
     - | Maximum number of rows of the Excel file that the user import JOB can read
       | Set this when you want to change the maximum number of rows of the Excel file that can be read by user import
     - Enabled
     - "20000"
   * - exastro-platform.platform-job.extraEnv.JOB_USER_IMPORT_MAX_ROWS_ALLOWD
     - | Maximum number of columns of the Excel file that the user import JOB can read
       | Set this when you want to change the maximum number of columns of the Excel file that can be read by user import
     - Enabled
     - "20"
   * - exastro-platform.platform-job.extraEnv.JOB_USER_IMPORT_WAIT_MILLISECONDS
     - | Wait time (milliseconds) for each record processed by the user import JOB
       | Affects the performance and resource usage of the user import JOB
     - Enabled
     - "10"
   * - exastro-platform.platform-job.extraEnv.JOB_USER_IMPORT_XL_BUFFERED_ROWS
     - | Number of records to buffer when the user import JOB reads the Excel file
       | Affects the performance and resource usage of the user import JOB
     - Enabled
     - "100"
   * - exastro-platform.platform-job.extraEnv.JOB_FORCE_UPDATE_STATUS_INTERVAL_SECONDS
     - Startup interval (seconds) of the JOB that forcibly sets the status of JOBs stuck in processing for a certain period to failed
     - Enabled
     - "180"
   * - exastro-platform.platform-job.extraEnv.JOB_FORCE_UPDATE_STATUS_TIMEOUT_SECONDS
     - | Timeout (seconds) of the JOB that forcibly sets the status of JOBs stuck in processing for a certain period to failed
       | Change this setting if JOB timeouts occur frequently in your environment
     - Enabled
     - "60"
   * - exastro-platform.platform-job.extraEnv.JOB_FORCE_UPDATE_STATUS_PROGRASS_SECONDS
     - Time (seconds) after which the status of a JOB stuck in processing for a certain period is forcibly set to failed
     - Enabled
     - "600"


