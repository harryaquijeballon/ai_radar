---
slug: 2026-roy-multiagent-zero-trust-framework
title: "Multi-Agent Zero Trust Framework for Cyber Attacks Detection and Mitigation"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.25038
canonical_ids: ["arxiv:2612.25038"]
publisher_or_author: "Shovan Roy, Lopamudra Praharaj, Maanak Gupta — arXiv preprint (cs.CR)"
published: 2026-12-15
captured: 2026-12-21
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  A concrete continuous-verification control for agent-monitored systems —
  a multi-agent, RAG-grounded policy engine that fuses specialized LLM
  agents' risk assessments to catch post-authentication attacks — with
  strong quantified detection performance; usable for lens 6
  (reproducibility, security, governance).
---

# Multi-Agent Zero Trust Framework for Cyber Attacks Detection and Mitigation

## Summary

The paper extends the authors' earlier Agentic-ZTA framework to address
post-authentication attacks (device posture drift, credential cloning,
insider command injection, sensor data fabrication) that Zero Trust
Architectures typically miss once a session is already verified at login.
A central Policy Engine agent coordinates specialized, RAG-grounded LLM
agents that monitor live session telemetry and retrieve security policies,
logs, and threat intelligence; a confidence-weighted trust algorithm fuses
their risk assessments and triggers automated containment. Key claims
(unverified beyond the fetched abstract): tested on a five-zone Internet of
Battlefield Things coalition testbed across four post-authentication attack
scenarios mapped to MITRE ATT&CK, over 602 evaluation samples the system
reached 95.7% detection accuracy, 94.9% precision, 97.7% recall, 96.2% F1,
and a 6.9% false-positive rate.

## Why it matters

Gives builders of agent-monitored or agent-facing systems a concrete,
quantified pattern for continuous post-authentication verification —
specialized LLM agents fusing live telemetry against retrieved policy and
threat intelligence — directly usable for lens 6 (governance, security
controls) beyond the specific coalition-network testbed.

## Verification notes

Claims traced to the fetched arXiv abstract page (architecture, testbed,
and the specific detection-performance figures). Verification is `partial`:
figures come directly from the source text as fetched; no independent
corroboration, full-text read, or check of the cited prior Agentic-ZTA
framework was attempted this run.

## Updates

None yet.

## Related entries

None yet.
