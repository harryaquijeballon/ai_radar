---
slug: 2026-servicenow-eva-bench-multilingual
title: "EVA-Bench Goes Multilingual: What English Scores Don't Tell You"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://huggingface.co/blog/ServiceNow-AI/eva-bench-goes-multilingual
canonical_ids: []
publisher_or_author: "ServiceNow-AI — Hugging Face blog"
published: 2026-12-02
captured: 2026-12-08
relevance:
  ai_engineering: high
  social_science: n/a
verification: verified
rationale: >-
  A large, quantified voice-agent benchmark (213 enterprise scenarios, nine
  languages, multiple commercial systems) showing English benchmark scores
  and rankings do not transfer across languages — directly on lens 4
  (evaluation/validation), with specific, citable numbers.
---

# EVA-Bench Goes Multilingual: What English Scores Don't Tell You

## Summary

ServiceNow-AI extends their EVA-Bench voice-agent benchmark (previously
English-only) to EVA-Multilingual: 213 enterprise scenarios across three
domains (airline customer service, medical HR, IT service management) in
nine languages (English, European French, European Spanish, Italian,
German, Dutch, Japanese, Korean, Hindi), scoring each conversation on
accuracy (EVA-A) and conversational experience (EVA-X). Across systems and
languages, EVA-A pass@1 averages 17 points below English and EVA-X pass@1
averages 11 points below; 153 of 384 paired system-language-metric
comparisons are significantly below the English result. Rankings shift
sharply by language: Cartesia Managed Agents (0.86 in English) and
ElevenAgents (0.79) score only 0.32 and 0.26 in Japanese, both behind Gemini
3.8 Live Extended Thinking (Low) at 0.50; in Korean, Cartesia drops from
second place on the experience metric to last, falling from 0.96 to 0.35.
Japanese and Korean show the largest accuracy drops (35 and 26 points on
average); German is closest to English (6 points). No system passes more
than 12% of scenarios across all nine languages on accuracy; on experience,
ElevenAgents passes 71% of scenarios across all nine languages, while the
next-best system reaches only 23%.

## Why it matters

A concrete, numbers-backed warning against treating an English voice-agent
benchmark score as representative: specific commercial systems that lead in
English fall to the bottom of the field in Japanese or Korean, and no system
is reliably strong across all nine languages tested. For anyone selecting,
building, or evaluating multilingual voice or conversational agents, this
gives a citable methodology (per-language, per-metric significance testing
against an English baseline) and a direct answer to "does this benchmark
result hold in language X?": usually not, and the specific system matters
more than any general multilingual-capability trend.

## Verification notes

Claims traced directly to the Hugging Face blog post (fetched and read in
full): the scenario count, language list, the headline point-drop averages,
the specific per-system per-language scores (Cartesia, ElevenAgents, Gemini
3.8 Live), and the pass-rate consistency figures all appear in the fetched
text. Verification is `verified`: the figures are stated directly by the
benchmark's own publisher with specific numbers, not paraphrased third-hand,
though as a first-party benchmark release no independent replication exists
yet. The URL path in this project's deferred-candidates queue
(`huggingface.co/blog/servicenow/eva-bench-multilingual`) 404s; the correct
path uses a different case and slug (`ServiceNow-AI/eva-bench-goes-
multilingual`), confirmed working today.

## Updates

None yet.

## Related entries

None yet.
