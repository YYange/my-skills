# Output Templates

## Use This Reference

Read this file when generating journal-style empirical outputs: variable definitions, conceptual framework figures, descriptive statistics, or model-results tables.
Prefer Chinese for headings, table titles, notes, and interpretation unless the user explicitly requests English output.

## Unified Markdown Deliverable

Default to one Markdown document with this section order:

```md
# [研究标题或结果标题]

## 1. 变量定义与测量

## 2. 概念模型

## 3. 描述性统计与诊断

## 4. 模型结果

## 5. 结果解读
```

Rules:
- Keep the Mermaid figure inside `## 2. Conceptual Framework`.
- Keep every table in the same document unless the user explicitly asks for separate files.
- If only a subset is requested, still return one Markdown document containing only the requested sections.
- Write headings and table labels so the document can be pasted into a paper draft with minimal editing.
- Keep the report prose in Chinese by default, while allowing original-language variable names and model terms where needed.
- Round all reported numeric values to at most 3 decimal places and keep precision consistent within the same table.

## Variable Definitions and Measurements

Use a four-column structure by default:

| Type | Variables | Definition | Measurements |
|---|---|---|---|

Rules:
- Order blocks as `DV`, `IV`, `Mediator`, `Moderator`, `CV` unless the paper needs another order.
- Merge or repeat the `Type` label as needed for readability.
- Keep definitions manuscript-facing and concise.
- State the data source or measurement method in `Measurements` such as manual coding, platform data, Librosa, SnowNLP, or transcript-based extraction.
- Translate column headers and surrounding prose into Chinese by default when the user does not request English.

## Conceptual Framework Figure

Prefer Mermaid for text-first deliverables.

Base pattern:

```mermaid
flowchart LR
    A["Independent Variable"] -->|H1| D["Dependent Variable"]
    A -->|H2| B["Mediator"]
    B --> D
    C["Moderator"] -. moderates .-> B
```

Rules:
- Use quoted node labels when punctuation or parentheses appear.
- Keep the graph left-to-right unless the manuscript requires another layout.
- Show mediators on the pathway, not as detached notes.
- Show moderators with dashed arrows or clear annotation if Mermaid syntax would otherwise be ambiguous.
- Prefer Chinese node labels unless the manuscript already fixes the constructs in English.

## Descriptive Statistics and Diagnostics

Default structure:

| Variable | Mean | SD | Min | Max | VIF |
|---|---:|---:|---:|---:|---:|

Rules:
- Put the dependent variable first.
- Keep variable names aligned with the manuscript.
- Use raw-scale descriptives unless the manuscript explicitly wants standardized values.
- Use `-` for cells where VIF does not apply.
- Add a note with `N`, the meaning of `VIF`, and whether descriptives are pre-standardization.
- Report all numeric values with at most 3 decimal places.

Suggested note pattern:
- `Note: N = ..., VIF = variance inflation factor. Descriptive statistics are reported using raw values before standardization.`
- Chinese note is preferred, for example: `注：N = ...；VIF = 方差膨胀因子。描述性统计基于标准化前的原始值。`

## Model Results Table

Base structure:

| Variables | Coefficient |
|---|---:|

Rules:
- Group rows when it improves readability: independent variables, mediators, moderators, acoustic controls, textual controls, emotional controls, account-level controls, fixed effects, and model summary rows.
- Put the uncertainty measure directly below the coefficient row in parentheses when the user wants manuscript-style tables.
- Keep significance markers inline with the coefficient.
- Include only diagnostics that match the estimator.
- Report all numeric values with at most 3 decimal places.

Minimum bottom-panel items by estimator:
- OLS: `Observations`, `R^2`, `Adjusted R^2`
- Logit/Probit: `Observations`, `Pseudo R^2`, `Log-likelihood`
- Poisson/Negative Binomial: `Observations`, `Pseudo R^2` when available, `Log-likelihood`
- Multilevel models: `Observations` plus grouping or variance-component information when useful

Suggested significance note:
- `Note: * p < 0.10, ** p < 0.05, *** p < 0.01.`
- Chinese note is preferred, for example: `注：* p < 0.10，** p < 0.05，*** p < 0.01。`

## Interpretation Block

If the user asks for prose interpretation after the table:
- explain the sign, magnitude scale, and significance of focal variables first
- separate hypothesis support from control-variable discussion
- mention the estimator by name
- avoid causal language unless the design justifies it
- keep interpretation in Chinese by default
- keep any reported numeric values to at most 3 decimal places
