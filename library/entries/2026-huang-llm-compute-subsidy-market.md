---
slug: 2026-huang-llm-compute-subsidy-market
title: "When Money Cannot Buy Compute: Model Design, Competition and Subsidies in the LLM Market"
status: accepted
domains: [social_science]
source_type: academic
source_url: https://arxiv.org/abs/2612.28958
canonical_ids: ["arxiv:2612.28958"]
publisher_or_author: "Difang Huang, Shuo Jiang, Boyao Wu, Xiaoyue Xu — arXiv preprint (econ.GN, cross-listed cs.AI)"
published: 2026-12-17
captured: 2026-12-19
relevance:
  social_science: high
  ai_engineering: low
verification: partial
rationale: >-
  A calibrated industrial-organization model of the LLM API market (244 API
  products) that gives a quantified, policy-usable answer to whether compute
  subsidies can offset compute export restrictions — squarely lens 4
  (competition/regulation economics of compute and foundation models) with a
  concrete, numeric conclusion a policy analyst could apply.
---

# When Money Cannot Buy Compute: Model Design, Competition and Subsidies in the LLM Market

## Summary

The paper models when a government subsidy for LLM training compute can
offset a government restriction on that compute. Developers choose model
size and training data under a compute cap, then compete on API prices;
independent hosts serve open-weight models at cost. The authors calibrate
and estimate the model on data from 244 API products. Key results: a
subsidy leaves a constrained developer's models unchanged until it covers
the gap between the price of additional compute and its value to that
developer, and market data (prices, model choices) cannot reveal the size of
that gap — developers that differ only in the gap behave identically.
Training efficiency acts like additional compute and improves outcomes at
every gap level. In the calibration, removing the sparse architectures
Chinese developers have documented would lower their spending share from
19.8% to 13.2% — about the same effect as halving their compute. A 50%
subsidy raises constrained developers' spending share to 41.6% if they
already buy compute at the margin, but has no effect if additional compute
costs twice its value to them. Doubling training efficiency raises the
share to at least 27.8% under either assumption. (unverified: the exact
calibration and estimation procedure beyond what the abstract/HTML
rendering states.)

## Why it matters

Gives a quantified, falsifiable answer to a live policy question —
"can a compute subsidy counteract an export restriction?" — rather than
qualitative debate: the answer depends on an unobservable gap that market
data cannot reveal, and training-efficiency gains (e.g., sparse
architectures) can do as much as doubling compute. Directly usable for
anyone assessing AI-compute export-control or subsidy policy (lens 4), and
relevant background for growth/productivity analysis of compute-constrained
AI development (lens 1).

## Verification notes

Claims traced to the arXiv abstract/HTML page content as fetched (research
question, methods, and the specific percentage figures). Verification is
`partial`: the headline quantified claims (19.8%→13.2%, 41.6%, 27.8%) come
directly from the fetched source text, but no independent corroboration of
the model's calibration or estimation was attempted — this is a single,
recent working paper (submitted 17 Dec 2026) with no independent replication
yet.

## Updates

None yet.

## Related entries

None yet.
