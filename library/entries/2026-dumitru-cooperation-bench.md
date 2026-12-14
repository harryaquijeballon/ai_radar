---
slug: 2026-dumitru-cooperation-bench
title: "Cooperation Bench: Tools Are Easy, People Are Hard"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.15271
canonical_ids: ["arxiv:2612.15271"]
publisher_or_author: "Razvan-Gabriel Dumitru, Tu Trinh, Edgar Arakelyan, et al. (29 authors) — arXiv preprint"
published: 2026-12-09
captured: 2026-12-14
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on lens 4 (evaluation): a named, quantified evaluation gap — agents
  that execute tools correctly still fail office work because they don't
  ask colleagues for information, wait for replies, or notify affected
  people — tested across 22 models from 12 providers, with a specific,
  actionable failure taxonomy (not asking, not waiting, not telling).
---

# Cooperation Bench: Tools Are Easy, People Are Hard

## Summary

The authors argue that LLM agents can execute every tool call correctly
and still fail at realistic office work, because much of that work
requires coordinating with people rather than systems. Cooperation Bench
tests whether an agent can ask colleagues for information, wait for
replies, and notify people affected by its actions, inside a simulated
property-management company with 11 office services and 287 tools. The
environment runs in real time, with new messages arriving during the
task. The benchmark has 75 tasks (25 public, 50 held out privately).
Across 22 models from 12 providers, the best model is reported to
reliably solve 38.7% of tasks. The dominant failure modes were not
asking, not waiting, and not telling, with "not asking" the most common
failure, occurring in 69 of 75 tasks. The 25 public tasks are released on
Hugging Face.

## Why it matters

A concrete reminder, with a named three-part failure taxonomy and a
released public task set, that tool-calling competence is not the same as
workplace competence: an agent evaluation or deployment pipeline that
only checks tool-call correctness will miss the dominant failure mode
(asking/waiting/telling) that this benchmark isolates — directly usable
as an additional check when validating agents meant to operate inside
human organizations (lens 4).

## Verification notes

Claims traced to the arXiv abstract page (arXiv:2612.15271, v1 submitted
9 December 2026, 16:37:57 UTC; primary category cs.AI, cross-listed cs.CL,
cs.MA). The page's full abstract exceeds this tool's quoting limits, so
the summary above is a close paraphrase; the headline figures (38.7% best
solve rate, 69 of 75 tasks for "not asking," 75-task/22-model/12-provider
scope) are as stated by the authors. No independent corroboration was
available or attempted beyond the source text; this is the paper's own
first-reported benchmark result. Verification: `partial`.

## Updates

None yet.

## Related entries

None yet.
