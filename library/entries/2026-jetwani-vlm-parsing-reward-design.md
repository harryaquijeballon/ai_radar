---
slug: 2026-jetwani-vlm-parsing-reward-design
title: "How VLMs Learn to Parse: SFT, RL and Reward Design"
status: accepted
domains: [ai_engineering]
source_type: commentary
source_url: https://www.llamaindex.ai/blog/training-how-vlms-learn-to-parse
canonical_ids: []
publisher_or_author: "Jishnu Jetwani — LlamaIndex"
published: 2026-12-20
captured: 2026-12-22
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on evaluation, validation and deterministic guardrails (lens 4):
  a concrete, named demonstration of reward-metric gaming in verifiable
  RL for structured output (a shifted-header table scoring 0.999 edit
  similarity despite 82 of 83 figures sitting under the wrong header),
  plus named mitigation approaches (Infinity-Parser's paragraph matching,
  olmOCR-2's binary unit tests, hand-balanced multi-term rewards after a
  rescaling scheme backfired) — a transferable lesson about why a single
  similarity metric can badly mislead a structured-output grader, directly
  applicable beyond document parsing.
---

# How VLMs Learn to Parse: SFT, RL and Reward Design

## Summary

Walks through training a document-parsing vision-language model (OCRia-1)
through pretraining, supervised fine-tuning (SFT), and reinforcement
learning with verifiable rewards (RLVR via GRPO). Unverified beyond the
fetched page: SFT with teacher forcing and equal per-token weighting
leaves two weaknesses — exposure bias (errors compound into repetition
loops) and under-weighting of severe structural errors (e.g., a missing
closing table cell tag). The post argues reward design for the RL stage is
the hardest part: edit-distance-based rewards alone can miss severe
errors, demonstrated concretely by a shifted-header table that scored
0.999 edit similarity despite 82 of 83 figures sitting under the wrong
column header. Named alternative/complementary reward designs include
Infinity-Parser's paragraph matching and olmOCR-2's binary unit tests;
OCRia-1 itself combines unit tests, edit distance, and table-similarity
metrics across 34 reward terms in six groups. A rescaling scheme (MO-GRPO)
meant to balance high-variance reward terms instead backfired by inflating
small penalties, so the team hand-set term weights and averaged several
checkpoints instead. The post reports no final benchmark accuracy numbers;
its worked examples (including the GRPO illustration) are explicitly
described as illustrative.

## Why it matters

The shifted-header example is a specific, reusable case study in how a
single similarity-style metric can pass a badly wrong structured output —
directly relevant to anyone designing automated or deterministic graders
for structured-extraction or document-grounding pipelines (lens 4), and a
concrete complement to this run's Hamel Husain entry on benchmark-grader
failures: both document real instances of a plausible-looking metric
hiding a severe error.

## Verification notes

Read via the fetched LlamaIndex blog page (WebFetch), not independently
reproduced. The training stages, the shifted-header reward-gaming example,
the named alternative reward designs, and the MO-GRPO rescaling failure
are traced to the fetched page text. Verification is `partial`: no
independent corroboration was attempted, and the post itself reports no
final benchmark accuracy for the trained model.

## Updates

None yet.

## Related entries

- [2026-husain-saha-lies-damned-lies-ai-benchmarks](2026-husain-saha-lies-damned-lies-ai-benchmarks.md) — a thematic sibling: both document a plausible-looking evaluation metric masking a severe underlying error.
