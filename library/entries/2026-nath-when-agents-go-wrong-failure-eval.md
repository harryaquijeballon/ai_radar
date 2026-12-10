---
slug: 2026-nath-when-agents-go-wrong-failure-eval
title: "When Do Agents Go Wrong: A Failure-Centric Evaluation of Agentic Systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.10794
canonical_ids: ["arxiv:2612.10794"]
publisher_or_author: "Sujoy Nath, Aswini Kumar, Archana Yadav, Akshay Nambi, Tanmoy Chakraborty"
published: 2026-12-07
captured: 2026-12-10
relevance:
  ai_engineering: high
  social_science: n/a
verification: verified
rationale: >-
  High on lens 4 (evaluation, validation and deterministic guardrails):
  three reference-free trajectory metrics that reveal execution-level
  failure modes success rates hide, validated against human judgment across
  multiple agent frameworks and benchmarks.
---

# When Do Agents Go Wrong: A Failure-Centric Evaluation of Agentic Systems

## Summary
Most agent benchmarks score only final-task success, which hides how agents
behave along the way — agents with similar success rates can fail very
differently. The authors introduce an execution-level failure taxonomy that
locates where breakdowns occur in an agent's decision pipeline without
needing task-specific ground truth, plus three reference-free trajectory
metrics: Tool Usage Entropy (tool-use diversity), Plan Distribution
Divergence (planning stability), and Reasoning-Action Correlation (alignment
between stated reasoning and taken actions). Experiments across several
agent frameworks on the GAIA benchmark, with further validation on
WebVoyager, show these metrics surface execution problems and error
propagation patterns that success rates alone miss, and a human evaluation
reports strong agreement with expert judgment.

## Why it matters
Gives builders three concrete, reference-free diagnostics to run against
agent traces without needing ground-truth labels — directly usable as a
standardized debugging/monitoring layer for agent systems where success
rate alone is known to mask reliability problems.

## Verification notes
Read from the arXiv abstract page (arXiv:2612.10794, v1, submitted 7 Dec
2026; full verbatim abstract exceeds quoting limits, paraphrased from the
page). The three named metrics, benchmarks used, and the human-agreement
claim are stated in the abstract and traceable to it. Verification:
`verified` for the stated results; no independent replication attempted
this run.

## Updates

- None yet.

## Related entries
None yet.
