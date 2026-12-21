---
slug: 2026-vinson-agentic-red-teaming-cyber-fraud
title: "Agentic Red-Teaming for Cyber Fraud Defense: Adversarial Simulation with LLM-Driven Adaptation"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.25475
canonical_ids: ["arxiv:2612.25475"]
publisher_or_author: "Jonas Vinson, Jack Ji, Erfan Pirmorad — arXiv preprint (cs.MA)"
published: 2026-12-15
captured: 2026-12-21
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  A transferable agentic-security-testing methodology — self-play between
  Red and Blue LLM agents with persistent strategy notes to proactively
  stress-test fraud-detection controls — with quantified theft-rate deltas
  and a demonstrated control fix; usable for lens 6 (security, reproducible
  adversarial evaluation) beyond the fraud domain.
---

# Agentic Red-Teaming for Cyber Fraud Defense: Adversarial Simulation with LLM-Driven Adaptation

## Summary

The paper argues that widely used fraud defenses are reactive, learning
only from incidents that already caused losses. It proposes a proactive
framework in which Red and Blue LLM agents alternate in a synthetic
account-takeover environment structured around the Cyber Fraud Prevention
Framework kill chain, each updating persistent strategy notes between
episodes. Key claims (unverified beyond the fetched abstract): over 30-run
conditions, theft rate against a non-adapting defender rose 19.6 percentage
points from first to final episode, and fell 17.2 points against a
non-adapting attacker; a combined control-and-transaction-cap patch reduced
mean theft rate across episodes from 34.0% to 23.2%; a logging-gap
configuration shifted attacker activity toward payee registration and
transfers, revealing reliance on behavioral signals.

## Why it matters

Gives security builders a reusable template — adversarial LLM-agent
self-play with persistent memory, structured around a kill-chain framework
— for proactively finding and patching gaps in agent-facing or
agent-monitored controls, with quantified before/after effect of a fix
(lens 6), transferable beyond the fraud use case tested.

## Verification notes

Claims traced to the fetched arXiv abstract page (method and the specific
theft-rate figures for attacker/defender adaptation and the combined
patch). Verification is `partial`: figures come directly from the source
text as fetched; no independent corroboration or full-text read was
attempted this run; the authors note results hold only within a controlled
simulated environment.

## Updates

None yet.

## Related entries

None yet.
