---
slug: 2026-song-swan-speculative-tool-execution
title: "Speculate Wide, Answer Narrow: Lossless Speculative Tool Execution for Reasoning Agents"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.00940
canonical_ids: ["arxiv:2612.00940"]
publisher_or_author: "Zihe Song et al. — arXiv preprint"
published: 2026-12-01
captured: 2026-12-02
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  Squarely on lens 5 (observability, cost and latency): a named technique
  with a correctness guarantee and quantified latency-hiding gains over a
  prior method, on standard agent benchmarks.
---

# Speculate Wide, Answer Narrow: Lossless Speculative Tool Execution for Reasoning Agents

## Summary

Reasoning agents alternate between thinking and running tools, and each tool
call adds wait time. Speculative tool execution guesses likely tool calls in
advance and runs them during reasoning to hide this latency; existing methods
(e.g., SPORK) count a speculative guess as useful only if its arguments
exactly match the eventual call, which creates a trade-off: early guesses
leave more time to hide latency but more often have the wrong arguments,
while late, accurate guesses arrive too late to help. The authors observe
that a broader tool result can often answer a narrower call even when the
predicted arguments differ, and propose SWAN, which combines early probing,
budget-aware widening of the predicted query region, and pooling of results
across turns. SWAN serves calls through provable containment, so its outputs
match serial execution exactly and it does at least as well as exact-match
speculation by construction.

Evaluated on SWE-bench Verified, BIRD-Bigscale, and GAIA-Text-103 with
Qwen3-8B and Qwen3-4B: with the 8B model, SWAN hides 85.7%, 29.5%, and 67.2%
of serial tool time on the three benchmarks respectively, versus 55.2%,
10.8%, and 37.5% for SPORK. Across both model sizes, SWAN hides 1.5 to 3.4
times as much tool time as SPORK, and on SWE-bench Verified it achieves 70%
of the theoretically attainable end-to-end latency reduction.

## Why it matters

A directly applicable technique for anyone running tool-heavy reasoning
agents where tool-call latency dominates wall-clock time: because SWAN's
correctness guarantee means its outputs are provably identical to serial
execution, it can be adopted purely as a latency optimization without a
correctness trade-off, unlike optimizations that risk changing agent
behavior. The reported 1.5–3.4x improvement over a named prior method gives
a concrete benchmark for evaluating other speculative-execution approaches.

## Verification notes

Fetched the arXiv abstract page directly (v1, submitted 1 Dec 2026). The
summary traces to its stated method and quantified comparisons to SPORK; no
independent corroboration was attempted beyond the source text — first-
reported result. The correctness-containment claim is as stated by the
authors and not independently reproduced here.

## Updates

None yet.

## Related entries

None yet.
