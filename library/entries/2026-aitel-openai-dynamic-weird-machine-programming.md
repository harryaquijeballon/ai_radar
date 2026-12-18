---
slug: 2026-aitel-openai-dynamic-weird-machine-programming
title: "Dynamic Weird Machine Programming"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://openai.com/index/dynamic-weird-machine-programming
canonical_ids: []
publisher_or_author: "Dave Aitel — OpenAI"
published: 2026-12-15
captured: 2026-12-18
relevance:
  social_science: n/a
  ai_engineering: high
rationale: >-
  High on reproducibility/security/governance (lens 6): a concrete,
  practically-actionable agentic-exploitation technique (a reasoning model
  adapting exploit behavior to live target state at runtime) with a named
  real-world CVE, a stated impact rubric, and explicit defensive
  recommendations (revisit exploitability/CVSS scoring, add AI-assisted
  testing to triage, prefer memory-safe rewrites) — the kind of concrete
  control/threat-model shift this profile's governance lens tracks. Vendor
  source with no independently reported trial counts; treated as a
  first-party capability claim, not an audited result.
verification: partial
---

# Dynamic Weird Machine Programming

## Summary

OpenAI describes "dynamic weird machine programming": instead of scripting
an exploit for one expected target state, a reasoning model (GPT-6 Cyber)
is given the vulnerable application's source code and allowed to inspect
live memory/results and choose its next action while the exploit runs —
branching on, for example, heap contents disclosed by the target at
runtime. The authors frame this as moving exploit "porting" work (across
versions, configurations, OSes) into the exploit's own runtime decisions,
so no single final hardcoded exploit needs to exist.

Test case: an NGINX HTTP/2 vulnerability (found by Ikotas Labs using
Codex) giving a live memory-reading primitive, tested on a loaded Rocky
Linux server. A hardcoded follow-on exploit "stopped in every run the
authors observed" when it hit an unexpected byte; the agentic version
using GPT-6 Cyber "reached code execution in every run" under the same
conditions, without being told the OS in advance, and determined
AVX-512 support at runtime to adapt its payload. The post does not give
exact trial counts — only "every trial"/"every run we observed"
(unverified beyond this qualitative framing).

The authors propose a rough impact rubric — exploitability × number of
vulnerable internet-facing systems × importance of those systems — and
recommend defenders revisit exploitability assessments and CVSS scores
using equivalent AI-assisted testing, track success rate/time/human-effort
when doing so, and prioritize memory-safe rewrites of legacy
memory-unsafe code. The underlying bug is tracked as CVE-2026-123007,
fixed in NGINX Open Source 1.31.9 and 1.30.7.

## Why it matters

For reproducibility/security/governance (lens 6), this is a concrete,
named shift in the agentic-security threat model: an LLM-driven exploit
that adapts to runtime target state rather than relying on a fixed,
pre-scripted payload, demonstrated against a real, CVE-tracked
vulnerability rather than a toy benchmark. The source's own
recommendation — re-score CVSS/exploitability using equivalent AI-assisted
testing, not static assumptions — is directly actionable for anyone
running vulnerability triage or red-team programs that currently assume a
fixed exploit cost.

## Verification notes

Read via WebFetch summarization of the published page; the technique
description, test setup, and qualitative results ("every run," "every
trial") are traced to the source's own stated claims. The post explicitly
omits trial counts, so the strength of the "every run" claim cannot be
independently assessed from the public page; this gap is carried into the
entry rather than smoothed over. No independent corroboration exists yet
for a vendor's internal red-team test; the entry is tagged `verified:
partial` accordingly.

**First-party caveat.** This is a vendor (OpenAI) reporting its own
model's capability on its own test setup, with an evident interest in
positioning its reasoning models' security-research capability; treat the
"every run" claim as a first-party demonstration pending independent
replication.

## Updates

None yet.

## Related entries

None yet.
