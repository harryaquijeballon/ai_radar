---
slug: 2026-pandey-typed-plans-lightweight-judges
title: "Typed Plans, Lightweight Judges: Rethinking Representation and Verification in Tool-Calling Agents"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.17231
canonical_ids: ["arxiv:2612.17231"]
publisher_or_author: "Akshat Pandey, Aryan Jain, Sarwari Mallela, Mohith Kotiya — arXiv preprint"
published: 2026-12-10
captured: 2026-12-14
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on lens 3 (tool use) and lens 4 (deterministic guardrails, the core
  policy-simulation lens): a typed-plan representation plus a small
  decision-only verifier matches a much larger LLM-reviewer architecture's
  relevance while cutting reviewer calls ~9.5x and harmful actions ~19x
  across three benchmarks — a concrete, quantified alternative to
  "run a big model over every tool call."
---

# Typed Plans, Lightweight Judges: Rethinking Representation and Verification in Tool-Calling Agents

## Summary

Tool-calling agents that invoke external APIs are typically kept safe
either by running a large reviewer model over every proposed call, or by
structuring the planning problem with graphs and search — both expensive,
since a heavy model runs even when a small one would suffice, and both
unpredictable, since an LLM reviewer can hallucinate approvals or
rejections. The authors propose an architecture built on JEV, a
decision-only verifier that outputs label probabilities against a fixed
threshold rather than free-text judgment. A 4B-parameter planner writes a
typed intermediate plan representation with explicit data references,
return types, and a safe/danger tag; JEV screens the plan before
execution and re-screens after each step; a larger (27B) editor/judge
model is invoked only when JEV flags a problem. On the BFCL Non-Live
benchmark, the 4B planner is reported to roughly match a GPT-4o-plus-o3-mini
reviewer system on relevance while using about 9.5x fewer reviewer calls
and producing about 19x less harm, for a roughly 2.9x higher
help-to-harm ratio; similar results are reported on TaskBench and
τ²-bench. LoRA tuning is reported to raise relevance further, and the
typed representation is said to suffer less damage from the reviewer than
a graph-based plan representation does.

## Why it matters

A concrete, measured pattern for cutting the cost and unpredictability of
agent tool-call verification: route most decisions through a small,
deterministic-style (thresholded) verifier and reserve the expensive judge
model for flagged cases, with a plan representation (typed, explicit
references) chosen specifically to make that cheap verification reliable
— directly applicable to any tool-using agent pipeline that currently
pays for a large reviewer on every call (lenses 3 and 4).

## Verification notes

Claims traced to the arXiv abstract page (arXiv:2612.17231, v1 submitted
10 December 2026; primary category cs.AI, cross-listed cs.CV, cs.MA). The
page's full abstract exceeds this tool's quoting limits, so the summary
above is a close paraphrase; the quantified figures (9.5x, 19x, 2.9x) are
as stated by the authors. No independent corroboration was available or
attempted beyond the source text; this is the paper's own first-reported
benchmark result. Verification: `partial`.

## Updates

None yet.

## Related entries

None yet.
