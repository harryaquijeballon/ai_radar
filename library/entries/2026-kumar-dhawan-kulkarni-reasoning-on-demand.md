---
slug: 2026-kumar-dhawan-kulkarni-reasoning-on-demand
title: "Reasoning on Demand for Production Multi-Agent Assistants"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.06883
canonical_ids: ["arxiv:2612.06883"]
publisher_or_author: "Rohit Kumar, Eeshan Dhawan, Prateek Kulkarni"
published: 2026-12-04
captured: 2026-12-10
relevance:
  ai_engineering: high
  social_science: n/a
verification: verified
rationale: >-
  High on lens 1 (agent architecture and orchestration): a deployed
  production system comparing continuous reasoning, upfront planning, and a
  named hybrid (Reasoning on Demand), with quantified cost and latency
  numbers from 400 live, expert-scored queries.
---

# Reasoning on Demand for Production Multi-Agent Assistants

## Summary
Multi-agent assistants must repeatedly decide which agent acts next.
ReAct-style continuous reasoning asks an LLM at every step (flexible but
expensive); upfront planning decides once (cheap but inflexible to runtime
conditions). Studying a deployed programmatic-advertising assistant with
specialist agents for data retrieval, documentation answers, and live
campaign changes, the authors compare these two with Reasoning on Demand
(RoD): follow an upfront plan and invoke an LLM only when rules flag a
runtime anomaly or before a consequential hand-off. On 400 live queries
scored by domain experts, RoD matches upfront planning's cost and continuous
reasoning's quality, at about 40% lower cost and half ReAct's median
latency. The analysis finds static plans rarely fail outright during
execution — instead they overcomplete, taking actions the retrieved context
no longer supports. RoD prevents most such unjustified actions but can still
be fooled by semantically flawed plans that never trigger an anomaly rule.

## Why it matters
A production-validated, named middle ground between the two standard
multi-agent control strategies, with concrete cost/latency/quality numbers
from a live deployment — directly actionable for anyone building
cost-sensitive multi-agent systems who currently must choose between
expensive flexibility and cheap rigidity.

## Verification notes
Read from the arXiv abstract page (arXiv:2612.06883, v1, submitted 4 Dec
2026, 05:11 UTC; full verbatim abstract exceeds quoting limits, paraphrased
from the page). The cost/latency figures and the 400-query evaluation are
stated in the abstract and traceable to it. Verification: `verified` for the
stated results; proprietary production system, no independent replication
attempted this run.

## Updates

- None yet.

## Related entries
None yet.
