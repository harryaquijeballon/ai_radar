---
slug: 2026-nikanjam-mem-gepa-mutation-memory
title: "MEM-GEPA: Experience-Driven Evolution of LLM-Based Agents through Mutation Memory"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.40020
canonical_ids: ["arxiv:2612.40020"]
publisher_or_author: "Amin Nikanjam, Ching-Ting Tsai, Bradley Rose, Soroosh Shahtalebi — arXiv working paper"
published: 2026-12-23
captured: 2026-12-28
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  Clears lens 1/2 (agent architecture and orchestration; harness and context
  engineering): extends GEPA prompt optimization with a persistent mutation
  experience memory, giving a concrete, reusable pattern for making
  agent self-improvement build on past attempts instead of treating each
  mutation step in isolation, with a quantified gain on an interactive
  tool-using agent.
---

# MEM-GEPA: Experience-Driven Evolution of LLM-Based Agents through Mutation Memory

## Summary

MEM-GEPA extends GEPA, an LLM prompt-optimization method, with a persistent
"Mutation Experience Memory." The memory logs each proposed change as a
structured record — the parent instruction, the reflection that motivated
the change, the resulting text edit, its outcome, and the measured
objective changes — so later reflection steps can retrieve relevant past
records and build on earlier attempts rather than treating each mutation in
isolation. The authors tested the approach on four benchmarks and on an
interactive, multi-step tool-using agent in NVIDIA NeMo Gym. On the
benchmarks, MEM-GEPA beat plain GEPA on several model/task combinations,
with gains varying by model and task. On the interactive agent, mean
validation score was 86.67% for MEM-GEPA versus 82.78% for GEPA, each taken
at its best rollout checkpoint, averaged over three independent runs. The
authors conclude that persistent optimization experience can improve
LLM-agent self-evolution, but effectiveness depends on the underlying model
and task (unverified beyond the abstract: specific benchmark-by-benchmark
figures).

## Why it matters

A concrete, implementable pattern for agent harnesses that self-optimize
prompts or instructions over time: instead of discarding the record of
what was tried and why, MEM-GEPA keeps a structured experience log and
retrieves from it during later optimization steps. For builders running
long-lived agentic systems that iterate on their own instructions, this is
a directly adoptable mechanism — and the quantified gain on an interactive
agent (86.67% vs. 82.78%) is a usable reference point, with the caveat that
the authors themselves report inconsistent gains across model/task
combinations.

## Verification notes

Checked via the arXiv abstract page (arXiv:2612.40020, submitted 23 Dec
2026 21:52:53 UTC, v1). Title, authors, method description, and the
quantified interactive-agent result are traced to the abstract text. The
per-benchmark breakdown was not independently confirmed — verification is
partial. No secondary coverage found.

## Updates

None yet.

## Related entries

None yet.
