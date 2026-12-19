---
slug: 2026-metr-hawk-open-source-eval-platform
title: "Hawk: an open-source agent evaluation platform"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://metr.org/blog/2026-12-17-hawk/
canonical_ids: ["repo:METR/hawk"]
publisher_or_author: "Mischa Spiegelmock — METR"
published: 2026-12-17
captured: 2026-12-19
relevance:
  ai_engineering: high
  social_science: n/a
verification: verified
rationale: >-
  A concrete, open-source agent-evaluation infrastructure with a named
  architecture (gateway-recorded telemetry, sandbox isolation, centralized
  LLM proxy, human-in-the-loop approvals) already adopted by independent
  evaluators (EU AI Office, SaferAI, SecureBio) — directly on lens 4/5, a
  transferable design any team building agent evals could study or reuse.
---

# Hawk: an open-source agent evaluation platform

## Summary

METR (a nonprofit studying advanced AI agents) published and open-sourced
Hawk, its platform for running large-scale, long-duration agentic
evaluations, succeeding its earlier platform Vivaria. Hawk runs UK AI
Security Institute Inspect tasks natively plus a generic task specification
for open-ended agentic work, via a CLI, web interface, and API, with evals
run on Amazon EKS. Design features: a gateway architecture that routes
agent LLM calls through Hawk so platform-recorded telemetry (trusted) is
distinguished from task-reported telemetry (merged in but less trusted);
isolation between platform code and task code, to contain agents that might
try to cheat or compromise the harness; a centralized LLM proxy
("Middleman") holding provider credentials with access controls and SSO, so
API keys aren't widely distributed; sandbox hardening options (gVisor,
Kata, Nitro on EKS, network proxies); centralized results/transcripts in
Aurora PostgreSQL with a web viewer and access controls for non-public
models/outputs; and support for human-in-the-loop and LLM-adjudicated tool-
use approvals plus human baselines run over SSH. METR reports running tens
of thousands of simultaneous sandboxes for its Frontier Risk Report and 1.7
million sandbox-hours over 16 weeks in production, with external adopters
including the EU AI Office, Trajectory Labs, SaferAI, and SecureBio.
Planned work includes more transcript-viewer plug-ins, project-based access
controls, CI for tasks, stronger sandbox isolation, external monitoring
integration, and an event-driven recording architecture. (unverified: the
exact software license, which the post does not name beyond "open-source.")

## Why it matters

A rare, independently-run (non-vendor) agent-evaluation platform published
with real production scale figures and named external adopters doing
safety/governance evaluation — directly usable reference architecture for
anyone building or commissioning agentic evaluations that need to resist
agent gaming of the harness itself (gateway-recorded telemetry, code/task
isolation), which is squarely this radar's evaluation/guardrails lens (4)
and observability lens (5).

## Verification notes

Fetched and read in full from metr.org; the architecture description,
scale figures (tens of thousands of sandboxes, 1.7M sandbox-hours/16 weeks),
and named adopters all appear directly in the fetched source text.
Verification is `verified`: METR states specific, checkable claims about its
own infrastructure and deployment; the named external adopters give some
independent corroboration of real-world use beyond METR's own claim.

## Updates

None yet.

## Related entries

None yet.
