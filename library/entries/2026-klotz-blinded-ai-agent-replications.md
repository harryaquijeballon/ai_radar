---
slug: 2026-klotz-blinded-ai-agent-replications
title: "Replications and specification range analyses with selectively blinded AI agents"
status: accepted
domains: [social_science, ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.38654
canonical_ids: ["arxiv:2612.38654"]
publisher_or_author: "Philipp Klotz, Sebastian Kranz, Simon Maier, Alexander Rieber, Dennis Steinle — arXiv preprint (econ.GN)"
published: 2026-12-23
captured: 2026-12-25
relevance:
  social_science: high
  ai_engineering: high
verification: partial
rationale: >-
  Cross-domain. Social science lens 5/6 (causal inference credibility and AI
  applied to research): reanalyses 166 published studies with AI agents run
  under three blinding conditions, quantifying how much published
  significance is an artefact of researcher degrees of freedom.
  ai_engineering lens 4 (evaluation/validation): a concrete, evaluable
  methodology for using LLM agents as independent reanalysis tools, with a
  named failure mode (unblinded agents drift toward published results).
---

# Replications and specification range analyses with selectively blinded AI agents

## Summary

The authors use AI agents to reanalyse 166 social and behavioural science
studies, giving each agent only the hypothesis and the data (not the
published article). Each study gets five agent sessions: one "Neutral"
analysis (the agent's own judgment of the most appropriate specification),
one "Pro" session searching for evidence supporting the hypothesis, and one
"Contra" session searching for evidence against it. At the 5% significance
level, the authors report 92% of original published results were
significant, vs. 68% of Neutral reanalyses and 96% of Pro reanalyses; at the
0.1% level, published and Neutral rates were close (39% vs. 37%). Contra
analyses are reported to overturn significance for nearly all published
findings, with about one-fifth flipping to a significant effect in the
opposite direction, and the Pro-Contra gap is reported to grow with sample
size. An independent AI evaluator (blind to the articles) ranked Neutral
analyses above the published ones; giving agents the original article is
reported to shift their estimates toward the published results (unverified
beyond the fetched abstract). The authors' stated conclusion: "conventional
reanalyses may overstate analytical robustness," and analysts should be
blinded to previously reported results.

## Why it matters

For social-science readers: a quantified, large-sample warning about how
much of published significance may reflect specification-search degrees of
freedom rather than robust effects — directly usable in how replication and
robustness claims should be read or required (lens 5), and a concrete,
evaluable demonstration of AI agents doing reanalysis work at scale (lens
6). For ai_engineering readers: a specific, actionable failure mode for any
AI-assisted research pipeline — agents shown prior results drift toward
confirming them — making "blind the agent to the target answer" a concrete
design rule for evaluation/validation pipelines (lens 4), directly relevant
to this profile's standing policy-simulation interest.

## Verification notes

Read via the fetched arXiv abstract page (WebFetch), not the full paper.
The significance-rate figures (92%/68%/96% at 5%; 39%/37% at 0.1%), the
Contra-flip finding, and the anchoring-toward-published-results result when
agents see the original article are traced to the fetched abstract text.
Verification is `partial`: the 166-study sample's composition and the
independent AI evaluator's own validity were not independently checked
against the full paper.

## Updates

None yet.

## Related entries

None yet.
