---
slug: 2026-weng-loghub3-agentic-cloud-observability
title: "Loghub-3.0: A Large-Scale SWE-Aligned Observability Benchmark for Agentic Cloud Systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.27806
canonical_ids: ["arxiv:2612.27806"]
publisher_or_author: "Shihao Weng, Jiongchi Yu, Yang Feng, Jinyang Liu, Zhihan Jiang, Xinfeng Li, Yang Liu, Michael R. Lyu — arXiv preprint (cs.CR, cross-listed cs.AI, cs.SE)"
published: 2026-12-17
captured: 2026-12-21
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  A rigorous, large-scale benchmark showing that conventional cloud
  observability and AIOps telemetry largely miss authorization/decision-
  plane failures in agentic systems, with extensive quantified detection
  gaps and a stated partial fix — directly on lens 5 (observability and
  debugging).
---

# Loghub-3.0: A Large-Scale SWE-Aligned Observability Benchmark for Agentic Cloud Systems

## Summary

The paper argues that cloud observability and AIOps pipelines are usually
tested against obvious ("loud") failures like crashes or resource spikes,
but agentic cloud systems can accept a well-formed yet unauthorized request
while containers look healthy and resource use stays flat. Loghub-3.0 links
runtime telemetry to real software defects and the source revisions before
and after each fix, reproducing 40 vulnerabilities across 410 runs on
Atrium, an enterprise cloud platform integrating 27 unmodified open-source
products, comparing vulnerable and patched deployments on identical
requests. Key claims (unverified beyond the fetched abstract): the
monitoring pipeline detects 76.7% of injected faults overall (96.7% per
service); across 19 AIOps/security detectors, the best detection rate falls
from 60.8% (attacks vs. benign traffic) to 6.7% (successful vs. blocked
attacks); combining logs, metrics, packets, traces, and security rules
catches only 9 of 40 CVEs (1 of 16 "quiet" ones on consecutive patches); 30
of 40 CVEs lack any check that would log them; an external policy check
against extracted action context separates 12 of 30 quiet CVEs at zero false
positives and transfers unchanged to 3 unseen AI products.

## Why it matters

A concrete, quantified demonstration that standard cloud/AIOps telemetry is
largely blind to the authorization-layer failures agentic systems introduce
— with a tested partial remedy (checking action context against policy
outside the system) — directly usable for lens 5 (observability) when
instrumenting agentic production systems.

## Verification notes

Claims traced to the fetched arXiv abstract page (benchmark design, testbed
scale, and the specific detection-rate and CVE-coverage figures).
Verification is `partial`: figures come directly from the source text as
fetched; no independent corroboration or full-text read was attempted this
run.

## Updates

None yet.

## Related entries

None yet.
