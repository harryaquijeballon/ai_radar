---
slug: 2026-waseem-memoryarena-agent-memory-study
title: "Memory Matters, but Retrieval Is Not Enough: An Empirical Study of Memory Systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2611.35997
canonical_ids: ["arxiv:2611.35997"]
publisher_or_author: "Muhammad Waseem, Md Nasir Uddin Shuvo, Md Aidul Islam, Sampo Autio, Juho Poteri, Arto Salminen, Pekka Abrahamsson — arXiv preprint (cs.SE)"
published: 2026-11-26
captured: 2026-11-30
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  A controlled, multi-model comparison of three named memory systems
  (Mem0, Hindsight, Acontext) against a stateless baseline on interdependent
  task completion — lens 2 (harness and context engineering: memory) —
  with a named, quantified, model-dependent failure mode (retrieval volume
  does not track usefulness) directly actionable for builders choosing a
  memory system.
---

# Memory Matters, but Retrieval Is Not Enough: An Empirical Study of Memory Systems

## Summary

The authors test whether external memory systems help LLM-based software
workflows complete interdependent tasks, or mainly increase retrieval
activity without improving outcomes. They compare a stateless baseline
against three memory systems (Mem0, Hindsight, and Acontext) on 40
MemoryArena-based tasks, using three LLMs and three repeated runs (1,440
task-level observations total). Mean progress rose from 0.238 (stateless
baseline) to 0.316 with Mem0 and 0.311 with Hindsight; Acontext's gain was
smaller and not significant at the task level. Strict task completion
stayed near the floor for all systems regardless of memory. Gains were
strongly model-dependent: the largest appeared with GPT-5.5, while Gemini
3.5 Flash showed no reliable gain from any memory system. Acontext
retrieved the most records but had the lowest answer overlap and lowest
marked usage; Mem0 retrieved fewer records but scored highest on both
diagnostics when retrieval succeeded. The authors conclude memory can
support partial progress without reliably producing task completion, and
argue memory systems should be evaluated as part of the full
model-plus-memory configuration, not in isolation. (unverified: the exact
MemoryArena task design and statistical tests were not read beyond the
abstract's reported figures.)

## Why it matters

For AI-engineering readers choosing or evaluating an agent memory layer,
this is a direct, quantified warning against assuming "more retrieval" or
"any named memory product" improves task completion: the gains are small,
model-dependent, and retrieval volume is inversely associated with
retrieval quality in this study (Acontext retrieves most but helps least).
It gives builders a concrete evaluation template — compare against a
stateless baseline, across multiple models, with both progress and strict
completion metrics — rather than taking a memory system's own claims at
face value.

## Verification notes

Fetched the arXiv abstract page directly (arXiv:2611.35997, v1 submitted
26 Nov 2026). The summary traces to the abstract's stated experimental
design (3 memory systems, 1 baseline, 3 LLMs, 40 tasks, 3 runs, 1,440
observations) and its headline quantitative findings (0.238/0.316/0.311
mean progress scores; the model-dependence and retrieval-vs-usefulness
findings). No independent corroboration was attempted beyond the source
text — first-reported empirical result.

## Updates

None yet.

## Related entries

None yet.
