---
slug: 2026-li-watermark-partial-identification-coding-agents
title: "Which Repairs Would Have Failed? Partial Identification of Watermark Effects in Coding Agents"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.41014
canonical_ids: ["arxiv:2612.41014"]
publisher_or_author: "Xiaoyu Li et al."
published: 2026-12-24
captured: 2026-12-26
relevance:
  social_science: n/a
  ai_engineering: medium
verification: partial
rationale: >-
  Medium on lens 4 (evaluation and validation): a methodological
  contribution using bicausal optimal transport to bound how many
  "successful" coding-agent repairs are actually borderline (could have
  failed under minor variation), with a quantified result (22.45% of
  baseline success probability is borderline, falling to 1.48% under a
  5-point margin) on 612 paired review-policy runs over 34 SWE-bench
  Verified issues. Technically dense and narrow in direct applicability,
  but a usable caution for anyone citing coding-agent success rates as
  if they were stable.
---

# Which Repairs Would Have Failed? Partial Identification of Watermark Effects in Coding Agents

## Summary

The authors study whether a "watermark" — a file read inserted into a
coding agent's log — changes which successful repairs would have failed,
using a method (bicausal optimal transport) that pairs runs so both the
review policy and the joint distribution of test outcomes are preserved,
then computes sharp bounds on failure risk. The experiment covers 612
pairs of six-step review policies across 34 SWE-bench Verified issues,
with each pair's outcome table fixed under shared random draws. Histories
whose failure risk could fall on either side of the pair's mean account
for 22.45% of baseline success probability; requiring a five-percentage-point
margin on both sides reduces that share to 1.48%. Theoretically, under
squared loss, Bayes risk for prediction from both runs does not increase
with history length, while minimax regret for attribution from the
baseline run alone does not decrease.

## Why it matters

A methodological caution for anyone treating a coding agent's reported
success rate as a stable property of the agent rather than of the
specific run: a non-trivial share of "successes" sit close enough to the
failure boundary that a small perturbation (here, an inserted watermark
read) could have flipped the outcome. Relevant to lens 4's concern with
deterministic guardrails around stochastic agent behaviour — a reminder to
report sensitivity/margin alongside raw pass rates when evaluating coding
agents.

## Verification notes

Fetched directly from arxiv.org/abs/2612.41014 (allowlisted; 2026-12-26).
The method, sample size, and both headline percentages (22.45%, 1.48%)
are traced to the abstract text. The full paper's optimal-transport
derivation and the theoretical claims about Bayes risk/minimax regret were
not independently verified, so verification is marked `partial`.
Submission date (24 Dec 2026) confirmed on the same page, within the
7-day discovery cap.

## Updates

None yet.

## Related entries

None yet.
