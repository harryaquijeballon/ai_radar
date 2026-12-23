---
slug: 2026-langchain-company-coding-agent
title: "How to build a company coding agent"
status: accepted
domains: [ai_engineering]
source_type: commentary
source_url: https://www.langchain.com/blog/how-to-build-a-company-coding-agent
canonical_ids: []
publisher_or_author: "Ishaan Lal — LangChain (LangSmith blog)"
published: 2026-12-22
captured: 2026-12-23
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  High on lenses 1, 2, 3, 6 (architecture, harness design, tool use,
  security/governance): a concrete, file-by-file reference architecture
  for a shared team coding agent — sandboxing, scoped credentials,
  policy-as-code middleware, human-in-the-loop gating, and tracing — with
  quantified adoption context. Discounted per the framework-vendor-promotion
  policy (LangChain's own harness), but the patterns themselves generalize.
---

# How to build a company coding agent

## Summary

LangChain describes the design of a "company coding agent" — one agent shared by a whole team rather than per-user — built on LangSmith Managed Agents and the open-source Deep Agents harness. The post maps each design concern to a concrete artifact: `agent.py` (harness/model definition), `instructions.md` (system prompt), `skills/` (task playbooks loaded by name/description first, full instructions only when needed, to limit context bloat), `sandbox/` (per-conversation isolated filesystem and shell), `middleware/` (fixed-point execution hooks), `tools/mcp.py` (remote MCP connections, e.g. GitHub), `channels/`/`schedules/` (Slack exposure and cron runs), and `memory.py` (cross-conversation knowledge).

Named engineering patterns: per-conversation sandboxes with an idle TTL and command timeout, plus an auth proxy that keeps secrets out of the sandbox and attaches them only to allow-listed destinations; clone-once middleware that avoids re-cloning a repo on follow-up messages; policy-as-code middleware (PII detection blocking GitHub tokens, a cap of 50 model calls per run, a cap of 5 `push_files` calls) reviewed through normal code review; scoped credentials distinguishing agent-scoped (shared service-account-like) from user-scoped (PRs open under the requester's identity, access limited to what that person can reach) connections; least-privilege tool exposure (the GitHub MCP server exposes only four allowlisted tools); human-in-the-loop gating via `interrupt_on` pausing before `create_pull_request` until a human approves; identity-preserving Slack integration (each run executes as its sender); two-layer memory (shared repo facts vs. per-user preferences); and automatic LangSmith tracing of every run's triggers, calls, errors, and latency. Cited context: a Stack Overflow survey reporting 73% of developers use AI assistants/agents daily, and that 50% of LangChain's own Managed Agents runs are schedule-triggered.

## Why it matters

This is a complete, concrete reference architecture for the specific and increasingly common case of a *shared* (not per-user) coding agent, where credential scoping and policy enforcement matter more than in a single-user assistant. The most transferable individual patterns, independent of LangChain's specific tooling, are: separating agent-scoped from user-scoped credentials so a shared agent's actions remain attributable and boundable; enforcing capability limits (call counts, specific tool caps) as reviewable code rather than prompt instructions; and gating only the specific high-stakes action (opening a PR) rather than the whole agent run. Any team building a shared coding or operations agent faces the same credential-scoping and policy-enforcement problem regardless of framework.

## Verification notes

Fetched and read directly from the LangSmith blog post. All architectural details and the two cited statistics (73% daily AI-assistant use, 50% schedule-triggered runs) are as stated in the post; neither statistic's underlying source/methodology was independently checked. Discounted per `profiles/ai_engineering/sources.md`'s framework-vendor-promotion policy — this describes LangChain's own product stack — but the credential-scoping and policy-as-code patterns are specific and concrete enough to clear the bar on their own terms, not merely promotional.

## Updates

None yet.

## Related entries

- [2026-langchain-cli-for-coding-agents](2026-langchain-cli-for-coding-agents.md) — companion post, same week, on CLI design for coding agents.
- [2026-langchain-raven-1-trajectory-eval-model](2026-langchain-raven-1-trajectory-eval-model.md) — companion evaluation tooling for the kind of agent runs this architecture produces.
