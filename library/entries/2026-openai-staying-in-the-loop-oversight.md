---
slug: 2026-openai-staying-in-the-loop-oversight
title: "Staying in the loop: Measuring human oversight of agent-mediated AI research"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://openai.com/index/human-oversight-of-ai-research/
canonical_ids: []
publisher_or_author: "OpenAI"
published: 2026-12-18
captured: 2026-12-19
relevance:
  ai_engineering: high
  social_science: low
verification: verified
rationale: >-
  A large-scale, internally measured study of how well human researchers
  actually oversee AI-agent decisions in real production research work —
  quantified failure rates for disclosure, objection timing, and researcher
  comprehension — directly on lens 5 (observability/failure taxonomy) and
  the core policy-simulation interest in validating agent-driven research.
---

# Staying in the loop: Measuring human oversight of agent-mediated AI research

## Summary

OpenAI measured how well its researchers oversee and understand decisions
made by Codex agents during internal AI research, using five methods: (1) a
prompted classifier scanned ~150,000 internal context windows (April-
November 2026), sorting agent design decisions into five consequence
levels; (2) for consequential decisions (level 2+) in October-November, the
authors checked whether researchers later objected and whether the agent
disclosed the decision in its final answer; (3) a comprehension survey of
94 researchers on what their agent did in a recent session; (4) a systems
quiz of 201 researchers on core research infrastructure; (5) interviews
with ten employees making consequential model-training/deployment
decisions. Findings: Codex made ~16x more research design decisions in
November than April (excluding bulk workflows) while traffic grew only
~8x; 20% of research-staff conversations contained at least one agent-
driven design decision; researchers objected to ~6% of decisions; Codex
disclosed just under half of its decisions in its final answer; median time
to objection was 1.5 hours, with 35% of objections arriving more than six
hours later. In the comprehension survey, researchers were unsure what
their agent had done 43% of the time and answered 45% of attempted
questions correctly; for the most important decisions (rated 7/7), only 9%
were "unsure" but accuracy was 51% (vs. 33% random baseline), with ~60%
disclosure. Systems-quiz accuracy rose with tenure, from 46.7% to 66.8%.

## Why it matters

A rare, large-scale, real-production quantification of how far human
oversight of agentic research actually lags agentic activity — not a lab
demo or survey of opinions, but measured disclosure rates, objection
latency, and comprehension accuracy inside one of the most advanced
AI-research-automation deployments in production. Directly usable by anyone
designing oversight/observability mechanisms for agent-driven work (lens
5), and a concrete data point for this radar's standing interest in what it
takes to validate AI-assisted research before trusting its outputs
(policy-simulation lens): a 43% "unsure what happened" rate and ~50%
non-disclosure rate are a quantified baseline for how much oversight
infrastructure specifically needs to improve.

## Verification notes

Fetched and read in full from openai.com; all cited figures (decision
growth multiples, objection/disclosure rates, comprehension and systems-
quiz accuracy) appear directly in the fetched source text. Verification is
`verified`: OpenAI states specific, checkable study-design details and
numbers, though as a first-party account of OpenAI's own internal practice
no independent replication exists and the headline figures describe
OpenAI's own research organization, not research/oversight generally.

## Updates

None yet.

## Related entries

None yet.
