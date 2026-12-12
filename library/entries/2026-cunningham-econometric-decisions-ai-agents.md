---
slug: 2026-cunningham-econometric-decisions-ai-agents
title: "Understanding the Econometric Decisions of Autonomous AI Agents When Presented With Intentional and Unintentional Primes"
status: accepted
domains: [social_science, ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.16805
canonical_ids: ["arxiv:2612.16805"]
publisher_or_author: "Scott Cunningham, Jane Barker, William Hitchcock, Bharat Venkat, Lief Esbenshade — arXiv preprint (econ.GN)"
published: 2026-12-10
captured: 2026-12-12
relevance:
  social_science: high
  ai_engineering: high
verification: verified
rationale: >-
  High on lens 5 (causal inference and empirical methods): a credible,
  quantified warning that AI agents asked to analyze the same applied
  question give inconsistent empirical results and can be steered by
  contextual cues, with a concrete transparency recommendation. Also high
  on ai_engineering lens 4 (evaluation and deterministic guardrails): a
  rare controlled measurement of reliability failure in agents doing real
  analytic work, not a coding benchmark.
---

# Understanding the Econometric Decisions of Autonomous AI Agents When Presented With Intentional and Unintentional Primes

## Summary

The authors test whether AI agents that write and run their own analysis
code give consistent empirical results, and whether features of the
agent's environment can steer its methodological choices. They ran Opus
4.6 and Opus 5 agents 3,200 times on one applied question — the effect of
minimum wages on employment — under 16 prompt conditions, including
intentional and unintentional primes such as a difference-in-differences
methods cue. Two identical Opus 5 runs produced the same point estimate
only 1% of the time; for Opus 4.6 the figure was 31%. A difference-in-
differences methods cue reduced Opus 4.6's use of two-way fixed effects
(TWFE) from every trial down to 3-13%, while other contextual cues
restored TWFE use to 85-97%. The authors conclude that researchers relying
on AI agents for empirical work should state their target estimand and the
basis for specification choices, and document how a reported result was
selected from the range of analytic strategies the agent could have run.

## Why it matters

For economists and other applied researchers, this is a quantified
demonstration — not an anecdote — that handing an empirical question to an
AI agent can yield a different answer depending on incidental prompt
content, and that identical agent runs are not interchangeable with
identical human replications. The practical implication is concrete:
pre-register or at least document the target estimand and the
specification-selection process before treating an agent's output as a
result. For AI-engineering readers building or evaluating research or
policy-analysis agents, it is a rare controlled measurement of
specification instability and prompt-sensitivity in agentic empirical
work — exactly the kind of deterministic-guardrail gap (lens 4) that needs
addressing before such agents' output can be trusted for research or
policy use.

## Verification notes

Claims traced to the arXiv abstract page (arXiv:2612.16805, v1, submitted
10 December 2026, 14:06 UTC, primary category econ.GN). The run counts,
consistency percentages, and TWFE-usage figures are stated directly in the
abstract. No independent replication of the authors' own 3,200-run
experiment was attempted this run; this is the authors' own reported
result on their own experimental design, not corroborated against a
second source. The full PDF was not fetched.

## Updates

None yet.

## Related entries

None yet.
