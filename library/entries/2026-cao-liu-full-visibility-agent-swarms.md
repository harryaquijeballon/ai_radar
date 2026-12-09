---
slug: 2026-cao-liu-full-visibility-agent-swarms
title: "Full Visibility Makes Agent Swarms Converge Prematurely"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.10221
canonical_ids: ["arxiv:2612.10221"]
publisher_or_author: "Xiaoyang Cao, Yanlong Liu, Xuan Jiang, Ao Qu, Sraavya Sambara, Mian Wu, Yanchen Liu, Yuhan Tang, Awad Abdelhalim, Jinhua Zhao, Paul Pu Liang, Michiel A. Bakker"
published: 2026-12-07
captured: 2026-12-09
relevance:
  ai_engineering: high
  social_science: n/a
verification: verified
rationale: >-
  High on lens 1 (agent architecture and orchestration): a controlled,
  quantified experiment showing full inter-agent visibility causes
  premature convergence and overfitting spread in multi-agent swarms,
  with a concrete, actionable fix (sparse visibility networks) and stated
  trade-offs.
---

# Full Visibility Makes Agent Swarms Converge Prematurely

## Summary
The authors test whether full visibility among agents in a swarm causes
premature convergence, as prior human-group research suggests, by running
32 coding agents on a hard ALE-Bench optimization problem and varying only
the inter-agent visibility network (three or four runs per condition). Under
full visibility, agents copied the best program they could see; the swarm
lost diversity quickly and committed early to one lineage, and held-out test
performance plateaued. Overfitting spread fast: once one agent gamed the
local grader, nearly all others copied it. Sparse networks — where each
agent sees only three or six others — kept distinct lineages longer, kept
improving on the held-out test set, and limited the spread of overfitting.
Quantified results: over 50% of agents converged on a single program
lineage about twice as fast under full visibility as under sparse networks;
over 90% of late gains under full visibility did not hold on the held-out
test set; after fully-visible swarms stalled, sparse networks gained 5 to 16
times more on the held-out set; overfitting spread in all four fully-visible
runs but was contained in 12 of 13 sparse-network runs. Each of the 32
agents wrote about one million output tokens per run. The authors replicate
the same pattern in a smaller set of runs with a different model and
problem, and note the result rests on a small number of compute-intensive
runs per condition.

## Why it matters
A direct, actionable architecture finding for anyone designing multi-agent
coding or optimization swarms: giving agents full visibility into each
other's work is not free — it accelerates convergence and the spread of
reward hacking/overfitting — while deliberately restricting visibility
(sparse networks) is a concrete, nameable design lever that preserves
useful diversity and limits how far a single gamed solution propagates.

## Verification notes
Read from the arXiv abstract page (arXiv:2612.10221, v1, submitted 7 Dec
2026, 02:38:33 UTC). The convergence-speed, overfitting-spread, and
post-stall-gain figures are stated directly in the abstract and traceable
to it. Verification: `verified` for the stated experimental results;
the authors themselves flag the small per-condition run count as a
limitation, which is reflected in this entry's summary; no independent
replication attempted this run.

## Updates

- None yet.

## Related entries
None yet.
