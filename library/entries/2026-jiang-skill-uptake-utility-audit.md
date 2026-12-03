---
slug: 2026-jiang-skill-uptake-utility-audit
title: "From Availability to Utility: Auditing Skill Uptake and Conversion in LLM Agents"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.01715
canonical_ids: ["arxiv:2612.01715"]
publisher_or_author: "Penghao Jiang, Jiayi Li, Jiaojiao Jiang, Yulei Sui, Xiao Cheng"
published: 2026-12-01
captured: 2026-12-03
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  High on lens 2 (harness and skill engineering): a controlled audit
  quantifying where agent "skills" actually get used (discovery and
  conversion bottlenecks, not just availability), with a measured
  intervention (an explicit instruction to read the skill) that closes much
  of the gap — directly actionable for anyone authoring or evaluating agent
  skills, including this project's own skill-based engine.
---

# From Availability to Utility: Auditing Skill Uptake and Conversion in LLM Agents

## Summary

The paper audits whether making a "skill" (a packaged resource/instruction
set) available to an LLM agent actually translates into the agent using it
and benefiting from it, as distinct from simply measuring whether
performance differs with the skill present. Method: a controlled no-skill
(NS) vs. with-skill (WS) comparison across 87 tasks and four model
families, using 348 paired NS/WS model-task outcomes drawn from 2,088
primary runs plus 1,044 diagnostic runs; it measures pass rate,
trajectory-level engagement with skill resources, failure mechanisms, and
execution cost, with control conditions isolating a hint alone, the skill
package alone, and an explicit instruction to read the skill.

Reported findings:
- Pass rate rose from 32.2% (NS) to 42.0% (WS) on average; 77.0% of paired
  outcomes were unchanged, with 57 failure-to-pass transitions against 23
  regressions.
- Gains varied substantially by model (3.4 to 21.8 percentage points); only
  Claude showed a statistically detectable model-specific improvement.
- Discovery is a bottleneck: only 44.5% of WS cells engaged with the
  provided resources at all, and only 43.4% read the SKILL.md file.
- Conversion is a further bottleneck: only 9.2% of WS cells executed or
  imported the provided code.
- An explicit instruction to read the skill added 18.4 percentage points
  over the skill package alone; neither a hint alone nor the package alone
  (without the instruction) produced a detectable gain on its own.
- Of 39 recoveries that followed skill-reading, 84.6% involved
  documentation-only engagement (not code execution).
- Post-read failures (including 12 regressions) were mostly semantic
  errors, incomplete artifacts, and output-contract violations, not
  infrastructure failures.

## Why it matters

A directly usable framework for anyone designing or evaluating agent
skills: availability is not utility — the paper's discovery/conversion
decomposition and the measured effect of an explicit "read this" instruction
give a concrete lever (and a bottleneck to instrument for) rather than a
vague recommendation to "write better skills." Directly relevant to this
project's own skill-based engine design, where skill discovery and actual
uptake (versus mere presence in a skills directory) is exactly the gap this
paper measures.

## Verification notes

Fetched and read directly at the arXiv abstract page. All figures above are
traced to the source as stated. The paper's own statistical caveat (only
Claude's gain was "statistically detectable" as model-specific) is
preserved rather than generalized to all models.

## Updates

None yet.

## Related entries

None yet.
