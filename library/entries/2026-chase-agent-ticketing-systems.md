---
slug: 2026-chase-agent-ticketing-systems
title: "The Unreasonable Effectiveness of Ticketing Systems for Agents"
status: accepted
domains: [ai_engineering]
source_type: commentary
source_url: https://www.langchain.com/blog/unreasonable-effectiveness-of-ticketing-systems-for-agents
canonical_ids: []
publisher_or_author: "Harrison Chase — LangChain blog"
published: 2026-12-06
captured: 2026-12-07
relevance:
  social_science: n/a
  ai_engineering: medium
verification: partial
rationale: >-
  Medium on agent architecture and orchestration: a structured 2x2 framework
  (who creates a ticket vs. who completes it: human-human, human-agent,
  agent-human, agent-agent) for when ticketing-style coordination fits
  human/agent work, illustrated with LangChain's own internal GTM agent and
  named customer practices (lens 1). An architecture opinion piece rather
  than an evaluated pattern — no quantified results — discounted per the
  sources list's explicit framework-promotion caveat for LangChain posts.
---

# The Unreasonable Effectiveness of Ticketing Systems for Agents

## Summary

LangChain's Harrison Chase argues that ticketing systems — built for
human-to-human coordination — generalize as a model for human/agent and
agent/agent coordination. He frames the question as a 2x2 grid by who
creates a ticket and who completes it: **humans → humans** (standard tools:
Linear, Jira, help desks); **humans → agents** (well suited to many similar,
independent, easily-verified tasks such as customer support, where a ticket
gives a clear "done" definition and a metric to improve against — tied to
evals and specs); **agents → humans** (suited to proactive, always-on agents
needing human approval for sensitive actions, illustrated by LangChain's
internal GTM agent, which posts blockers and approval requests to a per-rep
task board — tied to async human-in-the-loop review); and **agents →
agents** (suited to autonomous, long-horizon agents that spawn subagents,
illustrated by Factory's "workstreams," where agents track their own work —
tied to long-horizon state and agent-to-agent communication). The piece
notes these roles are fluid — e.g., the GTM team hopes an agent will
eventually take over tickets a human currently completes. (unverified: the
Databricks and Factory characterizations are relayed from the author's
conversations, not independently sourced; no benchmark or measured outcome
is offered for any quadrant.)

## Why it matters

A reusable vocabulary for deciding how to structure human/agent and
agent/agent handoffs: cast the interaction as a ticket (creator, completer,
a definition of done) and the quadrant you land in suggests the right
coordination primitive — a support-style eval loop, an async approval queue,
or a self-tracked subagent workstream. Useful for scoping harness design on
multi-step agent systems, even though the piece itself offers no evidence
beyond anecdote.

## Verification notes

Blog post fetched directly (2026-12-07); title, author (Harrison Chase),
"December 6, 2026" publication date, the 2x2 framework, and the
LangChain-GTM-agent/Factory-workstreams examples all trace directly to the
fetched article text. `partial` rather than `verified`: the piece contains
no quantified or benchmarked claims to corroborate, and its named-customer
characterizations (Databricks, Factory) are the author's own account,
unverified against an independent source — consistent with this project's
existing discount for LangChain/LlamaIndex framework-promotion content
(`profiles/ai_engineering/sources.md`).

## Updates

None yet.

## Related entries

[2026-johanson-langchain-sre-agent-kubernetes](2026-johanson-langchain-sre-agent-kubernetes.md) — same source; human-in-the-loop approval gating is a shared theme.
