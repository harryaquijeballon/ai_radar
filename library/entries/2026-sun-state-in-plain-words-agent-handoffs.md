---
slug: 2026-sun-state-in-plain-words-agent-handoffs
title: "State in Plain Words: How Language Reshapes Work Across LLM Agent Handoffs"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.40097
canonical_ids: ["arxiv:2612.40097"]
publisher_or_author: "Yiheng Sun, Huifei Wang, Yancheng Zhu, Zhenyu Li, Zebin Zhao, Yifan Yuan — arXiv working paper"
published: 2026-12-24
captured: 2026-12-27
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  Clears lens 2 (harness and context engineering): a quantified empirical
  study (360 tasks, six public corpora, 15 controlled variations) showing
  that natural-language handoffs between agents systematically reorganize
  and sometimes distort state — directly usable for anyone designing
  multi-agent handoff or memory-summarization mechanisms.
---

# State in Plain Words: How Language Reshapes Work Across LLM Agent Handoffs

## Summary

When one LLM agent hands work to another, the handoff note necessarily
selects, compresses, and reorganizes information; once the original records
are out of view, the next stage treats that interpretation as ground truth.
The authors analyzed 360 tasks across six public corpora, checking
single-step handoffs for unjustified changes in claim status and comparing
agents' decisions when working from a handoff versus from the full record.
They also ran 15 controlled variations across four categories of
natural-language framing, holding handoff content fixed while varying
presentation, and tested structured handoffs that explicitly flagged
unresolved issues. Claim status shifted without justification in 16.8% of
single-step handoffs (e.g., a requirement silently downgraded to a
suggestion, or an open question treated as settled). Agents reversed 32.7%
of their full-record decisions when working from the handoff instead, even
when the relevant information could still be recovered from it. Framing a
plan as a firm commitment increased compliance with it but barely changed
accuracy; structured handoffs that highlighted unresolved issues improved
respect for restrictions but could also discourage warranted action
(unverified: exact task/corpus breakdown behind the aggregate percentages).

## Why it matters

A rigorously quantified demonstration that the *language* of a handoff —
not just its informational content — measurably changes downstream agent
behavior, with two headline numbers (16.8% unjustified claim-status shifts;
32.7% decision reversals) that any team building multi-agent pipelines with
handoffs, summarization, or compaction should treat as a baseline risk
estimate. It complements this library's existing entries on semantic
checkpoints and binding drift in agent handoffs by isolating framing and
presentation, rather than information loss alone, as an independent source
of state corruption — a concrete, actionable lens for harness and
context-engineering design (lens 2).

## Verification notes

Checked via the arXiv abstract page (arXiv:2612.40097, submitted 24 Dec
2026, v1). Title, authors, method, and the two headline percentages are
traced to the abstract text. The six underlying public corpora, the 15
controlled variations, and per-category breakdowns were not independently
read — verification is partial. No secondary coverage found.

## Updates

None yet.

## Related entries

- [2026-chen-semantic-checkpoints-agent-handoffs](2026-chen-semantic-checkpoints-agent-handoffs.md) — related: both concern information fidelity across LLM agent handoffs.
