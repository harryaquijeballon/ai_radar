---
slug: 2026-allenai-dr-tulu2-deep-research-agent
title: "DR Tulu 2"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://huggingface.co/blog/allenai/dr-tulu2
canonical_ids: []
publisher_or_author: "Ai2 (Allen Institute for AI) — Hugging Face blog"
published: 2026-12-01
captured: 2026-12-02
relevance:
  social_science: low
  ai_engineering: high
verification: verified
rationale: >-
  Squarely on lens 1 (agent architecture) and lens 8 (reliable research
  products): a reproducible, quantified method (DR-Anything simulated search
  environments) for training deep-research agents at a fraction of live-web
  cost, with concrete sim-to-live transfer evidence.
---

# DR Tulu 2

## Summary

Ai2 released DR Tulu 2, an open 4B-parameter deep-research (DR) agent, together
with DR-Anything, a framework for automatically building simulated training
environments for such agents, trained without distillation. Instead of
training against live commercial search APIs, DR-Anything builds offline
search environments from a document collection and a handful of seed
questions: it generates training questions with reference answers or grading
rubrics, adds simulated web-like pages (including distracting results) to the
collection, and runs a deliberately weaker BM25 retriever that the authors say
encourages stronger information-seeking behavior. Reinforcement learning was
applied directly to Qwen3.5-4B across three environments in sequence (General
Web, Science, Finance), with a 128,000-token context and up to 150 tool calls
per attempt.

Reported results: simulated search cost about $17.52 versus $4,548 on the live
web for the same training run, and average search wait fell from 186 seconds
to 0.8 seconds. The model reports state-of-the-art results among open DR
agents on 9 of 10 benchmarks tested, averaging 9.7 points higher than Tongyi
DeepResearch with a page summarizer and more than 8 points higher than a DR
agent built on Nemotron 3 Super 120B-A12B. Agents trained in simulation
averaged 38.2 on live-web evaluations versus 35.4 for agents trained directly
on the live web — the authors report no observed sim-to-real gap. Average
performance rose from 30.8 (starting model) to 49.3 after all three training
stages. Against proprietary systems: with search, DR Tulu 2 scored 48.8 versus
65.7 for GPT-6.1 Sol; without search, 7.9 versus 37.3. It came within 0.9
points of the much larger open Qwen3.5-397B-A17B (49.3 vs. 50.2).

## Why it matters

A directly reusable recipe for anyone building long-horizon research agents on
a budget: simulate the search environment instead of hitting live search APIs
during RL training, deliberately degrade the retriever to force better
search skills, and include distracting results so the training distribution
matches the live web. The reported absence of a sim-to-real gap, if it holds
up outside Ai2's own benchmarks, removes a common objection to simulation-based
training for agentic systems — directly relevant to this profile's standing
interest in simulation harnesses for policy/research agents (lens 8).

## Verification notes

Fetched the Hugging Face blog post directly — the primary release
announcement. The summary traces to its stated method (DR-Anything simulated
environments, three-stage RL on Qwen3.5-4B) and headline figures (cost,
latency, benchmark scores). No independent corroboration was attempted beyond
the source text — first-reported result; the sim-to-live transfer claim and
comparison to proprietary models rely on Ai2's own benchmark suite.

## Updates

None yet.

## Related entries

None yet.
