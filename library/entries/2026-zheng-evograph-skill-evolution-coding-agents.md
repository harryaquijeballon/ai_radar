---
slug: 2026-zheng-evograph-skill-evolution-coding-agents
title: "History-Aware and Scope-Constrained Skill Evolution for Coding Agents"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.28888
canonical_ids: ["arxiv:2612.28888"]
publisher_or_author: "Xuyang Zheng, Zhonghao Jiang, Zhongxin Liu, Tao Jiang, Jianfeng Chen, Shuiguang Deng — arXiv preprint (cs.SE); ICLR 2027"
published: 2026-12-17
captured: 2026-12-21
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  Names two concrete failure modes in self-evolving coding-agent skill
  memory (knowledge degeneration, cross-repository contamination) and a
  graph-based architecture that fixes both with measured gains — directly
  usable for lens 1/7 (agent architecture, AI-assisted development).
---

# History-Aware and Scope-Constrained Skill Evolution for Coding Agents

## Summary

The paper addresses how coding agents that accumulate reusable "skill"
knowledge from past tasks can degrade as repositories change. It identifies
two failure modes in existing self-evolution methods: knowledge
degeneration (repeated updates make knowledge redundant or too
task-specific because update history is ignored) and cross-repository
contamination (experience from one repository wrongly modifies knowledge
scoped to another). The authors propose EvoGraph, representing reusable
knowledge as skills tracked in an Evolution History Graph that stores past
skill versions and their revision/derivation/consolidation relations, with
each skill's repository scope constraining retrieval and updates. Key
claims (unverified beyond the fetched abstract): evaluated on SWE-bench
Verified and SWE-bench Pro across four models (Qwen3.6-27B, GPT-5 mini,
DeepSeek-V4-Flash, GPT-6-Luna), EvoGraph achieves average relative
resolution-rate improvements of 6.90%–14.04% over all baselines.

## Why it matters

Gives builders of self-improving coding agents a concrete architectural
fix — version-and-scope-aware skill graphs — for two specific, named
degradation modes, with cross-model quantified gains on standard
benchmarks; directly applicable to any agent system that persists and
reuses learned skills (lens 1, lens 7).

## Verification notes

Claims traced to the fetched arXiv abstract page (failure-mode definitions,
architecture, and the specific resolution-rate improvement range across
four models). Verification is `partial`: figures come directly from the
source text as fetched; no independent corroboration or full-text read was
attempted this run.

## Updates

None yet.

## Related entries

None yet.
