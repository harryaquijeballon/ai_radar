---
slug: 2026-liu-anatomy-agent-specific-bugs
title: "An Anatomy of Agent-Specific Bugs in LLM-Based Multi-Agent Systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.32710
canonical_ids: ["arxiv:2612.32710"]
publisher_or_author: "Daniel Liu, Krishna Upadhyay, A.B. Siddique, Umar Farooq"
published: 2026-12-20
captured: 2026-12-23
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on lens 5 (observability and debugging): a failure taxonomy built
  from 303 real, fixed, agent-specific bugs across six production
  frameworks, each paired with its merged repair — exactly the
  "transferable across frameworks" failure-taxonomy evidence the profile
  asks for, with a named, actionable finding (silent failure as the
  dominant manifestation).
---

# An Anatomy of Agent-Specific Bugs in LLM-Based Multi-Agent Systems

## Summary

The authors assembled a dataset of 303 fixed, agent-specific bugs from six widely used agentic frameworks, each paired with its merged repair, and classified every bug by root cause, lifecycle origin, and manifestation. Orchestration-control and data-logic faults form the largest root-cause group, with multi-agent coordination issues (faulty handoffs, lost shared context) forming a second major group. Most defects arise at the point where an agent turns its plan into tool calls and executes the workflow. Defects at the model-tool boundary tend to raise explicit errors, while defects in the output pipeline fail silently — the paper's stated headline finding is that "silent failure is the most common manifestation," making detection a central reliability challenge rather than correction. The labeled dataset is released publicly.

## Why it matters

This is a cross-framework empirical failure taxonomy rather than a single framework's postmortem, which is exactly what lens 5 asks for: evidence transferable across tooling choices. The practical takeaway for anyone building or debugging multi-agent systems is where to put observability budget — not primarily at the model-tool boundary (which already surfaces explicit errors) but at the output-pipeline stage, where failures are silent by default and therefore require deliberate instrumentation (e.g., validating tool-call outputs and shared-context state, not just catching exceptions) to even detect. The released, labeled bug dataset is a reusable resource for benchmarking agent-debugging or agent-repair tools against a real failure distribution rather than synthetic bugs.

## Verification notes

Claims traced to the arXiv abstract via direct fetch, including a verified "[Submitted on 20 Dec 2026]" line confirming the visibility date is within this run's 7-day eligibility window. The full paper (the six frameworks studied, the exact taxonomy categories, and the released dataset itself) was not read; the abstract's summary of root-cause distribution and the "silent failure is the most common manifestation" quote are taken as stated. No independent corroboration attempted.

## Updates

None yet.

## Related entries

None yet.
