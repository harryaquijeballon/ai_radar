---
slug: 2026-go-swelsp-symbol-indexed-navigation
title: "SWELSP: Symbol-Indexed Navigation for Efficient Coding Agents"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.29124
canonical_ids: ["arxiv:2612.29124"]
publisher_or_author: "Gwihwan Go, Yujue Wang, Chijin Zhou, Quan Zhang, Zhenpeng Chen, Yu Jiang — arXiv preprint (cs.AI, cross-listed cs.MA); ICLR 2027"
published: 2026-12-17
captured: 2026-12-21
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  A concrete, no-extra-dependency tool-interface pattern (symbol identifiers
  surfaced in an agent's existing bash workflow via LSP) with quantified
  cost reductions on standard coding-agent benchmarks — usable for lens 1/2/3
  (architecture, context engineering, tool use) this quarter.
---

# SWELSP: Symbol-Indexed Navigation for Efficient Coding Agents

## Summary

The paper addresses coding agents' heavy token spend on text-search and
line-based code reading, which often requires follow-up queries to resolve
symbol definitions and relationships. Existing fixes add auxiliary models
or separate analysis pipelines, and navigation tools are not reliably used
even when offered. SWELSP connects the Language Server Protocol to agents'
existing bash-based workflows by adding symbol identifiers to bash output so
agents can directly request definitions and references, without extra
dependencies. Key claims (unverified beyond the fetched abstract): on
SWE-bench Multilingual and SWE-QA, SWELSP reduces API cost by 10.1%–21.3%
and 19.8%–29.6% respectively while maintaining task performance, mainly by
cutting intermediate searches and windowed reads; it has the lowest cost
per resolved task compared with Serena and AiderMap when run inside
OpenHands.

## Why it matters

Gives builders a low-overhead way to cut coding-agent token cost without
sacrificing task performance, by exposing existing LSP-derived symbol
information through a channel (bash output) agents already use — directly
applicable to any coding-agent harness this quarter.

## Verification notes

Claims traced to the fetched arXiv abstract page (mechanism, benchmarks,
and the specific cost-reduction ranges and comparison to Serena/AiderMap).
Verification is `partial`: figures come directly from the source text as
fetched; no independent corroboration or full-text read was attempted this
run.

## Updates

None yet.

## Related entries

None yet.
