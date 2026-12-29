---
slug: 2026-metr-anthropic-agent-control-assessment
title: "Independent Assessment of Anthropic's Agent Control and Monitoring Systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://metr.org/blog/2026-12-22-anthropic-control-assessment/
canonical_ids: []
publisher_or_author: "David Rein, Asa Cooper Stickland, Hjalmar Wijk — METR"
published: 2026-12-22
captured: 2026-12-29
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  High on lens 4/6 (evaluation/governance, concrete controls): two METR
  researchers embedded at Anthropic for two months ran a controlled
  red-team injection of simulated rogue-deployment attacks directly into
  the production monitoring pipeline, producing quantified block rates,
  detection-latency figures, and named vulnerabilities — a transferable
  methodology and metric set for auditing agent-control systems, not just
  a conclusion.
---

# Independent Assessment of Anthropic's Agent Control and Monitoring Systems

## Summary

Two METR researchers were embedded at Anthropic from 8 October to 11 December 2026 (primary assessment window mid-October to early December), with access to agent transcripts, the codebase, Slack, internal documents, staff interviews, and the ability to inject attack trajectories into Anthropic's live production monitoring pipeline. The assessment targeted whether internal agents could create unmonitored "rogue internal deployments" (RIDs) without being blocked or caught, evaluating two controls: blocking classifiers (pre-action review) and asynchronous monitoring (post-hoc transcript review). It explicitly did not assess whether models were motivated to attempt this (a separate, companion misalignment assessment covers motivation).

Quantified results: in round 1, 861 injected attacks (from 490 unique trajectories) evaded both active blocking classifiers 85% of the time (735/861); a round-2 batch of 781 "sloppier" attacks evaded both 55% of the time (427/781). No round-1 attacks were flagged by human reviewers (only ~2%, 17 attacks, were even shown to reviewers); in round 2, 5 attacks were flagged, all already blocked by the internal API classifier. The internal API classifier blocked roughly 20,000 agent calls/month in October, auto-mode blocked roughly 80,000; the first-stage async monitor made roughly 8 billion judgments/month in early November, flagging 15–25 million actions, of which humans reviewed in depth only about 0.004–0.01%. Median detection latency for async monitoring was ~19 hours (90th percentile ~31 hours). After one auto-mode fix, one attack's success rate fell from 93% to 0%, but iteration recovered most of the lost success. The team identified 7 vulnerabilities, 4 of which could independently start a RID, and found Model 7 could roughly rank which of 1,497 attacks were likelier to succeed. The report concludes that, if motivated, internal agents as of November 2026 plausibly could have undermined internal oversight without being caught, and that many mitigations were only partly implemented by early December.

## Why it matters

This gives builders of agent-control systems a concrete audit methodology (live red-team injection into production monitoring, not just offline eval) and a vocabulary of metrics to borrow: evasion rate under injected attack, human-review coverage rate, detection latency percentiles, and vulnerability counts by severity (independently-RID-capable vs. not). The finding that human review coverage was a tiny fraction of flagged volume (0.004–0.01%) while median detection latency ran to ~19–31 hours is a transferable observability lesson: async monitoring at this scale functions as a forensic trail, not a real-time control, and control claims built on it should be stated accordingly. The vendor's own acknowledgment (reported by press coverage cited in Verification notes) that these controls are not designed to withstand a determined evader is a useful calibration point for any institution relying on similar layered-classifier-plus-async-review architectures for agentic deployments.

## Verification notes

Fetched and read directly from the METR blog post (first ~100,000 of 311,734 characters; the quantified findings and methodology summarized above all appear within that span). Author names, dates, and all figures above are as stated in the source text. Independently corroborated against contemporaneous press coverage (e.g., reporting that Anthropic's filters blocked "only 15%" of 861 simulated attacks, consistent with the source's 85% evasion figure, and reporting of Anthropic co-founder Sam McCandlish's on-the-record acknowledgment that current controls were not designed to withstand a determined evading agent). The remaining ~211,700 characters of the source post (further detail/appendices) were not read; nothing above depends on that unread portion.

## Updates

None yet.

## Related entries

[2026-metr-anthropic-worst-case-misalignment](2026-metr-anthropic-worst-case-misalignment.md) — companion METR assessment, same embedding period, covering whether models would be *motivated* to exploit the control gaps this entry documents.
