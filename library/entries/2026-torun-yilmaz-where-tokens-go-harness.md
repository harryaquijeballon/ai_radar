---
slug: 2026-torun-yilmaz-where-tokens-go-harness
title: "Where the Tokens Go: Decision Models and Harness Optimizations in a Production Coding Agent"
status: provisional
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.11850
canonical_ids: ["arxiv:2612.11850"]
publisher_or_author: "Hakan Torun, Ali Yılmaz — arXiv preprint (cs.SE, cross-listed cs.AI)"
published: 2026-12-07
captured: 2026-12-11
relevance:
  social_science: n/a
  ai_engineering: high
verification: unverified
rationale: >-
  A measured, whole-session cost breakdown of a production coding agent
  (puq code / XON) across 504 real sessions, separating fixed harness
  optimizations from small-model routing decisions, with quantified
  session-level savings and an explicit warning that single-turn-task
  savings can vanish or reverse at the session level — directly usable
  harness-engineering evidence for lens 2 and lens 5.
---

# Where the Tokens Go: Decision Models and Harness Optimizations in a Production Coding Agent

## Summary

The authors measure how the harness around a coding agent drives token
cost, using puq code, a production terminal coding agent developed by XON,
analyzing 504 test-graded multi-turn sessions plus single-turn runs and
same-model comparisons against five other agents. They distinguish fixed
harness optimizations (cache layout, tool-output digests) from decisions
made by a small model (tool selection, effort level, model routing), and
find that each call's prompt grows with the previous output, with four
named classes of harness defects re-billing context already paid for. With
model, effort, and tests held constant, harness optimizations cut
twelve-turn session costs by 51% on Claude Opus 5.5 and 28% on Sonnet 5.5,
and lowering effort from high to medium saved 17-40%. The authors conclude
that cost levers must be measured on whole sessions, since gains visible on
single-turn tasks often vanished at the session level and some
token-saving changes raised total cost.

## Why it matters

The central, transferable finding — that harness-level cost levers must be
validated at the whole-session level because single-turn-task gains can
reverse — is a directly actionable warning for anyone optimizing a
production coding-agent harness this quarter (lens 2, lens 5), backed by a
substantial real-session sample (504) rather than a synthetic benchmark.

## Verification notes

Claims traced to the arXiv abstract page (source directly fetched); the
percentage savings are the authors' own measurements on their own
production system (puq code / XON) and were not independently replicated.
Verification: `partial`.

## Updates

None yet.

## Related entries

None yet.
