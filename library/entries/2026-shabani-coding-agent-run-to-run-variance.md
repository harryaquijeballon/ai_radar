---
slug: 2026-shabani-coding-agent-run-to-run-variance
title: "Same Agent, Same Task, Different Outcome: What Can a Harness Recover from Coding-Agent Run-to-Run Variance?"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.47484
canonical_ids: ["arxiv:2612.47484"]
publisher_or_author: "Milad Shabani"
published: 2026-12-27
captured: 2027-01-01
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on lens 2 (harness and context engineering) and lens 7
  (AI-assisted software development): a quantified study of how much
  run-to-run variance in coding-agent benchmarks a harness can actually
  recover from (restart policies, run selection, LLM judges), using public
  leaderboard data with released code/data/tooling — directly useful for
  anyone trying to get a reliable reading from a small number of
  coding-agent runs.
---

# Same Agent, Same Task, Different Outcome: What Can a Harness Recover from Coding-Agent Run-to-Run Variance?

## Summary

The paper studies how much a coding agent's run-to-run variance can be
recovered by simple harness-level policies, holding the underlying model
fixed. It uses public leaderboard data with five runs per agent-task pair:
two SWE-rebench configurations (48 agent-harness configurations) and the
Terminal-Bench 2.0 leaderboard (67 configurations). About 28–36% of
agent-task pairs are "flaky" (inconsistent across runs), and pass@5
exceeds pass@1 by 13–18 points; distinguishing two harness variants by 3
points on roughly 100 tasks requires 12–15 runs each. On restart policies,
no fixed restart schedule beats simply letting a running attempt finish at
equal total budget, and only failures with a visible signal (e.g.
timeouts) are worth retrying. Failed runs touch or add more edit regions
than their successful sibling runs by 10–12 points. On picking one of five
runs to report: doing so without executing tests — via patch-size
heuristics or learned selectors — recovers at most 16% of the
pass@1-to-pass@5 gap; LLM judges from 2026 recover 39–49%, but a judge
released before the benchmark tasks existed recovers only 26%, suggesting
the newer judges' advantage may partly reflect exposure to the tasks
rather than pure judging skill. Agents' outcomes across repeated runs on
one task are more "all-or-nothing" than their overall strength would
predict: five runs of one agent cover 6–8 fewer tasks than an additive
model expects, while one run each from five different agents matches the
additive expectation. The author releases code, data, and a tool for
running these same checks on any table of repeated agent runs.

## Why it matters

A direct, practical caution for anyone comparing coding-agent harnesses or
models using a small number of runs: flakiness is large enough that naive
single-run comparisons (or even small multi-run comparisons) can be
misleading, cheap post-hoc run-selection methods recover only a modest
fraction of the achievable gap, and LLM-judge-based selection methods may
be partly benefiting from task exposure rather than genuine judging skill
— a concrete reason to budget more runs, or to use the released tooling to
check a specific harness-comparison claim before trusting it.

## Verification notes

Read the arXiv abstract page in full, including the condensed paraphrase
of the abstract, author, submission history, and subject classification
(primary cs.SE, cross-listed cs.AI and cs.LG); the paper's full HTML/PDF
text was not fetched this run. All claims reported above are traceable to
the abstract's own stated findings (the flakiness rates, restart-policy
result, edit-region finding, run-selection recovery percentages including
the judge-exposure caveat, and the all-or-nothing finding). No independent
corroboration of the specific percentages was attempted this run, though
the underlying leaderboard data is itself public. No load-bearing claim is
flagged unverified in the abstract itself, so the entry is accepted
despite partial verification.
Consistent with `verification: partial`.

## Updates

- **2027-01-01** — Entry created from the arXiv preprint (submitted
  2026-12-27, appeared in the 31 Dec 2026 cs.SE listing, read in today's
  discovery run).

## Related entries

None yet.
