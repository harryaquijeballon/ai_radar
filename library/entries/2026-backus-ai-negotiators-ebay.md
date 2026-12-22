---
slug: 2026-backus-ai-negotiators-ebay
title: "AI Negotiators on eBay: Market Data versus General Intelligence"
status: accepted
domains: [social_science, ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.31168
canonical_ids: ["arxiv:2612.31168"]
publisher_or_author: "Matt Backus, Dirk Bergemann, Soheil Ghili, Jianliang He, Xinyang Hu, Ralvi Isufaj, Nitzan Mekel-Bobrov, Alex Nus, Bruce Wen, Zhuoran Yang — arXiv preprint (econ.GN)"
published: 2026-12-18
captured: 2026-12-22
relevance:
  social_science: high
  ai_engineering: high
rationale: >-
  High on causal inference/empirical methods (lens 5) and growth/markets
  (lens 1): fine-tunes an LLM on millions of real eBay negotiations to
  build a market simulator, uses it to estimate otherwise-unobserved
  reservation prices, then benchmarks frontier LLMs and a small
  RL-trained model against real human traders — a usable method for
  estimating latent economic parameters from LLM-simulated markets.
  Cross-domain high on agent architecture (ai_engineering lens 1): a
  concrete, quantified result that a small (4B-parameter) RL-trained
  negotiator, given market-specific data, outperforms both frontier LLMs
  and humans on realized price — evidence against "bigger general model
  always wins" for a deployed negotiation task.
verification: partial
---

# AI Negotiators on eBay: Market Data versus General Intelligence

## Summary

The authors build AI negotiators for eBay's "Best Offer" platform and
compare them against human traders. They first fine-tune a language model
on millions of real buyer-seller negotiation transcripts to build a
simulated market that closely matches held-out real data. Inside this
simulation they estimate traders' unobserved reservation prices, substitute
frontier LLMs for human traders, and separately train a small
four-billion-parameter negotiator with reinforcement learning on the
simulated market. Key claims (unverified beyond the fetched abstract):
frontier LLMs outperform the human traders they face; the small RL-trained
model achieves better seller prices than both the frontier LLMs and human
sellers; its advantage comes from extracting higher prices (market
knowledge) rather than closing more deals; and it opens with firmer offers
and concedes later than human sellers typically do, a tactic real
negotiation data suggest pays off. The authors conclude that effective AI
negotiation is likely to become cheap and widespread, and that a market's
proprietary transaction data may earn durable returns that general model
intelligence alone does not erode.

## Why it matters

For economics: gives researchers a template for recovering latent
structural parameters (reservation prices) from LLM-simulated markets
calibrated on real transaction data — a method applicable beyond
negotiation to any market where true valuations are unobserved (lens 5).
For AI engineering: a concrete, quantified counter-example to "just use the
frontier model" — a small, cheaply-run, RL-trained model beats both humans
and frontier LLMs on the metric that matters (realized price) once given
market-specific fine-tuning data, directly relevant to anyone deciding
between a general frontier model and a smaller specialized one for a
deployed agentic task (lens 1).

## Verification notes

Read via the fetched arXiv abstract page (WebFetch), not the full paper.
The simulation-calibration method, the frontier-LLM-vs-human comparison,
the small model's price advantage, and its bargaining-tactic finding are
the authors' own reported results, traced to the fetched abstract text.
Verification is `partial`: no independent corroboration of the reported
comparisons was attempted, and the full paper (calibration diagnostics,
magnitude of the price advantage) was not read.

## Updates

None yet.

## Related entries

- [2025-korinek-ai-agents-economic-research](2025-korinek-ai-agents-economic-research.md) — AI agents used as a research instrument in economics, the methodological sibling to this paper's simulation-calibration approach.
