---
slug: 2026-xiao-3dgameagentbench-requirement-persistence
title: "3DGameAgentBench: Evaluating Coding Agents under Changing Game Requirements"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.41291
canonical_ids: ["arxiv:2612.41291"]
publisher_or_author: "Yuanhang Xiao et al. (93 authors) — arXiv working paper"
published: 2026-12-24
captured: 2026-12-28
relevance:
  social_science: n/a
  ai_engineering: medium
verification: partial
rationale: >-
  On-lens for lens 4 (evaluation): a concrete method for testing whether a
  coding agent's earlier delivered requirements still hold after later
  changes, but demonstrated only on a narrow, game-specific benchmark — the
  authors themselves frame generalization beyond 3D browser games as a
  hypothesis, not a result, so medium rather than high.
---

# 3DGameAgentBench: Evaluating Coding Agents under Changing Game Requirements

## Summary

3DGameAgentBench evaluates coding agents that build playable 3D games in a
browser from natural-language requests, following 65 games through 529
user requests over multi-turn dialogue where users add, revise, or
withdraw requirements. For each saved build, the request history
determines which behaviors to test and what each test should expect; the
authors rank 25 agent configurations on delivered games and replay selected
tests across builds to see when failures first appear and whether requested
changes persist. Results: the top two agents swapped rankings once tests
for earlier, still-active requirements were added; of 1,525 builds tested
with both earlier and final-turn tests, 53 passed every final-turn test,
and 25 of those failed at least one earlier-requirement test; in a separate
study of 19 rule changes, 72 of 76 runs met a new rule when it took effect,
and all 72 kept meeting it at every later check through delivery
(unverified beyond the abstract: which specific agents/models were
evaluated).

## Why it matters

A concrete demonstration that measuring only final-turn correctness
hides regressions against earlier, still-valid requirements — rankings
change once persistence is tested, not just delivery. The history-driven
test-selection-and-replay method is a pattern builders of any multi-turn,
requirement-revising agent workflow could adapt, though the authors
themselves caution that generalization beyond this 3D-browser-game
benchmark is untested.

## Verification notes

Checked via the arXiv abstract page (arXiv:2612.41291, submitted 24 Dec
2026 17:24 UTC, v1). Title, author count, benchmark design, and the
quantified results above are traced to the abstract text. The specific
agent/model configurations evaluated were not named in the abstract and
were not independently identified — verification is partial. No secondary
coverage found.

## Updates

None yet.

## Related entries

None yet.
