---
slug: 2026-zheng-swe-unship-benchmark
title: "SWE-Unship: When Passing Tests Should Fail"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.50871
canonical_ids: ["arxiv:2612.50871"]
publisher_or_author: "Leqi Zheng, Fang Niu, Yichen Gong, Siyu Lin, Gan Luo, Xiaomeng Hu, Jiajun Zhang, Yue Chen, Tong Zhang, Jiwei Tang, Songyuanyi Lu, Zeyu Zheng"
published: 2026-12-31
captured: 2027-01-02
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  Lens 4 (evaluation, validation and deterministic guardrails) and lens 7
  (AI-assisted software development): a 160-task, 11-language benchmark
  isolating feature-removal and joint removal-and-addition coding tasks,
  with quantified, cross-model, cross-harness results showing a consistent
  ordering (removal-only easier than joint tasks) and a concrete failure
  mode (passing the initial request but breaking other rounds) — directly
  usable for teams evaluating coding agents on maintenance work, not just
  feature addition.
---

# SWE-Unship: When Passing Tests Should Fail

## Summary

Software maintenance often means retiring a feature while keeping other capabilities that share its code, sometimes while adding a new feature in the same revision — a task shape standard coding-agent benchmarks rarely test. The authors introduce SWE-Unship, a benchmark of 160 tasks across 11 programming languages: 71 tasks require selectively removing a feature, and 89 require removing one feature while adding another in the same revision, with agents revising their own code across rounds (conversation history intact) and a task counting as successful only if every round passes. Testing 13 models under Claude Code with four attempts per task, Gemini 4 Neon scored highest overall (48.4% Pass@1, 61.3% Pass@4); on the 145 two-round tasks, removal-only tasks averaged 43.2% Pass@1 versus 29.7% for joint removal-and-addition tasks, with all 13 models showing the same ordering under both Claude Code and Codex. Even after passing the initial request, agents under Claude Code failed 21.4% of removal-only revisions and 27.3% of joint revisions in later rounds, and no Claude Code model completed any of the 15 longest tasks (6–24 rounds). (Figures as stated in the paraphrased abstract; not independently re-derived from the full paper.)

## Why it matters

Evidence that coding-agent benchmarks built around feature addition systematically overstate reliability on maintenance work: a builder evaluating agents for long-lived codebases should expect materially worse performance on removal and especially joint removal-and-addition tasks, and should specifically test multi-round durability (agents that pass an initial request still broke later rounds over a fifth to a quarter of the time).

## Verification notes

Fetched directly from arXiv; abstract and metadata confirmed (v1 submitted 31 Dec 2026, within the discovery window; primary category cs.SE, no cross-lists listed). Quantified figures (48.4%/61.3%, 43.2% vs 29.7%, 21.4%/27.3%) are as stated in the abstract; the full task corpus and harness configuration were not independently re-derived from the full paper, hence `partial` verification.

## Updates

None yet.

## Related entries

None yet.
