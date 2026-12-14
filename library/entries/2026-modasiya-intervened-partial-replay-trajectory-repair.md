---
slug: 2026-modasiya-intervened-partial-replay-trajectory-repair
title: "Intervened Partial Replay for Multi-Turn Agent Trajectory Repair"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.17271
canonical_ids: ["arxiv:2612.17271"]
publisher_or_author: "Hanav Modasiya, R. Patrick Xian, Ahmed Alaa, Reza Abbasi-Asl — arXiv preprint"
published: 2026-12-10
captured: 2026-12-14
relevance:
  social_science: n/a
  ai_engineering: medium
verification: partial
rationale: >-
  On-lens for lens 5 (observability and debugging, failure recovery): an
  offline-replay repair method that fixes a failing multi-turn agent
  trajectory via a localized instruction intervention from a separate
  agent, reported to lower inference cost and raise survival/success
  rates without retraining — a usable pattern, though evidence is a
  single paper's own reported gains without a named baseline comparison.
---

# Intervened Partial Replay for Multi-Turn Agent Trajectory Repair

## Summary

The authors treat AI-agent reliability in multi-turn tasks as a life-
testing problem: failures depend heavily on context and are hard to
predict at the start of a task. They propose fixing failures locally by
inserting instructions through agent-agent interaction, using an offline
replay method with best-of-N sampling to generate instruction
interventions that change the agent's later behavior and repair the
trajectory. The intervention is carried out by a separate agent, so the
original (failing) agent is never asked to repair itself. Using one
localized feedback signal placed near the point where the failure begins
is reported to lower inference cost and improve both success rate and
turn-indexed survival on existing long-horizon agent tasks, without
changing the underlying model. The authors suggest the results can
inform the design of verbalized controls for multi-agent systems.

## Why it matters

A concrete alternative to full-trajectory retries or self-repair prompts
for fixing a failing long-horizon agent run: intervene once, locally, via
a separate "repair agent," near where the failure actually starts, rather
than restarting or asking the original agent to fix itself — directly
relevant to anyone building retry/recovery logic for multi-step agent
pipelines (lens 5).

## Verification notes

Claims traced to the arXiv abstract page (arXiv:2612.17271, v1 submitted
10 December 2026; primary category cs.AI, cross-listed cs.CL, cs.MA). The
page's full abstract exceeds this tool's quoting limits, so the summary
above is a paraphrase; the fetched summary did not disclose a specific
quantified improvement figure or named baseline, only a qualitative
"lowers cost, improves success/survival" claim, which is why relevance is
scored medium rather than high despite being squarely on-lens. No
independent corroboration was available or attempted beyond the source
text. Verification: `partial`.

## Updates

None yet.

## Related entries

None yet.
