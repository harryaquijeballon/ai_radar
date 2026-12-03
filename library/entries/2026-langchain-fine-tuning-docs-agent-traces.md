---
slug: 2026-langchain-fine-tuning-docs-agent-traces
title: "Fine-tuning an open model on our docs agent's traces"
status: accepted
domains: [ai_engineering]
source_type: commentary
source_url: https://www.langchain.com/blog/fine-tuning-an-open-model-on-our-docs-agents-traces
canonical_ids: []
publisher_or_author: "LangChain Labs"
published: 2026-12-02
captured: 2026-12-03
relevance:
  social_science: n/a
  ai_engineering: medium
verification: partial
rationale: >-
  On lens 1 (agent architecture) and lens 7 (AI-assisted development) with
  a quantified three-way comparison of fine-tuning methods and a production
  A/B result; scored medium rather than high because it is framework-vendor
  content promoting LangChain's own stack, discounted per
  profiles/ai_engineering/sources.md.
---

# Fine-tuning an open model on our docs agent's traces

## Summary

LangChain Labs describes replacing the model behind Chat LangChain (their
documentation-answering agent) with a fine-tuned version of GLM 5.3 Flash,
trained on the agent's own production traces. They compared three
fine-tuning methods against the base model: supervised fine-tuning (SFT)
from a larger GLM 5.3 teacher, GRPO (a reinforcement-learning method), and
"answer-only" DPO (a preference-tuning method trained only on final
answers, not full trajectories). Training tasks were built from
production traces grouped into usage patterns, split into a held-out
benchmark of 128 questions (78 selected because the base model struggled on
them), scored 1/0/−0.5 for correct/short/confidently-wrong and averaged
over 8 attempts.

Reported results (unverified beyond the source; vendor's own benchmark):
- Base GLM 5.3 Flash: 0.679; answer-only DPO (deployed): 0.735; GPT-6.1 Sol
  cited at 0.748.
- Gains over base: answer-only DPO +0.056, SFT +0.052, GRPO +0.037,
  self-distillation +0.014.
- Cost: the fine-tune is reported ~83% cheaper than GPT-6.1 Sol ($12 per
  1,000 questions vs. $20 for the previously deployed Gemini 3.5 Flash
  Lite; base GLM costs $9).
- In a three-way production traffic split scored by LangSmith online
  evals: the fine-tune led on groundedness every day of the test; answered
  about twice as slowly as the Gemini variant it replaced; follow-up
  questions occurred in 36% of threads vs. 41% for Gemini; a model-judge
  preferred a GLM variant in 82% of 119 substantive comparisons.
- SFT and GRPO substantially increased tool-call counts per question (SFT's
  student: 14.5 calls vs. 5 for base); DPO added far fewer extra tool calls
  (+33%) while still improving the benchmark score.

## Why it matters

A concrete, quantified comparison of three fine-tuning strategies
(SFT/GRPO/answer-only DPO) for a production LLM agent, including the
counter-intuitive finding that the cheapest-to-apply method (answer-only
DPO on final answers, not full trajectories) won on both benchmark score
and tool-call efficiency. Directly transferable to anyone deciding how to
fine-tune an open model from an existing agent's own traces.

## Verification notes

Fetched and read directly at the cited LangChain blog URL; figures are
traced to the source. This is vendor content promoting LangChain's own
agent stack and benchmark (built and scored by LangChain itself, not an
independent evaluator) — verification is "partial" and relevance capped at
medium per the source's vendor-promotion discount in
profiles/ai_engineering/sources.md. No independent corroboration of the
cost or benchmark figures was attempted.

## Updates

None yet.

## Related entries

None yet.
