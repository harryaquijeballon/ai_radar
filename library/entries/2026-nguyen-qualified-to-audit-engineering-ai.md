---
slug: 2026-nguyen-qualified-to-audit-engineering-ai
title: "Qualified to audit: A multi-aspect human-agent framework for trustworthy artificial intelligence in engineering systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.49412
canonical_ids: ["arxiv:2612.49412"]
publisher_or_author: "Phuc Truong Loc Nguyen, Truong Thanh Hung Nguyen, Nguyen Truong Toan To, Hung Cao"
published: 2026-12-30
captured: 2027-01-02
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  Lens 6 (reproducibility, security and governance): a concrete
  qualification-based auditing framework separating four roles
  (measurement, fault-search agent, challenger agent, human decision) with
  a quantified controlled experiment showing the framework's effect on
  accepted-finding accuracy, and an honest limitation (missed unconfirmed
  safety checks) — a transferable human-in-the-loop governance pattern
  beyond its engineering-inspection use case.
---

# Qualified to audit: A multi-aspect human–agent framework for trustworthy artificial intelligence in engineering systems

## Summary

Engineering organizations struggle to audit AI systems reliably after each change (e.g., updates to maintenance planning or infrastructure inspection): LLM-based agent findings are easy to accept without scrutiny, and the faults they miss stay hidden. The authors propose qualification-based auditing, modeled on non-destructive testing: an auditor earns authority by demonstrably detecting hidden faults. The framework evaluates six trust aspects (data, model, explanation, operation, oversight, agent conduct), where a strong result in one aspect cannot offset a weak one, and separates four roles — a measurement program, a fault-searching agent, a challenging agent, and a human engineer who makes the final decision — using detection probabilities (at their lower confidence limits) to determine when an agent may conclude autonomously and how much risk remains when a report finds nothing. In a controlled experiment with simulated endorsement, four LLMs audited 32 constructed cases (a milling line and a power grid, 72 hidden faults total) while two other models acted as engineers: when the framework's knowledge covered 54 of the faults, the share of findings accepted as real by simulated engineers rose from 68% (agent working alone) to 87%, with almost no wrong findings, though the second (challenging) agent's effect on wrong findings specifically was not demonstrated. The two stronger agents qualified as a pair for every fault group, but still missed half of the safety confirmations not covered by any rule — which the authors say a human engineer must always review. (Figures as stated in the paraphrased abstract; not independently re-derived from the full paper.)

## Why it matters

A transferable governance pattern for any institutional deployment of agentic auditing, not just engineering inspection: qualification-by-demonstrated-detection, role separation between a finder and a challenger agent, and an explicit, honestly-reported limit (rule-uncovered safety checks still need a human) give a concrete template for how much autonomy an audit agent should be given and where a human must stay in the loop.

## Verification notes

Fetched directly from arXiv; abstract and metadata confirmed (v1 submitted 30 Dec 2026, within the discovery window; primary category cs.AI, cross-listed cs.CY, cs.MA). The 68%→87% and fault-coverage figures are as stated in the abstract; the full six-aspect scoring methodology and confidence-limit calculations were not independently re-derived from the full paper, hence `partial` verification.

## Updates

None yet.

## Related entries

None yet.
