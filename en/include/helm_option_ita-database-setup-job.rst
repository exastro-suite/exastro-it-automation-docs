
.. list-table:: Values list for ita-database-setup-job
   :widths: 25 25 10 20
   :header-rows: 1
   :align: left
   :class: filter-table

   * - Parameters
     - Description
     - Change
     - Default Value / Available Options
   * - exastro-it-automation.ita-database-setup-job.image.repository
     - Container image repository name
     - Disabled
     - ※This parameter is not currently used.
   * - exastro-it-automation.ita-database-setup-job.image.tag
     - Container image tag
     - Disabled
     - ※This parameter is not currently used.
   * - exastro-it-automation.ita-database-setup-job.image.pullPolicy
     - Image pull policy
     - Enabled
     - | :program:`IfNotPresent` (Default): Pull only if the container image does not exist
       | :program:`Always`: Always pull
       | :program:`None`: Do not pull
       | ※This parameter is not currently used.
