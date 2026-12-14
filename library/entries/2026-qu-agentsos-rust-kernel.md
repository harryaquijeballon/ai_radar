---
slug: 2026-qu-agentsos-rust-kernel
title: "AgentsOS: A Bare-Metal Rust OS Kernel for Multi-Agent Systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.15688
canonical_ids: ["arxiv:2612.15688"]
publisher_or_author: "Huanyu Qu, Weihao Zhang, Yitong Zhou, Lukai Li, Songchen Ma — arXiv preprint"
published: 2026-12-09
captured: 2026-12-14
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on lens 1 (agent architecture and orchestration): a stated,
  measured trade-off (lower peak memory/CPU than Codex, Claude Code, and
  DeepSeek Harness, and 10,000 agents handled in 643 MB) for a
  purpose-built kernel approach, directly addressing the scaling limits
  of running large agent populations as ordinary user-space processes.
---

# AgentsOS: A Bare-Metal Rust OS Kernel for Multi-Agent Systems

## Summary

The authors note that AI agents are growing from single assistants into
large teams sharing one machine — hundreds to thousands of event-driven
agents, each running code the agent itself generates in environments
assembled at runtime. Conventional operating-system kernels assume
pre-built programs, so today's agents run as ordinary user-space
processes with state and code scattered across processes, interpreters,
and sandboxes. AgentsOS is a kernel built around three abstractions under
one execution model: (1) long-lived agents and short-lived activities
coordinate through a kernel-wide subscription index; (2) "live program
streams" insert newly generated low-level code fragments into already-
running execution, letting agents revise upcoming fragments as they run;
and (3) runtime-composed environments act as on-demand, task-specific
kernels that bind memory and callable interfaces without a restart. On
128-way Terminal-Bench tasks, the authors report lower peak memory and
CPU use than Codex and Claude Code, and much lower usage than DeepSeek
Harness (which is reported to run out of memory on a 32 GB VM). On
production-trace replay, AgentsOS is reported to handle 10,000 agents in
643 MB, using substantially less CPU than a Linux asyncio-based VM.

## Why it matters

A systems-level argument, backed by head-to-head resource measurements
against three named existing harnesses (Codex, Claude Code, DeepSeek
Harness), that treating large-scale multi-agent orchestration as an
operating-system design problem rather than a user-space scripting
problem can materially change how many agents a given machine can run —
relevant to anyone operating agent fleets at a scale where per-agent
memory/CPU overhead becomes the binding constraint (lens 1).

## Verification notes

Claims traced to the arXiv abstract page (arXiv:2612.15688, v1 submitted
9 December 2026, 19:03 UTC; primary category cs.OS, cross-listed cs.AI,
cs.MA). The page's full abstract exceeds this tool's quoting limits, so
the summary above is a close paraphrase; the named comparisons (Codex,
Claude Code, DeepSeek Harness) and the 643 MB / 10,000-agent figure are as
stated by the authors. No independent corroboration was available or
attempted beyond the source text; this is the paper's own first-reported
benchmark result, and the exact numeric memory/CPU figures for the
Codex/Claude Code/DeepSeek comparisons were not disclosed in the fetched
summary (only the ranking). Verification: `partial`.

## Updates

None yet.

## Related entries

None yet.
