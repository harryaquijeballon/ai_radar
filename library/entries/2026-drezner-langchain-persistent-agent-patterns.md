---
slug: 2026-drezner-langchain-persistent-agent-patterns
title: "Patterns for Building Persistent Agents"
status: accepted
domains: [ai_engineering]
source_type: commentary
source_url: https://www.langchain.com/blog/patterns-for-building-persistent-agents
canonical_ids: []
publisher_or_author: "Nathan Drezner — LangChain"
published: 2026-12-19
captured: 2026-12-22
relevance:
  social_science: n/a
  ai_engineering: medium
verification: partial
rationale: >-
  Medium on agent architecture/orchestration and harness/context
  engineering (lenses 1, 2): six named, composable patterns (watch mode,
  goals, skills, heartbeat, dreaming, agent swarms) for agents that persist
  across conversations and act on a schedule, with concrete mechanisms
  (file-based goal/memory state, an attention-budget rule limiting
  unsolicited offers, a nightly memory-consolidation job) — framework-
  specific context worth knowing, but the vendor's own post states the
  evidence is illustrative with no measured results, so it does not clear
  the high bar.
---

# Patterns for Building Persistent Agents

## Summary

Describes six patterns, presented as composable primitives in LangSmith
Managed Agents, for agents that stay active across conversations, follow
up on work, and act on a schedule. Unverified beyond the fetched page
(the author states the evidence is illustrative, with no measured
results): **watch mode** (an agent monitors a whole channel and a
`[quiet]` response suppresses output when it has nothing to add); **goals**
(multi-step outcomes tracked as status files with a single heartbeat loop
advancing all of them, rather than one polling schedule per goal);
**skills** (repeated work packaged with frontmatter, explicit limits, and
per-user learned preferences, so improving one shared copy benefits every
adopter); **heartbeat** (an hourly wake-up with an explicit "attention
budget" — at most one unsolicited offer per 24 hours, a 7-day cooldown
after a declined offer, and a record of past offers to avoid guessing);
**dreaming** (a nightly job consolidating a dated, sourced conversation
buffer into durable per-user memory files, with safeguards against
clearing the whole buffer or deleting unconfirmed notes); and **agent
swarms** (named async subagents — researcher, reviewer, clone, and a
general-purpose subagent — launched from a lead agent that keeps talking
to the user while they run).

## Why it matters

Gives builders of long-running, proactive agents a named vocabulary and
concrete file/schedule-based mechanisms (the attention-budget rule and the
buffer-then-consolidate memory pattern are the most specific) to compare
against their own designs for context/memory management and scheduled
agent behavior (lenses 1, 2) — useful framework-specific context, though
unvalidated by the vendor's own account.

## Verification notes

Read via the fetched LangChain blog page (WebFetch), not independently
tested. The six patterns and their stated mechanisms are traced to the
fetched page text; the author explicitly states the evidence is
illustrative (example configurations and diagrams) with no reported
measured results. Verification is `partial`: no independent corroboration
was attempted, and per profiles/ai_engineering/sources.md this is a
framework-vendor post, discounted accordingly for promotional framing.

## Updates

None yet.

## Related entries

None yet.
