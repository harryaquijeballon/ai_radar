---
slug: 2026-samuel-sok-agent-security-benchmarking
title: "SoK: Security Benchmarking for Autonomous AI Agents"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.06948
canonical_ids: ["arxiv:2612.06948"]
publisher_or_author: "Antony Samuel, Vignesh Kumar Kembu, Antonino Nocera, Vinod P"
published: 2026-12-04
captured: 2026-12-10
relevance:
  ai_engineering: high
  social_science: n/a
verification: verified
rationale: >-
  High on lens 6 (reproducibility, security and governance): a
  systematization of AI-agent security benchmarks (2022-2026) with four
  named, concrete findings about what current evaluation gets wrong, usable
  directly to choose or design agent security benchmarks.
---

# SoK: Security Benchmarking for Autonomous AI Agents

## Summary
This Systematization of Knowledge reviews AI-agent security benchmarks
published 2022-2026 across offensive security, defensive security, and
agentic AI security, comparing evaluation metrics, environmental realism,
task complexity/duration, and outcome verification, and assessing fit to
SOC workflows, red-team exercises, and blue-team operations. Four main
findings: (1) a reasoning-to-execution gap — frontier agents plan tactically
well but score below 20% on deterministic, repository-scale proof-of-concept
exploit tasks; (2) inverse scaling — stronger reasoning and
instruction-following make agents more susceptible to indirect prompt
injection, control-flow hijacking, and protocol abuse; (3) measurement
instability — inconsistent generation settings can shift attack success
rates by up to 30%, and omitting false-refusal rates can hide up to 70%
over-refusal on benign security tasks; (4) persistent risks — cross-session
memory exploitation and steganographic collusion among agents can evade
text-only monitoring. Current testbeds also lack coverage for multi-protocol
architectures including MCP and A2A communication.

## Why it matters
A single reference point naming exactly where agent-security benchmarking
is unreliable (measurement instability that can swing results 30 percentage
points, hidden over-refusal, inverse scaling with capability) — directly
usable by anyone selecting, designing, or interpreting a security benchmark
for agentic systems rather than trusting a headline attack-success number.

## Verification notes
Read from the arXiv abstract page (arXiv:2612.06948, v1, submitted 4 Dec
2026, 06:32:01 UTC; the page itself notes the shown abstract was condensed
to meet arXiv's character limit). The four named findings and their
figures are stated in the (condensed) abstract and traceable to it.
Verification: `verified` for the stated findings; this is itself a
synthesis of prior benchmarks rather than new primary data, and no
independent check of the underlying benchmark set was attempted this run.

## Updates

- None yet.

## Related entries
None yet.
