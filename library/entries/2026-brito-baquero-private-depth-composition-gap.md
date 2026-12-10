---
slug: 2026-brito-baquero-private-depth-composition-gap
title: "Encode Alone, Compose Together: Private Depth and the Composition Gap in Latent Multi-Agent Communication"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.13022
canonical_ids: ["arxiv:2612.13022"]
publisher_or_author: "Luís Brito, Carlos Baquero"
published: 2026-12-08
captured: 2026-12-10
relevance:
  ai_engineering: high
  social_science: n/a
verification: verified
rationale: >-
  High on lens 1 (agent architecture and orchestration): a quantified,
  layer-level answer to how much of an LLM's computation agents should run
  privately versus jointly before combining retrieved facts, with numbers
  attached to the resulting "composition gap."
---

# Encode Alone, Compose Together: Private Depth and the Composition Gap in Latent Multi-Agent Communication

## Summary
When worker agents encode documents separately and a reader combines them
later, the reader can retrieve every needed fact but still combine them
incorrectly — a "composition gap." Using Qwen3-4B with three worker agents,
the authors vary how many of 36 layers are computed privately before a
reader processes documents jointly. On 730 HotpotQA bridge questions,
computing the first 8 of 36 layers privately recovers 84% of the accuracy
lost under fully independent encoding; the penalty size depends on question
type (about 15 points on a 300-question bridge subset, about 5.25 points on
400 independent-lookup-comparison questions). On paired checkout/rounding
problems, after 12 private layers the reader recalls all required facts on
479 of 544 problems but still produces 31 wrong totals — reasoning over the
same stored memory corrects all 31. With all 36 layers private, 23 of 311
fully-recalled problems remain wrong even with an 8,192-token budget, and on
the bridge subset that budget still leaves fully independent caches 9.7
points behind joint reading.

## Why it matters
Gives multi-agent system designers a concrete lever — how many layers of
private computation to allow before composing agent outputs — rather than a
binary "private vs. shared" choice, and separates two distinct failure modes
(missing facts vs. correct recall but wrong combination), each needing a
different fix.

## Verification notes
Read from the arXiv abstract page (arXiv:2612.13022, v1, submitted 8 Dec
2026, 11:57 UTC; full verbatim abstract exceeds quoting limits, summarized
from the page). The quantified recovery and gap figures are stated in the
abstract and traceable to it. Verification: `verified` for the stated
results; single experimental setup (one model), no independent replication
attempted this run.

## Updates

- None yet.

## Related entries
None yet.
