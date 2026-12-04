---
slug: 2026-hu-code-as-orchestration-system
title: "Code as Orchestration: Self-Evolving Multi-Agent Collaboration through Executable Scripts"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.03504
canonical_ids: ["arxiv:2612.03504"]
publisher_or_author: "Xuanwei Hu, Ziyin Qiu, Hanjun Wang, Rui Wang, Yiran Zhao, Jing Kong, Yanchen Deng, Bo An — arXiv preprint"
published: 2026-12-02
captured: 2026-12-04
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  High on lens 1 (agent architecture and orchestration): a self-evolving
  orchestration pattern — coordination written as an executable, diagnosable,
  regeneratable script rather than a fixed graph — with quantified
  benchmark gains over established baselines on the same base model.
---

# Code as Orchestration: Self-Evolving Multi-Agent Collaboration through Executable Scripts

## Summary

The paper proposes **COS (Code as Orchestration System)**: each task's
multi-agent coordination is written as an executable script specifying
agent calls, control flow, and information exchange, which a runtime executes
directly. When the evidence gathered doesn't support the candidate answer,
COS diagnoses the failure from execution traces and regenerates the
orchestration script rather than the agents themselves. A fact store carries
reviewed findings across rounds, and regeneration is scoped to the
orchestration strategy only.

COS was evaluated on four benchmarks spanning deep research and scientific
reasoning against ReAct, Frontier Agent, and DeepSeek Harness baselines,
holding the base model constant. Reported results: 89.65% on BrowseComp,
2.37 percentage points above the strongest baseline; 53.33% on
FrontierScience-Research, 21.67 points above the strongest baseline. (Results
for the other two benchmarks were not stated in the abstract.)

## Why it matters

A transferable pattern for multi-agent systems that fail intermittently
rather than lacking the underlying capability: treating the coordination
logic itself — not just agent prompts or weights — as the unit that gets
diagnosed and regenerated from execution traces. The reported FrontierScience-
Research gain (+21.67 points) is a large enough margin to be worth testing
against other orchestration baselines directly.

## Verification notes

Fetched the arXiv abstract page directly — the primary source for this
preprint. The summary traces to the abstract's stated method and the two
reported benchmark figures; no independent corroboration was attempted
(first-reported preprint, no external benchmark to check against). The
abstract does not report figures for two of the four evaluated benchmarks.

## Updates

None yet.

## Related entries

None yet.
