---
slug: 2026-qin-xie-repodiet-code-deletion
title: "Coding Agents Can Write Code. Can They Delete It?"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.39207
canonical_ids: ["arxiv:2612.39207"]
publisher_or_author: "Bowen Qin, Yi Xie"
published: 2026-12-23
captured: 2026-12-26
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on lens 4/7 (evaluation and AI-assisted software development): a
  purpose-built benchmark (RepoDiet) from real historical cleanup commits
  tests whether coding agents can find and safely remove obsolete code
  given only a general cleanup request, not a diff to apply. Quantified,
  actionable results (56.8% full-removal success; 81.6% of safety-gate-passing
  patches still contain excess/unflagged deletions) give builders a concrete
  failure mode to validate against before trusting agent-driven cleanup.
---

# Coding Agents Can Write Code. Can They Delete It?

## Summary

The authors argue that deciding what code to delete requires a distinct
skill from writing new code — spotting genuinely obsolete code and knowing
when to stop deleting are separable competencies they call "code taste."
To test this, they build RepoDiet, a benchmark constructed from historical
cleanup commits in real Python repositories: agents receive only a general
cleanup request and must identify the code to remove themselves, rather
than apply a given diff. The benchmark checks for regressions and credits
deletions beyond the original maintainer's patch when the repository
supports them. Results: 56.8% of first-round patches removed every
required target; among patches that also passed the safety (no-regression)
gate, 81.6% still contained extra deletions flagged as excess by the
scorer; a separate manual audit found both legitimate additional cleanups
and changes that broke public APIs.

## Why it matters

A concrete, quantified caution for anyone letting coding agents perform
open-ended cleanup rather than apply pre-specified diffs: even patches that
pass automated regression checks frequently over-delete, and some of that
over-deletion breaks public interfaces. This gives builders a specific
validation target — checking not just "did it break tests" but "did it
delete only what was asked" — before trusting agentic repository cleanup
in production.

## Verification notes

Fetched directly from arxiv.org/abs/2612.39207 (allowlisted; 2026-12-26).
The benchmark description and the three quantified figures (56.8%, 81.6%,
and the audit finding) are traced to the abstract text. The benchmark's
exact scoring mechanism and the specific repositories used were not
independently fetched, so verification is marked `partial`. Submission
date (23 Dec 2026) confirmed on the same page, within the 7-day discovery
cap.

## Updates

None yet.

## Related entries

None yet.
