---
slug: 2026-epoch-naive-eci-frontier-benchmarking
title: "Faulty Benchmarking Could Understate Frontier AI Progress"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://epoch.ai/data-insights/naive-eci-frontier
canonical_ids: []
publisher_or_author: "Emilia Alvarez, Alexander Barry — Epoch AI"
published: 2026-12-14
captured: 2026-12-15
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  High on lens 4 (evaluation design and validity — the core policy-
  simulation lens): an independent measurement organization quantifies how
  much flawed benchmarks and artificial score ceilings distort a capability
  index, with a stated effect size (a 4-point ECI gap equal to roughly
  three months of frontier progress) and an explicit stress-test
  methodology disclosing its own limitations (sampler divergence in a third
  of seeds).
---

# Faulty Benchmarking Could Understate Frontier AI Progress

## Summary

Epoch AI built a "naive" version of its Epoch Capabilities Index (ECI) that
adds 19 benchmarks the published index excludes as Flawed or Not Enough
Information, and removes the score ceilings the published ECI sets below
100% for benchmarks with known errors (so a perfect score becomes
achievable on every benchmark). The naive index spans 77 benchmarks and 274
models, versus 58 and 267 for the published ECI; about 18% of its scores
come from the added benchmarks. The two indices track closely through
GPT-5, then diverge, with roughly three-quarters of the gap attributable to
the removed ceilings — a model that has solved everything solvable on a
capped benchmark still reads as falling short once the cap is removed. Both
indices use the same Bayesian model and anchors (Claude 3.5 Sonnet = 130,
GPT-5 = 150). At the time of writing, the most capable model, Fable 5.2,
scored 168 on the naive index versus 172 on the published one — a 4-point
gap the authors equate to roughly three months of frontier progress,
enough to affect assessments of whether AI R&D is accelerating. The authors
designed the naive index as a stress test (it still screens for benchmarks
they judge high-quality) and note that about a third of random seeds
produced sampler divergences in the fit; they report results from a seed
where the fit converged as intended.

## Why it matters

Gives builders and evaluators of agent/model capability a concrete,
quantified illustration that benchmark hygiene choices — which flawed tests
to include, and whether to cap scores below 100% for known-buggy
benchmarks — can move a widely cited capability index by an amount
equivalent to months of apparent frontier progress. That is directly usable
as a caution when citing or constructing any capability or eval index for
research or policy purposes: the index's own curation choices, not just the
models, can drive apparent acceleration or deceleration.

## Verification notes

Epoch AI data-insight page fetched directly (2026-12-15); authors (Emilia
Alvarez, Alexander Barry), publication date (14 Dec 2026) confirmed. Every
claim in the Summary — the naive index's construction (19 added benchmarks,
removed ceilings), the benchmark/model counts, the convergence-then-
divergence pattern, the ceiling's share of the gap, the anchor models and
scores, the Fable 5.2 4-point gap and its "~3 months of progress"
interpretation, and the sampler-divergence caveat — traces directly to the
fetched page text. Epoch AI is treated by this profile as an independent
measurement organization (a counterweight to vendor benchmarks); no further
independent corroboration attempted given the page's own explicit
disclosure of its methodology and limitations.

## Updates

None yet.

## Related entries

None yet.
