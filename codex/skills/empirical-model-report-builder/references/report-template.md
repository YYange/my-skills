# Empirical Report Template

Use this section order for the Markdown deliverable.

```md
# [研究标题]

## 1. 变量定义与测量

| Type | Variables | Definition | Measurements |
| --- | --- | --- | --- |

## 2. 概念模型

```mermaid
flowchart LR
    A1["自变量 1"] -->|H1| Y["因变量"]
    A2["自变量 2"] -->|H2| Y
    A3["自变量 3"] -->|H3| Y
    M["调节变量"] -. 调节 .-> A1
    M -. 调节 .-> A2
    M -. 调节 .-> A3
```

## 3. 描述性统计与诊断

| Variable | Code | Mean | SD | Min | Max | VIF |
| --- | --- | ---: | ---: | ---: | ---: | ---: |

## 4. 模型结果

| Variables | Model 1 | Model 2 | Model 3 | Model 4 |
| --- | ---: | ---: | ---: | ---: |
| 核心变量 |  | 0.000** | 0.000** | 0.000** |
|  |  | (0.000) | (0.000) | (0.000) |
| Observations |  |  |  |  |
| Pseudo R² |  |  |  |  |
| Log-likelihood |  |  |  |  |
| AIC |  |  |  |  |

## 5. 稳健性与边际效应

## 6. 结果解读
```

Notes:

- Report descriptives on the raw scale even when estimation uses standardized variables.
- Use `-` where a variable is not included in a model.
- Use `* p < 0.10, ** p < 0.05, *** p < 0.01`.
- For interactions, explain effects on the estimator scale and with marginal effects.
