---
slug: 2026-zhang-xu-entering-the-index-benchmark-goodhart
title: "Entering the Index: Do AI Benchmark Scores Respond to a Leading Leaderboard?"
status: accepted
domains: [ai_engineering, social_science]
source_type: academic
source_url: https://arxiv.org/abs/2612.40417
canonical_ids: ["arxiv:2612.40417"]
publisher_or_author: "Yukun Zhang, Qiqi Xu"
published: 2026-12-24
captured: 2026-12-26
relevance:
  social_science: medium
  ai_engineering: high
verification: partial
rationale: >-
  High on lens 4 (evaluation, validation and deterministic guardrails): a
  quantified event-study design (ten benchmark-revisions on the Artificial
  Analysis Intelligence Index) finds models released after a benchmark
  joins the index score ~0.37 SD higher on it than otherwise-similar
  earlier models, with the effect confined to reasoning models and absent
  for un-rewarded benchmarks — a concrete Goodhart's-law warning for anyone
  citing post-inclusion leaderboard scores as capability evidence. Medium
  for social_science lens 5 (causal inference and empirical methods): the
  authors themselves flag that causal identification is unresolved, which
  is itself a useful methodological caution rather than a settled result.
---

# Entering the Index: Do AI Benchmark Scores Respond to a Leading Leaderboard?

## Summary

The authors reconstruct, day by day, the composition of the Artificial
Analysis Intelligence Index leaderboard and compare models released after
a given benchmark enters the index with those released before, relative to
benchmarks whose index status did not change, across ten benchmark
inclusions over 2025-26. Models of similar general capability released
after a benchmark's inclusion score about 0.37 standard deviations higher
on it (95% interval 0.28-0.47). The rise does not appear before inclusion,
holds within models and model families, and is confined to reasoning
models rather than reflecting re-scoring by the index operator. The effect
size is sensitive to the comparison group: against benchmarks no index
rewards it is small and insignificant; against benchmarks no developer
reports it is larger (~0.4) but rests on two frontier-mathematics
benchmarks near their scoring floor. The authors explicitly state that
whether index inclusion causes the improvement is not identified — new
benchmarks may simply improve quickly regardless of being indexed.

## Why it matters

A concrete, quantified instance of Goodhart's law in AI evaluation: once a
benchmark becomes a tracked leaderboard component, subsequent models'
scores on it rise in a pattern consistent with targeted optimization, not
general capability gain. For ai_engineering, this is directly actionable
guidance for anyone using leaderboard scores to select or justify a model:
discount post-inclusion gains on indexed benchmarks relative to
un-indexed ones. For social_science, the authors' own acknowledgment that
causal identification is unresolved is a useful methodological
illustration of how hard it is to separate "benchmark-chasing" from
organic improvement in observational AI-capability data — relevant to
researchers using benchmark trends as evidence in economic or policy
analysis.

## Verification notes

Fetched directly from arxiv.org/abs/2612.40417 (allowlisted; 2026-12-26).
The method, sample, effect-size estimate, and the authors' own causal
caveat are traced to the abstract text. The full paper's robustness checks
and benchmark list were not independently fetched, so verification is
marked `partial`. Submission date (24 Dec 2026) confirmed on the same
page, within the 7-day discovery cap.

## Updates

None yet.

## Related entries

None yet.
