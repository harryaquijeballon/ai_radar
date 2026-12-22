---
slug: 2026-epoch-spire-dread-mode-human-gap
title: "GPT-6.3 Astra beats average human players in Slay the Spire 2's Dread Mode, but trails the top human"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://epoch.ai/data-insights/slay-the-spire-2-dread-mode
canonical_ids: []
publisher_or_author: "Benjamin Ou, Simon Chen — Epoch AI"
published: 2026-12-17
captured: 2026-12-22
relevance:
  social_science: n/a
  ai_engineering: medium
verification: partial
rationale: >-
  Medium on evaluation, validation and deterministic guardrails (lens 4):
  not an engineering pattern itself, but a rigorous independent-evaluator
  methodology case study — fixed random seeds shared across models and
  humans, 90% Wilson confidence intervals, and explicitly stated
  limitations (harness interface errors, biased human sample, non-
  independent human runs) — a counterpoint methodology to the benchmark-
  validity failures documented elsewhere in today's scan.
---

# GPT-6.3 Astra beats average human players in Slay the Spire 2's Dread Mode, but trails the top human

## Summary

Epoch AI extended its SpireClimb benchmark methodology to a beta game mode
("Dread Mode"), running three frontier models (GPT-6.3 Astra, Gemini 4
Neon, Fable 5.2) for 90 fixed-seed runs each across six characters, scored
by win rate with 90% Wilson confidence intervals. Unverified beyond the
fetched page: GPT-6.3 Astra won 15/90 (16.67%, CI 11.20%-24.08%), Gemini 4
Neon 6/90 (6.67%), and Fable 5.2 0/90 (0.00%). A top human player (logged
from Twitch livestreams, 23/66 wins, 34.85%, CI 25.97%-44.92%) and a
broader human baseline from community-submitted playthroughs (6.1% win
rate) were used for comparison. GPT-6.3 Astra's confidence interval does
not overlap the top human's, which Epoch reads as a real skill gap rather
than chance, while GPT-6.3 Astra's win rate is about 2.7x the broader
human-sample average. Epoch states several explicit limitations: the
visual computer-use harness may understate model skill via interface
errors; the community human sample likely skews toward more engaged,
skilled players (upward bias); the top human's 35% may not be the true
human ceiling (unverified higher claims exist but lack complete video
evidence); humans played on undisclosed seeds while models used fixed
ones; and human runs are not independent (players improve between runs),
so human confidence intervals may understate true uncertainty.

## Why it matters

Less useful for its specific result (a game-benchmark capability gap) than
as a transferable methodology example: fixed shared seeds, confidence-
interval-based claims about overlap rather than point-estimate
comparisons, and an explicit, itemized limitations section acknowledging
exactly where the comparison could mislead — a positive counter-example to
set against today's Hamel Husain entry on benchmark grading and validity
failures (lens 4).

## Verification notes

Read via the fetched Epoch AI data-insights page (WebFetch), not
independently reproduced. The win-rate figures, confidence intervals, and
stated methodology/limitations are Epoch's own reported results, traced to
the fetched page text. Verification is `partial`: no independent
corroboration was attempted.

## Updates

None yet.

## Related entries

- [2026-husain-saha-lies-damned-lies-ai-benchmarks](2026-husain-saha-lies-damned-lies-ai-benchmarks.md) — a counterpoint: a careful, limitations-aware benchmark methodology, against a catalogue of ways benchmarks go wrong.
