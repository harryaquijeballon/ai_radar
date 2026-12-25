---
slug: 2026-paz-skillspector-prepublication-security-control
title: "SkillSpector: A Pre-Publication Security Control for Agent Skills"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.38115
canonical_ids: ["arxiv:2612.38115"]
publisher_or_author: "Nir Paz, Keshav Pradeep, Narendran Raghavan, Ashley Nikirk, Yashraj Basavaraj Patil, Mohit Gupta — arXiv preprint (cs.CR)"
published: 2026-12-23
captured: 2026-12-25
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on reproducibility, security and governance (lens 6): a
  pre-publication scanner for agent-skill supply-chain risk combining
  deterministic static/AST/taint analysis with advisory LLM semantic
  passes, evaluated against a named taxonomy (OWASP, MITRE ATLAS, OSV.dev)
  across 64 rule patterns, with the authors' own explicit scope caveat
  about unproven ecosystem-scale precision/recall.
---

# SkillSpector: A Pre-Publication Security Control for Agent Skills

## Summary

The paper treats agent "skills" — bundles of procedural knowledge,
activation metadata, permission declarations, dependencies, and helper code
for LLM agents — as a new software supply-chain risk, and presents a
different tool, also named SkillSpector, that runs before publication to
screen them. It combines static pattern detection, AST and taint analysis,
manifest/metadata checks, supply-chain checks, and optional LLM-based
semantic analyzers, drawing its taxonomy from OWASP guidance, MITRE ATLAS,
and OSV.dev data. It outputs terminal, JSON, Markdown, and SARIF reports, a
0-100 risk score, and 64 rule patterns across 16 categories, with
deterministic analyzers as the enforcement core and LLM analyzers as
advisory signals for human reviewers. The evaluation includes functional
tests, an unlabeled 178-skill field exercise, and a 1,058-trace CI/CD
analysis; the authors explicitly state they "do not claim precision,
recall, or ecosystem-scale accuracy" without a labelled corpus (unverified
beyond the fetched abstract).

## Why it matters

Gives AI-engineering readers building or auditing agent-skill distribution
pipelines a concrete, named rule taxonomy and report format (SARIF, a
0-100 score) to adopt or benchmark against, and — via the authors' own
scope caveat — an explicit reminder that pre-publication scanners of this
kind should be deployed as advisory triage rather than a certified
pass/fail gate (lens 6).

## Verification notes

Read via the fetched arXiv abstract page (WebFetch), not the full paper.
The tool's component list, the 64-rule/16-category taxonomy, the evaluation
scope (178-skill field exercise, 1,058-trace CI/CD analysis), and the
authors' precision/recall caveat are traced to the fetched abstract text.
Verification is `partial`: the field exercise and CI/CD trace results
themselves were not independently checked against the full paper.

Note: this tool shares its name with a different, unrelated tool (reported
as an NVIDIA open-source scanner) covered in
[2026-vu-skillspector-agent-skill-scanner](2026-vu-skillspector-agent-skill-scanner.md);
the two are not the same development — different authors, different
methodology, no shared identifier.

## Updates

None yet.

## Related entries

- [2026-vu-skillspector-agent-skill-scanner](2026-vu-skillspector-agent-skill-scanner.md) — a different tool of the same name (name collision, not the same development); also covers agent-skill security scanning.
- [2026-liu-openskillrisk-benchmark](2026-liu-openskillrisk-benchmark.md) — a benchmark quantifying the same underlying agent-skill risk this scanner targets.
