---
slug: 2026-luyten-what-additional-agents-buy
title: "What Do Additional Agents Buy? A Controlled Comparison of Single- & Multi-Agent Systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.28759
canonical_ids: ["arxiv:2612.28759"]
publisher_or_author: "Max Ruiz Luyten, Rahul Duggal, Tomas Pfister, Mihaela van der Schaar, Jinsung Yoon — arXiv preprint (cs.AI)"
published: 2026-12-17
captured: 2026-12-19
relevance:
  ai_engineering: high
  social_science: n/a
verification: partial
rationale: >-
  A controlled, multi-model, multi-benchmark comparison of optimized
  single-agent vs. multi-agent systems with a clear, stated trade-off and an
  actionable recommendation — exactly lens 1's bar ("patterns with stated
  trade-offs and evidence").
---

# What Do Additional Agents Buy? A Controlled Comparison of Single- & Multi-Agent Systems

## Summary

The paper asks whether an optimized single-agent system (SAS) can match the
gains usually attributed to adding more agents (more test-time compute,
subtask division, separate context windows). The authors compare optimized
SAS against multi-agent systems (MAS) across reasoning, business
automation, document research, and software-engineering tasks, using
Claude Sonnet 4.6 and 5, Gemini 3.8 Flash, and Qwen3-235B, on benchmarks
including SWE-bench Lite, WideSearch, ADRS, and SkyDiscover; when an
optimizer is free to build either architecture it explores both but usually
returns a SAS. With the newest models (Sonnet 5, Gemini 3.8 Flash), SAS
match or beat every MAS tested, typically at up to 3x lower cost and up to
3x lower median latency, and given the same test-time compute no MAS
outperformed running the same workflow in a single context. Optimized SAS
also matched or beat human-designed published MAS (some reporting
state-of-the-art or expert-level results) on the four benchmarks. A MAS
only outperformed the best SAS on older or weaker backbones (Sonnet 4.6,
Qwen3-235B), where fresh subagent contexts helped counter early stopping or
accuracy plateaus on long trajectories. The authors conclude: optimize a
SAS first on modern backbones, and add agents only when a controlled
comparison shows they help. (unverified: full per-benchmark numeric tables
beyond the headline comparisons, available only in the full paper.)

## Why it matters

A direct, evidence-backed challenge to the default assumption that
multi-agent decomposition improves performance: for current frontier
backbones, a well-optimized single agent is often cheaper, faster, and at
least as capable, with multi-agent advantages concentrated in older/weaker
models compensating for context-length limits. Gives builders a concrete
decision rule — optimize the single-agent baseline first, add agents only
when a controlled comparison justifies it — directly usable when designing
or auditing an agent architecture (lens 1), with the policy-simulation
corollary that added agentic complexity should be justified by measured
gains, not assumed.

## Verification notes

Claims traced to the arXiv abstract/HTML page as fetched: the models,
benchmarks, cost/latency multipliers, and the backbone-dependent finding
all appear in the fetched source text. Verification is `partial`: traceable
to the abstract, but the full per-benchmark results tables were not
independently checked, and this is a single, very recent (17 Dec 2026)
working paper without independent replication yet.

## Updates

None yet.

## Related entries

None yet.
