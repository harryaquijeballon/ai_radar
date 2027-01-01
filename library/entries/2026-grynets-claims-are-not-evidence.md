---
slug: 2026-grynets-claims-are-not-evidence
title: "Claims Are Not Evidence: How the Grade of Evidence Shapes Repair, Learning and Monitoring in LLM Agent Systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.47646
canonical_ids: ["arxiv:2612.47646"]
publisher_or_author: "Oleg Grynets, Vasyl Lyashkevych, Danylo Kovalchuk, Dmytro Babarytskyi, Dmytro Koziuberda, Viktoriia Tsymbal, Fuad Huseynov, Ivan Fedorchuk, Iryna Tsudzenko, Roman Mysiuk"
published: 2026-12-30
captured: 2027-01-01
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on lens 4 (evaluation, validation and deterministic guardrails) and
  lens 5 (observability and debugging): a six-study empirical case (LLM
  agents migrating Oracle code to PostgreSQL) showing concretely that an
  agent's own success signal (matching execution output) is not the same
  as correctness against the real target system, and quantifying how
  different grades of evidence change repair, rule-learning, and
  prompt-update outcomes — a direct, evaluable argument for independent
  verification before an agent reuses its own "successful" results.
---

# Claims Are Not Evidence: How the Grade of Evidence Shapes Repair, Learning and Monitoring in LLM Agent Systems

## Summary

The paper studies how LLM migration agents judge success when converting
Oracle database code to PostgreSQL — a setting where a PostgreSQL run can
execute successfully and still produce different results than Oracle
would. Across six studies, the authors examine how different grades of
existing evidence are used to refine generated code, select
experience-derived rules, and evaluate prompt revisions. Using three LLMs
as judges of whether a transformation succeeded, each agreed with actual
execution results in only 28–35 of 45 cases. Adding PostgreSQL execution
feedback raised completed transformations from 71 (first attempt) to 84
of 87; adding self-error analysis stored in episodic memory reached 85
completed transformations, at about 23% more token cost than feedback
alone. Of 28 retained rules in a rule-learning process, seven came from
PostgreSQL-only tests (i.e., validated only against the weaker evidence
grade); checking those rules against Oracle led to removing six of them
and revising one. In a prompt-update experiment, the median number of
accepted transformations that actually matched Oracle's output rose from
17 to 46 of 80 development units, but on 36 held-out units it rose only
from 10 to 11 — a large gap between development-set and held-out gains.
The authors conclude that reliability can silently decline even while the
agent's own distribution of "success" reports stays the same, so
independent verification of accepted results is needed before an agent
reuses them as evidence.

## Why it matters

A concrete, quantified demonstration — not just a conceptual warning — of
a failure mode any team building agents that self-evaluate or
self-improve should worry about: an agent's own execution-based success
signal can diverge from ground truth, and rules or prompt updates learned
from that signal can look like improvement on a development set while
generalizing poorly. The paper's evidence-grading framework (what counts
as weak vs. strong confirmation of success) is directly transferable
beyond the database-migration setting to any agent system that learns
from its own reported outcomes.

## Verification notes

Read the arXiv abstract page in full, including the paraphrased abstract,
author list, submission history, and subject classification (primary
cs.SE, cross-listed cs.LO); the paper's full HTML/PDF text was not fetched
this run. All claims reported above are traceable to the abstract's own
stated findings (the judge-agreement rates, the feedback/self-error-memory
completion counts and token-cost comparison, the rule-retention and
Oracle-check numbers, and the development-vs-held-out prompt-update gap).
No independent corroboration of the specific counts was attempted this
run. No load-bearing claim is flagged unverified in the abstract itself,
so the entry is accepted despite partial verification.
Consistent with `verification: partial`.

## Updates

- **2027-01-01** — Entry created from the arXiv preprint (submitted
  2026-12-30, appeared in the 31 Dec 2026 cs.SE listing, read in today's
  discovery run).

## Related entries

None yet.
