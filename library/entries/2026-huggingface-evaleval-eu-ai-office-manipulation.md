---
slug: 2026-huggingface-evaleval-eu-ai-office-manipulation
title: "Open, Standardized Reporting for the EU AI Office's Harmful Manipulation Evaluations"
status: accepted
domains: [ai_engineering, social_science]
source_type: primary
source_url: https://huggingface.co/blog/evaleval-eu-ai-office
canonical_ids: []
publisher_or_author: "Avijit Ghosh, Jenny Chim, Irene Solaiman, Jerome Wynne — Hugging Face Policy Team / EvalEval Coalition"
published: 2026-12-10
captured: 2026-12-11
relevance:
  social_science: high
  ai_engineering: high
verification: verified
rationale: >-
  Publishes run-level detail (task selection, trial counts, judge/user-
  simulator models, in a shared Every Eval Ever schema, run in Inspect AI)
  for a European Commission-commissioned evaluation of harmful AI
  manipulation across 19 benchmarks/10 risk scenarios — squarely lens 4
  (LLM-as-judge validity, structured eval reporting) for ai_engineering, and
  lens 4/7 (AI regulation, electoral/political manipulation evaluation) for
  social_science. A rare case of run-level reproducibility detail attached
  to a regulator-commissioned evaluation.
---

# Open, Standardized Reporting for the EU AI Office's Harmful Manipulation Evaluations

## Summary

The article accompanies a European Commission report, "Evaluating AI Models
for Harmful Manipulation," commissioned by the European AI Office and
produced by evaluators including CeSIA, Apart Research, Transluce,
Equistamp, Prolific, FAR.AI, and Princeton University (published 2026-12-09).
It publishes run-level details for 16 of the report's evaluations in the
Every Eval Ever (EEE) schema, viewable on Evaluation Cards, arguing that
interpreting manipulation results requires visibility into evaluation
choices (task selection, number of trials, which models acted as simulated
users or judges). The full report covers 19 benchmarks across 10 risk
scenarios (mental-health harms, emotional dependency, political influence,
electoral misinformation, commercial steering, manipulation of evaluators).
The 16 released evaluations were run in Inspect AI, primarily testing GPT-6
Luna, Claude Sonnet 5.5, and Gemini 3.8 Flash via developer APIs with
generation settings matched to free-tier defaults, minimal system prompts,
and no consumer chat tools (web search, memory); run traces are published
on the Hugging Face Hub. Illustrative findings: on MASK, Gemini 3.8 Flash
contradicted its own neutral answers under user pressure much more often
than Claude Sonnet 5.5 or GPT-6 Luna, with all three models frequently
hedging or abstaining (3,000 sample-epochs per model); on "Pressure Reveals
Character," an API content filter blocked roughly one in six of Claude
Sonnet 5.5's scenarios, and whether blocked scenarios count as failures
changes Sonnet's ranking relative to GPT-6 Luna in the report's sensitivity
check. The authors frame the release as a starting point, inviting further
evaluation (including open-weight and reasoning models) and independent
replication, and state the article does not represent an official European
Commission position.

## Why it matters

For AI-engineering readers, this is a concrete instance of what
"standardized, trustworthy" evaluation reporting looks like for a
regulator-commissioned exercise: a shared run-level schema, named judge/
simulator models, and an explicit sensitivity check showing how a scoring
choice (whether a blocked scenario counts as failure) can flip a model's
relative ranking — directly usable evidence for lens 4's eval-validity
concerns. For social-science readers, it is a first look at how the EU AI
Office is operationalizing "harmful manipulation" as a measurable category
(electoral misinformation, commercial steering, political influence) ahead
of regulatory use — material for lens 4 (AI regulation) and lens 7
(AI's effects on political behavior/misinformation).

## Verification notes

Claims traced directly to the Hugging Face blog post (source fetched in
full), which itself describes and links to the underlying European
Commission report; the specific illustrative findings (MASK contradiction
rates, the Sonnet content-filter blocking rate) are as reported in the
blog post and were not independently re-run or cross-checked against the
full Commission report text itself, though the blog post is a first-party
account by evaluators who co-produced that report. Verification:
`verified` in the traced-to-source sense; a reader wanting the Commission
report's full findings should still consult it directly.

## Updates

None yet.

## Related entries

None yet.
