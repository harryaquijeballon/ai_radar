---
slug: 2026-swazinna-llm-answer-instability
title: "Accuracy Is Stable, Answers Are Not: Characterizing and Harnessing LLM Answer (In)stability"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.39664
canonical_ids: ["arxiv:2612.39664"]
publisher_or_author: "Leon Swazinna, Elisabeth Kirsten, Bruno Demattos Nogueira, Asja Fischer, Muhammad Bilal Zafar — arXiv preprint (cs.CL)"
published: 2026-12-23
captured: 2026-12-25
relevance:
  social_science: n/a
  ai_engineering: high
rationale: >-
  High on evaluation/validation (lens 4): across six models, five
  benchmarks, and a temperature/top-p grid, shows aggregate accuracy stays
  flat while per-prompt answer instability rises sharply — and converts the
  finding into a usable selective self-consistency policy with a quantified
  compute saving.
verification: partial
---

# Accuracy Is Stable, Answers Are Not: Characterizing and Harnessing LLM Answer (In)stability

## Summary

The paper argues that a single aggregate accuracy score hides how LLMs
behave under non-greedy decoding, where an identical question under
identical settings can get different answers across samples. Across six
models, five benchmarks, and a grid of temperature and top-p values, the
authors report accuracy stays nearly flat for temperatures between 0 and 1,
while the share of prompts with inconsistent answers rises by about 48
percentage points on average. Instability is reported to concentrate on
lower-accuracy prompts, persist across temperatures, and be linked to early
divergence and consequential branching decisions during generation. The
authors show future instability can be predicted from pre-generation
features without ground-truth labels, and use this to build a selective
self-consistency policy that is reported to match the accuracy of existing
adaptive-sampling methods while reducing wall-clock time by about 27% on
average (unverified beyond the fetched abstract). Their stated conclusion:
answer instability should be treated as a distinct factor in benchmarking
and deployment, separate from accuracy.

## Why it matters

Gives AI-engineering readers a directly actionable evaluation and
cost-control lesson: aggregate accuracy can be stable even while individual
answers are not, so benchmarking and deployment decisions need a separate
instability metric — and the paper supplies a concrete, pre-generation
instability predictor plus a selective self-consistency policy with a
quantified ~27% compute saving a builder could adopt (lens 4).

## Verification notes

Read via the fetched arXiv abstract page (WebFetch), not the full paper.
The six-model/five-benchmark design, the ~48-point instability rise, and
the ~27% wall-clock saving are traced to the fetched abstract text.
Verification is `partial`: the pre-generation instability predictor's own
accuracy and the five benchmarks used were not independently checked
against the full paper.

## Updates

None yet.

## Related entries

None yet.
