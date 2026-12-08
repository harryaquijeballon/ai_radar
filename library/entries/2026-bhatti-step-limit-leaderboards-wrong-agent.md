---
slug: 2026-bhatti-step-limit-leaderboards-wrong-agent
title: "Same Runs, Different Winner: Step-Limit Leaderboards Can Pick the Wrong Coding Agent"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.06816
canonical_ids: ["arxiv:2612.06816"]
publisher_or_author: "Amit Singh Bhatti, Vishal Vaddina — AAAI-27 Workshop on Agentic Software Engineering"
published: 2026-12-04
captured: 2026-12-08
relevance:
  ai_engineering: high
  social_science: n/a
verification: partial
rationale: >-
  A pre-registered, quantified eval-validity finding directly on lens 4: two
  scoring methods (completed-submission-only vs. grading the leftover code at
  a step limit) named opposite winners for the same runs, with a named
  measurement method (CURVE) a builder could apply to re-score existing
  leaderboard runs at other step budgets.
---

# Same Runs, Different Winner: Step-Limit Leaderboards Can Pick the Wrong Coding Agent

## Summary

Coding-agent leaderboards such as SWE-bench typically score a task "solved"
only if the agent submits a passing answer within a fixed step limit, which
discards whatever code the agent left behind when it ran out of steps. The
authors argue this throws away information needed to pick the right agent
for a given step budget, and test it directly: in a pre-registered comparison
of GPT-5.4-mini and MiniMax-M3 at a 30-step limit on 150 SWE-bench Verified
tasks, run across two agent harnesses, grading only completed submissions and
grading the agent's final leftover state produced opposite winners between
the two models. They introduce CURVE, a measurement method that snapshots
the repository after every step (or replays execution logs) so a single long
run yields valid scores at every smaller step limit, instead of requiring a
fresh run per budget. Their conclusion: leaderboard rankings based only on
completed submissions can pick the wrong model for a given step budget, and
a step-limit-aware scoring method would let one run stand in for many.

## Why it matters

Adds a second, independent, quantified eval-validity failure mode to this
library's existing coding-agent-leaderboard coverage (harness confounding,
silent instrument errors) — one about step-budget sensitivity specifically.
For anyone choosing or reporting a coding-agent benchmark result, this is a
concrete, actionable warning: a reported "winner" at one step budget may
reverse at another, and the CURVE method is a reusable way to check this
without re-running the whole benchmark grid.

## Verification notes

Claims traced to the arXiv abstract page (fetched directly, including the
exact title, sample size, and the opposite-winner finding). The full paper
was not read, so the CURVE method's implementation details and the complete
set of reported metrics are not independently confirmed. No independent
corroboration was available (newly submitted, accepted at a forthcoming
workshop) — hence `partial` verification.

## Updates

None yet.

## Related entries

[2026-tan-harness-advantage-leaderboard-audit](2026-tan-harness-advantage-leaderboard-audit.md) — related eval-validity finding on the same class of coding-agent leaderboards (harness confounding rather than step-limit truncation).
[2026-liu-silent-instrument-errors-agent-leaderboards](2026-liu-silent-instrument-errors-agent-leaderboards.md) — related: a different mechanism (silent instrumentation errors) reordering the same kind of leaderboard.
[2026-hardy-agent-evaluation-reliability](2026-hardy-agent-evaluation-reliability.md) — related: agent leaderboard reliability more broadly.
