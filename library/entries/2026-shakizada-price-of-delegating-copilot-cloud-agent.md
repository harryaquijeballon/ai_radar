---
slug: 2026-shakizada-price-of-delegating-copilot-cloud-agent
title: "\"Fix This, Please\": The Price of Delegating Tasks to the GitHub Copilot Cloud Agent"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.28460
canonical_ids: ["arxiv:2612.28460"]
publisher_or_author: "Yagut Shakizada, Jonan Richards, Gianmario Voria, Hao Li, Youmei Fan, Mohammed Sayagh, Mairieli Wessel, Yutaro Kashiwa — arXiv preprint (cs.SE)"
published: 2026-12-17
captured: 2026-12-21
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  A large-scale, measured account of how delegated coding-agent tasks
  actually play out in production (request types, costs, merge rates,
  follow-up dynamics) — directly usable for lens 7 (AI-assisted software
  development) in judging where to delegate and where cost/review overhead
  accumulates.
---

# "Fix This, Please": The Price of Delegating Tasks to the GitHub Copilot Cloud Agent

## Summary

The paper studies the GitHub Copilot cloud agent, where a developer assigns
an issue and gets back a pull request, with follow-up comments becoming the
next prompt when the result misses intent. Using AgentLogs (linking
prompts, execution traces, token usage, and PRs), the authors analyzed
363,624 agent tasks from 40,565 public repositories, classifying requests
and follow-ups with an LLM classifier validated on 384 manually labeled
prompts. Key claims (unverified beyond the fetched abstract): code
authoring (49.4%) and failure reporting (21.1%) initiate roughly 70% of
tasks; overall merge rate is 77% (code authoring 78%, delegation 79%,
inquiry 57%), versus 46% for agent fixes on the AIDev benchmark; code
authoring averages 17.4k output tokens versus 3.5k for review; follow-up
rounds generate 57% of a steered task's output tokens, with iterative
modification the most common follow-up type (41.4%); 48% of tasks trigger
another corrective round, yet most converge, and only 7% end with the
developer taking over.

## Why it matters

Gives teams adopting coding-cloud-agents a measured baseline for which
request types are cheap/likely to merge versus which accumulate follow-up
cost, and how often collaboration breaks down into a developer takeover —
directly usable for lens 7 (AI-assisted software development) delegation
decisions this quarter.

## Verification notes

Claims traced to the fetched arXiv abstract page (dataset scale, method,
and the specific request-type, merge-rate, cost, and follow-up figures).
Verification is `partial`: figures come directly from the source text as
fetched; no independent corroboration or full-text read was attempted this
run.

## Updates

None yet.

## Related entries

None yet.
