---
slug: 2026-zhai-agent-framework-code-smells
title: "From Design Choices to Engineering Risks: A Large-Scale Empirical Study of Best Practices and Code Smells in Developer-Facing Open-Source Agent Frameworks"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.36371
canonical_ids: ["arxiv:2612.36371"]
publisher_or_author: "Yibo Zhai, Shenao Wang, Junjun Si, Yanjie Zhao, Weiguo Lin, Haoyu Wang — arXiv preprint (cs.SE)"
published: 2026-12-22
captured: 2026-12-25
relevance:
  social_science: n/a
  ai_engineering: high
rationale: >-
  High on harness/context engineering and agent architecture (lenses 1, 2):
  a large-scale empirical study (10 frameworks, ~13,000 deduplicated
  downstream projects) deriving 14 agent-construction best practices from
  official documentation and 10 observable code-smell patterns, with
  quantified prevalence — directly usable by any team choosing or auditing
  an agent framework.
verification: partial
---

# From Design Choices to Engineering Risks: A Large-Scale Empirical Study of Best Practices and Code Smells in Developer-Facing Open-Source Agent Frameworks

## Summary

The authors study how open-source LLM-agent frameworks (e.g., LangChain)
shape agent development, adoption, and downstream code quality. From 116
candidate frameworks they selected 10 popular ones and analyzed popularity
and maintenance; they derived 14 agent-construction best practices from
official documentation and operationalized seven of them into 10 observable
code-smell patterns. Analyzing roughly 15,000 framework-project
observations across about 13,000 deduplicated downstream projects, they
report uneven framework support for the derived best practices — LangGraph
scoring highest, followed by LangChain and CrewAI — and widespread code
smells: about 96.8% of downstream projects had at least one, about 75.3%
had at least two, and about 4.4% had four or more (unverified beyond the
fetched abstract).

## Why it matters

Gives AI-engineering readers a quantified, framework-by-framework
comparison of how well popular agent frameworks support documented best
practices, plus named, detectable code-smell patterns with real-world
prevalence figures — directly usable for a team choosing a framework or
auditing its own agent codebase for the specific risks this study
identifies (lens 1, harness/context engineering; lens 2).

## Verification notes

Read via the fetched arXiv abstract page (WebFetch), not the full paper.
The framework count, the ~13,000-project sample, the framework ranking, and
the code-smell prevalence figures are traced to the fetched abstract text.
Verification is `partial`: the 10 code-smell detectors' precision and the
full list of 14 best practices were not independently checked against the
full paper.

## Updates

None yet.

## Related entries

None yet.
