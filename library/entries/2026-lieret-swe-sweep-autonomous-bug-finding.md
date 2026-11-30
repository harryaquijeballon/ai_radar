---
slug: 2026-lieret-swe-sweep-autonomous-bug-finding
title: "SWE-sweep: Can Agents Autonomously Find and Fix Bugs?"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2611.35250
canonical_ids: ["arxiv:2611.35250"]
publisher_or_author: "Kilian Lieret, Jeffrey Jian Ma, Rahul Kindi, Yuxiang Wei, Jeremy Ma, Sten Sootla, Parth Thakkar, Chao Zhou, Pengcheng Yin, Rui Hou, Ofir Press, John Yang — arXiv preprint (cs.SE, cs.AI)"
published: 2026-11-25
captured: 2026-11-30
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  A new benchmark (from the SWE-bench authors) for autonomous,
  self-directed bug-finding and fixing rather than resolving a pre-reported
  issue — lens 7 (AI-assisted software development: measured results) and
  lens 4 (evaluation design): a stark, quantified gap (4.7% best-agent
  resolution rate) between current coding agents and autonomous software
  maintenance, directly recalibrating expectations for agentic SWE
  deployments.
---

# SWE-sweep: Can Agents Autonomously Find and Fix Bugs?

## Summary

Most software-engineering benchmarks give coding agents a well-defined
task: a codebase plus a specific, already-identified issue. The authors
argue that as users hand agents broader goals, agents must also decide
what work needs doing — which problems exist, which matter, and how to fix
them, before anyone reports them. SWE-sweep is a benchmark for this
open-ended setting: an agent receives a codebase with many concurrent bugs
and no information about where they are, and must find and fix as many as
it can. For each of 100 repositories (including NumPy, OpenCV, and Lean 4,
spanning 22 programming languages), the authors gathered real GitHub
issue–pull-request pairs and selected a commit where the largest number of
bugs coexist, yielding 4,068 bugs total. Fixes are checked against hidden
tests from the matching pull requests plus the existing test suite (to
catch regressions). Evaluating 7 language models, the best agent resolved
only 4.7% of all bugs, with discovering bugs — not repairing them — the
main bottleneck; simple test-time-scaling approaches help but show
diminishing returns (no specific figures given in the abstract).
(unverified: per-model breakdown and the specific test-time-scaling
figures were not read beyond the abstract's qualitative claim.)

## Why it matters

For teams evaluating how far coding agents can be trusted with open-ended
maintenance work (rather than ticket-by-ticket fixes), this is a
concrete, quantified calibration point: even frontier models resolve well
under one in ten bugs in a codebase when not told where to look, with bug
*discovery* — not patch quality — as the dominant failure mode. That
distinction is directly actionable for anyone deciding whether to invest
in agent-driven proactive maintenance versus keeping agents scoped to
specific, already-triaged issues.

## Verification notes

Fetched the arXiv abstract page directly (arXiv:2611.35250, v1 submitted
25 Nov 2026, cs.SE with cs.AI cross-list). The summary traces to the
abstract's stated benchmark design (100 repositories, 4,068 bugs, 22
languages, hidden-test validation) and its headline quantitative finding
(4.7% best-agent resolution rate across 7 evaluated models). No
independent corroboration was attempted beyond the source text — this is
the paper's own first-reported benchmark result.

## Updates

None yet.

## Related entries

None yet.
