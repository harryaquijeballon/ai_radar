---
slug: 2026-chen-sun-ehr-multiagent-policy-placement
title: "Policy Placement and Evidence Access in Multi-Agent EHR Workflows"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.17996
canonical_ids: ["arxiv:2612.17996"]
publisher_or_author: "Chen, Sun — arXiv preprint"
published: 2026-12-11
captured: 2026-12-15
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  High on lens 8 (reliable research and policy products — human-in-the-loop
  and validation patterns for data-analysis/record-handling agents): a
  concrete, quantified demonstration that which agent role receives shared
  evidence (not just adding a verifier) determines whether a multi-agent
  pipeline prevents duplicate clinical orders, with a stated cost trade-off
  for the alternative design.
---

# Policy Placement and Evidence Access in Multi-Agent EHR Workflows

## Summary

Studies a multi-agent pipeline for electronic health record (EHR) tasks —
chart reading, ordering, and review split across agents — varying which
agent receives the write policy and what information is passed to the
writer and verifier, using MedAgentBench with Claude Haiku 5.5 and Sonnet
5.5. Across all 165 traced runs that placed a duplicate medication order,
no agent had retrieved the patient's prior order. When the writer or
verifier was given the patient's medication order history, the Haiku
pipeline stopped all duplicate orders and placed all valid orders. A
verifier design that lacked the order list instead ran extra searches that
often failed to finish within the action limit, leaving about 12 of 30
valid orders unplaced per run and raising API cost roughly 13x over a
summary-handoff design without a verifier. On the full 150-task write
benchmark, adding final-answer review raised the pipeline's score from 81.7
to 91.3, approaching (but not reaching) the 95.3 scored by a single agent
with an auditor.

## Why it matters

Gives builders of multi-agent systems handling records or structured
decisions (not only clinical ones) a concrete, falsifiable lesson: adding a
verifier role does not by itself prevent errors like duplicate
actions — what matters is which agent is given the specific evidence (here,
order history) needed to catch the error, and a verifier denied that
evidence can both miss errors and multiply cost through failed search
attempts. The quantified cost and completion trade-offs give a usable basis
for deciding how to route evidence access when designing a checker/verifier
role in any agentic record-handling pipeline.

## Verification notes

arXiv abstract page fetched directly (2026-12-15); submission date (11 Dec
2026, v1) confirmed. Every claim in the Summary — the pipeline design, the
MedAgentBench/model setup, the 165-run duplicate-order finding, the
evidence-placement result, the verifier-without-evidence cost/completion
figures, and the 150-task score progression — traces directly to the
fetched abstract text. Full paper not read at capture. No independent
corroboration attempted beyond the abstract: these are the paper's own
reported experimental results, not external facts requiring corroboration.

## Updates

None yet.

## Related entries

None yet.
