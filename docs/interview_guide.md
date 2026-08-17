# Interview Guide

## Why A/B testing?

It provides a controlled framework for comparing a treatment experience with a control experience on a predefined KPI.

## Why conversion rate?

The outcome is binary: a user either converted or did not. Conversion is therefore a natural primary KPI for a landing-page experiment.

## Why a two-proportion z-test?

The KPI is a proportion and the objective is to compare two independent group proportions.

## What is the null hypothesis?

The control and treatment conversion probabilities are equal.

## What does the p-value mean?

Under the null hypothesis, it is the probability of observing a result at least as extreme as the observed result.

## Statistical vs practical significance

A small p-value does not tell us whether the effect is large enough to matter commercially. We therefore report effect size and confidence interval and compare the estimated lift with a predefined practical threshold.

## Why remove mismatched rows?

If a treatment user was shown the old page, the observed exposure does not correspond to the assigned treatment. Including such rows can contaminate the comparison.

## Why remove duplicate users?

The intended unit of analysis is the user. Counting one user multiple times can give disproportionate weight to that user.

## What would you do in production?

I would pre-register the primary KPI and decision threshold, validate randomization and exposure, monitor guardrail metrics, define the experiment stopping rule in advance, and consider revenue/retention impacts before rollout.
