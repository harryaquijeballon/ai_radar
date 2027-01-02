---
slug: 2026-kerbel-context-inheritance-coding-agents
title: "Context Inheritance: A Git-Native Architecture and Pre-registered Study of Repository Context for AI Coding Agents"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.49326
canonical_ids: ["arxiv:2612.49326"]
publisher_or_author: "Pavel Kerbel, Milana Kerbel, Vitali Abramov, Liat Abramov"
published: 2026-12-29
captured: 2027-01-02
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  Lens 2 (harness and context engineering): a pre-registered experiment on
  SWE-bench Verified testing a versioned, repo-native "Repository Context
  Layer," with an honest, hedged report of which effects held up
  (capability-gradient gains for weaker agents) and which did not survive
  multiple-comparison correction — the kind of evidence-backed, limitation-
  aware context-management pattern this profile's "high" tier calls for.
---

# Context Inheritance: A Git-Native Architecture and Pre-registered Study of Repository Context for AI Coding Agents

## Summary

The authors argue that AI coding agents keep relearning project constraints that repositories never record, and propose a "Repository Context Layer": agent-facing context stored in the repo, versioned with the code, deterministically discoverable, and written by agents only after human review. In a pre-registered experiment on SWE-bench Verified, a small local model benefited substantially from context written by a more capable model, but not from context it wrote itself — a "context inheritance" pattern the authors describe as looking like a capability gradient, while noting the evidence is not fully causal. For a frontier agent the gains were weaker: self-generated lessons helped somewhat on constraint-sharing tasks, but that result did not survive multiple-comparison correction, so the authors report it as a direction rather than a confirmed effect. Exploratory results suggest a sharded context store the agent reads selectively beat a single monolithic file at about a third of the token cost, while on a broad random sample a frontier agent hit a resolve ceiling that no added context improved. (Figures and framing as stated in the paraphrased abstract; not independently re-derived from the full paper.)

## Why it matters

A practically adoptable pattern — version repository context as a first-class, human-reviewed artifact, write it with the strongest available model, and expect the most benefit for cheaper agents rather than frontier ones — backed by a pre-registered design that explicitly separates confirmed from unconfirmed effects, which is more trustworthy for research/policy product teams than the typical unvalidated harness-design post.

## Verification notes

Fetched directly from arXiv; abstract and metadata confirmed (v1 submitted 29 Dec 2026, within the discovery window; primary category cs.SE, no cross-lists listed). The pre-registration and multiple-comparison-correction framing are as stated in the abstract; the full experimental protocol and statistics were not independently re-derived from the full paper, hence `partial` verification.

## Updates

None yet.

## Related entries

None yet.
