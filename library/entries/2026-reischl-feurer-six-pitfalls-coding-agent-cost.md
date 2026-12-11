---
slug: 2026-reischl-feurer-six-pitfalls-coding-agent-cost
title: "Six Pitfalls in Measuring the Cost of Coding Agents: Evidence from a Cross-provider Study of Code Mode"
status: provisional
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.15434
canonical_ids: ["arxiv:2612.15434"]
publisher_or_author: "Max Reischl, Alexander Feurer — arXiv preprint (cs.SE)"
published: 2026-12-09
captured: 2026-12-11
relevance:
  social_science: n/a
  ai_engineering: high
verification: unverified
rationale: >-
  A pre-registered, cross-provider (six models, five providers, four
  open-source harnesses) comparison of code-mode vs. native tool calling
  that names six specific, generalizable pitfalls in agent cost
  measurement — a methods contribution any builder reporting agent cost
  numbers could apply, not a single benchmark result (lens 5).
---

# Six Pitfalls in Measuring the Cost of Coding Agents: Evidence from a Cross-provider Study of Code Mode

## Summary

Noting that agent benchmarks increasingly report cost alongside accuracy,
but that cost is often estimated from token counts and a single provider's
prices on one task suite and run, the authors compare code mode
(programmatic tool calling) with native tool calling across six models from
five providers plus four open-source harnesses, under a pre-registered
protocol with every request metered through a gateway logging usage and
cache data. On a second task suite, code mode was cheaper per task for two
models (DeepSeek and gpt-6-luna), holding up under statistical correction
and a counterbalanced re-run; neither saving appeared on a first suite. The
paper names six measurement pitfalls: token volume is not cost, cache
configuration is part of the treatment, accounting data can be missing,
execution order affects cost, cost without quality can mislead, and one
suite is not enough. The authors release their gateway, logs, and analysis
code.

## Why it matters

This gives anyone reporting or comparing agent-harness cost numbers a
concrete checklist of what makes such comparisons unreliable, backed by a
pre-registered multi-provider, multi-harness experiment rather than a
single internal benchmark — directly actionable for lens 5 (cost/latency
monitoring across frameworks) and a useful corrective to vendor-reported
cost claims appearing elsewhere in this library.

## Verification notes

Claims traced to the arXiv abstract page (source directly fetched); the
specific cost-saving result (two of six models, second suite only) and the
six named pitfalls are the authors' own stated findings, not independently
re-run. Verification: `partial`.

## Updates

None yet.

## Related entries

None yet.
