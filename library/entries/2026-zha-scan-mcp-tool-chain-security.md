---
slug: 2026-zha-scan-mcp-tool-chain-security
title: "Agent Smith in Action: Internet-scale, Automated Security Analysis of MCP Tools"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2611.36552
canonical_ids: ["arxiv:2611.36552"]
publisher_or_author: "Mingming Zha, Ying Li, Yuan Tian, XiaoFeng Wang — arXiv preprint (cs.CR, cs.SE)"
published: 2026-11-26
captured: 2026-11-30
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  An internet-scale (10,121 servers, 90,200 tools) automated security audit
  of the MCP ecosystem finding that exploitable chains form across
  independently-built tools even when each tool looks safe alone — directly
  on lens 3 (Tool use and MCP: interoperable, reusable integration
  knowledge) and lens 6 (concrete security controls), with a validated,
  quantified precision figure rather than a conceptual argument.
---

# Agent Smith in Action: Internet-scale, Automated Security Analysis of MCP Tools

## Summary

The Model Context Protocol (MCP) is becoming a standard way for AI
applications and agents to connect to external tools, and independently
built tools are increasingly combined at runtime by an LLM or user through
shared files, state, parameters, and conversation context — creating
exploitable chains even when each individual tool looks harmless.
Conventional source-level call-graph analyzers miss these cross-tool
dependencies. The authors present SCAN-MCP, a framework combining
LLM-assisted mapping of tool handlers, Tree-sitter-based static slicing,
semantic source/sink inference, inter-tool dependency graphs, and
deterministic structural/type checks; the LLM proposes mappings, data
flows, and proof-of-concept sketches, which are then screened by
source-level and structural checks before analysts manually validate
reports in an isolated sandbox. Run across 10,121 MCP servers (90,200
discovered tools), it produced 27,123 findings, 8,422 of them (31.05%)
tool-chain reports spanning multiple tools. On a stratified validation
subset of 100 servers, 124 of 150 reports were confirmed (82.67% overall
precision: 105/130 single-tool, 19/20 tool-chain), the highest precision
among the analyzers compared on that subset; sink-only controls reproduced
the asserted effect in 0 of the 19 confirmed tool-chain cases. (unverified:
the identities and design of the "analyzers compared" baseline tools were
not read beyond the abstract's claim of highest relative precision.)

## Why it matters

For builders integrating or publishing MCP tools, this is quantified
evidence that tool-level security review is insufficient: the dangerous
behavior frequently only exists in the *composition* of tools at runtime,
which single-tool audits and conventional call-graph analysis cannot see.
The SCAN-MCP pipeline (LLM-proposed mappings validated by deterministic
structural/type checks, then human-verified in a sandbox) is itself a
transferable pattern for scaling security review of agent tool ecosystems
without trusting LLM output directly.

## Verification notes

Fetched the arXiv abstract page directly (arXiv:2611.36552, v1 submitted
26 Nov 2026). The summary traces to the abstract's stated method
(LLM-assisted mapping + static slicing + dependency graphs + deterministic
checks + manual sandbox validation) and its headline quantitative findings
(corpus size, finding counts, validation precision, control comparison).
No independent corroboration was attempted beyond the source text — this
is the paper's own first-reported empirical result.

## Updates

None yet.

## Related entries

None yet.
