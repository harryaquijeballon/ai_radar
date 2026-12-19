---
slug: 2026-belkada-qwen4-harness-adapters
title: "The finest Qwen4 harness adapters: a single LoRA adapter for efficient agentic coding at every reasoning level"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://huggingface.co/blog/qwen4-harness-adapters
canonical_ids: []
publisher_or_author: "Younes Belkada, Ben Burtenshaw, Nathan Habib, Lysandre Debut, Joel Niklaus, Lewis Tunstall — Hugging Face blog"
published: 2026-12-18
captured: 2026-12-19
relevance:
  ai_engineering: high
  social_science: n/a
verification: verified
rationale: >-
  A concrete harness-engineering technique (one LoRA adapter trained across
  three reasoning-effort levels at once, via GRPO) with quantified
  before/after token and accuracy figures across two benchmarks, plus a
  stated failure mode (per-level adapters don't transfer across effort
  settings) — lens 2.
---

# The finest Qwen4 harness adapters: a single LoRA adapter for efficient agentic coding at every reasoning level

## Summary

Hugging Face trained a single LoRA "harness adapter" (Qwen4-35B-A3B-pi-
adapted) for the Pi coding agent, using reinforcement learning (GRPO via
TRL's AsyncGRPOTrainer) on the hard subset of UltraTerminal, with each
training step running the same tasks at all three reasoning levels (low,
high, xhigh) and averaging the three losses — aiming for "one adapter for
all three reasoning levels" rather than training a separate adapter per
level as prior work did. On SWE-bench Pro Hard, the adapter at high effort
uses 21% fewer output tokens per solved attempt than the base model at low
effort while both reach a 69.3% solve rate (avg@3) at high effort. The
chosen checkpoint (step 140) averages 0.4 points lower accuracy than the
base model across six benchmark-effort settings while using 19% fewer
output tokens per solved attempt; the largest single accuracy drop was 4.5
points (Terminal-Bench 2.1, low effort), and 95% bootstrap intervals for
the accuracy differences included zero in all six comparisons. On tasks
both models solved at the same effort, output tokens fell 9-11%
(Terminal-Bench 2.1) and 19-33% (SWE-bench Pro). The authors tested
variants (removing GRPO's standard-deviation normalization, effort-
dependent length penalties) but found the simplest baseline gave the best
accuracy/token-savings balance. Earlier adapters trained at a single
reasoning level did not reliably transfer gains to other levels; this
multi-level training approach is the stated fix. (unverified: full
six-benchmark-effort table beyond the headline comparisons cited.)

## Why it matters

A specific, reusable harness-engineering pattern — train one adapter across
all reasoning-effort settings simultaneously rather than one per setting —
with quantified token-savings and near-neutral accuracy impact, plus a
clearly named failure mode of the prior (single-level) approach. Directly
extends this library's existing harness-adapter entry with a materially
different technique and new benchmark results (lens 2: "names mechanisms
and when to use them").

## Verification notes

Fetched and read in full from huggingface.co; the training method and all
cited percentage/point figures appear directly in the fetched source text.
Verification is `verified`: the publisher states specific, checkable
benchmark numbers and confidence-interval caveats directly, though as a
first-party technique write-up no independent replication exists yet.

## Updates

None yet.

## Related entries

[2026-huggingface-harness-adapters-lora](2026-huggingface-harness-adapters-lora.md) — related: an earlier, differently-trained harness-adapter technique (single reasoning level per adapter) on the same general approach.
