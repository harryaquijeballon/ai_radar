---
slug: 2026-vattikonda-ata-agentic-economies-benchmark
title: "AτA: A Benchmark for Multi-Agent Interaction in Agentic Economies"
status: accepted
domains: [ai_engineering, social_science]
source_type: academic
source_url: https://arxiv.org/abs/2612.19026
canonical_ids: ["arxiv:2612.19026"]
publisher_or_author: "Vattikonda et al. — arXiv preprint"
published: 2026-12-11
captured: 2026-12-15
relevance:
  ai_engineering: high
  social_science: medium
verification: verified
rationale: >-
  High on ai_engineering lens 4 (evaluation design and validity): identifies
  a concrete blind spot in agent evaluation — single-user task-completion
  metrics miss two-sided market outcomes — and measures user/provider
  utility trade-offs directly under symmetric and asymmetric model
  pairings. Medium on social_science lens 6 (AI applied to social-science
  research): a market-design benchmark for agent-mediated economies rather
  than a result about real-world economic behavior.
---

# AτA: A Benchmark for Multi-Agent Interaction in Agentic Economies

## Summary

AτA is a benchmark for multi-agent interaction in "agentic economies," where
both users and providers act through autonomous agents in a market, aiming
to close the gap between single-user task-completion tests and outcomes
that matter in an actual two-sided marketplace. The authors measure user
and provider utility in two settings — symmetric (the same model
represents both sides) and asymmetric (different models represent each
side) — and examine how model choice, resource availability, and
coordination affect the Pareto trade-off between the two sides' outcomes.
The headline finding is that a high task-completion/booking rate does not
guarantee good outcomes for both sides: even strong models leave
substantial room to improve joint outcomes, a gap that task-completion-only
evaluation would not surface. The paper is 40 pages with code released on
GitHub.

## Why it matters

For ai_engineering: gives evaluators of agent-mediated transaction systems
(booking, negotiation, marketplace agents) a concrete argument and
measurement approach for testing two-sided outcomes rather than one-sided
task success — directly relevant to deciding whether an agent is "working"
in a market context, not just whether it completes its own task. For
social_science: offers a controlled testbed for studying how model
asymmetry between market sides shapes welfare distribution in
agent-mediated markets, a question with growing real-world relevance as
AI agents increasingly transact on users' behalf.

## Verification notes

arXiv abstract page fetched directly (2026-12-15); submission date (11 Dec
2026, v1) confirmed. Every claim in the Summary — the benchmark's purpose,
the symmetric/asymmetric design, the utility/Pareto-trade-off measurement,
and the headline finding about booking rate versus joint outcomes — traces
directly to the fetched abstract text. Full paper and code not read at
capture. No independent corroboration attempted beyond the abstract: this
is the paper's own reported benchmark design and finding, not an external
fact requiring corroboration.

## Updates

None yet.

## Related entries

None yet.
