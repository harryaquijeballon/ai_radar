---
slug: 2026-bichler-llm-pricing-agents-collusion
title: "Would Firms Adopt LLM Pricing Agents? Algorithm-Choice Equilibria, Punishment Tests and Finite-Horizon Play"
status: accepted
domains: [social_science]
source_type: academic
source_url: https://arxiv.org/abs/2612.15329
canonical_ids: ["arxiv:2612.15329"]
publisher_or_author: "Martin Bichler, Philip Hierhager, Kassian Köck, Fabian Pieroth — arXiv preprint (cs.GT, cross-listed econ.GN)"
published: 2026-12-09
captured: 2026-12-11
relevance:
  social_science: high
  ai_engineering: low
verification: verified
rationale: >-
  A quantified algorithm-choice equilibrium analysis of whether firms would
  actually adopt LLM pricing agents in repeated Bertrand duopolies, with
  explicit equilibrium computation, punishment-response tests, and
  finite-horizon unraveling behavior — directly on lens 4 (competition
  economics of AI, algorithmic collusion) with a method (estimate a game over
  algorithm choices) other competition researchers could reuse. Low for
  ai_engineering: the LLM is a game-theoretic object of study, not an
  engineering pattern.
---

# Would Firms Adopt LLM Pricing Agents? Algorithm-Choice Equilibria, Punishment Tests and Finite-Horizon Play

## Summary

The paper studies whether firms would adopt large language model (LLM)
pricing agents ("GR", a Gemini-based agent reading period-by-period price
histories) in repeated Bertrand duopolies with homogeneous goods, via three
tests, across 460 main market runs of 300 periods (~283,000 scheduled LLM
decisions). **Adoption:** with only eight standard repricing algorithms
available, estimated equilibria have price elevation 0.35-0.39 (buyers keep
61-65% of surplus); once GR is available, mutual GR adoption is the unique
equilibrium, with elevation 0.88 (buyers' surplus share falls to 12%) — a
2,000-bootstrap 95% interval for the highest equilibrium elevation moves
from 0.38-0.55 to 0.81-1.00, and GR appears in some equilibrium's support in
every replicate (unique-mutual-adoption in 43% of replicates). GR earns 99%
of the exact-optimal per-period profit against one rule-based rival and 87%
against another, a replacement gain of $44.85/period (95% CI $43.13-$45.63)
over rule-based repricing. **Punishment:** against a one-period cut from
$2.00 to $1.95, a one-period matching response deters the cut only at
discount factor δ ≥ 0.9 (vs. δ ≥ 0.47-0.74 for grim-trigger reversion);
agents reading summarized rather than raw price histories do not respond,
and GR's self-play net effect of a forced cut is statistically
indistinguishable from zero (Δ = -0.001, 95% CI -0.012 to 0.004).
**Unraveling:** with known market rules and an announced end date, agents
first priced below $2.00 one or two periods before the end in 78 of 80 runs
across every tested horizon (2-300 periods); told the rival is the same
model, both agents held $2.00 through the final period in 57 of 60 runs —
a best reply only under near-certain-mirroring beliefs (the authors derive
a mirroring-belief threshold of q* ≈ 0.947-0.990).

A history-format effect (raw vs. summarized price history) was detected for
the Gemini-based agent (effect size 0.50, Holm-adjusted p = 0.002) but not
for a Haiku-based agent tested the same way.

## Why it matters

This is a direct, quantified entry in the "algorithmic collusion" literature
that economists and competition regulators increasingly need: it treats
LLM-pricing-agent adoption as an equilibrium outcome rather than an assumed
one, specifies the conditions (discount factor ≥0.9, raw vs. summarized price
history) under which tacit collusion is sustained or breaks down, and shows
model self-recognition changes end-game behavior in a way textbook backward
induction does not predict. That is directly usable in arguing or evaluating
AI-and-market-power policy questions (lens 4) and in modeling AI's effect on
competitive outcomes (lens 1).

## Verification notes

Claims traced to the full arXiv HTML text (arXiv:2612.15329v1, source
directly fetched beyond the abstract), including exact figures for
equilibrium elevation, bootstrap intervals, discount-factor thresholds, and
run counts; the numeric detail is internally consistent across the paper's
reported sections (e.g., the equilibrium-elevation figures match across the
summary and the self-play final-window breakdown). No external
(second-source) corroboration was attempted for a just-posted working
paper, but every load-bearing number above was traced directly to the
paper's own reported results rather than paraphrased secondhand.
Verification: `verified`.

## Updates

None yet.

## Related entries

None yet.
