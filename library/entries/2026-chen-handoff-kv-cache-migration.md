---
slug: 2026-chen-handoff-kv-cache-migration
title: "Co-Optimizing Compute and Network for Fast KV Cache Migration Across LLM Agents"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.34363
canonical_ids: ["arxiv:2612.34363"]
publisher_or_author: "Zixuan Chen et al."
published: 2026-12-22
captured: 2026-12-24
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  Lens 2 (harness and context engineering; infrastructure efficiency): a
  system, Handoff, that co-schedules compute and network transfer for KV
  cache migration between LLM agents, with a measured 80.7% time-to-first-
  token reduction at matched accuracy on a real multi-GPU testbed — a
  concrete, transferable efficiency pattern for anyone running agent
  hand-offs between models.
---

# Co-Optimizing Compute and Network for Fast KV Cache Migration Across LLM Agents

## Summary

The paper proposes Handoff, a system for moving a model's key-value (KV)
cache from a sender LLM to a receiver LLM when handing off work between
agents. Existing methods repair the cache only on the receiver side,
leaving the sender's compute idle during the transfer. Handoff instead
schedules sender compute, network transfer, and receiver compute together.
For each layer it chooses among four options — direct KV reuse, sender-side
projection, receiver-side projection, or receiver recomputation — using a
scheduler (CROSS: Cache-Ready Operation Selection and Scheduling) that
profiles unsafe choices, searches route assignments by measured cost, and
checks complete plans against a task-score gate before returning the
lowest-latency validated plan.

Evaluated on vLLM across a two-node, 16×A100-80GB cluster, nine model pairs
(0.5B–70B parameters), and network links from 10–400 Gbps: at 100 Gbps,
time-to-first-token drops by up to 80.7% versus state-of-the-art methods;
across 21 cases spanning seven model pairs and three datasets, task score
drops by at most 2.1 percentage points (absolute); KV projection weights use
at most 0.04% of GPU memory.

## Why it matters

A concrete, measured efficiency pattern — co-scheduling compute and network
rather than treating cache transfer as a pure network problem — for anyone
building multi-agent or multi-model pipelines where handing work between
models is a latency bottleneck, with a stated accuracy cost (≤2.1pp) that
lets a team judge the trade-off directly.

## Verification notes

Read via the arXiv abstract page only (full PDF not fetched); the fetch
tool paraphrased rather than quoted the abstract verbatim. The quantitative
results (80.7%, 2.1pp, 0.04%) are as stated in the abstract and were not
independently corroborated against the paper body or an external source, so
verification is partial.

## Updates

None yet.

## Related entries

None yet.
