---
slug: 2026-liu-cancellation-not-reclamation-sandbox-accounting
title: "Cancellation Is Not Reclamation: Cleanup Ownership and Resource Accounting in Software-Agent Evaluation"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.04803
canonical_ids: ["arxiv:2612.04803"]
publisher_or_author: "You Liu, Quanchao Lu — Workshop on Agentic Software Engineering (AgenticSE), AAAI 2027"
published: 2026-12-03
captured: 2026-12-08
relevance:
  ai_engineering: high
  social_science: n/a
verification: partial
rationale: >-
  A controlled sandbox study showing that a cancelled container-creation
  request can leave a container running indefinitely beyond its nominal
  lifetime — a concrete, checkable failure mode in agent-evaluation
  infrastructure directly on lens 4/5 (evaluation validity, resource
  accounting), with a stated six-field checklist a builder could apply.
---

# Cancellation Is Not Reclamation: Cleanup Ownership and Resource Accounting in Software-Agent Evaluation

## Summary

The authors examine what software-agent evaluation environments need to get
right: preserving task state correctly, releasing resources after
interruption, and reporting interpretable costs. They compare 15 execution
components and eight measurement cases using operation-level contract
records linking observed events and resource boundaries to engineering
decisions. In a controlled study on OpenSandbox (Docker-based), normal
destroy operations and known-ID cancellations behaved as expected — 12
such controls showed the container gone at the first post-return check. But
all six create-container requests that were cancelled *after* the backend had
accepted them but *before* the container's ID was delivered back to the
caller left their containers running beyond 30 seconds, because no caller
ever received the ID needed to issue a destroy. Containers with a
finite configured lifetime were eventually reclaimed by expiry (measured at
about 600 seconds under the default setting); containers with a manual
(unbounded) lifetime were only removed when an administrator intervened
after observing them. The paper also notes that faster container acquisition
can trade off against reserved capacity, and that the speed of starting a
task run (rollout speedup) is not the same as speeding up a full evaluation
cycle. It proposes a six-field checklist linking these findings to
evaluation validity, task success measurement, lifecycle events, and
resource accounting.

## Why it matters

Identifies a specific, reproducible gap in agent-sandbox lifecycle
management — a cancel-before-ID-delivery race that silently leaks running
containers — that would otherwise inflate compute cost and could, in a
shared evaluation harness, quietly skew results for concurrently running
tasks. Directly useful for anyone building or auditing agent-evaluation
infrastructure: the six-field checklist is a concrete, applicable tool for
catching this class of bug before it corrupts a benchmark run's cost or
validity.

## Verification notes

Claims traced to the arXiv abstract page (fetched directly): the 15-component/
8-case comparison, the 12-control and 6-cancelled-create counts, and the
~600-second expiry figure all appear in the fetched text. The full paper
(the six-field checklist's exact fields, and the complete OpenSandbox study
protocol) was not read, so verification is `partial` rather than `verified`.
No independent corroboration was available (accepted at a forthcoming
workshop, no secondary coverage found).

## Updates

None yet.

## Related entries

[2026-sivaraman-readie-low-latency-sandboxes](2026-sivaraman-readie-low-latency-sandboxes.md) — related: agent-sandbox infrastructure, different concern (latency vs. lifecycle/cleanup correctness).
[2026-hardy-agent-evaluation-reliability](2026-hardy-agent-evaluation-reliability.md) — related: agent-evaluation reliability more broadly.
