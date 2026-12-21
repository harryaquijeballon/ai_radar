---
slug: 2026-badiaimompel-acumen-package-specific-skills
title: "acumen: optimizing package-specific agentic skills"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.27552
canonical_ids: ["arxiv:2612.27552"]
publisher_or_author: "Pau Badia-i-Mompel, Severin Dicks, Tim Treis, Fabian J. Theis, Anshul Kundaje — arXiv preprint (cs.AI, cross-listed cs.SE)"
published: 2026-12-16
captured: 2026-12-21
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  A validated, quantified method for authoring and optimizing package-
  specific agent skills — showing single-prompt-generated skills provide no
  real benefit while an iterative, feedback-driven optimization loop nearly
  doubles task success — directly usable for lens 2 (context/harness
  engineering) and lens 7.
---

# acumen: optimizing package-specific agentic skills

## Summary

The paper asks whether written "agent skills" that teach general-purpose
coding agents package-specific knowledge actually improve task performance
and whether agents reliably load them. The authors introduce acumen, which
develops and optimizes skills through iterative, quantitative evaluation
across agent models, measuring task success, skill loading, and execution
cost on curated tasks, then refining instructions from failure feedback
(optionally with wiki-style long-term memory); the best version is chosen
on validation tasks and tested on held-out instances. Applied to decoupler,
a Python omics-analysis package, skills were generated/optimized with two
different optimization models and tested on seven agent models from
Anthropic and OpenAI. Key claims (unverified beyond the fetched abstract):
single-prompt-generated skills gave no significant improvement over no
skill at all; with Claude Fable 5.1, mean held-out task success rose from
54% (no skills) to 93% (optimized skills), and mean skill-loading rate rose
from 45% to 85%; gains held across all seven models/both providers without
raising mean cost per run; results depended strongly on the optimizer
model, with GPT-6 Astra-optimized skills reaching only 62% success and 56%
loading.

## Why it matters

Shows that simply asking a model to write a package's "agent skill" is not
enough — and gives a concrete, validated recipe (iterative, feedback-driven
optimization against held-out tasks) that nearly doubled task success in
the authors' test — directly actionable for anyone authoring or
distributing agent skills this quarter (lens 2, lens 7).

## Verification notes

Claims traced to the fetched arXiv abstract page (method, target package,
and the specific before/after success and loading-rate figures).
Verification is `partial`: figures come directly from the source text as
fetched; no independent corroboration or full-text read was attempted this
run.

## Updates

None yet.

## Related entries

None yet.
