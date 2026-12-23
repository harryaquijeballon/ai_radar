---
slug: 2026-chaurasia-rl-agents-frozen-llms
title: "Reinforcement Learning for AI Agents with Frozen LLMs"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.31743
canonical_ids: ["arxiv:2612.31743"]
publisher_or_author: "Pranshu Chaurasia, Bhupati Bhupen Singh Mohanta, Rohan Antony Viji, Praveen Kumar Gupta, Nilanjan Adhikari"
published: 2026-12-18
captured: 2026-12-23
relevance:
  social_science: n/a
  ai_engineering: medium
verification: partial
rationale: >-
  Medium on lens 2 (harness and context engineering): a survey/review of
  reinforcement-learning methods that improve agents by optimizing harness
  components (prompts, memory, retrieval, routing, tool policy) without
  touching model weights — useful framework-level context for closed-model
  or limited-resource settings, but a review rather than a single validated
  result.
---

# Reinforcement Learning for AI Agents with Frozen LLMs

## Summary

The paper reviews how reinforcement learning can improve LLM-based agents without fine-tuning the underlying model or requiring access to its weights — relevant when the agent runs on a closed-source API or in a resource-limited setting. It organizes the literature around optimizing the agent's external, harness-level components instead: prompts, memory, retrieval, routing, tool-selection policy, and orchestration logic. Three areas are covered: black-box methods that refine prompts and context, reward-driven adapters for retrieval-augmented generation, and reinforcement learning for coordination and credit assignment across multi-agent systems. The authors argue rising AI infrastructure costs (memory and storage) make these lower-cost, weight-free optimization methods comparatively more attractive.

## Why it matters

This is a useful organizing framework for anyone optimizing an agent built on a closed model API (where fine-tuning is unavailable or uneconomical): it names the harness-level surfaces — prompt structure, memory/retrieval policy, routing, orchestration — as the actual optimization target, and reinforcement learning as one way to tune them, rather than treating "improve the agent" as synonymous with "fine-tune the model." The cost argument (rising memory/storage costs favoring weight-free methods) is a concrete framing for deciding where to invest engineering effort as a harness matures.

## Verification notes

Claims traced to the arXiv abstract via direct fetch, including a verified "[Submitted on 18 Dec 2026]" line confirming the visibility date is within this run's 7-day eligibility window. As a review/survey paper, no single quantified result is claimed to be verified; the three-area organization and the cost argument are as stated in the abstract. The full paper was not read.

## Updates

None yet.

## Related entries

None yet.
