---
slug: 2026-qiu-all-gates-green-automated-checks
title: "All Gates Green: What Automated Checks Catch and Miss in an LLM Engine for Early-Stage Product Innovation"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.40769
canonical_ids: ["arxiv:2612.40769"]
publisher_or_author: "Yiwu Qiu — arXiv working paper"
published: 2026-12-24
captured: 2026-12-28
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  Clears lens 4 (evaluation, validation and deterministic guardrails — the
  core lens for the policy-simulation interest): a fault-injection study
  showing deterministic automated gates reliably catch missing/malformed
  items but almost entirely miss meaning-level errors, directly bearing on
  how much trust a builder should place in "all checks passed."
---

# All Gates Green: What Automated Checks Catch and Miss in an LLM Engine for Early-Stage Product Innovation

## Summary

The paper asks whether an LLM engine for early-stage product innovation can
be trusted when all of its automated checks pass, using production logs,
two finished reports, and deliberate fault injection. Across six runs, the
deployed gates returned results 765 times and sent work back 81 times,
mostly for missing or malformed items. Auditing two reports that had passed
every blocking gate, two LLM auditors flagged 59 claims and a second LLM
confirmed 46 as errors, 17 serious enough to change a reader's decision.
Fault injection found the deployed gates caught 629 of 691 form/existence
faults but only 3 of 2,862 meaning faults (wrong units, reversed
comparisons, real sources attached to the wrong claims); adding stricter
deterministic gates caught 43% of injected report faults but only 2 of the
46 real errors found by the LLM audit. The author also identifies three
specific weak gates (one checked against an allow-list containing the
report itself; one missed the incident it was designed to prevent; one
confirmed novelty searches ran without noticing many concerned a different
kind of robot), and reports each LLM auditor used under 1% of the tokens of
the run it audited (unverified beyond the abstract: the full per-gate
taxonomy and audit methodology).

## Why it matters

Direct, quantified evidence for the core claim the evaluation lens exists
to test: deterministic automated gates are good at catching form/existence
problems and almost blind to meaning-level errors, so "all gates green"
cannot be read as evidence a conclusion is correct. The author's concrete
recommendations — name each gate for what it actually compares, test gates
on known-bad inputs, never treat a passing gate as correctness evidence —
are directly actionable for anyone building guardrails around an agentic
research or policy-analysis pipeline, which is exactly this profile's
standing interest.

## Verification notes

Checked via the arXiv abstract page (arXiv:2612.40769, submitted 24 Dec
2026 11:02:47 UTC, v1). Title, author, and the quantified findings above
are traced to the abstract text. The specific gate implementations and the
full audit protocol were not independently confirmed — verification is
partial. No secondary coverage found.

## Updates

None yet.

## Related entries

None yet.
