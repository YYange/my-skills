---
name: empirical-results-reporter
description: "Create empirical-paper output packages in one unified Markdown document, preferably in Chinese: variable definitions and measurements, conceptual framework or hypothesis diagrams, descriptive statistics with diagnostics, and regression or model-results tables with appropriate model selection. Use when Codex is asked to write or revise 实证研究/计量研究/论文结果 sections, explain DV/IV/Mediator/Moderator/Control variables, choose a suitable statistical method from data structure, draw conceptual models, or format journal-style Table 3/Table 4/Table 5 outputs from data, coefficients, or manuscript notes."
---

# Empirical Results Reporter

## Overview

Produce a journal-style empirical results package instead of a single table.
Assemble every requested output into one Markdown document rather than scattering results across separate replies or files.
Prefer Chinese for headings, notes, interpretation, and narrative unless the user explicitly requests English.
Choose the model family from the dependent variable and data structure when the user provides raw data; preserve the user's stated model when they already provide fitted results.

## Workflow

1. Classify the study setup.
- Identify the unit of analysis, dependent variable, key independent variables, mediators, moderators, controls, and any fixed effects or clustering structure.
- If information is missing, ask only for the minimum needed to avoid inventing model assumptions.
- Keep manuscript-facing variable names aligned with the user's paper.
- If the user only provides screenshots or pasted tables, treat them as structural style references unless the user explicitly says the numbers should be reused.

2. Decide whether to select a model or only report one.
- If the user provides raw data or a model-ready dataset, choose a suitable method using `references/model-selection.md`.
- If the user provides coefficients, standard errors, or an already chosen estimator, do not silently change the model. Format and explain the reported model, and note any obvious mismatch only if it materially affects interpretation.

3. Produce the empirical output pack.
- Always build the outputs in the same order unless the user requests a subset:
  1. Variable definitions and measurements
  2. Conceptual framework or hypothesis figure
  3. Descriptive statistics and diagnostics
  4. Model results and interpretation
- Use the table and figure conventions in `references/output-templates.md`.
- Place all outputs in one Markdown document with clear section headings.

4. Validate before presenting.
- Do not fabricate coefficients, significance, fit statistics, VIFs, or sample sizes.
- Check that row order, group labels, and notes match the manuscript language.
- If variables were standardized for estimation but raw-scale descriptives are available, report descriptives on the raw scale and say so in the note.
- Confirm the final answer is one self-contained `.md` deliverable that includes the figure and every requested table.
- Check that all reported numeric values use at most 3 digits after the decimal point.

## Deliverable Format

Return one Markdown document as the default deliverable.
- Do not split the variable table, model figure, descriptive statistics, and regression results across separate files unless the user explicitly asks for that.
- Keep the conceptual model embedded inline as Mermaid in the same document.
- Use section headings so the document can be copied directly into a manuscript draft or working note.
- If the user asks for a file artifact, write one `.md` file containing the full package.
- Prefer Chinese section titles, notes, and interpretations. Keep original variable names or technical model names only where translation would reduce clarity.

## Required Outputs

### Variable Table

Create a definitions-and-measurements table with at least:
- `Type`
- `Variables`
- `Definition`
- `Measurements`

Use grouped roles such as `DV`, `IV`, `Mediator`, `Moderator`, and `CV` when applicable.
If the study uses several control families, keep them conceptually grouped in prose or section labels, but do not invent categories the manuscript does not support.

### Conceptual Figure

Draw a clean conceptual framework or hypothesis diagram.
- Prefer Mermaid unless the user explicitly wants another format.
- Show directional arrows, mediator chains, and moderator placement clearly.
- Label hypotheses (`H1`, `H2`, etc.) when the manuscript uses them.
- Keep node labels manuscript-ready rather than code-friendly.

### Descriptive Statistics

Create a descriptive statistics table with the manuscript variable names.
- Include at least `Mean`, `SD`, `Min`, and `Max`.
- Add `VIF` when multicollinearity diagnostics are appropriate and available for explanatory variables.
- Put the dependent variable first.
- Use `-` or an empty cell for diagnostics that do not apply to the dependent variable.

### Model Results

Create a regression or model-results table that matches the estimator.
- Group rows into independent variables and control blocks when that improves readability.
- Put standard errors or confidence intervals directly under the coefficient row unless the user requests another convention.
- Include the model diagnostics appropriate to the estimator instead of forcing negative binomial output.
- Add a concise note for significance thresholds and any estimator-specific details.

## Rules

- Default to one consolidated Markdown document.
- Default to Chinese output unless the user explicitly requests another language.
- Keep all reported numeric values at no more than 3 decimal places in tables, notes, and prose.
- Do not default to negative binomial regression. Choose it only when the outcome is count-like and the diagnostics support overdispersion relative to Poisson.
- Do not use OLS on clearly discrete outcomes without justification.
- Do not interpret coefficients before checking the estimator scale. Distinguish raw coefficients, log-odds, incidence-rate effects, marginal effects, and standardized coefficients.
- Do not mix transformed estimation variables with raw descriptive labels without explaining the difference.
- Do not output tables that omit core bottom-panel fit statistics when those statistics exist for the chosen model.
- Do not claim causal identification unless the user provides a design that supports it.
- Do not copy numeric values from screenshots unless the user explicitly asks for a transcription.

## References

- Read `references/model-selection.md` when the user expects the skill to choose the method.
- Read `references/output-templates.md` when producing the figure or any of the tables.
