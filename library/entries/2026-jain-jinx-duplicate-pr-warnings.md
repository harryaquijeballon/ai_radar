---
slug: 2026-jain-jinx-duplicate-pr-warnings
title: "Jinx: Explainable Duplicate Warnings for Pull Requests from Coding Agents"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.07624
canonical_ids: ["arxiv:2612.07624"]
publisher_or_author: "Harshul Jain, Saurabh Yergattikar, Tanya Sah, Parv Khatri"
published: 2026-12-07
captured: 2026-12-08
relevance:
  ai_engineering: high
  social_science: n/a
verification: partial
rationale: >-
  A measured, practically deployable tool (open-source GitHub Action/CLI)
  addressing a concrete coding-agent-era maintainer problem — duplicate
  agent-opened PRs — with quantified detection-rate results on real labeled
  data, directly clearing lens 7's "measured results or transferable
  practices" bar.
---

# Jinx: Explainable Duplicate Warnings for Pull Requests from Coding Agents

## Summary

Coding agents can open many pull requests in parallel, and some duplicate
work already in progress elsewhere in the repository, wasting maintainer
review time. The authors built Jinx, an open-source GitHub Action and CLI
that compares a new PR against all currently-open PRs in a repository and
posts a single comment listing likely duplicates with brief explanations.
It strips boilerplate that agents commonly add to PR descriptions and
combines text similarity with code- and link-based signals in a small
logistic model; it requires no API key, never executes PR code, and offers
a precheck command agents can run themselves before opening a PR. On 341
maintainer-labeled duplicate pairs drawn from 8 large repositories, Jinx
ranks the true duplicate first 72% of the time and within its top five
suggestions 92% of the time, outperforming a baseline rule that matches
shared linked issues. Tested on historical agent-opened PRs, Jinx produces
fewer false alarms than three existing open-source duplicate-detection bots,
though a simple link-based rule ranked slightly better on precision with
fewer false alarms in that comparison. At its default decision threshold,
Jinx flags 29% of the large-repository duplicate pairs tested.

## Why it matters

A concrete, deployable, measured answer to a problem this library's
agentic-PR-volume entries (e.g. on agentic pull requests and engineering
signals from vLLM/SGLang) have flagged but not solved: duplicate work from
parallel coding agents. Maintainers evaluating whether to adopt a
duplicate-PR filter now have real precision/recall numbers (72%/92% on a
341-pair labeled set) and a named baseline to compare against, rather than
having to build and validate one from scratch.

## Verification notes

Claims traced to the arXiv abstract page (fetched directly): the 341-pair
labeled dataset, the 72%/92% top-1/top-5 figures, the 29%-flagged-at-default-
threshold figure, and the comparison against three existing bots all appear
in the fetched text. The full paper and the tool's source code were not
independently inspected, so verification is `partial` rather than
`verified`. No independent corroboration was available (newly submitted
preprint, no secondary coverage found).

## Updates

None yet.

## Related entries

[2026-mazloomzadeh-agentic-pull-requests](2026-mazloomzadeh-agentic-pull-requests.md) — related: empirical study of agentic pull requests, the broader phenomenon this tool addresses one failure mode of.
[2026-li-engineering-signals-vllm-sglang-prs](2026-li-engineering-signals-vllm-sglang-prs.md) — related: longitudinal human-AI collaboration signals in pull requests.
