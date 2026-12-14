---
slug: 2026-cogent-langsmith-ai-native-cyber-defense
title: "How Cogent Security Is Building the First AI-Native Cyber Defense Factory with LangSmith"
status: accepted
domains: [ai_engineering]
source_type: commentary
source_url: https://www.langchain.com/blog/how-cogent-security-is-building-the-first-ai-native-cyber-defense-factory-with-langsmith
canonical_ids: []
publisher_or_author: "LangChain blog (Cogent Security case study)"
published: 2026-12-08
captured: 2026-12-14
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on lens 5 (observability and debugging) and lens 4 (evaluation):
  a customer case study with real production scale figures (50,000+
  traces, 1.1M model calls, 1.35M tool calls in a week) and concrete,
  countable detection results (3 issues independently flagged in week
  one; 99 of 494 traces flagging a specific tool-argument-mismatch
  pattern) — discounted per profiles/ai_engineering/sources.md's
  framework-vendor policy, but clearing the bar on the strength of its
  quantified, reproducible-sounding detail rather than vendor promotion
  alone.
---

# How Cogent Security Is Building the First AI-Native Cyber Defense Factory with LangSmith

## Summary

LangChain's blog describes how Cogent Security built and operates a
layered evaluation pipeline for its production AI agents on top of
LangSmith. The pipeline has three stages: (1) offline pre-release evals
running 50-60 queries against staging data in a local sandbox, graded by
a judge model from a different provider across multiple samples, scoring
both tool usage and final answers, with every prompt change requiring an
attached eval report; (2) a production batch grader running hourly on
live sessions, scoring hallucination, groundedness, tool handling, and
security; and (3) a "hill-climbing loop" run before major changes, where
a coding agent with an evaluation-review skill groups recurring failures
and proposes fixes for engineer review before a limited rollout.
Additional components include autonomous issue discovery (LangSmith
Engine sampling production traces to surface failure modes the evals
miss), trace-linked debugging (anonymized LangSmith traces linked to
Sentry traces for runtime context), a "context engine" that continuously
builds a wiki/graph-database understanding of live integrations, and
trajectory analysis across training iterations rather than aggregate
scores alone. Reported production figures: over 50,000 traces, 1.1
million model calls, and 1.35 million tool calls in a single week; in its
first week, LangSmith Engine independently flagged 3 production issues
that engineers had also found; in a 48-hour sample it flagged repeated
tool-argument mismatches in 99 of 494 traces; and a latency-regression
investigation spanning about 6,000 traces and 90,000 model calls over two
weeks traced the cause to a library upgrade that changed timeout
behavior. The team's stated eval philosophy: "you should only add
complexity you can measure."

## Why it matters

A rare vendor case study with enough concrete, countable detail (trace
and call counts, specific flagged-issue counts, a multi-stage eval
architecture with named responsibilities) to function as a transferable
template for building production agent observability and evaluation —
directly applicable to any team trying to move a production agent system
from "spot-checked" to "continuously monitored and evaluated" (lenses 4
and 5), while still carrying the framework-vendor caveat that the
customer is a LangSmith user discussing LangSmith's own tooling.

## Verification notes

Fetched the LangChain blog post directly (published 2026-12-08). All
figures and architectural details above are traced to the post's own
text; no independent corroboration of Cogent Security's internal metrics
was available or attempted, since they are first-reported operational
figures from the customer/vendor themselves. Verification: `partial`.

## Updates

None yet.

## Related entries

None yet.
