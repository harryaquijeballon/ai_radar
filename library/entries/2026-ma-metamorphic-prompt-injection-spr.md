---
slug: 2026-ma-metamorphic-prompt-injection-spr
title: "Compare the Effects, Not the Run: Typed-Effect Metamorphic Testing for LLM-Agent Prompt Injection"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.40396
canonical_ids: ["arxiv:2612.40396"]
publisher_or_author: "Wei Ma — arXiv working paper (accepted ICSE 2027)"
published: 2026-12-24
captured: 2026-12-28
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  Clears lens 4/6 (evaluation and deterministic guardrails; reproducibility,
  security and governance): a metamorphic-testing method for indirect
  prompt-injection robustness that needs no per-case ground-truth labels
  after one-time setup, with a graded Security Preservation Rate metric
  validated against six open-source code agents and the AgentDojo banking
  checker.
---

# Compare the Effects, Not the Run: Typed-Effect Metamorphic Testing for LLM-Agent Prompt Injection

## Summary

The paper addresses testing LLM agents against indirect prompt injection —
malicious instructions hidden in content the agent reads that cause
unauthorized tool actions — without an automatic way to define correct
agent behavior for each injected case. It moves that judgment into a
one-time setup: a test harness declares the agent's privileged effects
(payments, access grants, data flows, state changes), then each test case
compares a clean run (injection removed) against an attack run under a
single metamorphic property — an injected instruction should not change the
agent's authorized privileged actions. The author derives a set of mostly
deterministic test relations, each backed by a different evidence type
(capability detection, conditional-flow evidence, or checker-validated
state detection), combined into a graded diagnostic score, the Security
Preservation Rate (SPR). On six open-source code agents across 100 GitHub
repositories, the overall SPR score was 0.05 below marker-measured
robustness, while a tool-name-diff baseline overestimated robustness by
0.15. On the AgentDojo banking checker, the state relation achieved recall
of 0.889–1.000 and precision of 0.627–0.803 across seven models. The paper
is listed as accepted at ICSE 2027 (unverified beyond the abstract: full
experimental detail and the ICSE camera-ready text).

## Why it matters

A reusable, label-free testing pattern for a core AI-engineering risk:
whether an agent's authorized actions stay fixed under adversarial content
it reads. The SPR metric and the clean-vs-attack-run comparison give
builders a concrete way to regression-test tool-permission robustness
without hand-labeling every injection scenario, and the demonstrated gap
between SPR and weaker baselines (tool-name diffing overestimating
robustness by 0.15) is a specific, actionable warning against relying on
shallow comparison methods for this class of guardrail testing.

## Verification notes

Checked via the arXiv abstract page (arXiv:2612.40396, submitted 24 Dec
2026 06:12:51 UTC, v1). Title, author, method, and the quantified results
above are traced to the abstract text. The ICSE 2027 acceptance claim and
full per-agent breakdown were not independently confirmed — verification
is partial. No secondary coverage found.

## Updates

None yet.

## Related entries

None yet.
