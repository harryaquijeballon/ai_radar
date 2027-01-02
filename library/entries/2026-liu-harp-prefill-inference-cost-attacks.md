---
slug: 2026-liu-harp-prefill-inference-cost-attacks
title: "Prefill-Only Inference-Cost Attacks and Defenses in Reasoning RAG via Conflict-Induced Hesitation"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.50090
canonical_ids: ["arxiv:2612.50090"]
publisher_or_author: "Chengliang Liu, Liang-Bo Ning, Wenqi Fan, Qing Li"
published: 2026-12-31
captured: 2027-01-02
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  Lens 6 (reproducibility, security and governance) and lens 8 (reliable
  research and policy products — RAG done rigorously): both a concrete,
  quantified attack (HARP) and a concrete, fast defense (CIH-Shield,
  screening in 95ms) against inference-cost attacks on reasoning-RAG
  systems — directly usable by any team running retrieval-augmented
  reasoning models exposed to untrusted documents.
---

# Prefill-Only Inference-Cost Attacks and Defenses in Reasoning RAG via Conflict-Induced Hesitation

## Summary

The paper studies inference-cost attacks on reasoning language models using retrieval-augmented generation, where a single injected passage can make the model produce very long chains of thought. Existing attacks optimize such passages by decoding full responses, tying attack cost to output length. The authors test whether signs of extended reasoning can be read from prefill activations before decoding starts, finding two nearly orthogonal "Conflict-Induced Hesitation" directions via contrastive analysis on an open-weight proxy model; steering along them lengthens responses, and their prefill projections track output-length changes on five unseen frontier models without length supervision. They propose HARP, an attack using this prefill signal as a surrogate reward, speeding reward scoring 106.6x and full reinforcement learning 5.69x while matching a decoded-reward baseline, and CIH-Shield, a defense that screens retrieved contexts in 95ms and reduces excess output cost by 23–46% under overt attacks and 5.6–10.4% under covert RL-trained attacks. (Figures as stated in the paraphrased abstract; not independently re-derived from the full paper.)

## Why it matters

A concrete, deployable defense (CIH-Shield, ~95ms screening) against a realistic and costly attack class for reasoning-RAG systems — relevant to any research or policy product that retrieves and reasons over untrusted or lightly-trusted documents, where an attacker could otherwise inflate inference cost or degrade responsiveness via injected content; the attack side (HARP) also demonstrates the attack is cheap enough to train via RL, raising the defense's urgency.

## Verification notes

Fetched directly from arXiv; abstract and metadata confirmed (v1 submitted 31 Dec 2026, within the discovery window; primary category cs.CL, cross-listed cs.AI, cs.CR, cs.IR). Quantified figures (106.6x, 5.69x, 95ms, 23–46%, 5.6–10.4%) are as stated in the abstract; the "Conflict-Induced Hesitation" direction-finding methodology was not independently re-derived from the full paper, hence `partial` verification.

## Updates

None yet.

## Related entries

None yet.
