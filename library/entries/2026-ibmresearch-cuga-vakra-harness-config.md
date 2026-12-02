---
slug: 2026-ibmresearch-cuga-vakra-harness-config
title: "Harness Engineering Through Configuration: What VAKRA Taught CUGA"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://huggingface.co/blog/ibm-research/cuga-lessons-from-vakra
canonical_ids: []
publisher_or_author: "IBM Research — Hugging Face blog"
published: 2026-12-01
captured: 2026-12-02
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  Squarely on lens 1/2 (agent architecture, harness and context engineering):
  a configuration-level case study with quantified before/after gains on a
  named benchmark (VAKRA), naming the specific mechanisms responsible.
---

# Harness Engineering Through Configuration: What VAKRA Taught CUGA

## Summary

IBM Research describes how it used failures on its VAKRA enterprise-agent
benchmark to tune the configuration of CUGA, its open-source agent harness,
without changing the underlying model. Changes made: (1) an added
native-function-calling execution mode alongside CUGA's default code-first
execution (one script calling several tools in sequence), with an option to
enforce one tool call per step; (2) a configurable "shortlister" that narrows
a large tool catalog to a few candidates before the model chooses, selectable
as `llm` (default), `embedding`, `hybrid`, or a custom strategy; (3) a
controlled final-answer pipeline enforcing a strict output format,
deterministic cleanup, and retry gates, which also produces a scorable answer
when a run fails partway.

VAKRA tests four capabilities (BI APIs, Tool Selection, multihop tasks, and
multihop tasks across many sources under policy) and attributed CUGA's
first-run failures to the harness, not the model: large catalogs of
similar-looking tools caused wrong tool selection and invented arguments;
code-first execution committed to a full tool chain before seeing intermediate
results (e.g., passing a whole record to the next tool instead of extracting
a single field); answers sometimes used the wrong format or were unsupported
by retrieved data. With CUGA and a LangGraph ReAct reference harness both
using GPT-OSS-120B, configuration changes raised CUGA's scores from roughly
12–20% to 33–67% across the four capabilities, beating the reference harness
by between 5.3 and 24.9 points depending on capability (CUGA still trails the
reference on capability 1). The authors estimate the gain's source as roughly
45% function calling, 30% the shortlister, 20% the final-answer pipeline, 5%
other — explicitly flagged as an estimate, not an ablation. GPT-5.5 with ReAct
still leads on three of the four capabilities; CUGA-with-configuration leads
only on the multihop-with-policy capability.

## Why it matters

A concrete illustration that, for open-weight models at least, harness
configuration — not just model choice — is a first-order lever on agent task
performance, with a named attribution of which configuration levers mattered
most. Directly usable for anyone operating open-weight agents on enterprise
tool catalogs: shortlist tools when the catalog is large, match execution mode
(code-first vs. step-by-step) to whether steps are independent or dependent,
and enforce output format/cleanup so failures remain scorable.

## Verification notes

Fetched the IBM Research Hugging Face blog post directly — the primary
source. The summary traces to its stated configuration changes and
before/after figures; no independent corroboration was attempted beyond the
source text — first-reported result. The attribution-of-gain breakdown is
explicitly an estimate per the source itself, not a controlled ablation. The
authors note the results come from one benchmark, one base model, and single
runs, and that the individual configuration levers were not tested in
isolation. Notably, this contrasts with the same day's "Freehand" preprint
(see Related entries), which finds that for frontier models a less-configured
harness wins — a reminder that the right harness design may depend on model
strength rather than being universal.

## Updates

None yet.

## Related entries

- [2026-zeng-freehand-bitter-lesson-harnesses](2026-zeng-freehand-bitter-lesson-harnesses.md) — contrasting finding: minimal-configuration harnesses win for frontier models.
