---
slug: 2026-huang-more-agents-more-echo
title: "More Agents, More Echo: Why LLM Multi-Agent Systems Overlook What Only One Agent Knows"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.24280
canonical_ids: ["arxiv:2612.24280"]
publisher_or_author: "Enhao Huang, Nanjun Zhou, Yiming Li, Mengze Hong, Benying Tan, Zhan Qin, Kui Ren — arXiv preprint (cs.CL, cross-listed cs.MA)"
published: 2026-12-15
captured: 2026-12-21
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  Identifies and quantifies a specific, training-free-fixable multi-agent
  failure mode (the "hidden-profile trap"/echo effect, where more agents
  make shared-but-wrong facts win over a hidden-but-correct one) with large
  measured gains from a proposed fix — a directly usable pattern for lens 1
  (agent architecture/orchestration).
---

# More Agents, More Echo: Why LLM Multi-Agent Systems Overlook What Only One Agent Knows

## Summary

The paper explains why LLM multi-agent systems often converge on wrong
answers when the evidence needed for the correct answer is held by only
some agents while shared-but-misleading facts point elsewhere — connecting
this to the "hidden-profile trap" from social psychology and attributing it
to "echo": agents repeat what recipients already know, so adding agents
amplifies shared facts. Key claims (unverified beyond the fetched abstract):
scripted experiments show repeating shared facts lowers accuracy while
repeating a hidden fact raises it; the authors' training-free "back-channel"
fix, broadcasting compact fact fingerprints so each fact is relayed once,
raised Gemma accuracy from 30.0% to 93.8% and Qwen3.6-Plus from 20.7% to
96.6%, outperforming ten baselines; at 17-agent scale the back-channel held
above 91% accuracy versus the default's fall to 10.2%, using fewer tokens;
the trap and remedy are reported to extend to orchestrator-worker systems,
latent communication, and real web documents.

## Why it matters

Gives builders of multi-agent LLM systems a concrete, quantified failure
mode to test for (echo/hidden-profile convergence on shared-but-wrong
facts) and a stated, low-overhead fix (fact-fingerprint back-channel) that
needs no retraining — directly actionable for lens 1 (agent architecture)
this quarter.

## Verification notes

Claims traced to the fetched arXiv abstract page (mechanism, fix, and the
specific accuracy figures for Gemma, Qwen3.6-Plus, and the 17-agent scale
test). Verification is `partial`: figures come directly from the source
text as fetched; no independent corroboration or full-text/code read was
attempted this run, though the authors state code and data are public.

## Updates

None yet.

## Related entries

None yet.
