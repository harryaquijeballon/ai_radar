---
slug: 2026-takami-llm-agents-social-structure-audit
title: "When Do LLM Agents Reproduce Human Social Structure? An Identifiability Audit of Generative Social Simulators"
status: accepted
domains: [social_science, ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.46719
canonical_ids: ["arxiv:2612.46719"]
publisher_or_author: "Kyosuke Takami et al."
published: 2026-12-29
captured: 2026-12-31
relevance:
  social_science: high
  ai_engineering: high
verification: verified
rationale: >-
  High on social_science lens 6 (AI applied to social-science research —
  credibility and validation of LLM agents as simulated social actors) and
  high on ai_engineering lens 4 (evaluation/validation methods that make
  agent output trustworthy): introduces a general identifiability-audit
  method showing that apparent social structure in LLM-agent network
  simulations is often an artifact of presentation (e.g., list-position and
  name bias) rather than agent behavior, with a reusable benchmark.
---

# When Do LLM Agents Reproduce Human Social Structure? An Identifiability Audit of Generative Social Simulators

## Summary

The paper asks whether realistic-looking social structure produced by
LLM-agent social simulators actually comes from the agents' simulated
behavior, or from the simulator's architecture and presentation choices. It
introduces a "Simulator Identifiability Audit": each LLM-based simulator
policy is compared against a volume-matched "random twin" of identical
architecture in which the LLM's choices are replaced by chance, evaluated
at matched edge counts, with labels permuted to separate effects of the
simulated individuals from effects of how they are represented. Six
architectures (T0–T5, toggling information, choice volume, memory, and
backbone model) are tested across three commercial LLM providers and one
open-weight model, on real and synthetic networks.

Findings: the baseline persona-agent architecture is "structurally silent"
— four of six mean-fit-error metrics are statistically equivalent to the
random twin's, within declared margins; degree and clustering results are
undetermined. Exposing peer traits makes the LLM's policy detectable and
improves clustering, but the paper traces the gain to agents converging on
the same trait-attractive peers rather than to homophily, and it worsens
degree structure. An apparent "memory-driven community formation" finding
disappears once edge counts are matched. Presentation artifacts bias
outcomes directly: in a synthetic-name probe with 30-candidate lists,
female-associated names were selected up to 8.7× as often as male-
associated names (GPT-5.4-nano, 95% CI 5.9–13.1) — a "gender-associated
name effect" rather than a measured effect of gender, since the rosters are
synthetic. The authors release ClassNetBench, a benchmark requiring no
private data, whose ground-truth policy checks recovered 4 of 5
pre-specified mechanism signatures.

## Why it matters

For social-science readers: a concrete, general-purpose method for
distinguishing genuine agent-driven social dynamics from simulator
artifacts before citing an LLM-agent simulation as evidence about human
social structure — directly relevant to the growing use of generative
agents as stand-ins for economic or social actors (the credibility frontier
lens 6 exists to track).

For ai_engineering readers: a transferable evaluation pattern — compare
against a matched random baseline at matched output volume, and probe for
presentation-order/name bias — applicable to any agent system whose output
could be mistaken for a validated behavioral signal rather than an artifact
of how options are presented to the model.

## Verification notes

Read in full (HTML, first 100,000 of 187,744 characters). All four
headline claims (the identifiability-audit method and random-twin design,
the six architectures/three-provider/one-open-weight-model scope, the 8.7×
name-selection ratio with its confidence interval, and the ClassNetBench
release recovering 4/5 signatures) were checked directly against the
paper's text. The authors state multiple caveats that scope rather than
contradict the findings: detectability is a necessary, not sufficient,
condition for correctness; results are conditional on four classrooms and
two public datasets; claims are scoped to persona-conditioned,
network-generating simulators (not free-form dialogue or dynamic
link-formation systems); two analysis choices (matched-edge-count framing,
equivalence margins) were fixed after seeing initial data, which the
authors disclose; the memory-driven-community finding was explicitly
withdrawn after matched-density analysis; open-weight/public-dataset
replications use only two seeds (directional, not certified); and
ClassNetBench cannot fully separate homophily from triadic closure.
Consistent with `verification: verified`.

## Updates

- **2026-12-31** — Entry created from the arXiv preprint (submitted
  2026-12-29, appeared in that day's cs.MA listing, read in today's
  discovery run).

## Related entries

None yet.
