---
slug: 2026-hong-pcrr-coding-agent-regression
title: "Patch-Conditioned Regression Recovery from Partial Success in Coding Agents"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.41320
canonical_ids: ["arxiv:2612.41320"]
publisher_or_author: "Lang Hong Nguyet Anh, Ho Viet Duc Luong — arXiv working paper"
published: 2026-12-24
captured: 2026-12-28
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  Clears lens 4/7 (evaluation; AI-assisted software development): a named
  benchmark and quantified failure analysis for an intermediate
  coding-agent failure mode (fixing the target bug while introducing a
  regression) that full-patch-correctness metrics miss entirely.
---

# Patch-Conditioned Regression Recovery from Partial Success in Coding Agents

## Summary

Coding agents are usually judged on whether they produce a fully correct
patch. This paper studies an intermediate "partial success" state: an
agent fixes the requested behavior but introduces a regression in
previously working functionality. The authors define Patch-Conditioned
Regression Recovery (PCRR) — the agent must fix the regression without
undoing the target fix — and build Repair-the-Repair, a benchmark of 67
behaviorally verified partial-success states across 43 SWE-bench issues,
drawn from naturally occurring coding-agent outputs and execution
trajectories. Across three model families and two recovery conditions,
complete recovery remains difficult: Recovery@1 ranges 11.9%–23.9%.
Failures are structured — models more often keep the target fix and leave
the regression unresolved than repair the regression at the cost of losing
the fix. Explicitly telling the model about both recovery obligations
consistently improves regression repair, though its effect on preserving
the target fix and on complete recovery depends on the model. 14 issues
have multiple verified PCRR states, and recovery outcomes often differ
across states for the same issue even restricted to applicable recovery
edits (unverified beyond the abstract: full per-model breakdown).

## Why it matters

A concrete evaluation gap the field's dominant metric (full-patch
correctness) doesn't see: an agent can look like it "almost succeeded" by
standard measures while having broken something else, and whether it can
recover depends on the intermediate state it created, not just the
original issue. The named benchmark (Repair-the-Repair) and metric
(Recovery@1) give builders a directly reusable way to test and report this
failure mode, and the finding that explicit framing of both obligations
improves outcomes is an actionable prompting/harness lesson.

## Verification notes

Checked via the arXiv abstract page (arXiv:2612.41320, submitted 24 Dec
2026 17:46:25 UTC, v1). Title, authors, benchmark construction, and the
quantified results above are traced to the abstract text. The per-model
and per-condition breakdowns were not independently confirmed —
verification is partial. No secondary coverage found.

## Updates

None yet.

## Related entries

None yet.
