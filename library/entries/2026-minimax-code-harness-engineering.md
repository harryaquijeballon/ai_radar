---
slug: 2026-minimax-code-harness-engineering
title: "MiniMax Code: Harness Engineering for Agent Efficiency"
status: provisional
domains: [ai_engineering]
source_type: primary
source_url: https://arxiv.org/abs/2612.13801
canonical_ids: ["arxiv:2612.13801"]
publisher_or_author: "MiniMax Code (Bowen Mao et al., 42 contributors) — arXiv preprint (cs.SE, cross-listed cs.AI)"
published: 2026-12-08
captured: 2026-12-11
relevance:
  social_science: n/a
  ai_engineering: high
verification: unverified
rationale: >-
  A controlled comparison running the same model across eight coding
  harnesses on 230 tasks, showing top-tier success rates converge while
  per-task token cost varies nearly threefold, and naming a three-layer
  efficiency framework (token, attention, leverage) — a transferable
  harness-design vocabulary (lens 1/2), reported here with the vendor
  caveat that the efficiency-parity claim is self-benchmarked.
---

# MiniMax Code: Harness Engineering for Agent Efficiency

## Summary

The paper challenges the view that agent harnesses are minor wrappers
around a model. Running the same model across eight coding harnesses on
230 tasks, the authors find top-tier success rates converge while
per-task token cost varies by nearly threefold. They define whole-system
efficiency as accepted work per unit of scarce resource, subject to a
quality threshold, organized into three layers: token efficiency (avoiding
repeated re-reading of context), attention efficiency (reducing the
developer's need to supervise multiple agent windows, via asymmetric
coordination between models), and leverage efficiency (packaging proven
workflows into reusable skills, plugins, and "Mini Apps" that benefit
future tasks). The authors report that MiniMax Code matches Claude Code's
quality on the Pareto frontier while using 57% fewer tokens, and that it is
open-sourced under the MIT license.

## Why it matters

The three-layer efficiency vocabulary (token/attention/leverage) is a
reusable way to reason about where a coding-agent harness's real cost
lives beyond the model call itself (lens 1, 2), independent of whether
MiniMax Code's own headline comparison against Claude Code holds up —
which this entry treats as a vendor self-benchmark, not an independently
verified result.

## Verification notes

Claims traced to the arXiv abstract page (source directly fetched); the
230-task, eight-harness comparison and the "57% fewer tokens, matching
quality" headline are the authors' own reported results for their own
product (MiniMax Code), with no independent reproduction available.
Verification: `partial`; the vendor-authorship caveat in the rationale
applies to the comparative efficiency claim specifically.

## Updates

None yet.

## Related entries

None yet.
