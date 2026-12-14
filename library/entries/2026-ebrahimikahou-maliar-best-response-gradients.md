---
slug: 2026-ebrahimikahou-maliar-best-response-gradients
title: "Don't Differentiate Your Future Self: Deep Learning with Best-Response Gradients for a Markov Perfect Equilibrium"
status: accepted
domains: [social_science]
source_type: academic
source_url: https://arxiv.org/abs/2612.15847
canonical_ids: ["arxiv:2612.15847"]
publisher_or_author: "Mahdi Ebrahimi Kahou, Lilia Maliar — arXiv preprint"
published: 2026-12-09
captured: 2026-12-14
relevance:
  social_science: medium
  ai_engineering: n/a
verification: partial
rationale: >-
  Medium on lens 5 (causal inference and empirical methods, read broadly
  as "methods usable in applied work"): a deep-learning solution method
  that reportedly resolves a roughly 25-year-old numerical difficulty in
  solving dynamic games with time-inconsistent (quasi-geometric)
  discounting, validated by recovering closed-form solutions where known
  — a structural/computational-economics method contribution rather than
  a generative-AI application, hence medium rather than high.
---

# Don't Differentiate Your Future Self: Deep Learning with Best-Response Gradients for a Markov Perfect Equilibrium

## Summary

The authors study the optimal growth model with quasi-geometric
(time-inconsistent) discounting, framed as a dynamic game between a
household's current and future selves — a problem that has reportedly
resisted reliable numerical solution for about 25 years. They combine a
"best-response gradient" with the spectral bias of neural networks: the
equilibrium condition is a generalized Euler equation containing a term
for the future self's marginal propensity to invest, and when minimizing
the residual of this equation, the best-response gradient treats that
term as given, mirroring how the current self treats it in the actual
game. The method is reported to recover closed-form solutions in cases
where they exist. Ordinary and Chebyshev polynomial and spline
approximations are reported to produce oscillating (unstable) solutions,
whereas neural-network approximations do not, attributed to their
spectral bias. The authors report that the same approach works on a
second dynamic game, the "great fish war" model.

## Why it matters

A computational-economics method contribution: a specific, validated
numerical technique (best-response gradients exploiting neural-network
spectral bias) for solving a long-standing class of dynamic-game models
with time-inconsistent preferences — usable by applied/computational
economists working on structural models of self-control, present bias,
or other time-inconsistent-preference settings where standard
approximation methods are known to be numerically unstable (lens 5).

## Verification notes

Claims traced to the arXiv abstract page (arXiv:2612.15847, v1 submitted
9 December 2026; primary category econ.GN, cross-listed cs.GT, cs.LG).
The page's full abstract exceeds this tool's quoting limits, so the
summary above is a close paraphrase; no quantified accuracy figures (e.g.
error magnitudes versus the closed-form benchmark) were disclosed in the
fetched summary, only the qualitative "recovers closed-form solutions"
and "neural networks do not oscillate" claims, which is part of why
relevance is scored medium rather than high. No independent corroboration
was available or attempted beyond the source text. Verification:
`partial`.

## Updates

None yet.

## Related entries

None yet.
