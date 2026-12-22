---
slug: 2026-machacek-automated-occupational-regulation-agents
title: "Automated Collection of Data on Occupational Regulation Using AI Agents"
status: accepted
domains: [social_science, ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.33717
canonical_ids: ["arxiv:2612.33717"]
publisher_or_author: "Vít Macháček, Karolína Hájková, Štěpán Růt — arXiv preprint (econ.GN)"
published: 2026-12-20
captured: 2026-12-22
relevance:
  social_science: high
  ai_engineering: high
rationale: >-
  High on competition/regulation and economic development (lenses 4, 2):
  AI agents independently web-searched in each country's own language to
  build a structured, comparable dataset of occupational-licensing
  regulation across 53 professions in 48 jurisdictions (2,544
  profession-country pairs), with a manually-verified validation sample
  (90% accuracy against a reference set) and a released, interactive
  dataset — a usable comparative dataset plus a validated collection
  method. Cross-domain high on reliable research/policy products
  (ai_engineering lens 8): a concrete data-analysis-agent pipeline with a
  stated validation methodology against a manually-checked reference set.
verification: partial
---

# Automated Collection of Data on Occupational Regulation Using AI Agents

## Summary

Notes that detailed, comparable data on professional entry regulation are
scarce, especially within the EU, and that manual collection historically
takes years. The authors present a dataset covering 53 professions across
48 jurisdictions (2,544 profession-country pairs), structuring information
on regulatory regimes, qualification tracks, reserved activities, and
other entry requirements, each with a research report citing relevant
legislation. AI agents independently searched the web in each country's
own language; their findings were converted into a unified data model
distinguishing licensed from unregulated regimes, type of regulation,
qualification paths, and reserved activities. Validated against a manually
verified reference set (18 profession-country pairs, 300 questions), the
agent pipeline answered 90% of questions correctly and captured all
expected regulatory regimes (unverified beyond the fetched abstract); the
authors note the check measures whether key facts are present, not whether
extra information is redundant or false. The dataset is released on Zenodo
with an interactive browser, intended to support international regulatory
comparisons, identify candidates for simplification, and enable research
on the effects of specific regulatory instruments.

## Why it matters

A concrete, validated instance of AI agents producing a usable comparative
policy dataset at a scale manual collection could not match in reasonable
time — directly citable for research on occupational-licensing regulation
and its economic effects (lens 4) and for development/labor-market
research needing cross-country regulatory comparators (lens 2). For AI
engineering, the explicit validation design (held-out manually-verified
reference set, stated accuracy and its limits) is a transferable pattern
for anyone building data-collection agents for research or policy use
(lens 8).

## Verification notes

Read via the fetched arXiv abstract page (WebFetch), not the full paper.
The dataset's scope (53 professions, 48 jurisdictions, 2,544 pairs), the
validation methodology and its 90% accuracy figure, and the stated
limitation (presence-of-facts rather than redundancy/falsity check) are
traced to the fetched abstract text. Verification is `partial`: no
independent corroboration was attempted, and the Zenodo dataset itself was
not inspected.

## Updates

None yet.

## Related entries

None yet.
