---
slug: 2026-prieto-epoch-evidence-distillation
title: "Evidence of distillation in AI models' outputs"
status: accepted
domains: [ai_engineering, social_science]
source_type: primary
source_url: https://epoch.ai/publications/evidence-of-distillation
canonical_ids: []
publisher_or_author: "Samuel Prieto, Vanessa Bates Ramirez — Epoch AI"
published: 2026-12-18
captured: 2026-12-19
relevance:
  ai_engineering: medium
  social_science: low
verification: partial
rationale: >-
  An independent, methodologically transparent technique for detecting
  output-similarity (and hence possible distillation) between 131 models
  from different labs, with named caveats about what it can and can't prove
  — useful evaluation/governance background (lens 6 ai_engineering) and
  minor context for the AI-compute competition debate (lens 4 social
  science), though not itself a policy-actionable result.
---

# Evidence of distillation in AI models' outputs

## Summary

Epoch AI compared the text outputs of 131 models from US, Chinese, and
French labs across four task sets (Legal, Science, Fiction, Python). For
each model they trained a small "analog language model" on its responses,
then tested how well each analog predicts other models' text — better
prediction implies more similar writing. After adjusting for overall
predictability, they combined similarity scores with release dates to
infer a possible direction of influence. Findings: Kimi K3 and GLM-5.3
write most like Anthropic's Claude Fable 5; MiniMax M3.1 Flash resembles
OpenAI's GPT-5.6 models; ByteDance models resemble mainly each other; most
US frontier models resemble their own lab's predecessors; Alibaba's Qwen
models and DeepSeek-V4-Pro show mixed or domain-dependent patterns. The
authors are explicit about limitations: similarity does not prove
distillation, direction is only inferred from release dates, and writing
similarity doesn't necessarily imply capability similarity. They note
distillation is contested — OpenAI and Anthropic have accused Chinese firms
of unauthorized use of their outputs, and US security agencies frame it as
a strategic-leadership threat — and argue the method could add transparency
to that debate without establishing intent or the extent of any capability
transfer on its own.

## Why it matters

A rare independent (non-litigant) method for empirically comparing model
outputs across labs without needing access to private training data,
useful background for anyone evaluating distillation claims or designing
model-provenance/governance checks (ai-engineering lens 6); the underlying
US-China distillation dispute is also minor, non-actionable context for
AI-compute competition and export-control debates (social-science lens 4),
though the post itself draws no policy conclusion.

## Verification notes

Fetched and read in full from epoch.ai; the method, named model pairs, and
stated limitations are traced directly to the fetched source text.
Verification is `partial`: the method and results are clearly stated by the
publisher, but Epoch AI's own repeated caution that similarity cannot
establish distillation means the paper's load-bearing claim (whether
distillation actually occurred) is explicitly not demonstrated, only a
correlational input to that question.

## Updates

None yet.

## Related entries

None yet.
