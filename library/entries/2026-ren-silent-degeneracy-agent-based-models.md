---
slug: 2026-ren-silent-degeneracy-agent-based-models
title: "Silent Degeneracy in Agent-Based Models: How Compensating Defects Produce Plausible Simulation Results"
status: accepted
domains: [ai_engineering, social_science]
source_type: academic
source_url: https://arxiv.org/abs/2612.15494
canonical_ids: ["arxiv:2612.15494"]
publisher_or_author: "Nathanael Ren — arXiv preprint (cs.DC, cross-listed cs.MA, cs.SE)"
published: 2026-12-11
captured: 2026-12-12
relevance:
  social_science: medium
  ai_engineering: high
verification: verified
rationale: >-
  High on ai_engineering lens 4 (evaluation, validation and deterministic
  guardrails): defines "silent degeneracy" — code defects in agent-based
  simulations that produce plausible, internally consistent, non-crashing
  output reflecting the implementation rather than the intended model —
  and gives a concrete, auditable diagnostic checklist and ablation
  procedure. Medium on social_science lens 6 (AI applied to social-science
  research): directly on point for the profile's stated concern with
  credibility and validation of automated empirical/simulation pipelines,
  via firm-pricing agent-based models, though the contribution itself is a
  software-verification method rather than an economic result.
---

# Silent Degeneracy in Agent-Based Models: How Compensating Defects Produce Plausible Simulation Results

## Summary

The paper defines "silent degeneracy": a verification failure in
agent-based simulation where a code defect produces output that looks
plausible, is internally consistent, and never crashes, yet reflects the
implementation rather than the intended model. Examining six instances of
the pattern across two generations of a firm-pricing agent-based model,
the author shows that inspecting output or reimplementing the model from
its specification can both fail to reveal the defects — a from-spec
reconstruction normalized the bugs away, destroying the evidence a
verifier would need. In one model, a weight-table collapse fixed one
strategy's probability at exactly 1/3 regardless of parameters; in
another, a load-bearing profit bug meant that repairing it shrank the
simulated firm population from about 147 to about 2, and in both models
simulated GDP was proportional to firm count and depended on nothing else.
A seven-check diagnostic suite exposed every failure (six of the seven
checks need at most one additional simulation run), and an ablation study
identified which defects the model's plausible-looking output actually
depended on — in the compensating-defects case, repairing one bug made
results worse, demonstrating that plausible output is not evidence of
correctness. The author makes no claims about real economies: the
specimen models are illustrative, unvalidated, and uncalibrated.

## Why it matters

For anyone building or reviewing agent-based or simulation-based
pipelines — including the economic agent-based models this radar already
tracks — this is a concrete reminder that a model can look right (stable,
plausible, internally consistent) while being silently wrong for reasons
neither output inspection nor independent reimplementation will catch, and
it supplies an actual checklist and ablation method rather than just the
warning. For AI-engineering readers, it is a transferable deterministic-
verification technique for any agent-driven or simulation-generating
system where "the output looks fine" is currently the de facto test.

## Verification notes

Claims traced to the arXiv abstract page (arXiv:2612.15494, submitted 11
December 2026, primary category cs.DC, cross-listed cs.MA and cs.SE,
single author Nathanael Ren). The specific figures (the 1/3 probability
collapse, the ~147-to-~2 firm-count drop, the seven-check suite) are
stated directly in the abstract. No independent replication of the
author's own specimen models was attempted this run, and the full PDF was
not fetched. The author's own stated limitation — no claims about real
economies, uncalibrated and unvalidated specimen models — is retained
here rather than omitted.

## Updates

None yet.

## Related entries

None yet.
