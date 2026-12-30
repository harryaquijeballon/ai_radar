---
slug: 2026-lore-kharlapenko-llm-auction-collusion
title: "Inference limits tacit collusion among language-model sellers in a uniform-price auction"
status: accepted
domains: [social_science]
source_type: academic
source_url: https://arxiv.org/abs/2612.44627
canonical_ids: ["arxiv:2612.44627"]
publisher_or_author: "Nunzio Lore, Dmitry Kharlapenko — arXiv preprint (cs.GT, cross-listed econ.GN)"
published: 2026-12-28
captured: 2026-12-30
relevance:
  social_science: high
  ai_engineering: low
verification: partial
rationale: >-
  High on competition, regulation and public policy (lens 4) and AI
  applied to social-science research (lens 6): the first study to let an
  LLM bidder set both price and quantity in a uniform-price auction, with
  quantified results on when hidden-rival inference limits tacit
  algorithmic collusion — directly usable evidence for how competition
  regulators should think about algorithmic/LLM pricing agents.
---

# Inference limits tacit collusion among language-model sellers in a uniform-price auction

## Summary

Tests four frontier LLMs as sellers and as monitors in a repeated
uniform-price auction with assigned costs, where each seller submits a
full price-quantity supply schedule (prior work let models choose only a
single number — a markup or slope). Across nine experimental stages
grouped into three subgroups — intent to collude, strategic
sophistication, and monitor quality — conduct is scored from 0 (linear
supply-function equilibrium) to 1 (Cournot outcome) (unverified beyond the
fetched abstract, not independently corroborated).

Key findings: in duopolies, all four models withhold supply when
instructed to maximize own profit (scores 0.34–0.89); with three sellers
three of four models bid the competitive equilibrium, and with five
sellers all four do. Models reach an assigned joint-profit target from the
first period and best-respond to rivals they can observe — but when two
*unobserved* rivals each withhold 30% of supply, no model follows them,
each earning only 47–64% of its best-reply profit. A private communication
channel among three sellers raises collusive positioning sharply (by
0.55–0.95). As monitors, the models rarely sanction competitive behavior,
and when sanctioning do not reliably target the seller actually
responsible. The authors conclude that the *inference* of hidden rival
conduct — not an inherent collusive disposition — is what limits tacit
collusion in these markets.

## Why it matters

Gives competition economists and regulators a concrete, quantified answer
to "can LLM pricing agents tacitly collude without communicating," and
where the limiting mechanism actually sits (detection of hidden
withholding, not model restraint) — directly usable in arguing or
evaluating algorithmic-collusion policy questions (lens 4). Also a
methodologically careful example of LLMs as simulated strategic economic
agents, with a concrete and evaluable experimental design (lens 6).

## Verification notes

Read via the fetched arXiv abstract page (WebFetch), not the full paper.
The experimental design, scoring scale, and quantified results (score
ranges, 47–64% best-reply profit under hidden withholding, 0.55–0.95
positioning shift under communication) are traced to the fetched
abstract/summary text. Verification is `partial`: no independent
corroboration was attempted and the full paper was not read.

## Updates

None yet.

## Related entries

None yet.
