---
slug: 2026-anthropic-logic-bugs-agentic-code-review
title: "Finding logic bugs without general-purpose bug oracles"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://www.anthropic.com/research/finding-logic-bugs
canonical_ids: []
publisher_or_author: "Anthropic — Frontier Red Team"
published: 2026-12-02
captured: 2026-12-04
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  High on lens 4 (evaluation) and lens 7 (AI-assisted software development):
  a quantified comparison of bug-finding techniques across a 21-bug benchmark
  and real-world codebases, with multiple real CVEs found by the
  best-performing method — a directly transferable security-review practice.
---

# Finding logic bugs without general-purpose bug oracles

## Summary

Anthropic's Frontier Red Team compares techniques for finding logic bugs —
ones that produce no crash and need no fuzzing-style oracle. The two
best-performing techniques both route through agentic inspection rather than
automated search: **agentic code review**, where an agent with source access
forms hypotheses about a program's intended invariants and writes concrete
inputs that trigger suspected violations as proof of concept; and **informal
correctness proofs**, where an agent writes a natural-language proof of the
program's invariants and turns any step it cannot justify into a test input.
Both are compared against LLM-driven symbolic execution and LLM-driven
fuzzing-oracle generation, on the same benchmark and models.

On a 21-historical-logic-bug benchmark with Claude Mythos 5: agentic code
review found 20 bugs when given the target invariant ("informed") and 11
without it ("blind"); informal correctness proofs found 21 informed and 8
blind; LLM symbolic execution found 13 informed and 0 blind; LLM fuzzing-oracle
generation found 1 informed and 0 blind. Blind agentic-code-review performance
scaled with model generation: Claude Sonnet 4.5 found 1 of the 21 bugs, Opus
4.5 found 5, Opus 5 found 9, Claude Mythos Preview found 12, Claude Mythos 5.2
found 15. Run beyond the benchmark against real codebases, the techniques
together surfaced 316 unique additional bugs (189 already fixed or known, 127
newly reported to maintainers), including a time-of-check-to-time-of-use bug
in Caliptra (CVE-2026-11835), a macOS privilege-escalation bug
(CVE-2026-43783), and over a hundred eBPF verifier soundness bugs, one tracked
as CVE-2026-98041. The authors' summary: "Simplicity wins" — the simpler
agentic-inspection techniques outperformed the more complex symbolic/fuzzing
pipelines throughout.

## Why it matters

A directly adoptable security-review technique: pointing an agent at source
with instructions to hypothesize invariants and prove or disprove them beat
more elaborate automated bug-finding pipelines, and surfaced real,
previously-unknown CVEs in widely-used codebases (Caliptra, macOS, eBPF). The
blind-performance progression across Claude generations also gives a concrete
capability baseline for how far current models get without being told what
to look for — useful for anyone deciding whether to invest in this class of
technique today versus waiting.

## Verification notes

Fetched the Anthropic Research page directly — the primary source. The
summary traces to its stated benchmark figures, model-progression numbers,
and named CVEs; no independent corroboration was attempted for the benchmark
figures (first-reported internal evaluation), but the cited CVE identifiers
are independently checkable against public vulnerability databases.

## Updates

None yet.

## Related entries

None yet.
