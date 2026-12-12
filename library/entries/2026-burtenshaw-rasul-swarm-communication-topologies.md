---
slug: 2026-burtenshaw-rasul-swarm-communication-topologies
title: "Swarms, Solos, Messageboards, and Artifactory: When Does It Help to Let a Swarm Talk?"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://huggingface.co/blog/training-swarms-part-2
canonical_ids: []
publisher_or_author: "Ben Burtenshaw, Kashif Rasul — Hugging Face"
published: 2026-12-11
captured: 2026-12-12
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  High on lens 1 (agent architecture and orchestration): names concrete
  communication-topology trade-offs (fact-forwarding board vs. open debate
  vs. coordinator vs. blackboard) against a token-matched evaluation
  ladder that credits independent-attempt baselines, backed by a
  reproduced laptop-scale ablation that isolates when shared information
  actually helps — a pattern with stated trade-offs and evidence, not an
  opinion piece.
---

# Swarms, Solos, Messageboards, and Artifactory: When Does It Help to Let a Swarm Talk?

## Summary

This is Part 2 of a Hugging Face series on building agent swarms. The
authors ask when letting agents communicate improves results versus just
spending extra compute, using an equal-token-budget "ladder" (from He et
al., arXiv:2611.32606) that compares a team against independent attempts
at the same cost: beating one solo attempt (Level 1), beating a
majority vote across as many independent attempts as the team's tokens
would buy (Level 2), and beating pass@n at matched cost, which credits an
independent group whenever any attempt is correct (Level 3). On
HiddenBench, a fact-forwarding protocol scored 95.9% (about 31 points
above the independent pass@n baseline) using 6.2 attempts' worth of
tokens; an ordinary blackboard, which only beat the independent vote and
fell well short of pass@n, scored 36.9%. When agents shared evenly split
facts (DocSweep) or private information, communication helped; when all
agents already saw the same information, debate, a blackboard, and a
coordinator all scored at or below the token-matched vote across six
benchmarks on Qwen3.5-9B — multiple agents voting for the same decoy was a
named failure mode. A laptop-scale reproduction (Qwen3-4B, 4-bit, 60
held-out HiddenBench questions) confirmed the pattern: with split
evidence, a visible board beat the independent vote by 16.7 points; with
shared evidence, the team beat the vote by 18.3 points, but hiding the
board (while keeping the same facts available) dropped the score sharply,
showing that reading teammates' messages — not just having access to more
facts — drove the gain.

## Why it matters

Gives builders of multi-agent systems a concrete, evidence-backed answer
to "should these agents talk to each other?": communication pays off when
agents hold complementary information, and often doesn't — or actively
hurts — when they already share the same inputs and mainly vote. The
token-matched evaluation ladder itself (solo vs. matched-cost vote vs.
pass@n) is a transferable method for avoiding the common mistake of
judging a multi-agent system against an unfairly cheap baseline.

## Verification notes

Claims traced to the full Hugging Face blog post (huggingface.co/blog/
training-swarms-part-2, by Ben Burtenshaw and Kashif Rasul, published
11 December 2026). The HiddenBench and DocSweep headline figures are
attributed in the post itself to He et al. (arXiv:2611.32606) and are
flagged there as not independently reproduced by the authors; the
laptop-scale ablation (Qwen3-4B, 60 questions) is the authors' own,
smaller-scale experiment, explicitly caveated as such. No further
independent corroboration was attempted this run.

## Updates

None yet.

## Related entries

None yet.
