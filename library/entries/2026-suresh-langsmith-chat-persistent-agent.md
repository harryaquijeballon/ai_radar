---
slug: 2026-suresh-langsmith-chat-persistent-agent
title: "How We Rebuilt LangSmith Chat into a Persistent Agent"
status: accepted
domains: [ai_engineering]
source_type: commentary
source_url: https://www.langchain.com/blog/how-we-rebuilt-langsmith-chat-into-a-persistent-agent
canonical_ids: []
publisher_or_author: "Vishnu Suresh, Tom Nguyen — LangChain blog"
published: 2026-12-14
captured: 2026-12-15
relevance:
  social_science: n/a
  ai_engineering: medium
verification: partial
rationale: >-
  Medium on lenses 2/3 (context engineering; tool use and MCP): deferred
  tool loading via an MCP server and per-turn Slack identity/auth are
  concrete, transferable patterns, with real quantified outcomes (tool
  capacity, token savings, code deleted, self-caught production failures).
  Discounted from high per profiles/ai_engineering/sources.md's framework-
  vendor-promotion policy — a single-vendor case study without independent
  benchmarking.
---

# How We Rebuilt LangSmith Chat into a Persistent Agent

## Summary

LangChain merged LangSmith Chat (a chatbot for querying agent traces) with
LangSmith Engine (an agent for improving agents) into one persistent agent
that works toward user-set goals, runs ongoing analysis and scheduled
checks, and operates in Slack as well as the LangSmith UI. Key changes:
Engine was rewritten from TypeScript to Python; it now runs on LangSmith
Managed Agents (per-conversation sandboxes, subagents, scheduled jobs,
context summarization); tools come from the LangSmith MCP Server with
deferred tool search, with only a small set of chat-specific tools
maintained directly; each Slack turn runs as the sending user via Agent
Auth, with separate conversations per user inside a shared thread; and
Slack messages become background runs handled by a scheduler for one-time
and recurring checks. Reported figures: a 61-task eval suite drawn from
real usage and production failures, five of which were first caught by
Engine itself; the team shipped the major changes in under a month without
negative user impact (no numeric eval score given for that claim); ~100
tool schemas would otherwise add ~20k tokens to every model call, addressed
by deferred loading; Engine can now call roughly three times as many tools
as before; moving 16 self-maintained tools onto the MCP server let the team
delete ~24,700 lines of hand-written tool code; and a single Slack turn can
refresh its access token up to 20 times.

## Why it matters

Gives builders of long-running, multi-surface (chat UI plus Slack)
production agents two concretely transferable patterns: deferred tool
loading through an MCP server to avoid paying a fixed per-call token tax
for a large tool surface, and per-turn identity/auth binding to safely
multiplex a shared agent across many users in one channel. The fact that
the team's own eval suite caught production failures the team had not
otherwise noticed is a usable argument for maintaining a usage-derived eval
suite as a detection mechanism, not just a release gate.

## Verification notes

LangChain blog post fetched directly (2026-12-15); authors, publication
date (14 Dec 2026) confirmed. Every claim in the Summary — the
architecture change, the MCP-server/deferred-loading/Agent Auth mechanisms,
and the quantified figures (61 tasks, 5 self-caught failures, ~20k token
tax, 3x tool capacity, ~24,700 deleted lines, up to 20 token refreshes) —
traces directly to the fetched post text. No independent corroboration
attempted: these are the vendor's own reported internal figures about its
own product, discounted accordingly per the sources.md framework-vendor
policy; recorded as `partial` rather than `verified`.

## Updates

None yet.

## Related entries

None yet.
