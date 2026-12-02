---
slug: 2026-leal-budget-forcing-fails
title: 'When Budget Forcing Fails: Forced "Wait" Extensions Add Little Beyond the Token Cap and Run-to-Run Noise'
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.02436
canonical_ids: ["arxiv:2612.02436"]
publisher_or_author: "Luis Leal — arXiv preprint"
published: 2026-12-01
captured: 2026-12-02
relevance:
  social_science: n/a
  ai_engineering: medium
verification: verified
rationale: >-
  On lens 4 (evaluation and validation): a methodological debunking of a
  widely cited test-time-scaling result, demonstrating how small-sample
  reasoning-benchmark gains can be noise — a transferable caution for
  evaluating agentic techniques, though narrower than a reusable guardrail.
---

# When Budget Forcing Fails

## Summary

"Budget forcing" (from the s1 line of work) controls a reasoning model's
thinking in two ways: capping thinking at a token budget, and extending it
by suppressing the end-of-thinking marker and appending "Wait." The
original authors credited the forced extension with improving AIME 2024
accuracy for s1-32B. This paper argues most of that credited gain actually
comes from the token cap, not the forced extension, and that the forced
extension's effect is largely statistical noise. On 150 competition
problems with four runs, forced "Wait" extensions changed s1-32B accuracy by
only +0.67 points for 28% more thinking tokens — statistically consistent
with zero effect, with the paper's confidence interval excluding a gain of
the originally published size. Cutting thinking at 2,000 tokens cost about
10.8 points, so the scaling curve the original work reported mainly
reflects the token cap. Re-examining the original study's own files, the
headline gain traced to only 2 of 30 problems, and none of 42 forcing
comparisons was individually significant. Across six other reasoning models
tested at 8,192 tokens, the effect was small, positive, driven by only two
models, and changed sign depending on how capped traces were scored.
Identical greedy (deterministic) requests changed the grade of roughly 3–7%
of reasoning-model answers, and simulations suggest small studies can report
large gains purely by chance. Forced extension clearly failed for one small
distilled model, which looped until hitting the token cap; elsewhere it
mostly did little and added inference cost. The paper notes its own pipeline
did not reproduce the published s1-32B baseline exactly.

## Why it matters

A concrete, quantified caution for anyone evaluating or reporting gains from
test-time-compute tricks on reasoning or agentic benchmarks: small
competition-math-style benchmarks can show 3–7% grading noise on identical
inputs, so single-run, small-sample comparisons can produce headline effects
that do not replicate under repeated runs and proper statistical treatment.
Directly applicable as a checklist item before trusting a reported
scaling/technique gain: check run-to-run variance, not just a single
reported number.

## Verification notes

Fetched the arXiv abstract page directly (v1, submitted 1 Dec 2026). The
summary traces to its stated re-analysis and quantitative figures; no
independent corroboration was attempted beyond the source text — first-
reported result, except that the paper itself reports it could not exactly
reproduce the original s1-32B baseline, a limitation carried into the
summary above.

## Updates

None yet.

## Related entries

None yet.
