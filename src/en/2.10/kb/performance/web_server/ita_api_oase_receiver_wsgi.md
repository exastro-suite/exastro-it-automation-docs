---
orphan: true
---

# Example of WSGI tuning for processing large volumes of OASE events (ita-api-oase-receiver)

## Overview

If ita-api-oase-receiver is slow at processing a large volume of events, performance may be improved by adjusting the number of WSGI processes and threads. This document introduces a specific tuning example for CPU-bound processing such as assigning a large number of labels.

## Tuning example

### Prerequisites
- **ITA version**: 2.8.0
- **Platform version**: 1.12.0
- **Installation environment**: kubernetes
- **System environment**: 8-core CPU

### Scenario
- **Processing target**: 100 events per request received by ita-api-oase-receiver
- **Labeling settings**: Approximately 1,300 labeling settings using regular expressions per event to be processed

In such an environment, a large amount of regular expression matching becomes CPU-bound, which may slow down processing.

### Settings

```diff
# exastro.yaml
exastro-it-automation:
# (omitted)
  ita-api-oase-receiver:
    image:
      repository: "docker.io/exastro/exastro-it-automation-api-oase-receiver"
      tag: ""
      pullPolicy: IfNotPresent
    extraEnv:
      LISTEN_PORT: "8000"
      PLATFORM_API_HOST: "platform-api"
      PLATFORM_API_PORT: "8000"
+     OASE_RECEIVER_WSGI_PROCESSES: "7"
+     OASE_RECEIVER_WSGI_THREADS: "2"
```

The Exastro default settings are 2 processes and 8 threads. With this configuration, at most 2 cores can be used. By increasing the number of processes to 7, 7 cores can be used in parallel, which is expected to speed up the CPU-bound labeling process.

### Setting parameters

| Item | Default value | Set value | Description |
|-----|-----|-----|------|
| `OASE_RECEIVER_WSGI_PROCESSES` | 2 | 7 | Number of processes. Adjust according to the number of CPU cores (guideline: number of cores - 1) |
| `OASE_RECEIVER_WSGI_THREADS` | 8 | 2 | Number of threads per process. Set a smaller value for CPU-bound processing |


### Expected effects

- **Improved throughput**: Parallel use of multiple CPU cores speeds up the processing of a large volume of events
- **Reduced latency**: The time to complete event processing is shortened

To check the effect in the actual environment, compare the event processing time, CPU usage, and so on before and after tuning.
