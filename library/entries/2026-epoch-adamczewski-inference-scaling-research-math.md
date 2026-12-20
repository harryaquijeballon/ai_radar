---
slug: 2026-epoch-adamczewski-inference-scaling-research-math
title: "Testing the limits of inference scaling for research mathematics"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://epoch.ai/publications/inference-scaling-research-mathematics
canonical_ids: ["epoch:inference-scaling-research-mathematics"]
publisher_or_author: "Tom Adamczewski — Epoch AI"
published: 2026-12-16
captured: 2026-12-20
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  A controlled, quantified test of how far inference-compute scaling (single
  long trajectories vs. 32-agent swarms) extends on a hard research-math
  benchmark, with a direct model-progress-vs-compute-scaling comparison —
  squarely lens 4 (evaluation design, capability measurement, antidote to
  vendor benchmarks).
---

# Testing the limits of inference scaling for research mathematics

## Summary

Epoch AI tested whether returns to inference compute plateau on hard
research-mathematics problems (68 Erdős problems in FrontierMath Erdős,
default budget $300/problem). With long single-agent trajectories and
32-agent swarms, the share of solved problems kept rising with the log of
the budget up to about $6,300–$9,600 per problem; independent (non-swarm)
attempts plateaued above roughly $1,500–$2,500 per problem. At 32× budget, a
GPT-6.2 Astra swarm solved 25% of problems versus 9% for GPT-6 Astra — but a
single $300 GPT-6.2 Astra attempt already solved 12%, more than GPT-6 Astra
managed even at $9,600/problem, despite GPT-6.2 Astra arriving only 75 days
later. The experiment spent about $4.5 million at API prices. Six problems
were solved for the first time, each verified in Lean.

## Why it matters

A rare, directly comparable test of two different ways to "buy" more
capability — inference-compute scaling (swarms/long trajectories) versus
waiting for the next model generation — on a genuinely hard, verifiable task
(research mathematics, Lean-checked). Directly useful for anyone deciding
whether to invest in agent-orchestration/compute scaling versus model
upgrades, and a transferable method (swarm vs. independent-attempt scaling
curves) for evaluation design more broadly (lens 4).

## Verification notes

Claims traced directly to the Epoch AI publication page as fetched (budget
figures, percentage-solved figures, cost, and the Lean-verification claim).
This is a primary analytical source; verification is `partial` because no
independent corroboration of Epoch's experimental setup or cost accounting
was attempted.

## Updates

None yet.

## Related entries

None yet.
