---
slug: 2026-wei-shared-errors-llm-peer-review
title: "Second Opinions or Echoes? Measuring Shared Errors Across LLM Peer Review Stages"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.05742
canonical_ids: ["arxiv:2612.05742"]
publisher_or_author: "Yuxiang Wei, Sherry Ruan, Liwei Jiang, Qizhen Lan, Jonas Mueller"
published: 2026-12-03
captured: 2026-12-08
relevance:
  ai_engineering: high
  social_science: n/a
verification: partial
rationale: >-
  A large, quantified empirical test of LLM-panel-as-judge validity against
  real human review outcomes (1,404 ML-conference submissions, four review
  stages) — squarely lens 4's "LLM-as-judge validity" concern, with a
  concrete negative result (correlated panel errors persist through every
  stage) and six tested remedies that all failed to fix it.
---

# Second Opinions or Echoes? Measuring Shared Errors Across LLM Peer Review Stages

## Summary

The authors test whether panels of up to eight LLM reviewers, drawn from
different model families, catch the same weaknesses independent human
reviewers catch, and whether they correct each other across review stages
the way human panels do. Using 1,404 submissions to six machine-learning
conferences (2021-2025) with recorded human judgments, they compare LLM
panels against humans across four stages: independent review, rebuttal,
discussion, and area-chair decision. Individual LLMs agree with human
reviewers about as well as humans agree with each other (Kimi K3 performs
best among models tested), but the eight LLMs pooled together score papers
about as accurately as only 2.4-3.0 human reviewers would — even pooled,
they miss 33-47% of the weaknesses human reviewers raise, and their scoring
errors are two to four times more correlated with each other than human
reviewers' errors are. These shared errors persist through rebuttal,
discussion, and area-chair stages rather than being corrected out. The
authors tested six remedies and found none restored independent judgment
while still improving panel scoring. They conclude LLMs are useful for
surfacing concerns but that full-cycle LLM panel review should not be used
to score papers without a human in the loop, and release review traces,
code, and human annotations of missed weaknesses.

## Why it matters

A rare, well-powered (1,404-submission) empirical benchmark of LLM-judge
panels against real human review outcomes across an entire multi-stage
review process, not just a single judging pass — directly actionable for
anyone building or evaluating LLM-as-judge pipelines (eval design, agentic
research-review tooling, or any multi-model "ensemble of judges" scheme):
pooling more LLM judges does not buy independence the way pooling more human
reviewers does, because their errors are correlated and that correlation
survives every correction mechanism tested. That is a concrete reason to
keep a human in the loop specifically where panel *independence* (not just
individual accuracy) matters.

## Verification notes

Claims traced to the arXiv abstract page (fetched directly): sample size,
stage structure, the "2.4-3.0 human reviewers" accuracy-equivalent figure,
the 33-47% missed-weakness range, and the six-remedies result all appear in
the fetched text. The full paper and released artifacts (review traces, code,
human annotations) were not independently inspected, so verification is
`partial` rather than `verified`. No independent secondary coverage was found
(v2 revision dated 2026-12-05, no outside corroboration yet).

## Updates

None yet.

## Related entries

None yet.
