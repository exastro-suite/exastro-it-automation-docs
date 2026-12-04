
.. list-table:: Optional Parameters for the GitLab Container
   :widths: 25 25 10 20
   :header-rows: 1
   :align: left
   :class: filter-table

   * - Parameters
     - Description
     - Change
     - Default Value / Available Options
   * - exastro-platform.gitlab.enabled
     - Whether to Deploy the GitLab Container
     - Enabled
     - | :program:`true` : Deploy the GitLab container.
       | :program:`false` (Default): Do not deploy the GitLab container.
   * - exastro-platform.gitlab.extraEnv.GITLAB_OMNIBUS_CONFIG
     - Environment variable settings of the GitLab container
     - Enabled
     - | postgresql['shared_buffers'] = "2048MB"
       | postgresql['work_mem'] = "128MB"
       | postgresql['maintenance_work_mem'] = "128MB"
       | postgresql['effective_cache_size'] = "128MB"
       | postgresql['checkpoint_segments'] = 16
       | postgresql['checkpoint_timeout'] = "10min"
       | external_url 'http://gitlab:40080'
       | nginx['listen_port'] = 40080
       | gitlab_rails['initial_root_password'] = "${GITLAB_ROOT_PASSWORD:-}"
       | gitlab_rails['registry_enabled'] = false;
       | gitlab_rails['db_prepared_statements'] = false;
       | gitlab_rails['monitoring_whitelist'] = ['0.0.0.0/0']
       | # gitlab_rails['env'] = {'MALLOC_CONF' => 'dirty_decay_ms:1000,muzzy_decay_ms:1000'}
       | # puma['worker_processes'] = 0
       | prometheus_monitoring['enable'] = false
       | # sidekiq['max_concurrency'] = 10
       | # gitaly['env'] = {'MALLOC_CONF' => 'dirty_decay_ms:1000,muzzy_decay_ms:1000', 'GITALY_COMMAND_SPAWN_MAX_PARALLEL' => '2'}
   * - exastro-platform.gitlab.extraEnv.GITLAB_POST_RECONFIGURE_SCRIPT
     - Token verification and creation command of the GitLab container
     - Disabled
     - | while ! curl -sfI -o /dev/null http://localhost:40080/-/readiness;
       | do
       | echo "GitLab service is not ready."
       | sleep 1
       | done
       | echo "GitLab service started normally"
       | curl -Ssf -H "PRIVATE-TOKEN: ${GITLAB_ROOT_TOKEN:-}" "http://localhost:40080/api/v4/version" || (
       |   gitlab-rails runner "token = User.find_by_username('root').personal_access_tokens.create(scopes: [:api, :write_repository, :sudo], name: 'exastro system token'); token.set_token('${GITLAB_ROOT_TOKEN:-}'); token.save!"
       | )
       | echo "GitLab post reconfigure script ended."
   * - exastro-platform.gitlab.image.repository
     - Container image repository name
     - Disabled
     - "docker.io/gitlab/gitlab-ce"
   * - exastro-platform.gitlab.image.tag
     - Container image tag
     - Disabled
     - "15.11.13-ce.0"
   * - exastro-platform.gitlab.image.pullPolicy
     - Image pull policy
     - Enabled
     - | :program:`IfNotPresent` (Default): Pull only if the container image does not exist
       | :program:`Always`: Always pull
       | :program:`None`: Do not pull
   * - exastro-platform.gitlab.persistence.enabled
     - Flag to enable data persistence of the GitLab container
     - Enabled
     - | :program:`"true"` (Default): Persist data
       | :program:`"false"`: Do not persist data
   * - exastro-platform.gitlab.persistence.volumeName
     - Volume name of the persistent volume
     - Disabled
     - pv-gitlab
   * - exastro-platform.gitlab.persistence.reinstall
     - Whether to initialize the data area on reinstallation
     - Disabled
     - | :program:`"true"`: Initialize (delete) data
       | :program:`"false"` (Default): Do not initialize (delete) data
   * - exastro-platform.gitlab.persistence.accessMode
     - Specify the access mode of the persistent volume
     - Enabled (When data persistence is enabled)
     - "ReadWriteMany"
   * - exastro-platform.gitlab.persistence.size
     - Disk capacity of the persistent volume
     - Enabled (When data persistence is enabled)
     - "20Gi"
   * - exastro-platform.gitlab.persistence.storageClass
     - Specify the storage class to use for the persistent volume
     - Enabled (When data persistence is enabled)
     - | :program:`"-"` (Default): Do not specify a storage class.
       | :program:`Storage class name`: Specify the storage class name provided by a cloud provider or similar.
   * - exastro-platform.gitlab.persistence.matchLabels.name
     - Volume name of the persistent volume
     - Disabled
     - pv-gitlab
   * - exastro-platform.gitlab.resources.requests.memory
     - Memory request
     - Enabled
     - "4Gi"
   * - exastro-platform.gitlab.resources.requests.cpu
     - CPU request
     - Enabled
     - "4"
   * - exastro-platform.gitlab.resources.limits.memory
     - Memory limit
     - Enabled
     - "8Gi"
   * - exastro-platform.gitlab.resources.limits.cpu
     - CPU limit
     - Enabled
     - "8"
   * - exastro-platform.gitlab.service.type
     - GitLab service type
     - Enabled
     - | :program:`ClusterIP` (Default): Select when using an Ingress Controller, for example
       | :program:`LoadBalancer` : Select when using a LoadBalancer
       | :program:`NodePort` : Select when using a NodePort
   * - exastro-platform.gitlab.service.name
     - | Service name of GitLab
     - Disabled
     - "gitlab"
   * - exastro-platform.gitlab.service.port
     - | Public port number for the GitLab service
     - Enabled (When using NodePort)
     - "40080"
   * - exastro-platform.gitlab.service.nodePort
     - | Public port number for GitLab system management
     - Enabled (When using NodePort)
     - "30082"
