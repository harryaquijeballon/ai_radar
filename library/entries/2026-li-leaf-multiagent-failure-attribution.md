---
slug: 2026-li-leaf-multiagent-failure-attribution
title: "Beyond Correctness: Learning from Evolving Analyses for Multi-Agent Failure Attribution"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.12514
canonical_ids: ["arxiv:2612.12514"]
publisher_or_author: "Hongan Li, Guoqing Xia, Lipeng Ma, Bin Liang, Sihang Jiang, Yanghua Xiao, Bo Xu"
published: 2026-12-08
captured: 2026-12-10
relevance:
  ai_engineering: high
  social_science: n/a
verification: verified
rationale: >-
  High on lens 5 (observability and debugging): a reusable experience-learning
  method for multi-agent failure attribution, quantified against two
  benchmarks and an experience-learning baseline, with an ablation isolating
  what drives the gain.
---

# Beyond Correctness: Learning from Evolving Analyses for Multi-Agent Failure Attribution

## Summary
In LLM multi-agent systems, one agent's mistake can propagate, making it hard
to identify which agent and which step caused a failure. Prior approaches
either have an LLM analyze the failure directly (missing execution context)
or run agentic investigation (needing failure-specific knowledge to select
and interpret evidence). The authors propose LEAF, which learns reusable
attribution guidance by comparing an investigation's initial analysis against
its reviewed analysis — even when the final attributed agent is unchanged —
and validates that derived experience against source cases before applying
it to new failures. Using two LLMs on the TraceElephant and Who&When
benchmarks, LEAF achieves the highest exact step-level and joint attribution
accuracy among compared methods, beating the experience-learning baseline by
1.54 to 7.27 percentage points on both metrics. An ablation shows comparing
initial-vs-reviewed analyses yields higher joint accuracy than learning from
reviewed analyses alone.

## Why it matters
A concrete, benchmarked technique for a problem every multi-agent system
operator faces: pinpointing which agent and step caused a failure. The
comparison-based experience-derivation mechanism (not just "learn from past
investigations" but "learn from how review changed the reasoning") is a
specific, transferable design choice for building failure-attribution tooling
around agent traces.

## Verification notes
Read from the arXiv abstract page (arXiv:2612.12514, v1, submitted 8 Dec
2026, 05:41:07 UTC). The method description and the 1.54-7.27 percentage
point gain figures are stated directly in the abstract and traceable to it.
Verification: `verified` for the stated results; no independent replication
attempted this run; single-paper claims not externally corroborated.

## Updates

- None yet.

## Related entries
None yet.
