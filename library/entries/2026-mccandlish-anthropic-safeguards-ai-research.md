---
slug: 2026-mccandlish-anthropic-safeguards-ai-research
title: "Expanding our safeguards on AI research"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://www.anthropic.com/news/expanding-safeguards-ai-research
canonical_ids: []
publisher_or_author: "Sam McCandlish — Anthropic"
published: 2026-12-18
captured: 2026-12-19
relevance:
  ai_engineering: high
  social_science: medium
verification: partial
rationale: >-
  A concrete, named set of controls (blocking model assistance with LLM
  pretraining R&D, waiting periods before capabilities research, external
  evaluator access, a disclosure call to all frontier developers) with a
  reported measured side-effect on one eval — lens 6 (reproducibility,
  security and governance), with a secondary competition/regulation angle
  for social science.
---

# Expanding our safeguards on AI research

## Summary

Anthropic announced it will block Claude, starting with its next Opus
model, from helping with LLM pretraining work (data, tokenizers,
architectures, optimizers, scaling) at all model sizes; blocked requests in
its apps automatically fall back to an earlier Claude model, and API
developers can opt in to the block. Since Claude Fable 5.2, training
changes (not request-triggered) have aimed to slow the models' improvement
specifically at LLM research and development; non-LLM work (financial
models, recommendation systems, fraud prevention) is not targeted, though
the blocks may still flag some legitimate LLM-related work. Anthropic
frames the risk as "compute multipliers" — algorithmic efficiency gains that
are hard to contain because they spread via papers, leaks, code, and staff
moves — and argues AI is getting better at finding these, risking
dangerous-model proliferation and progress outpacing human oversight.
Anthropic disclosed that an earlier (June) safeguard silently weakened some
responses, which it says was the wrong choice, and has since changed the
safeguard to visibly fall back to an older model instead. In an internal
evaluation, Fable 5.2 with the training changes scored 1,137 on an honesty
metric versus 1,118 without them, and 86.7 vs. 87.3 on a "no wrong fact
stated" score; coding and general ML scores were within noise. Anthropic's
own internal research models are exempt from these limits, but the company
says it guards, tests, and slows its own discoveries instead: it has
delayed its next major pretraining run by at least six weeks, is testing a
14-day waiting period before using new frontier models for capabilities
research, and gives external evaluators employee-like access. It calls for
industry-wide rules (roughly 60-90 day waiting periods, government power to
block training runs/releases) and for every frontier developer to disclose
how its released models could accelerate AI research and what it is doing
about that. (unverified: the specific eval's full methodology beyond the
reported scores.)

## Why it matters

A rare case of a frontier lab naming concrete, falsifiable internal controls
(a specific blocked-capability list, a measured eval-score delta from the
safety intervention, a disclosed and corrected past mistake) rather than
only a governance statement of intent — directly usable as a reference
point for anyone evaluating what "safeguards on AI accelerating AI
research" can concretely look like (lens 6), and relevant background for
AI-compute competition/regulation debates (social-science lens 4), given the
explicit US-China framing of the risk.

## Verification notes

Fetched and read in full from anthropic.com; the safeguard mechanisms, the
disclosed June mistake, and the cited eval-score figures appear directly in
the fetched source text. Verification is `partial`: the specific numeric
eval scores are traceable to the source, but the underlying evaluation
methodology and the causal claim that training changes (vs. other factors)
produced the measured deltas were not independently checked — a first-party
account of Anthropic's own internal practice and evaluation.

## Updates

None yet.

## Related entries

None yet.
