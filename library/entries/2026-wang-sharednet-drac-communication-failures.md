---
slug: 2026-wang-sharednet-drac-communication-failures
title: "How Does Communication Fail in Distributed Runtime Agent Coordination?"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.43804
canonical_ids: ["arxiv:2612.43804"]
publisher_or_author: "Xisen Wang, Zijian Liu, Yaqi Zhao, Yu Chen, Yi Li, Yusen Zhang, Haonan Wang, Eugene Wu, Jindong Gu — arXiv preprint (cs.MA)"
published: 2026-12-27
captured: 2026-12-30
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on agent architecture/orchestration and observability (lenses 1,
  5): a formal failure taxonomy for decentralized, no-central-orchestrator
  multi-agent coordination, tested at scale (845 annotated team runs,
  2-32 agents) via a named open framework (SharedNet), with quantified
  harness-dependence and repairability findings a builder could use to
  reason about their own multi-agent system's failure modes.
---

# How Does Communication Fail in Distributed Runtime Agent Coordination?

## Summary

Studies communication failures in multi-agent systems that coordinate
through messages during execution with no central orchestrator — termed
"distributed runtime agent coordination" (DRAC): needed updates that are
never posted, arrive late, are misread, or are ignored. The authors
formalize a DRAC team model, build a failure taxonomy from it, and create
SharedNet, a modular DRAC framework for controlled experiments. Teams of
2 to 32 agents ran research and coding tasks, producing 845 annotated team
runs (about 5,700 agent sessions) (unverified beyond the fetched abstract,
not independently corroborated).

Key findings: which failure type dominates depends on the team harness
connecting the agents — under the reference harness, delivery failure is
most common, and the most severe failures occur when a run closes (when
few remain repairable). As teams scale up, failures involve more messages
and agents, but the *share* of messages involved in failures stays roughly
constant. Communication failures relate more to cost than to task
performance, and most are repairable later in the run — 78% in research
tasks and 87% in coding tasks.

## Why it matters

Gives builders of decentralized multi-agent systems a formal vocabulary
and a concrete, open testbed (SharedNet) for diagnosing where
coordination breaks down, plus an actionable prioritization signal: most
communication failures are repairable if caught before run-close, so
guarding the close transition matters disproportionately (lenses 1, 5).
The harness-dependence finding is a direct warning against generalizing
failure-mode conclusions across different agent frameworks.

## Verification notes

Read via the fetched arXiv abstract page (WebFetch), not the full paper.
The DRAC formalization, SharedNet framework, and quantified findings
(845 runs, 78%/87% repairability) are traced to the fetched
abstract/summary text. Verification is `partial`: no independent
corroboration was attempted and the full taxonomy/paper was not read.

## Updates

None yet.

## Related entries

None yet.
