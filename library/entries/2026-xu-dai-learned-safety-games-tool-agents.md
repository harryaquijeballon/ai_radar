---
slug: 2026-xu-dai-learned-safety-games-tool-agents
title: "Scalable Runtime Safety Enforcement for Tool-Using LLM Agents via Learned Safety Games"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.23339
canonical_ids: ["arxiv:2612.23339"]
publisher_or_author: "Ruiyang Xu, Shimeng Dai, Xinyu Qiu, Chuhong Xu, Bo Su, Ziyao Chen"
published: 2026-12-14
captured: 2026-12-17
relevance:
  ai_engineering: high
rationale: >-
  High on reproducibility, security and governance (lens 6): a scalable
  runtime defense against prompt-injection-driven tool misuse, framed as a
  learned two-player safety game to avoid the state-space explosion of exact
  model checking, with a large measured attack-success reduction
  (24.2% to 0.0%) and a stated per-decision inference cost — a concrete,
  deployable control rather than a conceptual proposal.
verification: verified
---

# Scalable Runtime Safety Enforcement for Tool-Using LLM Agents via Learned Safety Games

## Summary

Addresses runtime defense against prompt-injection attacks that manipulate tool-using LLM agents into harmful tool calls. Exact model checking for such defenses suffers from state-space explosion as the agent's action space grows. The authors frame tool-call enforcement as a two-player safety game and learn intervention strategies through self-play with policy/value-guided Monte Carlo tree search, producing a runtime "shield" that sits in front of the agent's tool calls.

Load-bearing findings: on AgentDojo with a live open-weight LLM agent, the shield reduced in-distribution attack success from 24.2% to 0.0%, with protection comparable to a probabilistic-monitoring baseline. Results were more stable across random seeds than a model-free reinforcement-learning alternative. Exact graph analysis became infeasible (exceeding a 60-second budget) beyond roughly six million reachable states, while the learned shield's inference took about 230 microseconds per decision (excluding training and other deployment overhead). The learned, specification-free safety policies generalized to unseen attack types, with a utility/protection trade-off that varies by domain.

## Why it matters

This is a concrete, measured runtime control against one of the most practically dangerous failure modes for agentic AI products — prompt-injection-driven tool misuse — with a real before/after attack-success number (24.2%→0.0%) rather than a theoretical bound. The stated 230µs per-decision cost is specific enough to reason about whether the control is affordable in a production tool-calling loop, and the scalability argument (learned shields avoid the state-space explosion that defeats exact model checking) is directly relevant to any team considering formal-methods-style defenses for agent tool use.

## Verification notes

Read via the arXiv abstract page (WebFetch), not the full paper. Figures (24.2%→0.0% attack success, ~6 million reachable states, ~230µs per decision) are the paper's own self-reported results, traced to the abstract text; no independent cross-check against an external AgentDojo leaderboard result was attempted this run. Submission date (14 December 2026) and categories (cs.CR primary, cross-listed cs.AI, cs.LG, cs.SE) confirmed from the arXiv page.

## Updates

None yet.

## Related entries

None yet.
