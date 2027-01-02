---
slug: 2026-saka-trustcontrast-over-refusal-benchmark
title: "TrustContrast: A Minimal-Contrast Benchmark for Over-Refusal and Trust Boundaries in Multi-Agent LLM Systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.50113
canonical_ids: ["arxiv:2612.50113"]
publisher_or_author: "Samed Saka"
published: 2026-12-31
captured: 2027-01-02
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  Lens 3 (tool use and MCP) and lens 6 (reproducibility, security and
  governance): a minimal-contrast benchmark (250 matched safe/attack pairs)
  isolating agentic over-refusal from genuine attack detection across
  model scale and reasoning style, with a quantified, counterintuitive
  finding (chain-of-thought increases attack escape) directly relevant to
  anyone tuning multi-agent runtime filters.
---

# TrustContrast: A Minimal-Contrast Benchmark for Over-Refusal and Trust Boundaries in Multi-Agent LLM Systems

## Summary

In multi-agent LLM systems, agents interact through peers, shared memory, MCP tools, and agent-to-agent endpoints; while internal-channel attacks draw most research attention, the author argues aggressive runtime filters can also wrongly block legitimate handoffs containing risky-sounding words ("agentic over-refusal"). The paper introduces TrustContrast, a benchmark of 250 matched pairs (500 examples): each pair has a safe example that should be allowed and a minimally edited attack version that should be blocked, matched in length and vocabulary across 10 security/trust categories, 8 enterprise domains, and 5 interaction topologies (iterative adversarial debiasing reduces a bag-of-words shortcut's accuracy from 51.0% to 21.6%; simple keyword filters score 0%). Evaluating open-weight models (Qwen2.5-3B/7B, Llama-3.1-8B) across 3,500 live audits, the paper reports: cross-family blind spots (e.g., Llama-3.1-8B over-refuses quoted-analysis handoffs yet handles reputation rug-pull attacks perfectly); a 3B→7B scaling tradeoff that sharply cuts over-refusal but nearly doubles attack escape; a "reasoning paradox" where chain-of-thought substantially increases attack escape across both model families; and a security-utility tradeoff where policy-falsification prompting greatly reduces attack escape but causes severe over-refusal. (Figures as stated in the paraphrased abstract; not independently re-derived from the full paper.)

## Why it matters

A directly usable evaluation tool and a set of counterintuitive warnings for teams tuning multi-agent runtime safety filters: bigger models and chain-of-thought reasoning are not free wins for security — both this paper's scaling tradeoff and "reasoning paradox" findings argue for testing over-refusal and attack-escape jointly, on matched pairs, rather than assuming safety improves monotonically with capability.

## Verification notes

Fetched directly from arXiv; abstract and metadata confirmed (v1 submitted 31 Dec 2026, within the discovery window; primary category cs.CR, cross-listed cs.LG, cs.MA). Quantified figures (51.0%→21.6%, 3,500 audits) are as stated in the abstract; the full per-model/per-category results were not independently re-derived from the full paper, hence `partial` verification.

## Updates

None yet.

## Related entries

None yet.
