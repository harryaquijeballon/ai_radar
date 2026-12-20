---
slug: 2026-zhu-gonzalez-pluribusbench-multiparty-negotiation
title: "PluribusBench: Can AI Agents Competently Represent Your Interests in Multi-Party Negotiations?"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.29306
canonical_ids: ["arxiv:2612.29306"]
publisher_or_author: "Alan Zhu, Joseph E. Gonzalez — arXiv preprint (cs.MA)"
published: 2026-12-18
captured: 2026-12-20
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  A named benchmark (six environments, up to 20 agents, 3,600 games across
  six LLMs) that quantifies how poorly current agents advance their
  principal's interests in multi-party negotiation, with named failure
  modes and released logs — squarely lens 4 (evaluation design and
  failure-mode analysis).
---

# PluribusBench: Can AI Agents Competently Represent Your Interests in Multi-Party Negotiations?

## Summary

Language-model agents will increasingly act for users in situations where
their interests conflict with others' — scheduling, sales, diplomacy — but
prior evaluations mostly focus on group-level outcomes or only a few
parties. The authors introduce PluribusBench, six consensus-building
environments with up to 20 agents with different preferences negotiating in
real time. Across 3,600 games with six language models, the agents are poor
at advancing their own user's interests: reward-maximizing agents can be
exploited by strategically-prompted agents, and when every agent receives
strategic prompts, total reward drops sharply. Agents are also sensitive to
how prompts are framed and tend to favor early proposals — a bias that
simple programmatic agents can exploit. Newer models appear more robust,
though some older models outperform them in certain settings. The authors
also test mitigations, including self-play prompt optimization, and release
their logs. (unverified: the specific per-model results and mitigation
effect sizes, beyond what the abstract states.)

## Why it matters

A concrete, quantified evaluation showing that current LLM agents are
exploitable and framing-sensitive in exactly the delegated, multi-party
settings (scheduling, negotiation, representation) that agentic products are
increasingly deployed into — a directly usable benchmark and failure-mode
catalogue for anyone evaluating whether an agent can be trusted to act on a
principal's behalf (lens 4), with released logs enabling independent
scrutiny.

## Verification notes

Claims traced to the arXiv abstract page content as fetched (benchmark
design, scale — 3,600 games, six models — and the qualitative findings on
exploitability and framing sensitivity). Verification is `partial`: the
headline findings are stated directly in the source, but no independent
corroboration of the per-model results or mitigation experiments was
attempted — a single, newly posted working paper with no independent
replication yet.

## Updates

None yet.

## Related entries

None yet.
