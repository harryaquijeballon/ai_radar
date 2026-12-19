---
slug: 2026-benallal-smolswarm-self-distillation
title: "SmolSwarm: learning to collaborate through self-distillation"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://huggingface.co/blog/smolswarm
canonical_ids: []
publisher_or_author: "Loubna Ben Allal, Lewis Tunstall, Edward Beeching, Carlos Miguel Patino, Amine Dirhoussi, Leandro von Werra — Hugging Face blog"
published: 2026-12-17
captured: 2026-12-19
relevance:
  ai_engineering: high
  social_science: n/a
verification: verified
rationale: >-
  A concrete multi-agent-collaboration training technique (self-distillation
  on filtered successful team trajectories) with quantified efficiency and
  accuracy gains across team sizes and two math benchmarks, including a
  controlled comparison showing individual-solution fine-tuning hurts team
  performance — lens 1.
---

# SmolSwarm: learning to collaborate through self-distillation

## Summary

Hugging Face researchers fine-tuned Qwen3.5-9B on its own successful
multi-agent team trajectories (a form of self-distillation) to improve how
agents collaborate via a shared message board, testing teams of up to 16
agents on math benchmarks. They filtered ~18,000 swarm trajectories down to
4,119 that were correct, high-quality, and showed genuine collaboration,
then ran full-parameter fine-tuning computing loss only on each agent's own
responses. Results: four SmolSwarm-9B agents reached 76.0% accuracy on AoPS
Bench using ~75,600 output tokens, versus 74.6% for sixteen base-model
agents using ~360,000 tokens — roughly a 4.8x token reduction for
comparable accuracy. On SmallMath, four-agent team accuracy rose from
80.5% to 85.2%; the advantage grew on harder problems, reaching an 11.2
percentage-point gain over the base model with sixteen agents. In a
control, fine-tuning on individual (non-team) solutions instead lowered
four-agent team accuracy from 69.8% to 60.6%, while the collaborative
training raised it — showing the gain comes specifically from training on
team collaboration data, not just more fine-tuning. (unverified: full
per-team-size results beyond the headline four- and sixteen-agent figures.)

## Why it matters

A concrete, quantified demonstration that fine-tuning on an agent's own
successful team trajectories (rather than its individual solutions)
specifically improves multi-agent collaboration efficiency and accuracy —
a transferable technique and a useful negative control (individual-solution
fine-tuning actively hurts team performance) for anyone building or
training multi-agent systems (lens 1).

## Verification notes

Fetched and read in full from huggingface.co; the method (trajectory
filtering, training-loss design) and all cited accuracy/token figures
appear directly in the fetched source text. Verification is `verified`:
the publisher states specific, checkable benchmark numbers directly,
including a controlled comparison against individual-solution fine-tuning,
though as a first-party write-up no independent replication exists yet.

## Updates

None yet.

## Related entries

None yet.
