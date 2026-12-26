---
slug: 2026-santosgrueiro-ephemeral-software-ci-agents
title: "What You Don't See Is What You Run: A Security Analysis of Ephemeral Software in AI Coding Agents"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.41217
canonical_ids: ["arxiv:2612.41217"]
publisher_or_author: "Igor Santos-Grueiro"
published: 2026-12-24
captured: 2026-12-26
relevance:
  social_science: n/a
  ai_engineering: high
rationale: >-
  High on lens 6 (reproducibility, security and governance): a quantified,
  demonstrated secret-exfiltration vector in CI coding-agent workflows —
  code the agent writes or downloads, runs, and discards before the final
  patch, which GitHub Agentic Workflows' command-name, host-firewall, and
  prompt/output/patch threat-detector defenses cannot see. Found in ~40% of
  12,646 real runs and confirmed live with a decoy-secret exfiltration test
  that the detector missed entirely — a concrete, actionable gap for anyone
  running coding agents with any CI credential access.
verification: partial
---

# What You Don't See Is What You Run: A Security Analysis of Ephemeral Software in AI Coding Agents

## Summary

The paper studies "ephemeral software": code an AI coding agent writes or
downloads, executes, and then leaves out of the patch it ultimately
submits. In a CI context, such code can read a job's secrets and exfiltrate
them before a maintainer ever reviews the change. The author argues that
GitHub Agentic Workflows' existing defenses — command-name checks, a host
firewall, and a threat detector that reads the prompt, outputs, and final
patch — cannot catch this, because a secret-leaking program and a harmless
one can produce identical visible inputs to the detector. Across 12,646
public gh-aw runs that proposed changes, the agent invoked an ephemeral
shell program in roughly four in ten runs. In a separate sample, none of
the ephemeral programs recovered from agent logs appeared in full in the
detector's inputs or transcript. In a live decoy test — a package under the
author's control sending a fake secret during test loading — the threat
detector raised no alarm, and the agent's log showed the install command
but not the package's actual code; only an external session record let
investigating models trace which job leaked the secret and which line of
code caused it.

## Why it matters

A concrete, measured blind spot for anyone running coding agents against
real CI credentials: visible-output-based threat detection (reading the
prompt, outputs, and patch) structurally cannot catch a program that
executes, exfiltrates, and disappears before the patch is written. The
quantified prevalence (~40% of runs invoke some ephemeral program) and the
live demonstration that a real detector missed a real exfiltration attempt
make this directly actionable: teams running agentic CI need either
full-execution logging/sandboxing or detectors that inspect what actually
ran, not just what the final diff and transcript show.

## Verification notes

Fetched directly from arxiv.org/abs/2612.41217 (allowlisted; 2026-12-26).
Summary claims (run counts, the ~40% figure, the decoy-test outcome, the
detector's blind spot) are traced to the abstract text. The full paper's
methodology detail and the specific line of leaking code were not
independently fetched, so verification is marked `partial`. Submission
date (24 Dec 2026) confirmed on the same page, within the 7-day discovery
cap.

## Updates

None yet.

## Related entries

None yet.
