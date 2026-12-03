---
slug: 2026-gandhi-code-slop-long-horizon-agents
title: "Evaluating Code Slop in Long-Horizon Coding Agents"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.01914
canonical_ids: ["arxiv:2612.01914"]
publisher_or_author: "Shubham Gandhi, Shyam Agarwal, Nachiket Kotalwar, Atharva Naik"
published: 2026-12-01
captured: 2026-12-03
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  High on lens 4 (evaluation) and lens 7 (AI-assisted software development):
  names and measures "code slop" — maintainability debt coding-agent
  evaluations typically ignore — and quantifies a monitor-triggered cleanup
  policy that cuts it at lower cost than periodic cleanup, a directly
  applicable control for anyone operating long-horizon coding agents.
---

# Evaluating Code Slop in Long-Horizon Coding Agents

## Summary

The paper defines "code slop" as unnecessary code volume, control-flow
complexity, and maintainability debt a coding agent introduces beyond task
requirements — debt that standard functional-correctness evaluations do not
capture, even though humans must review and maintain the resulting code.
Slop is operationalized via changes in three static-analysis metrics across
a trajectory.

The study covers 2,268 runs across 42 SWE-EVO tasks, three coding models,
three random seeds, and six cleanup policies. Reported findings:
- Functional utility (task success) stayed within a narrow 70–76% band
  across all cleanup conditions — cleanup policy did not meaningfully trade
  off against task success.
- Code-volume deltas ranged from −14.3 to −79.3 depending on the cleanup
  policy.
- A single final cleanup pass barely reduced slop.
- Periodic in-trajectory cleanup reduced slop but was costly and required a
  fixed, pre-set cadence.
- A monitor-triggered cleanup policy (cleanup invoked only when a monitor
  signal fires, rather than on a fixed schedule) produced the largest
  reduction across all three static-analysis metrics, at roughly 25% lower
  cost than the strongest periodic schedule.
- The reduction held across most individual runs rather than being driven by
  a few outliers.
- Gains were largest for weaker coding models; the strongest model already
  wrote comparatively compact code and changed little under any policy.

## Why it matters

Gives teams running long-horizon coding agents a concrete, quantified
alternative to fixed-cadence cleanup: trigger cleanup from a monitor signal
rather than a schedule, which the paper reports as both more effective and
cheaper. Also a usable methodological point for evaluation design generally
— that functional-correctness scores alone can mask growing maintainability
debt that a monitor-triggered policy can address without a measured hit to
task success.

## Verification notes

Fetched and read directly at the arXiv abstract page. Figures above are
traced to the source as stated; the underlying static-analysis metric
definitions and full experimental protocol were not independently
inspected beyond what the abstract/page states.

## Updates

None yet.

## Related entries

None yet.
