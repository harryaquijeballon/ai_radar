---
slug: 2026-garciacarrasco-compiling-agent-traces-typed-workflows
title: "Compiling Agent Traces into Typed Workflows for Cheaper and Faster Execution of Recurring Tasks"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2611.36322
canonical_ids: ["arxiv:2611.36322"]
publisher_or_author: "Jorge Garcia-Carrasco, Javier Sanchis, Sandra Garcia-Ponsoda, Alejandro Mate, Juan Trujillo — arXiv preprint (cs.AI, cs.SE)"
published: 2026-11-26
captured: 2026-11-30
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  A typed-graph compilation of successful agent traces into a reusable
  workflow, evaluated on AppWorld with extreme, reproducible quantified
  gains (98x cheaper, 76x faster, breakeven after 31-50 runs) — lens 2
  (harness engineering) and lens 5 (cost/latency observability), squarely
  matching the "practically usable... this quarter" high-tier criterion.
---

# Compiling Agent Traces into Typed Workflows for Cheaper and Faster Execution of Recurring Tasks

## Summary

LLM agents increasingly complete repetitive, multi-application digital
tasks (e.g., moving an alarm, rescheduling a meeting) where the same
procedure runs repeatedly with different data; running the full agent loop
for each instance is expensive. The authors propose compiling successful
agent traces into an intermediate-representation workflow: a directed
graph whose nodes fall into three categories — EXECUTE (computation/tool
calls), DECIDE (one bounded choice among candidates the graph declares),
and GENERATE (open-ended remainder). A compiler agent turns traces into
this graph; an execution engine then runs it, invoking a model only at
nodes that declare one, so deployment keeps neither the full agent loop
nor its context around. Evaluated on AppWorld by compiling workflows from
one agent's traces and running them on held-out instances: the compiled
workflows solved all instances, at 98x lower cost and 76x faster execution
per run than running the agent directly; compiling a workflow took three
to five minutes and paid for itself after 31 to 50 executions.

## Why it matters

For AI-engineering readers operating agents on recurring tasks, this is a
concrete, reproducible pattern — not just a conceptual proposal — for
converting expensive per-instance agent reasoning into cheap, typed,
mostly-deterministic execution, with a stated break-even point that makes
the cost/benefit decision directly actionable. It extends the general
"compile, don't merely retrieve" idea already represented in this library
(see Related entries) with a specific typed-node design and measured
AppWorld results.

## Verification notes

Fetched the arXiv abstract page directly (arXiv:2611.36322, v1 submitted
26 Nov 2026, cs.AI with cs.SE cross-list). The summary traces to the
abstract's stated design (EXECUTE/DECIDE/GENERATE node typing, compiler
agent, execution engine) and its headline quantitative findings (100%
held-out solve rate, 98x cost reduction, 76x speedup, 3-5 minute compile
time, 31-50 run breakeven). No independent corroboration was attempted
beyond the source text — first-reported empirical result.

## Updates

None yet.

## Related entries

- [2026-omran-muscle-memory-agents](2026-omran-muscle-memory-agents.md) — same general "compile recurring agent behavior instead of re-running the full loop" idea, different mechanism (typed-node workflow graph vs. compiled procedures) and different evaluation (AppWorld vs. the original benchmark).
