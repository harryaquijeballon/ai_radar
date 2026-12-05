---
slug: 2026-desai-dont-over-engineer-it
title: "Don't Over-Engineer It: AI Coding Agents Write Too Much Code, and a Short Prompt Reduces It"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.04613
canonical_ids: ["arxiv:2612.04613"]
publisher_or_author: "Jay Desai, Fanyou Wu, Srinivasan H. Sengamedu — arXiv preprint (cs.SE), AAAI-27 Workshop on Agentic Software Engineering"
published: 2026-12-02
captured: 2026-12-05
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  Defines a measurable "over-engineering" metric for coding-agent patches,
  quantifies it across 6,790 agent-task pairs and 14 agents, and shows a
  short system-prompt constraint cuts it substantially with no significant
  aggregate change in resolution rate — a transferable, evidence-backed
  practice for lens 7 (AI-assisted software development) usable this
  quarter.
---

# Don't Over-Engineer It: AI Coding Agents Write Too Much Code, and a Short Prompt Reduces It

## Summary

Defines "over-engineering" as correct agent patches that contain far more
code than the task needs (unrequested tests, documentation, refactoring,
error handling), and introduces the Over-Engineering Score (OES), which
compares an agent's patch size and location against the reference solution.
Analyzing 6,790 agent-task pairs from 14 public agents on SWE-bench
Verified, the authors find median OES ranges from 0.67x to 8.20x the
reference patch size depending on the agent, with a "Goldilocks zone" of
1-1.5x reference size showing the highest resolution rate (59.6%, vs. 34.8%
for patches above 10x). Adding a short system-prompt constraint — instructing
the agent to make minimal changes and avoid adding tests, documentation,
type annotations, error handling, or refactoring unless asked — reduced mean
OES by 40% across 14 models from 7 providers (13 of 14 models improved,
median per-model reduction 43%), cut input tokens per task by up to 42% for
13 of 14 models, and generalized to SWE-bench Multilingual and SWE-bench
Pro. Aggregate resolution rates did not change significantly on any
benchmark, though per-model effects varied in both directions.

## Why it matters

A low-cost, measured practice directly usable in coding-agent deployments
(lens 7): a short system-prompt constraint against unrequested scope
reliably shrinks patch size and token cost without a detectable aggregate
hit to correctness, and the OES metric gives teams a way to measure and
track over-engineering in their own agents rather than relying on
impression. The Goldilocks-zone finding (patch size closest to the
reference, not smallest, resolves best) is a useful calibration point for
anyone tuning agent verbosity.

## Verification notes

Fetched directly from the arXiv abstract page (arXiv:2612.04613, submitted
2026-12-02). All quantitative claims above (the OES range, the Goldilocks-
zone resolution rates, the 40% mean OES reduction, and the token-count
reduction) are traced to the abstract text fetched from the primary source.
No independent corroboration was attempted or available for these
first-reported figures; this is the paper's own novel empirical
contribution. Full paper (per-model breakdown, OES metric definition) not
read at capture — upgrade path: read the full PDF for the metric's formal
definition.

## Updates

None yet.

## Related entries

None yet.
