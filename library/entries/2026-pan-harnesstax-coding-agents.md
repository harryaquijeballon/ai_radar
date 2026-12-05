---
slug: 2026-pan-harnesstax-coding-agents
title: "HarnessTax: How Much Does the Harness Matter for Coding Agents?"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.05657
canonical_ids: ["arxiv:2612.05657"]
publisher_or_author: "Melissa Z. Pan, Shuo Yang, Negar Arabzadeh, Wei-Lin Chiang, Ion Stoica, Matei Zaharia — arXiv preprint (cs.AI/cs.SE)"
published: 2026-12-03
captured: 2026-12-05
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  First systematic study isolating harness design (vs. model) effects on
  coding-agent cost and success, with a component-by-component ablation
  across three production harnesses and eight models — directly usable for
  lens 2 (harness and context engineering): names specific cost drivers
  (system prompt, tool definitions, resent context) and shows minimal
  harnesses can match or beat feature-rich ones on the cost-success frontier.
---

# HarnessTax: How Much Does the Harness Matter for Coding Agents?

## Summary

A systematic study of how production coding-agent harnesses — and their
individual components — affect cost and success rate, holding the model
fixed. Eight models were run across three production harnesses (Claude
Code, Codex, and Pi) on four benchmarks (SWE-bench Lite, Terminal-Bench 2.0
and 4.0, and Terminal-Bench Science 0.1), with five harness components
modified one at a time to isolate their effect. Headline findings: for a
fixed model, the harness barely changes success rate but substantially
changes cost — the "harness tax" — with much of the extra cost coming from
the system prompt, tool definitions, and context resent with every model
call. With Claude Fable 5 on Terminal-Bench 4.0, Claude Code cost 2.1x as
much as Pi with no statistically detectable difference in success. Enabling
subagents in Codex raised cost 3.0x on Terminal-Bench 2.0 without improving
success. Pi, which exposes only four tools, sat on the cost-success Pareto
frontier across every benchmark tested. Models also performed competitively
outside their own provider's harness, often at lower cost.

## Why it matters

A directly actionable result for harness design (lens 2): feature-richness
and tool count add cost without reliably buying success, so builders of
agentic research/policy pipelines should budget harness complexity against
measured cost-success trade-offs rather than assuming more tools or
subagents help. The component-ablation method (varying one harness element
at a time, holding the model fixed) is itself a reusable evaluation pattern
for anyone choosing or designing a harness.

## Verification notes

Fetched directly from the arXiv abstract page (arXiv:2612.05657, submitted
2026-12-03). All quantitative claims above (the 2.1x and 3.0x cost figures,
the Pareto-frontier claim for Pi, and the cross-harness portability finding)
are traced to the abstract text fetched from the primary source. No
independent corroboration was attempted or available for these
first-reported figures; this is the paper's own novel empirical
contribution. Full paper (per-component breakdown, statistical tests) not
read at capture — upgrade path: read the full PDF for the five-component
ablation detail.

## Updates

None yet.

## Related entries

None yet.
