---
name: empirical-model-report-builder
description: Use when a user provides raw empirical data plus variable roles and wants a publication-style empirical report, significant model search, moderation analysis, binary Logit/probit-style results, variable tables, conceptual figures, diagnostics, or a reproducible report folder; require questions before modeling when data paths, DV, IVs, moderator, controls, clustering, or outcome type are incomplete.
---

# Empirical Model Report Builder

## Overview

Build a reproducible empirical-paper report from raw data and declared variable roles. The default deliverable is one self-contained Markdown report plus the reproducible analysis script, organized in a variable-named output folder.

## Non-Negotiable Input Gate

Do not start estimation until all required inputs are known or discoverable:

- data file path and readable format (`.csv`, `.xlsx`, `.parquet`)
- unit of analysis, or enough metadata to infer it
- dependent variable and outcome type
- at least three independent variables
- at least one moderator
- controls to include and controls explicitly excluded
- clustering or fixed-effect structure, if repeated observations exist
- preferred output folder or permission to use the default variable-name folder

If any required item is missing, ask concise questions and wait. If the data are present but ambiguous, inspect column names, types, missingness, and grouping counts before asking.

## Default Empirical Pattern

Use this pattern when the outcome is binary and the user asks for the same report style as the brand-podcast analysis:

1. Read the raw data and variable dictionary.
2. Drop complete-case rows only for variables used in the model.
3. Keep binary variables on the raw 0/1 scale.
4. Standardize continuous controls and the moderator for estimation.
5. Build interaction terms between each focal IV and the moderator.
6. Estimate nested binary Logit models:
   - Model 1: controls only
   - Model 2: controls + focal IVs
   - Model 3: controls + focal IVs + moderator
   - Model 4: controls + focal IVs + moderator + interactions
7. Use clustered robust standard errors when a credible cluster variable exists; otherwise use HC1 robust standard errors and say why.
8. Report raw-scale descriptives, VIF diagnostics, model fit, robustness checks, and average marginal effects at moderator = -1 SD, mean, +1 SD.
9. Interpret associations, not causality, unless the user provides an identification design.

For non-binary outcomes, choose the estimator from the DV type before using the table template. Do not force Logit onto non-binary outcomes.

## Output Folder Naming

Default folder name:

```text
outputs/empirical_results/IV_<iv1>_<iv2>_<iv3>__DV_<dv>__MOD_<moderator>/
```

For more than three IVs, include the focal three in the folder name and list the rest in the report. Put these files inside the folder:

- `empirical_report.md`
- `run_empirical_report.py` or another reproducible analysis script
- `handoff.md`

Also update the project-level handoff or equivalent documentation when project rules require it.

## Report Requirements

Use `references/report-template.md` for the exact Markdown section order. Every report must include:

- variable definition and measurement table
- Mermaid conceptual model
- descriptive statistics with `Mean`, `SD`, `Min`, `Max`, and VIF where appropriate
- nested model results table with standard errors under coefficients
- robustness table
- average marginal effects or equivalent substantive-effect table when interactions are used
- concise interpretation in the manuscript language

Rules:

- Use Chinese by default when the user writes in Chinese.
- Keep all reported numbers to at most three decimal places.
- Put standard errors in parentheses below coefficient rows.
- Include `N`, cluster count when used, pseudo `R²`, log-likelihood, and AIC for Logit.
- Clearly state excluded controls.
- Do not fabricate coefficients, significance, fit statistics, VIF, or sample size.

## Reusable Script

For binary outcomes, adapt `scripts/build_binary_logit_report.py`. Provide a JSON config with data path, variables, labels, and output folder. If the project already has a custom analysis script, preserve its local paths and conventions, but keep this skill's report structure and validation checks.

## Validation Before Final Answer

Before claiming completion:

- rerun the reproducible script from the project root
- confirm report, script, and handoff files exist in the variable-named folder
- confirm excluded controls do not appear as model rows
- scan the report for numbers with more than three decimal places
- report the fresh `N`, main fit statistic, and output paths to the user
