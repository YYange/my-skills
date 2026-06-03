# Model Selection

## Use This Reference

Read this file when the user provides raw data, a codebook, variable descriptions, or partial diagnostics and expects the skill to decide which empirical model to use.

## Decision Rules

1. Start from the dependent variable.
- Continuous and roughly symmetric outcome: begin with OLS or Gaussian GLM.
- Positive, skewed continuous outcome: consider log-transformed OLS or Gamma GLM with a justified link.
- Binary outcome: use logit or probit.
- Ordered categorical outcome: use ordered logit or ordered probit.
- Unordered categorical outcome: use multinomial logit or a comparable classifier when inference is the goal.
- Count outcome: compare Poisson against negative binomial, and consider zero-inflated or hurdle models only when excess zeros are substantively and statistically plausible.
- Fraction or proportion in `(0,1)`: use fractional logit or beta-family methods when appropriate.

2. Check structure before finalizing.
- Repeated observations within creator, account, episode, brand, or time period: consider clustered standard errors, fixed effects, or mixed models.
- Strong time structure: consider period fixed effects or panel models.
- Hierarchical nesting: prefer multilevel models when random intercepts or slopes are substantively needed.

3. Use count-model guardrails.
- Prefer Poisson when the conditional mean-variance relationship is adequate and overdispersion is not material.
- Prefer negative binomial when variance materially exceeds the mean and the extra dispersion is not trivial.
- Consider zero-inflated or hurdle specifications only when many structural zeros are credible and model diagnostics support the choice.
- Do not choose a zero-inflated model merely because there are many zeros.

4. Keep estimator changes defensible.
- If the user already estimated a model, preserve it unless there is a strong reason to challenge it.
- If several models are plausible, choose the simplest defensible model and explain why.

## Reporting by Model Family

### OLS / Gaussian Models

Report:
- Coefficients with standard errors or confidence intervals
- `N`
- `R^2` and adjusted `R^2`
- Fixed effects or clustering choices when relevant

### Logit / Probit

Report:
- Coefficients or marginal effects, but label clearly which scale is used
- Standard errors or confidence intervals
- `N`
- Pseudo `R^2`
- Log-likelihood and optionally `AIC` or `BIC`

### Count Models

Report:
- Coefficients on the log-count scale unless the user asks for IRR
- Standard errors or confidence intervals
- `N`
- Pseudo `R^2` when available
- Log-likelihood
- An NB-specific parameter such as `alpha` or `theta` when using negative binomial and when available

### Multilevel / Panel Models

Report:
- Coefficients with uncertainty estimates
- `N`
- Group counts when substantively useful
- Fixed effects, random effects, or clustering choices
- Model-fit indices appropriate to the estimator

## Missing Information

If model choice depends on facts you do not have, ask only for the smallest missing piece:
- outcome type
- unit of analysis
- presence of repeated measures or clustering
- whether the user wants explanation, estimation, or only table formatting
