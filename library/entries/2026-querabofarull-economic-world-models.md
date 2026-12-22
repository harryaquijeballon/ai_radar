---
slug: 2026-querabofarull-economic-world-models
title: "A scalable architecture for learning economic world models"
status: accepted
domains: [social_science, ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.31123
canonical_ids: ["arxiv:2612.31123"]
publisher_or_author: "Arnau Quera-Bofarull, Sebastian Towers, Sophia Davies, Maarten Scholl, José Moran, François Lafond, Luca Mungo, Anton Pichler, Dan Eichelsdoerfer, Eric Beinhocker, J. Doyne Farmer — arXiv preprint (econ.GN)"
published: 2026-12-18
captured: 2026-12-22
relevance:
  social_science: high
  ai_engineering: medium
rationale: >-
  High on AI applied to social-science research (lens 6): proposes a
  concrete five-element architecture (ontology, perception layer,
  mechanism library, simulators, inference engines) plus three feedback
  loops for building and refining economic world models, motivated by the
  observation that macro-forecasting accuracy has barely improved in
  about fifty years, with reported early progress on electricity markets
  — an evaluable, not purely aspirational, research program. Cross-domain
  medium on agent/system architecture (ai_engineering lens 1): an early-
  stage framework proposal with one applied pilot, not yet broad evidence.
verification: partial
---

# A scalable architecture for learning economic world models

## Summary

Argues the economy is a self-organized, adaptive system, and that better
prediction and control of it could improve public policy, business, and
financial decisions; notes that macroeconomic forecasting accuracy has
barely improved in roughly fifty years even as AI has advanced in many
other fields. Proposes a five-element architecture for economic world
models: an ontology of economic entities and interactions; a perception
layer linking that ontology to real-world data; a library of mechanisms
(e.g. market-clearing, behavioral models); simulators composed from that
library; and inference engines trained on the simulations. Three feedback
loops are described as supporting the architecture: a control loop, a
learning loop that refines models within a family, and a meta-learning
loop that searches over structural model revisions. The authors report
progress applying the architecture to electricity markets (unverified
beyond the fetched abstract: scope and results of this pilot were not
read) and outline a path toward a comprehensive global-economy model.

## Why it matters

Gives social-science researchers applying AI/ML to economic modeling a
named, evaluable architecture (rather than a single model or dataset) to
assess or build on — directly on the AI-applied-to-social-science-research
lens, with credibility weight from J. Doyne Farmer's complexity-economics
track record. For AI engineering, it is an early-stage system-architecture
proposal (ontology/perception/library/simulator/inference-engine
decomposition with nested feedback loops) relevant to anyone building
agentic or simulation-based research pipelines, though currently backed by
only one applied pilot.

## Verification notes

Read via the fetched arXiv abstract page (WebFetch), not the full paper.
The five-element architecture, the three feedback loops, and the
fifty-year forecasting-stagnation motivation are traced to the fetched
abstract text. Verification is `partial`: the electricity-market pilot's
actual results were not read in the abstract fetch and are not verified,
and no independent corroboration was attempted.

## Updates

None yet.

## Related entries

None yet.
