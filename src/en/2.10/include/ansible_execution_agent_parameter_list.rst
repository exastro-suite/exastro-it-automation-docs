.. list-table:: Parameters in env
   :header-rows: 1
   :align: left

   * - Parameter name
     - Description
     - Default value
     - Changeable
     - Version added
     - Remarks
   * - IS_NON_CONTAINER_LOG
     - Setting item for outputting logs to a file
     - 1
     - No
     - 2.5.1
     -
   * - LOG_LEVEL
     - Log output level setting value [INFO/DEBUG]
     - INFO
     - Yes
     - 2.5.1
     -
   * - LOGGING_MAX_SIZE
     - File size for log rotation
     - 10485760
     - Yes
     - 2.5.1
     - Commented out in the initial state
   * - LOGGING_MAX_FILE
     - Number of backups for log rotation
     - 30
     - Yes
     - 2.5.1
     - Commented out in the initial state
   * - LANGUAGE
     - Language setting
     - en
     - Yes
     - 2.5.1
     -
   * - TZ
     - Time zone
     - Asia/Tokyo
     - Yes
     - 2.5.1
     -
   * - PYTHON_CMD
     - Python execution command of the virtual environment to run
     - <PATH of the installed environment>/poetry run python3
     - No
     - 2.5.1
     -
   * - PYTHONPATH
     - Python execution command of the virtual environment to run
     - <installation destination entered in the interactive prompt>/ita_ag_ansible_execution/
     - Yes
     - 2.5.1
     -
   * - APP_PATH
     - PATH of the installation destination
     - <installation destination entered in the interactive prompt>
     - Yes
     - 2.5.1
     -
   * - STORAGEPATH
     - PATH of the data storage destination
     - <storage destination entered in the interactive prompt>/<unique service identifier: yyyyMMddHHmmssfff or string specified in the interactive prompt>/storage
     - Yes
     - 2.5.1
     -
   * - LOGPATH
     - PATH of the log storage destination
     - <storage destination entered in the interactive prompt>/<unique service identifier: yyyyMMddHHmmssfff or string specified in the interactive prompt>/log
     - Yes
     - 2.5.1
     -
   * - EXASTRO_ORGANIZATION_ID
     - ORGANIZATION_ID of the connection destination
     - <ORGANIZATION_ID entered in the interactive prompt>
     - Yes
     - 2.5.1
     -
   * - EXASTRO_WORKSPACE_ID
     - WORKSPACE_ID of the connection destination
     - <WORKSPACE_ID entered in the interactive prompt>
     - Yes
     - 2.5.1
     -
   * - EXASTRO_URL
     - URL of the ITA to connect to
     - <URL entered in the interactive prompt>
     - Yes
     - 2.5.1
     -
   * - EXASTRO_REFRESH_TOKEN
     - EXASTRO_REFRESH_TOKEN of the ITA to connect to
     - <EXASTRO_REFRESH_TOKEN entered in the interactive prompt>
     - Yes
     - 2.5.1
     -
   * - EXECUTION_ENVIRONMENT_NAMES
     - | Specifies the execution environments to run.
       | If empty, all execution environments are targeted.
       | To specify multiple, separate them with ",".
     - Empty
     - Yes
     - 2.5.1
     -
   * - AGENT_NAME
     - Identifier of the agent registered in the service.
     - ita-ag-ansible-execution-<unique service identifier: yyyyMMddHHmmssfff or string specified in the interactive prompt>
     - No
     - 2.5.1
     -
   * - USER_ID
     - Identifier of the agent.
     - <unique service identifier: yyyyMMddHHmmssfff or string specified in the interactive prompt>
     - No
     - 2.5.1
     -
   * - ITERATION
     - Number of processing iterations before the settings are initialized
     - 10
     - Yes
     - 2.5.1
     -
   * - EXECUTE_INTERVAL
     - Interval after the main process ends
     - 5
     - Yes
     - 2.5.1
     -
   * - EXECUTION_LIMIT
     - Controls the maximum number of jobs the agent can process simultaneously.
     - 5
     - Yes
     - 2.7.0
     -
   * - MOVEMENT_LIMIT
     - Controls the maximum number of unexecuted jobs the agent retrieves at one time.
     - 1
     - Yes
     - 2.7.0
     -
   * - AGENT_SSL_VERIFY_ENABLED
     - Controls whether the SSL certificate is verified in communication with Exastro IT Automation.
     - FALSE
     - Yes
     - 2.10.1
     -