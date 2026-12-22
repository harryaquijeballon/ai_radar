---
slug: 2026-wang-same-cap-twice-tokens-cost-matched-rankings
title: "Same Cap, Twice the Tokens: When Published Tables Can and Cannot Certify Cost-Matched Rankings"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.34992
canonical_ids: ["arxiv:2612.34992"]
publisher_or_author: "Chongyi Wang, Jiarui Zhu, Jianing Liang, Jiacheng Qv, Xiaoting Ye, Jianshan Yang, Yipeng Yu — arXiv preprint (cs.CL)"
published: 2026-12-21
captured: 2026-12-22
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on evaluation, validation and deterministic guardrails (lens 4):
  shows concretely that a published leaderboard row can name a winner
  while the same data proves it loses at equal mean token cost (a 32K-cap
  win flips to a 26-point loss at matched cost in one case), that 17 of 18
  published-table reversals replicate under common-prefix replay across
  three model families, and gives a cheap, reusable fix (two counts per
  length, ~6KB) to recover full cost-accuracy curves without needing
  reasoning text — a direct, quantified complement to today's benchmark-
  validity theme (Hamel Husain's entry) specifically for reasoning-model
  cost comparisons.
---

# Same Cap, Twice the Tokens: When Published Tables Can and Cannot Certify Cost-Matched Rankings

## Summary

Argues that a single published leaderboard row can simultaneously name a
winner and, on closer reading of the same table, prove that winner loses
once token cost is matched. Unverified beyond the fetched abstract: on
held-out math problems, a forced-answering Qwen3.5-4B checkpoint beats its
loss-masked counterpart by 8 points at a 32K token cap while using over
twice as many tokens; at matched cost, its best question-independent cap
mixture loses by 26 points instead. Because early finishes leave tokens
unused, reported mean lengths only bound accuracy at unreported caps —
under common-prefix replay, published tables certify 17 of 18 ranking
reversals across three model families the authors tested. For Phi-4,
however, the authors construct two samples that agree on every published
statistic yet produce opposite winners under randomized caps, showing
published statistics alone cannot always certify a ranking. They propose
that recording two counts per output length can recover full cost-accuracy
curves without storing reasoning text, at roughly 6KB of storage for
Qwen. The abstract's framing: "One leaderboard row can crown a winner and
prove it loses at equal mean token cost."

## Why it matters

A sharply specific, quantified instance of exactly the kind of benchmark-
table misreading this run's Hamel Husain entry warns about in general,
focused on reasoning-model cost-accuracy comparisons: gives anyone
reporting or consuming token-cost-vs-accuracy leaderboard rows a concrete
test (does the ranking survive cost-matching under replay?) and a cheap
reusable fix (two counts per length) for reporting results that remain
valid under different token caps (lens 4).

## Verification notes

Read via the fetched arXiv abstract page (WebFetch), not the full paper.
The Qwen3.5-4B figures, the 17/18 reversal-replication result, the Phi-4
counter-example, and the two-counts-per-length proposal are traced to the
fetched abstract text. Verification is `partial`: no independent
corroboration was attempted, and the full paper (the three model
families, the replay methodology) was not read.

## Updates

None yet.

## Related entries

- [2026-husain-saha-lies-damned-lies-ai-benchmarks](2026-husain-saha-lies-damned-lies-ai-benchmarks.md) — the general warning this paper's reasoning-model-specific finding instantiates concretely.
