---
slug: 2026-benmir-world-model-econometrics
title: "World Model Econometrics: With an Application to Yield Curve Pricing"
status: accepted
domains: [social_science]
source_type: academic
source_url: https://arxiv.org/abs/2612.45496
canonical_ids: ["arxiv:2612.45496"]
publisher_or_author: "Ghassane Benmir, Galo Nuño, Josselin Roman, Simon Scheidegger"
published: 2026-12-28
captured: 2026-12-31
relevance:
  social_science: high
  ai_engineering: low
verification: partial
rationale: >-
  High on lens 5 (causal inference and empirical methods — ML-assisted
  estimation usable in applied work): a neural-network surrogate for
  agents' belief-updating rule that makes structural learning-under-
  filtering models tractable to estimate, applied to postwar US interest
  rates with a large stated accuracy gain over the no-regime baseline. Low
  on ai_engineering — a simulation-harness-speedup technique, not an
  LLM/agent-product engineering pattern.
---

# World Model Econometrics: With an Application to Yield Curve Pricing

## Summary

The paper addresses a cost problem in estimating structural economic
models in which agents form expectations by filtering hidden states and
learning unknown parameters: standard estimation must recompute agents'
beliefs at every candidate parameter value and historical date, which is
intractable outside simple linear-Gaussian settings. The authors propose
training a neural network once to approximate agents' belief-updating rule
across candidate parameter values, while the economic laws of motion
remain exact; once trained, evaluation takes milliseconds and the same
network can serve any criterion based on agents' forecasts. The method is
applied to postwar US interest rates, where bond investors are assumed to
learn about shifts between calm and volatile regimes. Relative to the
no-regime version of the model, the regime-switching specification cuts
mean squared discrepancy across 29 survey and yield-curve statistics by
74.8% (unverified beyond the abstract's own statement — the comparison's
exact baseline specification and estimation sample were not independently
re-derived here). In 1980Q4 specifically, the regime model
implies investors raised their expected ten-year average short rate by 59
basis points, versus 243 basis points implied by the no-regime model. A
second specification, which estimates the prior using only short-horizon
surveys, produces a 390-basis-point revision in 1980Q4 but fails to fit the
yield curve.

## Why it matters

A usable methods contribution for researchers doing structural estimation
under learning and filtering (lens 5): it removes the main computational
barrier (the need to re-solve agents' beliefs at every parameter guess) via
a trained neural-network surrogate, without approximating the economic
model itself. The 1980Q4 application illustrates how much a no-regime
assumption can distort inferred investor beliefs relative to a
regime-aware model — a concrete caution for anyone using simpler filtering
assumptions in applied macro-finance work.

## Verification notes

Read at abstract level only (arXiv listing/abstract page; the full paper
was not fetched). The abstract's quantified claims — the 74.8% MSD
reduction, the 59bp vs. 243bp 1980Q4 comparison, and the 390bp
short-horizon-prior result — are quoted directly from the source text and
are internally consistent, but were not independently corroborated against
the full paper or an external source, so `verification: partial` rather
than `verified`. No claim summarized here is in dispute; the entry is
`accepted` rather than `provisional` because the abstract gives substantial,
specific, directly-traceable detail with no load-bearing claim left
unverified in the sense of contradicted or unsupported.

## Updates

- **2026-12-31** — Entry created from the arXiv preprint (submitted
  2026-12-28, appeared in today's econ.GN listing, read at abstract level
  in today's discovery run).

## Related entries

None yet.
