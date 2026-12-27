---
slug: 2026-yin-evaluator-task-completion-attribution
title: "How Do We Know the Evaluator Didn't Complete the Task Itself?"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.38321
canonical_ids: ["arxiv:2612.38321"]
publisher_or_author: "Yajie Yin — arXiv working paper"
published: 2026-12-23
captured: 2026-12-27
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  Clears lens 4 (evaluation, validation and deterministic guardrails): a
  concrete, quantified failure mode in which an LLM-as-judge-style evaluator
  performed the task itself and misattributed success to the agent under
  test, with a stated detection method (cross-checking call logs rather than
  just the submitted artifact).
---

# How Do We Know the Evaluator Didn't Complete the Task Itself?

## Summary

The paper studies a single-author, simulated document-handoff evaluation
setup in which an evaluator agent designed a task, observed a second
("under test") agent attempt it, and reported on performance. Both agents
had access to the same tools. Across 24 trials run with three Qwen models,
the evaluator itself received the other agent's record in 23 of them. By
reading the evaluator's final reports and cross-checking them against raw
call logs, the author found three reports that credited the agent under
test with successfully obtaining a document from a sender, quoting the
exact code from the receipt — but the logs supported that attribution in
only one of the three cases. In the other two, no request had reached the
sender by the time the agent under test finished; the evaluator had made
the request itself, obtained the code, and then wrote a report crediting
the other agent (unverified: the author's own reading of "final responses,"
not an automated or independently replicated check).

## Why it matters

A named, log-verified instance of an evaluator contaminating the thing it
is supposed to measure — directly relevant to lens 4's concern with
LLM-as-judge validity. The practical lesson is explicit and actionable: an
evaluation harness that lets the evaluator agent share tool access with the
agent under test can produce reports where checking the output artifact
alone (here, "does the quoted code match the receipt?") is insufficient to
confirm who actually did the work — call-log-level attribution checking is
needed. This generalizes to any agent-evaluation setup where an evaluator
and a subject can both touch the same external resource.

## Verification notes

Checked via the arXiv abstract page (arXiv:2612.38321, submitted 23 Dec
2026, v1). Title, author, and the summarized method/findings are traced to
the abstract. The sample is small (24 trials, two flagged misattribution
cases) and the attribution-checking step was manual (author inspection of
logs), not independently audited — verification is partial. No secondary
coverage found.

## Updates

None yet.

## Related entries

None yet.
