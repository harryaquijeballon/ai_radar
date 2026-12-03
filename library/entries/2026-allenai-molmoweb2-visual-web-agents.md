---
slug: 2026-allenai-molmoweb2-visual-web-agents
title: "MolmoWeb 2: Advancing Open Visual Web Agents with Reinforcement Learning"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://huggingface.co/blog/allenai/molmoweb2
canonical_ids: []
publisher_or_author: "Ai2 (Allen Institute for AI)"
published: 2026-12-02
captured: 2026-12-03
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
license: "weights, data, training code and eval harness released (licence not stated on the post itself)"
rationale: >-
  High on lens 1 (agent architecture): a fully open, reproducible
  SFT-then-RL recipe for a visual web agent, with released weights, training
  data, code, and eval harness, plus quantified before/after RL results and
  a named mechanism (asynchronous judge-based RL, ~3x faster per step) a
  builder could adopt directly.
---

# MolmoWeb 2: Advancing Open Visual Web Agents with Reinforcement Learning

## Summary

Ai2 released MolmoWeb 2, a family of open visual web agents (4B–27B
parameters) built on the Qwen3.5 multimodal base model. Training has two
stages: supervised fine-tuning (SFT) on MolmoWebMix 2 (~34,000 browsing
trajectories covering more websites, harder tasks, multi-website workflows,
and refusal examples), followed by reinforcement learning in which the
agent attempts tasks on live websites and a model judge scores whether each
full attempt succeeded. The judge scores an entire browsing attempt in one
call rather than per screenshot, and an asynchronous training setup made
each RL step reportedly about 3x faster than a synchronous one. Adding
~4,000 one-step refusal examples during SFT raised refusal performance and
held through RL.

Reported quantified results (unverified against third parties; as stated by
Ai2):
- Online-Mind2Web (27B model): task success rose from 64.8% (after SFT) to
  75.3% (after RL); the 4B model reached 60.3%. Cited comparators: GLM-5.3-Flash
  70.7%, Claude Opus 4.6 65.8%.
- Odysseys (27B): perfect-completion rate rose from 37.8% to 46.0%, versus
  44.5% cited for Claude Opus 4.6.
- WebVoyager (27B): 94.2%, versus 95.4% cited for GLM-5.3-Flash.
- WebTailBench-Refusals (27B): refusal rate rose from 61.9% to 95.5% and held
  after RL.

Ai2 released model weights, training data, the data-generation pipeline,
training code, the evaluation harness, and a technical report, and
explicitly cautions that evaluation setups differ across the cited
third-party comparators, so cross-source comparisons should be read with
care.

## Why it matters

A directly reusable, fully open recipe for anyone building or evaluating
browser-using agents: the judge-per-attempt (not per-step) RL scoring
design and the measured ~3x async speed-up are concrete, adoptable
engineering choices, not just capability claims. The released eval harness
and training code let a builder reproduce or extend the comparison rather
than trust the leaderboard numbers alone — directly actionable for lens 1
(agent architecture) and lens 4 (evaluation).

## Verification notes

Fetched and read directly at the cited Hugging Face blog URL. All
quantified figures above are traced to that post, which itself links to a
separate technical report not independently fetched this run — treat the
report-level methodological detail as unverified beyond what the blog post
states. The source's own caveat about cross-source evaluation-setup
differences is preserved rather than smoothed into a stronger claim.

## Updates

None yet.

## Related entries

None yet.
