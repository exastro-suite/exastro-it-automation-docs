| To execute jobs of :doc:`Ansible-Core <../../../configuration/ansible/ansible_core>`, the Docker or Podman socket file of the host is mounted on the ita-by-ansible-execute container.
| If you do not use Ansible-Core, uncomment :file:`HOST_DOCKER_SOCKET_PATH=/dev/null` in :file:`~/exastro-docker-compose/.env`.

.. code-block:: bash
   :caption: Example .env settings (for Docker)

   # HOST_DOCKER_SOCKET_PATH=/var/run/docker.sock
   HOST_DOCKER_SOCKET_PATH=/dev/null

.. code-block:: bash
   :caption: Example .env settings (for Podman)

   # HOST_DOCKER_SOCKET_PATH=/run/user/1000/podman/podman.sock
   HOST_DOCKER_SOCKET_PATH=/dev/null

.. warning::
   | If :file:`/dev/null` is set, job execution of Ansible-Core does not work.
   | Job execution of Ansible Automation Platform and Ansible Execution Agent does not use the socket file and is therefore not affected by this setting.

| * The following steps are for applying the settings to an environment where Exastro IT Automation is already installed.

| To ensure that no jobs are running, switch to :doc:`maintenance mode <../../../manuals/maintenance/maintenance_mode>` before applying the settings.

| Restart the containers to apply the settings.

.. code-block:: bash
   :caption: When using the docker command (Docker environment)

   cd ~/exastro-docker-compose
   docker compose up -d

.. code-block:: bash
   :caption: When using the podman command (Podman environment)

   cd ~/exastro-docker-compose
   podman compose up -d
