---
slug: 2026-duch-guenther-low-silicon-politics-swiss-referendums
title: "Silicon Politics: Predicting the Referendum Votes of Swiss Parliamentarians and Voters from Their Posts"
status: accepted
domains: [social_science]
source_type: academic
source_url: https://arxiv.org/abs/2612.41197
canonical_ids: ["arxiv:2612.41197"]
publisher_or_author: "Raymond Duch, Laurenz Guenther, Raymond Low"
published: 2026-12-24
captured: 2026-12-26
relevance:
  social_science: high
  ai_engineering: n/a
verification: partial
rationale: >-
  High on lens 7 (political science) and lens 6 (AI applied to
  social-science research): a pre-registered test builds LLM "digital
  twins" of 146 Swiss parliamentarians (1,371 recorded votes) and 654
  ordinary voters from their public posts, and checks the twins' predicted
  positions against real, later-revealed votes. Parliamentarian twins beat
  a pre-registered benchmark by 12-15 points (83-86% correct); voter twins
  missed official results by 5-8 points, wider than published polls'
  2-4 points, but still identified in advance the proposal with the
  largest parliament-electorate gap. A rare, rigorously pre-registered
  test of LLM-based preference measurement against real, verifiable
  outcomes rather than self-report.
---

# Silicon Politics: Predicting the Referendum Votes of Swiss Parliamentarians and Voters from Their Posts

## Summary

The authors build "digital twins" — language models conditioned on an
individual's public posts — of Swiss politicians and citizens, then use
the twins to estimate policy positions and check those estimates against
recorded behaviour on the same choices. Switzerland's referendum system is
well suited to this because members of parliament vote on proposals months
before the electorate does. Two pre-registered tests: (1) 146 National
Council members, with individually recorded votes across 1,371
parliamentary votes on ten proposals — digital twins correctly predicted
83% and 86% of votes (two model variants), 12-15 percentage points better
than the pre-registered benchmark; (2) 654 ordinary citizens whose ballots
are secret — modeled answers, weighted to match the electorate, were
deposited as forecasts the day before three national ballots; the two
models that answered every question missed the official results by 5-8
percentage points, wider than the 2-4 point miss of published polls.
Before the ballot, the forecasts correctly flagged the proposal with the
largest gap between the parliamentary chamber and the electorate.

## Why it matters

A genuinely rigorous test of LLM-based preference simulation: pre-registered,
checked against real recorded votes rather than self-reported survey
responses, with the model clearly outperforming a stated benchmark for
parliamentarians while underperforming professional polling for the
general electorate. For political scientists, this gives a calibrated
sense of where LLM-based "digital twins" are currently credible (modeling
individuals with a substantial public text trail and a track record of
recorded choices) versus where they still lag established methods
(forecasting a secret-ballot electorate). Directly useful for anyone
evaluating claims about LLMs as simulated political or survey subjects
(this profile's lens 6).

## Verification notes

Fetched directly from arxiv.org/abs/2612.41197 (allowlisted; 2026-12-26).
The method, sample sizes, and all quantified accuracy figures are traced
to the abstract text. The full paper's twin-construction methodology and
statistical tests were not independently fetched, so verification is
marked `partial`. Submission date (24 Dec 2026) confirmed on the same
page, within the 7-day discovery cap.

## Updates

None yet.

## Related entries

None yet.
