---
slug: 2026-langchain-raven-1-trajectory-eval-model
title: "raven-1: a model for evaluating agent trajectories"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://www.langchain.com/blog/raven-1-evaluating-agent-trajectories
canonical_ids: []
publisher_or_author: "LangChain"
published: 2026-12-16
captured: 2026-12-18
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  High on evaluation/deterministic guardrails (lens 4) and observability
  (lens 5): a purpose-built "trajectory model" that reads whole multi-
  million-token agent sessions (not truncated flat text), returns
  evidence spans for its verdicts, and reports a quantified cost/accuracy
  trade-off against a frontier LLM judge (about 90% of Opus 5.5's
  accuracy at roughly 450x lower cost) — directly actionable for anyone
  deciding whether full-trajectory LLM-judge evaluation is affordable at
  production scale. Discounted per the framework-vendor-promotion policy
  (LangChain's own product, no independent benchmark yet), but the stated
  trade-off and training-data disclosure (zero customer-trace retention)
  are concrete enough to clear the bar.
---

# raven-1: a model for evaluating agent trajectories

## Summary

LangChain released `raven-1`, a "Trajectory Model" purpose-built to
evaluate full agent-session trajectories (including subagents and tool
calls) cheaply enough to run on every production run — available in
LangSmith Online Evaluators and on OpenRouter as `langchain/raven-1`.
Unlike general decision models that read a trajectory as flat text and
may truncate it, raven-1 is designed to analyze trajectories spanning
millions of tokens (the authors report sampling 700 threads from seven
internal agents, of which 22 exceeded 1M tokens and the longest reached
6.6M), answer multiple evaluation questions per pass (e.g., was the user
frustrated, did the agent loop), and return exact text-offset evidence
spans supporting each answer. It accepts LangSmith messages, OpenAI Chat
Completions/Responses, Anthropic Messages, and ATIF formats. The authors
state training used no customer traces and the model is zero-data-retention
(ZDR) compliant, deployed only in the US.

On the authors' internal benchmark (built from a suite of different
agents' trajectories, questions modeled on LangChain's own online evals),
raven-1 scores 77.3 at $1.14 per 1,000 trajectories, versus Claude Opus
5.5 as a reference judge at roughly 90% higher accuracy but about 450x the
cost — i.e., raven-1 delivers roughly 90% of Opus 5.5's accuracy at
roughly 1/450th the cost, with the authors reporting the cost/accuracy
advantage growing on longer trajectories. Pricing is $0.00075/request plus
$0.0025/million input tokens (20% rate beyond 200K tokens); free in
LangSmith Online Evaluators until 2026-12-31.

## Why it matters

For evaluation/deterministic guardrails (lens 4), the explicit
cost/accuracy trade-off against a named frontier-model judge (90% of
accuracy at ~1/450th the cost) gives builders a concrete reference point
for deciding whether a cheap, specialized evaluator model is a viable
substitute for full LLM-as-judge grading at the scale of every production
run — the core economic question behind "can we actually afford to
evaluate everything."

For observability (lens 5), the whole-trajectory (not-truncated,
multi-million-token) design and evidence-span outputs address a specific,
named failure mode of general-purpose judges on long agent sessions:
truncation silently dropping the evidence a verdict should be based on.

## Verification notes

Read via WebFetch summarization of the published post; the model's
design, training-data disclosure, and benchmark numbers are traced to the
source's own stated claims. No external corroboration is needed for the
source's own reported benchmark comparison; the 77.3-score/$1.14 figure is
self-reported by the vendor selling the product, and is presented as such.
Discounted per
`profiles/ai_engineering/sources.md`'s framework-vendor-promotion policy,
but the quantified, named-baseline comparison (vs. Claude Opus 5.5
specifically, not a vague "competitive" claim) distinguishes it from purely
promotional vendor posts rejected elsewhere in this library.

## Updates

- **2026-12-23** — Companion engineering deep-dive published the same week: "How we built raven-1 to evaluate million-token agent trajectories" (langchain.com/blog/how-we-built-raven-1-million-token-trajectories), covering implementation detail behind this entry's model; no new capability or benchmark claims beyond what is already summarized above.

## Related entries

- [2026-langchain-cli-for-coding-agents](2026-langchain-cli-for-coding-agents.md) — same company, same week, a companion CLI-design post for the agents whose trajectories raven-1 evaluates.
- [2026-langchain-company-coding-agent](2026-langchain-company-coding-agent.md) — companion reference architecture for the agents raven-1 is built to evaluate.
