---
slug: 2026-latif-vibe-coding-competence-paradox
title: "Why Johnny Can't Vibe: The Competence Paradox of AI-Assisted Software Development"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2611.36449
canonical_ids: ["arxiv:2611.36449"]
publisher_or_author: "Sabbir Bin Abdul Latif, Md Raihan, Md. Mahfuzul Ahsan, MD. Fakhruddin Gazzali, Jannatun Noor — arXiv preprint (cs.SE)"
published: 2026-11-26
captured: 2026-11-30
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  A mixed-methods study (116 survey respondents, 14 contextual-inquiry
  participants) finding that AI-assisted coding shifts, rather than
  removes, the expertise required — a named "competence paradox" with
  concrete behavioral findings (planning moved into agent-read files,
  deliberate delegation boundaries, token cost as an active constraint,
  comprehension tracking authorship not seniority) — lens 7's criterion
  for measured, transferable practice.
---

# Why Johnny Can't Vibe: The Competence Paradox of AI-Assisted Software Development

## Summary

The authors argue that large language models write code but don't take on
the responsibility that writing code once carried, so the effort
AI-assisted development was supposed to remove reappears elsewhere. They
ran a mixed-methods study of Bangladeshi developers (116 survey
respondents; 14 developers in contextual inquiry and interviews building
an application with their own tools). Findings: developers moved their
planning into files the AI agent reads automatically; they set deliberate
boundaries on what they delegated; they treated token cost as an active
constraint; they spent most of the time AI saved on verification; code
comprehension tracked whether a developer had authored the code or
followed shared conventions, not seniority; and careful reading was
associated with less automation bias and fewer accepted bugs (described
qualitatively, not with figures, in the abstract). The authors call this
the "competence paradox of vibe coding": a tool marketed as flattening
expertise instead rewards a second, undocumented skill — operating the
tool well — which shows up in instruction files teams write but never
validate. They present a proof-of-concept skill generator, "Better
Skills," as a design response. (unverified: the reduction in automation
bias/accepted bugs and the instruction-file validation claim are reported
qualitatively in the abstract, without specific figures.)

## Why it matters

For AI-engineering readers, this names and evidences a specific
organizational failure mode worth checking for directly: teams write
agent instruction files (CLAUDE.md-style context) but rarely validate
them, and the resulting "second skill" of operating the AI well is
undocumented and unevenly distributed — a concrete risk factor for teams
assuming AI coding tools flatten the skill curve rather than
redistributing it.

## Verification notes

Fetched the arXiv abstract page directly (arXiv:2611.36449, v1 submitted
26 Nov 2026). The summary traces to the abstract's stated study design
(116 survey respondents, 14 contextual-inquiry/interview participants)
and its named qualitative findings (planning relocation, delegation
boundaries, token-cost awareness, verification time, authorship-tracked
comprehension, the "competence paradox" framing, the Better Skills
proof-of-concept). No independent corroboration was attempted beyond the
source text — first-reported qualitative/survey result.

## Updates

None yet.

## Related entries

None yet.
