---
slug: 2026-xu-self-induced-livelock-agent-harnesses
title: "Self-Induced Livelock in LLM Agent Harnesses"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.29384
canonical_ids: ["arxiv:2612.29384"]
publisher_or_author: "Xin Xu, Yuxiang Liu, Yang Liu, Jiayu Lu — arXiv preprint (cs.SE)"
published: 2026-12-17
captured: 2026-12-21
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  Names and quantifies a specific, cross-harness failure mode — context
  compaction dropping a needed file, triggering a reread-then-recompact
  loop — with a working detection monitor and real-world issue-tracker
  evidence of the problem's growth; directly on lens 2 (harness/context
  engineering) and lens 5 (observability/debugging).
---

# Self-Induced Livelock in LLM Agent Harnesses

## Summary

The paper studies a coding-agent failure mode the authors call
"self-induced livelock": the harness compacts the conversation by
summarizing older messages, which can drop a file the model still needs;
rereading that file triggers another compaction that drops a different
file, repeating indefinitely. By replacing the model with a script, the
authors isolated the harness's own behavior and built a predictive analysis
of when a compaction summary leaves too little room for the next step. Key
claims (unverified beyond the fetched abstract): predictions matched 60 of
62 outcomes for new file counts/sizes; the authors reproduced loops in six
released harnesses, with one run sending 132 million input tokens without
a result; a detection monitor stopped all 48 scripted loops in held-out
tests while letting all 48 control runs finish, forwarding 86.8%–99.8%
fewer tokens on loops; with GPT-5-mini, compaction below a reference size
looped in 11 of 40 runs versus 0 of 40 above it; a classifier found
loop-related issues' share of all issue reports across 20 harnesses more
than doubled from 2025Q1 to 2026Q3.

## Why it matters

Gives harness builders a named, detectable, and partially preventable
failure mode plus a concrete monitor design and measured early-warning
signal (issue-tracker growth) — directly actionable for anyone running
long-horizon coding agents with context compaction, this quarter (lens 2,
lens 5).

## Verification notes

Claims traced to the fetched arXiv abstract page (mechanism, the six-harness
reproduction, the monitor's held-out performance, the compaction-threshold
experiment, and the issue-report trend). Verification is `partial`: figures
come directly from the source text as fetched; no independent corroboration
or full-text/code read was attempted this run.

## Updates

None yet.

## Related entries

None yet.
