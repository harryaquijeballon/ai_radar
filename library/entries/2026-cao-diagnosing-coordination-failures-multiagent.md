---
slug: 2026-cao-diagnosing-coordination-failures-multiagent
title: "Diagnosing Coordination Failures in Multi-Agent LLM Systems: Plan Visibility, Revision Timing, and Task-Specific Remedies"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.06884
canonical_ids: ["arxiv:2612.06884"]
publisher_or_author: "Shun Cao"
published: 2026-12-04
captured: 2026-12-08
relevance:
  ai_engineering: high
  social_science: n/a
verification: partial
rationale: >-
  A large-scale (1,817 organizations of 14 agents), quantified test of how
  plan visibility and revision timing affect multi-agent coordination, with
  task-specific failure mechanisms and remedies — a stated-tradeoffs pattern
  lens 1 asks for, directly useful for anyone designing agent-orchestration
  information policies.
---

# Diagnosing Coordination Failures in Multi-Agent LLM Systems: Plan Visibility, Revision Timing, and Task-Specific Remedies

## Summary

The author studies how AI agents acting for different principals coordinate
when information visibility and revision timing change, across 1,817
organizations of 14 LLM agents (GPT-6 Luna and DeepSeek V4.1) on
threshold-provision, congestion, and renewable-commons coordination tasks.
With simultaneous revision, giving all agents full visibility into others'
plans *lowered* goal attainment below running agents in isolation — by 41
percentage points for GPT-6 Luna and 15 points for DeepSeek. Switching to
sequential (rather than simultaneous) revision raised attainment by over 97%
on the congestion and commons tasks. The failure mechanism differed by task:
in the congestion task, agents did not scale down their individual
corrections to account for how many other agents were revising concurrently,
causing aggregate overshoot that a shared team-total dashboard did not
prevent; in the threshold-provision task, visible nonparticipation by others
led GPT-6 Luna to withdraw further rather than compensate, an effect the
dashboard substantially reduced. The paper's central recommendation is that
coordination infrastructure (what information is shared, and when agents are
allowed to revise) should be matched to the specific failure mechanism a
task generates, rather than applying one visibility/timing policy uniformly.

## Why it matters

A concrete, quantified counterexample to the intuition that more visibility
between coordinating agents is always better: full plan visibility actively
hurt goal attainment under simultaneous revision, and the fix (sequential
revision, or a dashboard) only worked for some failure mechanisms and not
others. For anyone designing multi-agent orchestration systems, this is a
transferable design principle with evidence behind it — diagnose which
failure mechanism a coordination task produces before picking a visibility
or revision-timing policy, rather than defaulting to maximum transparency.

## Verification notes

Claims traced to the arXiv abstract page (fetched directly): sample sizes,
the two named models, the percentage-point and percentage effects, and the
two described failure mechanisms all appear in the fetched text. The full
paper was not read, so the complete experimental design and all reported
tasks/remedies are not independently confirmed beyond the abstract — hence
`partial` verification. No independent corroboration was available
(single-author preprint, no secondary coverage found).

## Updates

None yet.

## Related entries

None yet.
