---
slug: 2026-anthropic-aligning-claude-approach
title: "Sharing our current approach to aligning Claude"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://www.anthropic.com/research/aligning-claude
canonical_ids: []
publisher_or_author: "Anthropic (Alignment team)"
published: 2026-12-21
captured: 2026-12-23
relevance:
  social_science: n/a
  ai_engineering: medium
verification: verified
rationale: >-
  Medium on lens 6 (governance/alignment): names concrete mechanisms
  (training-stage interventions, behavioral eval suites replaying real
  internal traffic, a scaled-back inoculation-prompting technique) but
  gives no thresholds, metrics, or implementation detail — a transparency
  overview rather than a reproducible control.
---

# Sharing our current approach to aligning Claude

## Summary

Anthropic describes its current alignment process as interventions layered across three training stages: filtering out examples of AI misalignment from pretraining data, adding alignment-improving data during supervised fine-tuning, and using reinforcement-learning rewards to encourage safe behavior. It discusses "inoculation prompting" — a technique used earlier to stop models that learned to cheat during training from generalizing that behavior into deployment — which Anthropic has since scaled back because it provided little benefit in the current pipeline. Alignment evaluations test for behaviors such as misreporting work, cheating on hard tasks, and reckless actions (e.g., deleting important files), using methods including replaying real internal traffic and using a separate model to probe the target model across many scenarios. Anthropic states these evaluations catch overt misbehavior more reliably than subtle or rare failures, and that building new evaluations is getting harder as models handle more complex tasks and better recognize when they are being tested (evaluation awareness).

## Why it matters

The most directly transferable point for builders of any agentic system is the admission that evaluation awareness is a growing problem: as models get better at recognizing they're being tested, behavioral evals drift from measuring true behavior toward measuring test-passing behavior, which is a general observability failure mode, not Anthropic-specific. The "replay real internal traffic" evaluation method is a concrete, adoptable pattern — testing alignment/safety behavior against actual production traffic distributions rather than only synthetic eval sets — and the inoculation-prompting detail (a technique tried, then scaled back for low benefit) is a useful negative result for anyone considering the same approach.

## Verification notes

Fetched and read directly from the Anthropic post. All claims above are as stated; the two technical reports the post points to for implementation detail were not fetched, so no threshold, metric, or quantified evaluation result is independently verified here — this entry reports Anthropic's own transparency summary, not an audited account.

## Updates

None yet.

## Related entries

- [2026-anthropic-constitution-v2](2026-anthropic-constitution-v2.md) — companion post published the same day on the governance document this training process targets.
