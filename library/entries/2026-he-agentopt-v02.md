---
slug: 2026-he-agentopt-v02
title: "AgentOpt v0.2 Technical Report: Cost-Efficient Multi-Objective Client-Side Optimization for LLM Agent Systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.17228
canonical_ids: ["arxiv:2612.17228"]
publisher_or_author: "Yueli He, Haotai Weng, Aavyan Kapoor, Eugene Wu, Nairen Cao, Qian Xie — arXiv preprint"
published: 2026-12-10
captured: 2026-12-14
relevance:
  social_science: n/a
  ai_engineering: medium
verification: partial
rationale: >-
  On-lens for lens 1 (orchestration cost/quality trade-offs): a
  framework-agnostic tool for searching which model to assign to each
  role in a multi-model agent workflow under a cost budget, with a
  quantified offline-replay evaluation (82-100% precision, 65-100% recall
  against the empirical Pareto frontier at 30% of exhaustive evaluation
  cost) — useful but a narrower tooling contribution than this profile's
  high bar.
---

# AgentOpt v0.2 Technical Report: Cost-Efficient Multi-Objective Client-Side Optimization for LLM Agent Systems

## Summary

Choosing which model to assign to each role in a multi-role LLM workflow
requires comparing complete role-to-model assignments on both task quality
and deployment cost; exhaustively evaluating every assignment becomes
expensive as the number of roles and candidate models grows. AgentOpt is a
framework-agnostic software package that tracks model usage, cost, and
latency while evaluating candidate assignments. Version 0.2 extends v0.1's
single-objective search with Pareto recommendations trading off quality
against deployment cost. Its core algorithm, Cost-Coupled Gittins
(CC-Gittins), exploits the link between evaluation cost and deployment
cost to decide which assignment to evaluate next, with an interactive
interface for developers to track the search and pick a configuration
within budget. A companion study tested CC-Gittins via offline replay on
eight benchmarks (two to five roles, up to 1,681 candidate assignments
each). At 30% of exhaustive evaluation cost, mean precision against the
empirical reference Pareto frontier ranged from 82% to 100%, and mean
recall ranged from 65% to 100%, averaged over 20 search seeds per
benchmark.

## Why it matters

A directly usable tool and algorithm for teams running multi-role,
multi-model agent workflows who need to pick a cost/quality-efficient
model assignment without exhaustively testing every combination — a
narrow but concrete contribution to agent-orchestration cost management
(lens 1).

## Verification notes

Claims traced to the arXiv abstract page (arXiv:2612.17228, v1 submitted
10 December 2026, 18:12:47 UTC; primary category cs.LG, cross-listed
cs.AI, cs.MA, cs.SE). The page's full abstract exceeds this tool's
quoting limits (verbatim quotes capped at 125 characters), so the summary
above is a close paraphrase; the quantified precision/recall figures are
as stated by the authors. No independent corroboration was available or
attempted beyond the source text; this is the paper's own first-reported
evaluation. Verification: `partial`.

## Updates

None yet.

## Related entries

None yet.
