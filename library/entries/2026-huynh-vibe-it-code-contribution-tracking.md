---
slug: 2026-huynh-vibe-it-code-contribution-tracking
title: "Vibe-It: Tracking AI Code Contributions and Developer Decisions across Revisions"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.39567
canonical_ids: ["arxiv:2612.39567"]
publisher_or_author: "Nam Huynh, Samiul Mushfik, Egawati Panjei, Sanjana Mudduluru, Jie Cao, Sean Mackay, Sridhar Radhakrishnan, Ze Shi Li — arXiv preprint (cs.SE)"
published: 2026-12-23
captured: 2026-12-25
relevance:
  social_science: n/a
  ai_engineering: medium
verification: partial
rationale: >-
  Medium on AI-assisted software development (lens 7): a working VS Code
  extension (v0.9.5) that attributes code edits to AI agents only when the
  recorded agent operation exactly reproduces the edit, and tracks that
  attribution through later changes — a usable provenance mechanism,
  though the paper is a system/design description without comparative
  evaluation evidence.
---

# Vibe-It: Tracking AI Code Contributions and Developer Decisions across Revisions

## Summary

The authors present Vibe-It, a Visual Studio Code extension that records
the edit history that is normally lost between commits — including edits by
both developers and AI coding agents, plus the prompts and decisions behind
them. It attributes an edit to an AI agent only when replaying the recorded
agent operation reproduces that edit exactly, then tracks the attributed
text through subsequent changes; lines that mix attributed and unattributed
text are labelled as possible human-AI mixes, with the unattributed portion
left uncredited. The tool also lets developers link review decisions to
specific code; when that code changes, the linked decision is marked
outdated and excluded from the context prepared for the next agent task.
Records can be shared via Git notes or as a GitHub pull-request summary. The
paper describes the design and implementation of version 0.9.5 (unverified
beyond the fetched abstract; no comparative evaluation data given there).

## Why it matters

Gives AI-engineering readers a concrete provenance mechanism for a known
gap in coding-agent workflows: AI and human edits to the same lines between
commits are normally invisible to Git history. The exact-replay attribution
rule and the "outdated review excluded from next agent's context" design
are directly adaptable patterns for teams building their own AI-contribution
tracking or code-review tooling (lens 7).

## Verification notes

Read via the fetched arXiv abstract page (WebFetch), not the full paper.
The attribution mechanism, the review-decision linking, and the version
number (0.9.5) are traced to the fetched abstract text. Verification is
`partial`: the abstract presents a system description without quantified
evaluation results, so there is no load-bearing empirical claim to
corroborate; the full paper was not read.

## Updates

None yet.

## Related entries

None yet.
