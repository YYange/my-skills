---
name: negative-binomial-regression-latex-table
description: Use when writing academic LaTeX results tables for negative binomial regression, especially when the user provides coefficients and standard errors and wants a journal-style two-column table with grouped variables, fixed effects, significance stars, and model summary rows.
---

# Negative Binomial Regression LaTeX Table

## Overview

Generate a polished LaTeX regression table for count outcomes using negative binomial models.
Match the style of the user's provided table: one coefficient column, standard errors in parentheses, grouped sections, and bottom notes for significance levels.

## Workflow

1. Confirm table metadata.
- Use the user's caption, label, and dependent variable context.
- Keep the tabular layout as `\begin{tabular}{lc}` unless the user asks for additional models.

2. Structure rows in the same visual pattern.
- Add each predictor as two lines: coefficient row, then standard error row.
- Keep significance stars inline with coefficients (e.g., `0.07***`).
- Keep standard errors in parentheses on their own line.

3. Group variables with section headers.
- Use `\multicolumn{2}{l}{\textbf{...}}` for blocks such as independent variables, controls, and fixed effects.
- Preserve horizontal separators with `\midrule`.

4. Add negative binomial model diagnostics.
- Include model-level rows such as `Observations`, `Pseudo $R^2$`, and at least one NB-specific item (`Log-likelihood`, `AIC`, or `Dispersion parameter (alpha/theta)`), if available.
- If a metric is unavailable, omit it rather than invent values.

5. Finalize footnote convention.
- Keep: `Note: Standard errors in parentheses. * $p <$ 0.10, ** $p <$ 0.05, *** $p <$ 0.01.`
- Only change thresholds if user explicitly requests.

## Output Template

Use this base file and replace placeholders:
`references/negative-binomial-table-template.tex`

## Quick Rules

- Do not switch to odds ratios or IRR unless the user explicitly requests transformed coefficients.
- Do not round inconsistently; use the same decimal precision within the same table.
- Keep variable naming aligned with the manuscript text.
- Keep fixed-effect indicators (`YES/NO`) as plain text rows.
