---
slug: 2026-scheidegger-surbek-kritik-neuronalen-vernunft
title: "Kritik der Neuronalen Vernunft - Pathologies and Remedies in Deep Learning for Dynamic Economic Models"
status: accepted
domains: [social_science]
source_type: academic
source_url: https://arxiv.org/abs/2612.39990
canonical_ids: ["arxiv:2612.39990"]
publisher_or_author: "Simon Scheidegger, Oliver Surbek"
published: 2026-12-23
captured: 2026-12-26
relevance:
  social_science: medium
  ai_engineering: n/a
verification: partial
rationale: >-
  Medium on lens 5 (causal inference and empirical methods, read broadly
  as ML-assisted methods for economic modelling): names concrete failure
  modes of unsupervised deep-learning solvers for dynamic economic models
  (small Euler errors masking suboptimal allocations, missed occasionally
  binding constraints, misplaced long-run levels, structural-estimate bias
  from a single network fit across parameters) and proposes fixes
  (constraint-built-in training, a Newton-step policy correction,
  reference-free diagnostic checks). No quantified results in the
  abstract, so it stays below the high bar.
---

# Kritik der Neuronalen Vernunft - Pathologies and Remedies in Deep Learning for Dynamic Economic Models

## Summary

The paper examines simulation-based, unsupervised deep-learning solvers
for dynamic economic models. The authors build constraints directly into
the network, train by nonlinear least squares, and apply one Newton step
to the policy (which also estimates the error it removes). They introduce
reference-free checks to separate numerical error from model uncertainty,
and prove conditions under which exact first-order conditions along
simulated paths are sufficient for optimality. They demonstrate the
methods in a DSGE model with irreversible investment, where errors can be
measured against accurate benchmarks. The abstract reports no numerical
results; its findings are qualitative: standard training can produce
small Euler errors while converging to suboptimal allocations, missing
occasionally binding constraints, and misplacing long-run levels. A
single network solving across parameter values can bias structural
estimates, such that "the least accurate estimate looks the most robust"
in a robustness analysis.

## Why it matters

Names specific, previously under-documented failure modes of a method
(neural-network DSGE solvers) now common in computational macroeconomics,
plus concrete remedies (built-in constraints, a Newton correction step,
reference-free diagnostics). Useful for any economist using or evaluating
deep-learning-based model solvers: it gives named checks to run before
trusting a trained solver's policy or structural estimates.

## Verification notes

Fetched directly from arxiv.org/abs/2612.39990 (allowlisted; 2026-12-26).
The method and all qualitative claims are traced to the abstract text,
which itself states no numerical results. The full paper's DSGE
demonstration and proofs were not independently fetched, so verification
is marked `partial`. Submission date (23 Dec 2026) confirmed on the same
page, within the 7-day discovery cap.

## Updates

None yet.

## Related entries

None yet.
