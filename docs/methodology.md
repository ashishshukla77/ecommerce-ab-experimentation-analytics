# Methodology

## 1. Data validation

We inspect:
- row count
- unique users
- missing values
- duplicate users
- assignment/exposure mismatches
- valid conversion values

## 2. Experiment population

We retain only rows where assigned group matches observed landing page. We then retain one record per user.

This is a data-quality choice. It is not evidence that randomization itself was perfect.

## 3. KPI

The primary KPI is binary conversion.

For each arm:

`conversion = conversions / users`

## 4. Effect

Absolute lift:

`treatment_rate - control_rate`

Relative lift:

`(treatment_rate / control_rate) - 1`

## 5. Inference

We use a two-sided two-proportion z-test because the outcome is binary and the two arms are treated as independent samples.

The 95% confidence interval is calculated for the difference in proportions.

## 6. Decision

A result must be both statistically significant and exceed the predefined 0.5 percentage-point practical threshold to receive a `LAUNCH` recommendation.

This threshold is a project assumption and should be changed if a business provides a different minimum meaningful effect.
