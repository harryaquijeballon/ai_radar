---
slug: 2026-malica-verification-by-design-scientific-software
title: "Verification by Design for AI-Generated Scientific Software: A Controlled Experiment"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.04471
canonical_ids: ["arxiv:2612.04471"]
publisher_or_author: "Cristiano Malica"
published: 2026-12-02
captured: 2026-12-08
relevance:
  ai_engineering: high
  social_science: n/a
verification: partial
rationale: >-
  A concrete, pre-registered controlled experiment on verifying AI-generated
  scientific code via independent-route cross-checking — exactly the
  demo-to-defensible move lens 8 is written for, with a named, transferable
  caution (shared-error risk between checks) and ten stated lessons.
---

# Verification by Design for AI-Generated Scientific Software: A Controlled Experiment

## Summary

The author argues that AI coding agents can now assemble complex scientific
workflows quickly, shifting the real bottleneck to verifying what the
generated code actually computes. The experiment: compute a crystal elastic
tensor two independent ways (from stress, and from energy derivatives)
within an agent-built first-principles workflow covering all crystal
symmetries, and separately check both against an independent external
implementation — with acceptance criteria set before any code was written.
At converged settings, the two formulations and the independent code agree
to within about 1% on average (unverified: the exact statistic's definition
and the full set of test cases are not reproduced here beyond the abstract
paraphrase). The author cautions that agreement alone is incomplete evidence
of correctness, because independent-looking checks can still share numerical
errors or differ in how sensitive they are to the same bug — so reliability
depends on how genuinely independent the verification routes are. The paper
offers ten lessons for generating scientific software this way and proposes
graded robustness protocols tied to the degree of independence between
checks.

## Why it matters

A concrete worked example of "verification by design" for AI-generated
research code: pre-registered acceptance criteria plus multiple independent
computational routes, with an explicit warning against mistaking agreement
between correlated checks for genuine verification. Directly usable by
anyone building agentic scientific- or policy-analysis pipelines who needs a
template for deciding when a result is trustworthy enough to report, rather
than merely plausible.

## Verification notes

Claims traced to the arXiv abstract page (fetched directly). The full paper
(methodology detail behind the ~1% agreement figure, the ten lessons, and the
graded-protocol proposal) was not read, so verification is `partial` rather
than `verified`. No independent corroboration was available (single-author
preprint, no secondary coverage found).

## Updates

None yet.

## Related entries

None yet.
