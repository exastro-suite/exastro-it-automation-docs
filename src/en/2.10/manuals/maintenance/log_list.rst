========
Log List
========

| This document describes the log format and output examples of each Exastro IT Automation service.

Log List Overview
=================

| The "Log Format" column in the following list shows the name of the log format used.
| For details of the log format of each service, refer to the next section based on the log format name.

.. list-table::
   :widths: 20 25 20
   :header-rows: 1
   :align: left

   * - | Service
     - | Log format
     - | Notes
   * - | ita-ag-oase
     - | IT Automation Standard Log Format
     - |
   * - | ita-api-admin
     - | IT Automation API Log Format
     - |
   * - | ita-api-oase-receiver
     - | IT Automation API Log Format
     - |
   * - | ita-api-organization
     - | IT Automation API Log Format
     - |
   * - | ita-by-ansible-agent
     - | IT Automation Standard Log Format
     - |
   * - | ita-by-ansible-execute
     - | IT Automation Standard Log Format
     - |
   * - | ita-by-ansible-legacy-role-vars-listup
     - | IT Automation Standard Log Format
     - |
   * - | ita-by-ansible-legacy-vars-listup
     - | IT Automation Standard Log Format
     - |
   * - | ita-by-ansible-pioneer-vars-listup
     - | IT Automation Standard Log Format
     - |
   * - | ita-by-ansible-towermaster-sync
     - | IT Automation Standard Log Format
     - |
   * - | ita-by-cicd-for-iac
     - | IT Automation Standard Log Format
     - |
   * - | ita-by-collector
     - | IT Automation Standard Log Format
     - |
   * - | ita-by-conductor-regularly
     - | IT Automation Standard Log Format
     - |
   * - | ita-by-conductor-synchronize
     - | IT Automation Standard Log Format
     - |
   * - | ita-by-excel-export-import
     - | IT Automation Standard Log Format
     - |
   * - | ita-by-execinstance-dataautoclean
     - | IT Automation Standard Log Format
     - |
   * - | ita-by-file-autoclean
     - | IT Automation Standard Log Format
     - |
   * - | ita-by-hostgroup-split
     - | IT Automation Standard Log Format
     - |
   * - | ita-by-menu-create
     - | IT Automation Standard Log Format
     - |
   * - | ita-by-menu-export-import
     - | IT Automation Standard Log Format
     - |
   * - | ita-by-oase-conclusion
     - | IT Automation Standard Log Format
     - |
   * - | ita-by-terraform-cli-execute
     - | IT Automation Standard Log Format
     - |
   * - | ita-by-terraform-cli-vars-listup
     - | IT Automation Standard Log Format
     - |
   * - | ita-by-terraform-cloud-ep-execute
     - | IT Automation Standard Log Format
     - |
   * - | ita-by-terraform-cloud-ep-vars-listup
     - | IT Automation Standard Log Format
     - |
   * - | ita-migration
     - | IT Automation Standard Log Format
     - |
   * - | ita-web-server
     - | Web Standard Log Format
     - |
   * - | platform-api
     - | Platform API Log Format
     - |
   * - | platform-auth
     - | Platform Auth Log Format
     - |
   * - | platform-job
     - | Platform Job Log Format
     - |
   * - | platform-migration
     - | Platform Standard Log Format
     - |
   * - | platform-web
     - | Web Standard Log Format
     - |
   * - | keycloak
     - | Keycloak Log Format
     - |
   * - | mariadb
     - | https://mariadb.com/kb/en/error-log/
     - | For details of the logs, refer to the URL on the left.
   * - | mongodb
     - | https://www.mongodb.com/docs/manual/reference/log-messages/
     - | For details of the logs, refer to the URL on the left.
   * - | gitlab
     - | https://docs.gitlab.com/ee/administration/logs/
     - | For details of the logs, refer to the URL on the left.

Log Formats
===========

IT Automation Standard Log Format
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block::
   :caption: Format

   [%(asctime)s][%(levelname)s] %(message)s

.. code-block::
   :caption: Example

   [2023-02-06 14:18:05,212][INFO] AppLog instance(stdAppLogger) is created

.. list-table::
   :widths: 15 15 20 20
   :header-rows: 1
   :align: left

   * - | Format string
     - | Meaning
     - | Log example
     - | Notes
   * - | [%(asctime)s]
     - | Date and time
     - | [2023-02-06 14:18:05,212]
     - |
   * - | [%(levelname)s]
     - | Log level
     - | [INFO]
     - | One of DEBUG, INFO, or ERROR is output.
   * - | %(message)s
     - | Message
     - | AppLog instance(stdAppLogger) is created
     - |

Platform Standard Log Format
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block::
   :caption: Format

    %(asctime)s %(levelname)s (%(userid)s) %(pathname)s(%(lineno)d) %(message)s

.. code-block::
   :caption: Example

   2023/01/11 11:27:05.976995 INFO (None) /app/platform_init.py(88) platform initialize setting start


.. list-table::
   :widths: 15 15 20 20
   :header-rows: 1
   :align: left

   * -  Format string
     -  Meaning
     -  Log example
     -  Notes
   * -  %\(asctime\)s
     -  Log output date and time
     -  2023/01/11 11:27:05.976995
     -
   * -  %\(levelname\)s
     -  Log level
     -  INFO
     -  One of DEBUG, INFO, WARNING, or ERROR is output.
   * -  \(%\(userid\)s\)
     -  Access user (None means not specified)
     -  （None）
     -
   * -  %\(pathname\)s
     -  Source of log output
     -  /app/platform_init.py
     -
   * -  \(%\(lineno\)d\)
     -  Line of log output
     -  \(88\)
     -
   * -  %\(message\)s
     -  Message
     -  platform initialize setting start
     -

Web Standard Log Format
^^^^^^^^^^^^^^^^^^^^^^^

| The format is the default Apache log format.
| The settings are as follows.

.. code-block::
   :caption: Format

    LogFormat "%h %l %u %t \"%r\" %>s %b \"%{Referer}i\" \"%{User-Agent}i\"" combined \
    LogFormat "%h %l %u %t \"%r\" %>s %b" common \
    <IfModule logio_module> \
      # You need to enable mod_logio.c to use %I and %O \
      LogFormat "%h %l %u %t \"%r\" %>s %b \"%{Referer}i\" \"%{User-Agent}i\" %I %O" combinedio \
    </IfModule>


| The common format has the following structure.
| When common is specified for log storage, the information in the table is recorded on a single line.

.. code-block::
   :caption: Example

   XXX.XXX.XXX.X - - [12/Jan/2023:15:38:10 +0900] "GET /favicon.ico/platform/ HTTP/1.1" 200 9817
   "http://localhost:8000/org3/platform/roles" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36
   (KHTML, like Gecko) Chrome/XXX.XXX.XXX.X Safari/537.36"


.. list-table:: When common is specified for log storage
   :widths: 15 15 20 20
   :header-rows: 1
   :align: left

   * - | Format string
     - | Meaning
     - | Log example
     - | Notes
   * - | %h
     - | Host name of the access source
     - | 192.168.128.2
     - |
   * - | %l
     - | Client identifier
     - | -
     - |
   * - | &u
     - | Authenticated user name
     - | -
     - |
   * - | %t
     - | Time the request was received
     - | [12/Jan/2023:15:38:10 +0900]
     - |
   * - | \%r\
     - | First line of the request
     - | "GET /favicon.ico/platform/ HTTP/1.1"
     - |
   * - | %>s
     - | Status of the final response
     - | 200
     - |
   * - | %b
     - | Number of bytes sent
     - | 9817
     - |

| The combined format adds the following items to the common format.

.. list-table:: When combined is specified for log storage
   :widths: 15 15 20 20
   :header-rows: 1
   :align: left

   * - | Format string
     - | Meaning
     - | Log example
     - | Notes
   * - | \%{Referer}i\
     - | Referer
     - | "http://localhost:8000/org3/platform/roles"
     - | The referer is the referring page.
   * - | \%{User-Agent}i\
     - | User Agent
     - | "Mozilla/5.0 \(Windows NT 10.0; Win64; x64\) AppleWebKit/537.36 \(KHTML, like Gecko\) Chrome/XXX.XXX.XXX.X Safari/537.36"
     - | The User Agent is information about the OS, browser, etc. in use.

| The combinedio format adds the following items to the combined format.

.. list-table:: When combinedio is specified for log storage
   :widths: 15 15 20 20
   :header-rows: 1
   :align: left

   * - | Format string
     - | Meaning
     - | Log example
     - | Notes
   * - | &I
     - | Number of bytes received
     - | -
     - |
   * - | %O
     - | Bytes sent
     - | -
     - |

IT Automation API Log Format
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| The IT Automation API Log Format outputs a mixture of the Apache log of the Web Standard Log Format described above and the IT Automation Standard Log Format, but it is almost the same as the Web Standard Log Format.

.. code-block::
   :caption: Example

   [2023-01-05 18:05:22,875][INFO] - XXX.XXX.XXX.X - - [05/Jan/2023:18:05:22 +0900] "GET /favicon.ico/platform/ HTTP/1.1" 200 9817 "http://localhost:8000/org3/platform/roles" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/XXX.XXX.XXX.X Safari/537.36"

Platform API Log Format
^^^^^^^^^^^^^^^^^^^^^^^

| The Platform API Log Format outputs a mixture of the Apache log of the Web Standard Log Format described above and the Platform Standard Log Format, but it is almost the same as the Web Standard Log Format.

.. code-block::
   :caption: Example

   2023/01/11 11:27:05.976995 INFO (None) /app/platform_init.py(88) XXX.XXX.XXX.X - - [11/Jan/2023:11:27:05 +0900] "GET /favicon.ico/platform/ HTTP/1.1" 200 9817 "http://localhost:8000/org3/platform/roles" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/XXX.XXX.XXX.X Safari/537.36"

Platform Auth Log Format
^^^^^^^^^^^^^^^^^^^^^^^^

| The Platform Auth Log Format outputs a mixture of the Apache log of the Web Standard Log Format described above and the Platform Standard Log Format, but it is almost the same as the Web Standard Log Format.

.. code-block::
   :caption: Example

   [-] - XXX.XXX.XXX.X - - [08/Feb/2023:10:22:20 +0900] "GET /auth/resources/b3h1e/common/keycloak/node_modules/patternfly/dist/fonts/OpenSans-Light-webfont.woff2 HTTP/1.1" 200 63180 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/XXX.XXX.XXX.X Safari/537.36"

Platform Job Log Format
^^^^^^^^^^^^^^^^^^^^^^^

.. code-block::
  :caption: Format

  [%(asctime)s] [%(process)06d:%(threadName)s] [%(levelname)-5s] %(message)s

.. code-block::
  :caption: Example

  [2023-01-05 18:05:22,875] [000000:MainThread] [INFO] Get keycloak service account token. realm_name=master

.. list-table::
   :widths: 15 15 20 20
   :header-rows: 1
   :align: left

   * - | Format string
     - | Meaning
     - | Log example
     - | Notes
   * - | [%(asctime)s]
     - | Date
     - | [2023-01-05 18:05:22,875]
     - |
   * - | [%(process)06d:%(threadName)s]
     - | Process ID:Thread name
     - | [000000:MainThread]
     - |
   * - | [%(levelname)s]
     - | Log level
     - | [INFO]
     - | One of DEBUG, INFO, WARNING, or ERROR is output.
   * - | %\(message\)s
     - | Message
     - | Get keycloak service account token. realm_name=master
     - |

Keycloak Log Format
^^^^^^^^^^^^^^^^^^^

.. code-block::
   :caption: Format

   %d{yyyy-MM-dd HH:mm:ss,SSS} %-5p [%c] (%t) %s%e%n


.. code-block::
   :caption: Example

   2023-01-12 09:21:49,040 INFO  [org.keycloak.events] (default task-13) type=INTROSPECT_TOKEN, realmId=org3, clientId=system-org3-auth, userId=null, ipAddress=XXX.XXX.XXX.X, client_auth_method=client-secret


.. list-table::
   :widths: 15 15 20 20
   :header-rows: 1
   :align: left

   * - | Format string
     - | Meaning
     - | Log example
     - | Notes
   * - | %d{yyyy-MM-dd HH:mm:ss,SSS}
     - | Log output date and time
     - | 2023-01-12 09:21:49,040
     - |
   * - | %-5p
     - | Log level
     - | INFO
     - | One of DEBUG, INFO, WARN, ERROR, or FATAL is output.
   * - | \[%c\]
     - | Log category name
     - | \[org.keycloak.events\]
     - |
   * - | \(%t\)
     - | Thread name
     - | \(default task-13\)
     - |
   * - | %s
     - | Short message
     - | -
     - |
   * - | %e
     - | Exception
     - | -
     - |
   * - | %n
     - | Line break
     - | -
     - |

| For details of Keycloak logs, refer to the following URL.
| https://www.keycloak.org/server/logging
