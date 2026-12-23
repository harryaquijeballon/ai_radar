---
slug: 2026-hu-exclusive-channel-allocation-agent-memory
title: "Where Should Agent Experience Live? Exclusive Channel Allocation for LLM Agent Co-Optimization"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.34481
canonical_ids: ["arxiv:2612.34481"]
publisher_or_author: "Shaohua Hu, Yaohui Jin, Hao He"
published: 2026-12-21
captured: 2026-12-23
relevance:
  social_science: n/a
  ai_engineering: medium
verification: partial
rationale: >-
  Medium on lens 2 (harness and context engineering): a concrete,
  quantified method for deciding whether a batch of agent experience
  should update model parameters or the external harness, with measured
  gains over the strongest baseline on two benchmarks.
---

# Where Should Agent Experience Live? Exclusive Channel Allocation for LLM Agent Co-Optimization

## Summary

LLM agents can store learned experience from their trajectories in two places: the model's own parameters, or an external harness (memory, retrieval indices, prompts). Existing co-optimization methods update both with a fixed, predetermined structure, without accounting for the fact that the same batch of experience can help one storage medium more than the other. The authors name this the "medium-allocation problem" and propose Exclusive Channel Allocation (ECA): at each step, it compares two candidate agents that each update a different storage medium using the same batch of trajectories, and assigns that batch to whichever update produced the better agent. On AutomationBench and AppWorld, ECA outperforms the strongest baseline by 4.5 and 3.1 points respectively.

## Why it matters

This gives harness designers a concrete decision rule instead of a fixed assumption: rather than always writing new agent experience to both the model and the external harness (or arbitrarily choosing one), ECA's comparative-assignment approach is a transferable pattern for any system accumulating agent experience over time — test which storage medium a given batch actually improves before committing the update there. The measured gains (4.5 and 3.1 points over the strongest baseline, on two different benchmark types) give a concrete sense of how much this matters relative to a fixed-allocation baseline.

## Verification notes

Claims traced to the arXiv abstract via direct fetch, including a verified "[Submitted on 21 Dec 2026]" line confirming the visibility date is within this run's 7-day eligibility window. The full paper (the exact comparison procedure and benchmark setups behind the 4.5/3.1-point figures) was not read; those figures are as stated in the abstract. No independent corroboration attempted.

## Updates

None yet.

## Related entries

None yet.
