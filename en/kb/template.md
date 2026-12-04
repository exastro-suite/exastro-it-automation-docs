---
orphan: true
---

# Title

## Overview

Briefly explain the purpose of this setting/tuning and when it is effective (about 1-2 sentences).

If it addresses multiple problems, list them as bullet points:
- **Problem 1**: Summary of the countermeasure
- **Problem 2**: Summary of the countermeasure

## Tuning example

### Prerequisites
- **ITA version**: X.X.X
- **Platform version**: X.X.X
- **Installation environment**: kubernetes / Docker Compose
- **System environment**: (as needed) number of CPU cores, memory, etc.

### Scenario

- **Processing target**: Specific processing details and data volume
- **Problem**: The problem or situation that is occurring

Explain in what kind of environment or situation tuning becomes necessary (about 2-3 sentences).

### Settings

```diff
# exastro.yaml
exastro-it-automation:
  # (omitted)
  component-name:
    extraEnv:
      existing-setting: "value"
+     new-setting-parameter-name: "value"
+     new-setting-parameter-name-2: "value"
    image:
      repository: "docker.io/exastro/component-name"
      tag: ""
```

Briefly explain the Exastro default settings and the effect of the changed settings (about 1-2 sentences).

### Setting parameters

| Item | Default value | Set value | Description |
|-----|-----|-----|------|
| `parameter-name-1` | Default value | Set value | Description of the parameter and guidelines for adjustment |
| `parameter-name-2` | Default value | Set value | Description of the parameter and guidelines for adjustment |


### Expected effects

- **Effect 1**: Specific improvement
- **Effect 2**: Specific improvement

To check the effect in the actual environment, compare XX before and after tuning.
