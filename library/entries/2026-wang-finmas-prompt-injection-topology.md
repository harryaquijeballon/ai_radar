---
slug: 2026-wang-finmas-prompt-injection-topology
title: "FinMAS: Evaluating Indirect Prompt Injection in Financial Multi-Agent Systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.35728
canonical_ids: ["arxiv:2612.35728"]
publisher_or_author: "Shuquan Wang, Erfan Pirmorad, Jack Ji"
published: 2026-12-23
captured: 2026-12-24
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  Lens 6 (reproducibility, security and governance): a 57-task benchmark
  showing that moving from a single agent to a multi-agent team changes
  prompt-injection exposure in a non-obvious, measured way — attack success
  on Claude Sonnet 4 rose from 36% to 73% under a team topology — a concrete,
  actionable warning rather than governance commentary.
---

# FinMAS: Evaluating Indirect Prompt Injection in Financial Multi-Agent Systems

## Summary

LLM agents increasingly work in teams, where some agents read untrusted
external data and more-privileged agents take consequential actions. The
paper studies how this division of labor affects exposure to indirect
prompt injection — an attacker hiding instructions in data an agent reads.
The authors introduce FinMAS, a benchmark of 57 realistic financial-agent
tasks across five areas, each paired with injection attacks and scored by a
deterministic change in environment state; every task runs on a single agent
and on three multi-agent topologies. They decompose attack success into
*reach* (whether the injected instruction reaches the privileged agent) and
*obedience* (whether that agent acts on it). Key finding: moving to a team
lowers reach but raises obedience, because a relayed instruction looks like
a trusted colleague's request rather than external data — on Claude Sonnet
4, attack success rose from 36% to 73%. The obedience increase held for two
of three models from different vendors; the third already obeyed as a
single agent (unverified in detail: which specific model was the exception
was not confirmed beyond this summary). Standard ported defenses reduce the
attack but do not eliminate it, per the authors.

## Why it matters

A direct, quantified warning for anyone designing privilege-separated
multi-agent systems: team architecture does not automatically improve
security against prompt injection, and whether it helps or hurts has to be
measured on the actual configured system rather than inferred from a
model's single-agent robustness.

## Verification notes

Read via the arXiv abstract page only (full PDF not fetched); the fetch
tool paraphrased rather than quoted the abstract verbatim. The 36%→73%
figure and the "two of three models" finding are as stated in the abstract
and were not independently corroborated against the paper body, so
verification is partial; the identity of the exception model is flagged
unverified above.

## Updates

None yet.

## Related entries

None yet.
