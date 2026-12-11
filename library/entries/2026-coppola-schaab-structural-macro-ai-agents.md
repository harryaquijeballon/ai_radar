---
slug: 2026-coppola-schaab-structural-macro-ai-agents
title: "Structural Macroeconomics with AI Agents"
status: accepted
domains: [social_science, ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.14106
canonical_ids: ["arxiv:2612.14106"]
publisher_or_author: "Antonio Coppola, Andreas Schaab — arXiv preprint (econ.GN)"
published: 2026-12-08
captured: 2026-12-11
relevance:
  social_science: high
  ai_engineering: medium
verification: partial
rationale: >-
  Replaces the rational-expectations decision rule in a calibrated structural
  life-cycle model with a frontier LLM and shows it reproduces several
  consumption anomalies the rational benchmark misses, then uses the result
  for counterfactual policy evaluation — a concrete, evaluable instance of
  lens 6 (AI applied to social-science research) with a direct lens-1
  methodological payoff (structural macro estimation). Medium for
  ai_engineering as a simulation-harness pattern (lens 8) rather than a
  reliability/engineering contribution in itself.
---

# Structural Macroeconomics with AI Agents

## Summary

Antonio Coppola and Andreas Schaab propose estimating and simulating dynamic
structural economic models by replacing the standard rational-expectations
decision rule with a pre-trained large language model. Using a calibrated
two-asset life-cycle model of consumption and saving with unemployment risk,
they keep the economic environment and estimation targets fixed and
benchmark the LLM-agent solution against the rational-expectations solution.
Frontier language models match standard life-cycle and untargeted
cross-sectional moments, and reproduce several consumption patterns the
rational benchmark misses: a spending drop when unemployment benefits run
out, large spending responses to windfalls, sensitivity to anticipated
payments, income-source-dependent behavior, and pre-retirement withdrawals
from retirement accounts. The authors state that no parameters or prompts
were fit to the spending responses (unverified beyond the abstract's
framing). They use the model to evaluate counterfactual social-insurance
reforms, a setting where the rational model's poor empirical fit limits its
usefulness.

## Why it matters

For economists, this is a working method, not just a demo: a drop-in
decision-rule replacement inside an otherwise standard structural model,
benchmarked against the rational-expectations solution on the moments
economists already use to judge such models. It gives researchers a
concrete way to test whether behavioral deviations long documented in
micro data (e.g., excess sensitivity to anticipated income) can be captured
without hand-coding a new behavioral rule for each anomaly, and a template
for counterfactual policy analysis where the rational benchmark is known to
fit poorly. For AI-engineering readers, it is a instance of using an LLM as
a structured simulation component inside a larger deterministic numerical
pipeline (lens 8) — relevant to the policy-simulation interest, though the
paper does not address validation/reproducibility of the LLM component
itself.

## Verification notes

Claims traced to the arXiv abstract (source directly fetched). The abstract
is the authors' own characterization of their results; load-bearing
quantitative claims (e.g., magnitude of matched moments) are not given
precise figures in the abstract and were not independently corroborated —
verification is accordingly `partial`, with no claim marked unverified since
none beyond the abstract's own framing was summarized. Full-text claims
(e.g., model specification details) were not read beyond the abstract.

## Updates

None yet.

## Related entries

None yet.
