---
slug: 2026-ibm-cuga-agents-wake-up
title: "Agents That Wake Up: How CUGA Listens, Acts and Reports Back"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://huggingface.co/blog/ibm-research/cuga-agents-that-wake-up
canonical_ids: []
publisher_or_author: "Anupama Murthi, Jim Laredo, Sami Marreed — IBM Research (Hugging Face blog)"
published: 2026-12-09
captured: 2026-12-11
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  A concrete, open-source agent-architecture pattern (lens 1/2) for
  event-driven agents — a runtime "events service" kept outside the model
  (schedules, webhooks, polling, secrets) feeding a separate agentic layer
  (supervisor + sub-agents) — with named trade-offs and quantified latencies,
  directly applicable to building reliable always-on research/policy agents
  (lens 8).
---

# Agents That Wake Up: How CUGA Listens, Acts and Reports Back

## Summary

IBM Research describes how CUGA, its open-source "Configurable Generalist
Agent" harness, can start work without a user prompt and deliver results to
chat apps. It adds **events** — start on a schedule (CRON), on an external
change via webhook (PUSH, 42 built-in triggers), or when a tool check
detects a change (POLL) — and **channels**, letting one agent answer across
Discord, Slack, Telegram, WhatsApp, and CUGA's own web chat in the same
thread as the question. The demo, "GitHub Watcher," monitors the CUGA
repositories and reports read-only to a Discord server. Architecturally, an
**events service** (runtime layer, no model calls) receives/verifies events,
matches them to automations, runs schedules and polls, deduplicates what was
already posted, and holds secrets (e.g. the GitHub token) away from the
agent; it can sit in front of any agent. The **CUGA core** (agentic layer) is
a supervisor routing each run to one sub-agent that writes short Python code
calling its tools — `assistant` (chat Q&A via the official read-only GitHub
MCP server, 25 tools), `feed_writer` (one PUSH event → one line, no tools),
`news_editor` (the CRON daily report via a `repo_pulse` counting tool), and
a non-LLM POLL pre-check. The full agent is three YAML files (agents, tools,
automations) plus one small tool; all sub-agents run gpt-oss-120b on
watsonx.ai, which the authors say the harness-level counting/decision split
makes sufficient. Quantified: polls with no change run under 2 seconds with
no model calls; a feed post takes about a minute; webhook notification
latency is about a minute, polling latency up to 30 minutes. For enterprise
use the authors propose a read-only GitHub App with short-lived (one-hour)
tokens, a corporate secret manager, SSO-protected chat access, git-reviewed
team-owned automations, and admin-started/monitored automations (CUGA
Studio) that users cannot trigger ad hoc from chat.

## Why it matters

The core transferable lesson — keep the event-handling, secrets, and
dedup/state logic in a deterministic runtime layer entirely outside the
model, and let the model only see a routed, already-verified trigger — is a
directly applicable pattern for anyone building always-on research or
monitoring agents (lens 1, 2) and maps cleanly onto the human-in-the-loop,
auditable-automation concerns of the policy-simulation interest (lens 8):
admin-owned, git-reviewed automations with a non-model pre-check before any
LLM call is invoked is a concrete way to keep a long-running agent's blast
radius small.

## Verification notes

Claims traced directly to the Hugging Face blog post (source fetched in
full); architecture, quantified latencies, and the benchmark claim (CUGA
"#1 on AppWorld and WebArena") are as stated by the authors. The
benchmark-ranking claim specifically is self-reported by IBM Research and
not independently corroborated against the public AppWorld/WebArena
leaderboards — flagged here as an IBM-authored claim rather than omitted.
Verification: `verified` in the traced-to-source sense described above.

## Updates

None yet.

## Related entries

None yet.
