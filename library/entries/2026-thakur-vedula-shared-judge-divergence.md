---
slug: 2026-thakur-vedula-shared-judge-divergence
title: "Agreement Is Not Alignment: Measuring Shared Divergence in LLM Judge Panels"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.36354
canonical_ids: ["arxiv:2612.36354"]
publisher_or_author: "Thakur, Vedula"
published: 2026-12-23
captured: 2026-12-24
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  Lens 4 (evaluation, LLM-as-judge validity): introduces a new metric
  (Shared Judge Divergence Percentage) that separates judge-panel agreement
  from true human-preference alignment, with a concrete quantified finding
  that common alignment-improving strategies don't reliably reduce shared
  bias — directly actionable for anyone relying on LLM judge panels.
---

# Agreement Is Not Alignment: Measuring Shared Divergence in LLM Judge Panels

## Summary

Panels of LLM judges are increasingly used to evaluate model outputs, and
their mutual agreement is often taken as evidence that they reflect human
judgment. The authors examine seven benchmarks covering chatbot preferences,
summarization, and machine translation, and find that six LLM judges agree
with one another more than they agree with humans — but that gap alone
cannot separate noisy human ratings from bias the judges share. To address
this, they adapt Spearman's correction for attenuation (previously used to
compare two groups of human raters) into a new metric, Shared Judge
Divergence Percentage (SDP), which estimates how much of the judges' shared
variation is unexplained by human preference, after removing independent
noise among human raters (assuming human raters share no systematic bias).
On 5 of the 7 benchmarks, 19% to 48% of the judges' shared variation is
unexplained by human preference. The authors test five common
alignment-improving strategies and find none consistently reduces shared
judge divergence across tasks — some increase it, and others improve human
agreement without materially reducing divergence. Their conclusion: better
agreement with humans doesn't necessarily reduce shared bias between
judges, so both should be measured separately (unverified in detail:
per-benchmark SDP values and results for the remaining two benchmarks were
not read beyond the abstract).

## Why it matters

A directly actionable warning and tool for anyone using LLM-judge panels as
an evaluation method: panel agreement is not evidence of validity, and
common fixes aimed at improving human-alignment scores do not reliably fix
the shared bias problem — so both metrics need to be reported, not just
agreement.

## Verification notes

Read via the arXiv abstract page only (full PDF not fetched); the fetch
tool paraphrased rather than quoted the abstract verbatim. The headline
figures (7 benchmarks, 6 judges, 19–48% SDP on 5 benchmarks, 5 mitigation
strategies) are as stated in the abstract; per-benchmark detail is flagged
unverified above since it was not read.

## Updates

None yet.

## Related entries

None yet.
