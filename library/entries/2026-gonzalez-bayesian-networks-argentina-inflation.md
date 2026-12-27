---
slug: 2026-gonzalez-bayesian-networks-argentina-inflation
title: "Money, Deficits and Inflation in Argentina: Evidence from Bayesian Networks"
status: accepted
domains: [social_science]
source_type: academic
source_url: https://arxiv.org/abs/2612.32519
canonical_ids: ["arxiv:2612.32519"]
publisher_or_author: "Daniela Agostina Gonzalez, Rodrigo García Arancibia, Ricardo Luis Descalzi — arXiv working paper"
published: 2026-12-19
captured: 2026-12-27
relevance:
  social_science: high
  ai_engineering: n/a
verification: partial
rationale: >-
  Clears lens 5 (causal inference and empirical methods): applies Bayesian-network
  structure learning — an ML-assisted causal-discovery method — to a live
  monetary-vs-fiscal debate about Argentine inflation, without imposing a
  functional form or causal ordering a priori, and reaches a policy-actionable
  conclusion.
---

# Money, Deficits and Inflation in Argentina: Evidence from Bayesian Networks

## Summary

The authors test two competing theories of Argentine inflation — a monetary
view and a fiscal view in which deficits financed by money creation drive
prices — by representing each theory as a directed acyclic graph and
comparing it against causal structure learned directly from monthly
macroeconomic data spanning 2003–2024, using Bayesian-network structure
learning extended to handle serial dependence and lagged variables
(unverified: precise econometric specification of the extension).

The learned structure supports the fiscal-monetization view and finds a role
for real money balances operating through inflation expectations. The direct
money-to-inflation link is unstable across specifications, and external
(e.g., international) factors appear to follow domestic inflation rather
than drive it. Once lagged variables are included, inflation inertia is the
most robust feature of the data. The authors introduce a directional
arc-strength measure to assess how stable each learned causal link's
orientation is (unverified: exact construction of this measure).

## Why it matters

A concrete example of ML-assisted causal discovery (Bayesian network
structure learning) applied to a real, contested macro-policy question
rather than a synthetic benchmark — directly on lens 5 (causal inference and
empirical methods). The headline policy implication — that ending deficit
monetization is necessary but not sufficient for disinflation, since
anchoring expectations and breaking inertia also matter — is a usable
finding for applied macroeconomists and development-economics audiences
working on high-inflation emerging economies, and the method itself
(structure learning without a priori causal ordering, plus an arc-strength
robustness check) is a transferable empirical-methods pattern.

## Verification notes

Checked via the arXiv abstract page (arXiv:2612.32519, submitted 19 Dec
2026, v1). Title, authors, and the summarized claims above are traced to the
abstract text. The abstract does not state the assumptions required to
interpret the learned edges causally (e.g., causal sufficiency, absence of
unmeasured confounding), so that gap is flagged rather than assumed. The
full paper (methodology section, robustness checks) was not independently
read or corroborated — verification is partial. No secondary coverage found
to cross-check the headline claims.

## Updates

None yet.

## Related entries

None yet.
