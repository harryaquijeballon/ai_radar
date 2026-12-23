---
slug: 2026-caton-schuler-vallier-stateless-ai-traders
title: "Stateless AI Traders in a Continuous Double Auction: A Study of Agentic Markets and Agentic Institutions"
status: accepted
domains: [social_science, ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.32070
canonical_ids: ["arxiv:2612.32070"]
publisher_or_author: "James Caton (Visual Knowledge), John Schuler (George Mason University), Kevin Vallier (University of Toledo)"
published: 2026-12-10
captured: 2026-12-23
relevance:
  social_science: high
  ai_engineering: medium
verification: partial
rationale: >-
  High on lens 6 (AI applied to social-science research): a quantified test
  harness comparing LLM-driven trading agents against zero-intelligence
  baselines in a continuous double auction, with concrete efficiency
  numbers across market shapes and institutional rules. Medium on
  ai_engineering lens 1/4: the harness itself (2,983 controlled experiments
  across agent types and market conditions) is a transferable evaluation
  pattern for agentic-market benchmarking, though the paper frames itself
  as a proof of concept rather than a validated method.
---

# Stateless AI Traders in a Continuous Double Auction: A Study of Agentic Markets and Agentic Institutions

## Summary

The authors build a test harness comparing AI trading agents against classic zero-intelligence (ZI) traders under identical continuous-double-auction market conditions, running 2,983 experiments across five agent types — four built on large language models and one on a decision model. Without a no-loss trading rule, allocative efficiency varied widely across agents, from roughly 8% to 92%; imposing standard market rules narrowed this range. In symmetric markets, the AI agents averaged within about six efficiency points of the ZI baseline, though three of the five agents remained notably less efficient. Agents also diverged from one another in asymmetric market shapes (lopsided and steep supply/demand). The paper opens with "Economists know little about how AI agents form prices" and frames the work explicitly as a proof of concept for studying agentic markets and agentic institutions, not a final answer on AI trading behavior.

## Why it matters

For lens 6 (AI applied to social-science research), this is a concrete, quantified answer to a question the library has flagged repeatedly: how do LLM-driven economic agents actually behave relative to known theoretical baselines (zero-intelligence traders), and does that behavior depend on market structure and institutional rules? The efficiency range (8%–92% without the no-loss rule, narrowing under standard rules) is a usable number for anyone modeling agentic markets or arguing about AI price-formation. For ai_engineering, the harness design — holding market conditions fixed across heterogeneous agents and institutional rule sets — is a transferable pattern for benchmarking multi-agent systems in economically structured environments, complementing other agent-evaluation-harness entries in this library.

## Verification notes

Claims traced to the arXiv abstract page (title, full author list, submission date, category tags, and the quantitative efficiency figures) via a direct fetch. The full paper (methodology detail behind the 2,983 experiments, the specific LLMs and decision model used, and the exact definition of "no-loss rule") was not read; the abstract's quantitative claims are taken as stated. No independent corroboration attempted — this is a working paper, not yet appearing in secondary coverage.

## Updates

None yet.

## Related entries

None yet.
