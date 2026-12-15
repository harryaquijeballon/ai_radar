---
slug: 2026-an-ibm-programmatic-inference
title: "Programmatic Inference: Compiling Requests into Self-Verifying Programs"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://huggingface.co/blog/ibm-research/programmatic-inference
canonical_ids: []
publisher_or_author: "Sungeun An, Danish Contractor, Chad DeLuca, Kshitij Fadnis, Shanmukha Guttula, Rohan Kulkarni, Sadhana Kumaravel, Hima Patel, Siva Sankalp Patel, Sara Rosenthal, Yi Zhou — IBM Research (Hugging Face blog)"
published: 2026-12-14
captured: 2026-12-15
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on lens 4 (deterministic guardrails, structured outputs, schema
  enforcement): a trained program-generator compiles each request into a
  Python program that attaches checkable validators and retries only the
  failed call, with quantified gains across seven-to-ten instruction-
  following benchmarks and a direct comparison against Best-of-N/rejection
  sampling token cost. Partial verification: traced to the blog post, not
  the underlying paper/code.
---

# Programmatic Inference: Compiling Requests into Self-Verifying Programs

## Summary

IBM Research's Programmatic Inference (ProgInf) addresses a common failure
mode: a language model can satisfy the substance of a request while still
breaking checkable requirements (word limits, item ordering, table totals).
ProgInf has two parts: a Program Generator (a LoRA-trained Granite 4.1
model) that writes a Python program for each request, using the Mellea
library to make model calls and attach checks (Python validators or model
judgments); and an Executor (the unmodified Granite base model) that
answers those calls. When a check fails, the program retries only the
affected call with feedback, within a fixed attempt budget, and returns the
answer plus its execution trace. Across seven instruction-following
benchmarks, ProgInf raised averages by 4.7 points at 3B and 5.3 points at 8B
over direct answering; 3B-with-ProgInf (42.1) beat direct 8B (41.0) on
instruction following, though not on the full ten-benchmark average (47.2
vs. 48.4). Gains were largest on IFBench (+9.7 to +10.0) and CUTE (+7.1 to
+13.6); counting/length requirements gained 10.9-12.1 points. Local repair
alone added ~1.7-2.3 points at ~175-188 extra tokens per task — reported as
comparable to Best-of-N/rejection sampling at lower token cost. Untrained
models' self-written programs frequently failed to run (74% at 3B, 68% at
8B, zero-shot). Training used ~34,000 (3B) / ~24,000 (8B) instruction-
program pairs via supervised fine-tuning followed by GRPO reinforcement
learning.

## Why it matters

Gives builders a concrete alternative to prompting-only compliance fixes: a
small, trainable layer that compiles a request into an executable,
checkable program with a bounded retry budget, rather than relying on
one-shot generation or expensive full-response resampling. The reported
token-cost comparison against Best-of-N/rejection sampling gives a
practical basis for deciding when programmatic self-verification is cheaper
than brute-force sampling for enforcing hard constraints on agent or
assistant output.

## Verification notes

Hugging Face blog post fetched directly (2026-12-15); authors (IBM
Research team), publication date (14 Dec 2026) confirmed. Every claim in
the Summary — the two-part architecture, the benchmark averages and
per-benchmark gains, the local-repair token-cost comparison, the untrained-
model failure rates, and the training-data sizes — traces directly to the
fetched post text. The underlying paper/code was not independently fetched
or read, so recorded as `partial` rather than `verified`: load-bearing
numeric claims come from the authors' own post, not corroborated against
the primary paper.

## Updates

None yet.

## Related entries

None yet.
