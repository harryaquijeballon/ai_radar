---
slug: 2026-kansal-single-run-testing-agent-regression
title: "Did My Change Break the Agent? How Often Single-Run Testing Gets It Wrong"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.45641
canonical_ids: ["arxiv:2612.45641"]
publisher_or_author: "Tanu Kansal"
published: 2026-12-28
captured: 2026-12-31
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on lens 4 (evaluation, validation and deterministic guardrails): a
  large-scale (28,500-conversation) empirical study quantifying how often
  single-run before/after testing of an LLM agent mislabels a do-nothing
  change as a real gain or loss, and proposing a sequential per-task-type
  gate that detects planted regressions far more reliably.
---

# Did My Change Break the Agent? How Often Single-Run Testing Gets It Wrong

## Summary

The author evaluates an LLM agent, an unchanged copy of it, and 13
realistic changes on the tau-bench 2.0 retail benchmark, run 10 times each;
most of the study is repeated on a second, open-weight model, for 28,500
graded conversations in total. With a 2-point grading threshold, a single
before/after comparison labels 52–73% of *do-nothing* changes (the
unchanged copy vs. itself) as a gain or a loss — a baseline false-alarm
rate from run-to-run noise alone. A larger threshold produces fewer false
alarms but misses most small real gains. Comparing overall pass-rate totals
also misses regressions confined to a single task type: in simulation, a
totals-based test caught such planted regressions only about 5% of the
time, matching its own false-alarm rate. Running more repetitions of the
same totals-based comparison did not fix either problem. The author's
proposed alternative, a sequential gate that tests every task type
separately after each run, caught large planted regressions in 96–100% of
cases for the larger task types; its detection limit depended more on the
number of tasks within a type than on the number of repeated runs. One of
the 13 real changes helped one model's scores while hurting the other's.

## Why it matters

A direct, quantified warning against a common practice — "run the agent
once before and once after a change, compare pass rates" — with a
concrete, cheap alternative (per-task-type sequential testing) that any
team running regression tests on an LLM agent can adopt without new
infrastructure. The cross-model result (one change helping one model and
hurting another) is a separate, independently useful caution against
assuming a fix generalizes across models.

## Verification notes

The HTML/PDF full text could not be extracted in this run (the HTML
mirror 404'd; the PDF returned only unreadable binary/compressed data to
the fetch tool), so this entry is based on the arXiv abstract page only.
The quantified figures above (52–73%, ~5%, 96–100%, 28,500 conversations,
13 changes, tau-bench 2.0) are quoted directly from the abstract and are
internally consistent; none is corroborated against the paper's full
methodology or results tables, so `verification: partial` rather than
`verified`. No claim here is in dispute, so the entry is `accepted` rather
than `provisional`; a future run that can read the full text should
upgrade this via the Verify Provisionals-style procedure if any figure
turns out to need qualification.

## Updates

- **2026-12-31** — Entry created from the arXiv abstract (submitted
  2026-12-28, appeared in today's cs.SE listing, read at abstract level
  only in today's discovery run).

## Related entries

None yet.
