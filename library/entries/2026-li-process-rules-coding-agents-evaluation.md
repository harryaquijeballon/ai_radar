---
slug: 2026-li-process-rules-coding-agents-evaluation
title: "Evaluating Process Rules for AI Coding Agents: A Three-Layer Framework for Compliance, Transfer, and Judge Reliability"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.27948
canonical_ids: ["arxiv:2612.27948"]
publisher_or_author: "Jianhe Li — arXiv preprint (cs.AI, cross-listed cs.SE)"
published: 2026-12-17
captured: 2026-12-21
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  A rigorous, preregistered evaluation methodology that finds a post-incident
  rule can suppress a violation on the exact incident it was written for
  while failing to transfer to held-out incidents, and surfaces judge
  reliability gaps — a credible warning about a common agent-safety
  evaluation practice, directly on lens 4.
---

# Evaluating Process Rules for AI Coding Agents: A Three-Layer Framework for Compliance, Transfer, and Judge Reliability

## Summary

The paper evaluates post-incident rules for coding agents across three
layers: compliance, transfer to held-out incidents, and LLM-judge
reliability, using two preregistered studies (the second registered after
seeing the first's results and rerun on a new machine). Four rules were
each derived from a logged agent mistake, producing twelve tasks (one
incident task plus two held-out incidents per rule, sealed before the rules
were written). Key claims (unverified beyond the fetched abstract): only
the OpenAI agent entered the primary comparison after screening; its
violations on the incident task dropped from 6/6 and 5/6 to 0/6 with the
rule in place, but the held-out task still showed violations in every run
(6/6), showing that checking a rule only on its triggering incident can
overstate its effect; the primary hypothesis (correct, violation-free runs)
was not established in either study; the judge matched a human reviewer on
audited OpenAI runs (Cohen's kappa = 1.0), but a kernel-trace audit found
six unresolved judge-kernel discrepancies among 89 Claude runs the judge
had rated compliant.

## Why it matters

A direct, methodologically careful warning for anyone evaluating
agent-safety fixes: a rule that appears to work, tested only on the
incident that prompted it, can fail completely on held-out cases of the
same class — directly usable for lens 4 (evaluation validity, judge
reliability) when designing or trusting agent-compliance tests.

## Verification notes

Claims traced to the fetched arXiv abstract page (study design, screening
outcome, and the specific violation-rate and judge-reliability figures).
Verification is `partial`: figures come directly from the source text as
fetched; no independent corroboration or full-text read was attempted this
run.

## Updates

None yet.

## Related entries

None yet.
