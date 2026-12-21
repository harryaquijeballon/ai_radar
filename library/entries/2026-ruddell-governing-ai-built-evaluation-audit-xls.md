---
slug: 2026-ruddell-governing-ai-built-evaluation-audit-xls
title: "Governing an AI-Built Evaluation: A Controlled Study of the audit-xls Agent Skill"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.27668
canonical_ids: ["arxiv:2612.27668"]
publisher_or_author: "Gregory M. Ruddell (SnailSafe AI) — arXiv preprint (cs.AI), SnailSafe Technical Report SKV-01"
published: 2026-12-17
captured: 2026-12-21
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  A disciplined, layered-review methodology for having an AI agent build
  its own evaluation (including a ground-truth oracle and mutation-tested
  scorers) that caught real defects and produced a clear negative result —
  directly usable for lens 4 (evaluation, validation) and lens 6
  (governance of AI-built evaluations).
---

# Governing an AI-Built Evaluation: A Controlled Study of the audit-xls Agent Skill

## Summary

The report presents a 13-stage, protocol-driven methodology for AI-built
evaluation systems, applying systems-engineering and verification-and-
validation practice with humans kept in continuous authority and documented
authorization at each major transition. It is demonstrated on SKV-01, an
evaluation of Anthropic's published financial-spreadsheet auditing skill
(audit-xls): an AI agent built the evaluation system, including a separate
ground-truth oracle, mutation-tested scorers, and a budget-controlled
sandbox, with multi-layer review catching defects earlier layers missed,
including a client option that silently removed the skill from every
request. Key claims (unverified beyond the fetched abstract): across 36
runs (18 matched pairs) on six synthetic workbooks with Claude Sonnet 5.5,
detection/localization was at ceiling in both configurations; verified
structured diagnosis was 15/18 with the skill versus 18/18 without, with
three classification failures (two meeting the pre-specified criterion for
a reproducible failure); mean API cost was 25.2% higher and mean run time
14.0% longer with the skill, so under the tested conditions the skill
showed no measured benefit at higher cost.

## Why it matters

A concrete template for safely letting an AI agent build its own evaluation
harness (layered review, mutation-tested scorers, documented human
checkpoints) that surfaced a real defect and a clear, actionable negative
result — directly usable for lens 4/6 when judging whether a vendor-supplied
agent skill is actually worth its cost, and more broadly for governing
AI-built evaluations.

## Verification notes

Claims traced to the fetched arXiv abstract page (methodology, case study,
and the specific outcome/cost/time figures). Verification is `partial`:
figures come directly from the source text as fetched; the author notes
the small corpus, ceiling effects, and client-side delivery differences
limit generalization, and that independent reproduction is still
outstanding; no independent corroboration or full-text read was attempted
this run.

## Updates

None yet.

## Related entries

None yet.
