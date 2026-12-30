---
slug: 2026-ayaou-duplicate-tool-call-approvals
title: "Repeated and Misapplied Human Approvals of Tool Calls: A Study of Twelve LLM Agent Frameworks"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.44732
canonical_ids: ["arxiv:2612.44732"]
publisher_or_author: "Iliass Ayaou — arXiv preprint (cs.SE, cross-listed cs.MA)"
published: 2026-12-24
captured: 2026-12-30
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on tool use/MCP and reproducibility/security (lenses 3, 6): a
  large, controlled empirical study (6,984 runs across 12 frameworks)
  showing human-in-the-loop tool-call approval is broken by duplicate
  replies in most default configurations, with a concrete, validated fix
  (bind approval to the specific call, share an approved-call record) a
  builder could apply directly.
---

# Repeated and Misapplied Human Approvals of Tool Calls: A Study of Twelve LLM Agent Frameworks

## Summary

Studies what happens when a human's approval of an agent's tool call (e.g.
send an email, delete a file, transfer money) is duplicated — for example
when a reply is lost after the action already ran and the client resends
the approval. The author tested twelve widely used LLM agent frameworks
(nine on vendor-shipped or documented servers, three on an approval route
the author implemented from vendor documentation) across 6,984 runs
spanning six action types, four open-weight models, and simulated external
systems (unverified beyond the fetched abstract, not independently
corroborated).

In default configurations, nine of twelve frameworks failed: seven
re-executed the already-approved action, and three executed a *different*,
unapproved action (LlamaIndex appeared in both failure groups). When users
later asked the agent whether an action had completed, 44% of answers were
incorrect, missing, or inconclusive among the seven configurations that
stop the agent on client disconnect, versus 15% when the disconnect went
undetected. Four server design decisions account for the failures. The
author's proposed repair — binding each approval to its specific tool call
and sharing an approved-call record between server and agent — eliminated
both failure modes across 4,181 duplicate-containing runs, including 1,901
runs drawn from configurations that failed in most runs without the fix.

## Why it matters

Human-in-the-loop approval is one of the most common deterministic
guardrails for agentic tool use, and this study shows the mechanism itself
is silently unreliable under ordinary network conditions (lost replies,
retries) across most production frameworks — a finding builders of
agentic systems with real-world side effects (payments, deletions,
messaging) should check their own stack against. The binding+shared-record
repair is a concrete, validated pattern directly applicable to harness and
tool-interface design (lenses 3, 6).

## Verification notes

Read via the fetched arXiv abstract page (WebFetch), not the full paper.
The experimental scale, failure counts, and repair results are traced to
the fetched abstract/summary text. Verification is `partial`: no
independent corroboration was attempted, which of the twelve named
frameworks failed was not individually confirmed, and the full paper
(the four server design decisions, per-framework breakdown) was not read.

## Updates

None yet.

## Related entries

None yet.
