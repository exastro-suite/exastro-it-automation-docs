---
orphan: true
---

# Example of Apache and WSGI tuning for performance improvement (ita-api-organization)

## Overview

For ita-api-organization, the following problems may be resolved by adjusting the Apache and WSGI settings.

- **Timeouts when referencing a large number of records**: Extend the timeout
- **Resource accumulation due to long-running processes**: Adjust the process restart frequency

## Tuning example

### Prerequisites
- **ITA version**: 2.8.0
- **Platform version**: 1.12.0
- **Installation environment**: kubernetes

### Scenario

- **Problem 1**: Referencing a large number of records does not complete within the default timeout
- **Problem 2**: Resources accumulate because processes run for a long time

Referencing a large number of records takes a long time, so the timeout needs to be extended. In addition, with the Exastro default settings, the interval before an Apache process is restarted is long, and memory leaks and cache accumulation may occur during that time. By shortening the interval, the processes are restarted more frequently and resources are reset earlier, which is expected to keep the processes healthy.

### Settings

```diff
# exastro.yaml
exastro-it-automation:
  # (omitted)
  ita-api-organization:
    extraEnv:
      PLATFORM_API_HOST: "platform-api"
      PLATFORM_API_PORT: "8000"
+     APACHE_TIMEOUT: "600"
+     APACHE_MAX_CONNECTIONS_PER_CHILD: "5000"
+     WSGI_GRACEFUL_TIMEOUT: "600"
    image:
      repository: "docker.io/exastro/exastro-it-automation-api-organization"
      tag: ""
```



### Setting parameters

| Item | Default value | Set value | Description |
|-----|-----|-----|------|
| `APACHE_TIMEOUT` | 300 | 600 | Apache timeout (seconds). Extended so that referencing a large number of records does not time out |
| `APACHE_MAX_CONNECTIONS_PER_CHILD` | 10000 | 5000 | Upper limit of the number of requests an Apache child process handles. Lowering the value increases the process restart frequency, periodically resetting memory leaks and cache accumulation |
| `WSGI_GRACEFUL_TIMEOUT` | 300 | 600 | Timeout (seconds) for graceful shutdown of WSGI workers. Matching it with APACHE_TIMEOUT allows long-running requests to complete normally |


### Expected effects

- **Avoiding timeouts**: Timeout errors do not occur when referencing a large number of records
- **Improved memory management**: Increasing the process restart frequency periodically resets memory leaks and cache accumulation, keeping the processes healthy
- **Improved stability**: Prevents performance degradation and out-of-memory conditions caused by resource accumulation

To check the effect in the actual environment, check the request processing latency and the occurrence rate of timeout errors.
