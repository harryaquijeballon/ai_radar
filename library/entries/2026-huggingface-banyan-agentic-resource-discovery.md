---
slug: 2026-huggingface-banyan-agentic-resource-discovery
title: "Agentic Resource Discovery 1.0 and Banyan: Connecting Agents to the World's Open Data"
status: accepted
domains: [ai_engineering, social_science]
source_type: primary
source_url: https://huggingface.co/blog/agentic-resource-discovery
canonical_ids: []
publisher_or_author: "Hugging Face"
published: 2026-12-30
captured: 2027-01-01
relevance:
  ai_engineering: high
  social_science: high
verification: verified
rationale: >-
  High on ai_engineering lens 3 (tool use and MCP) and lens 8 (reliable
  research products) — a finalized, open discovery protocol plus a working,
  benchmarked service (Banyan) that lets agents find and query public data
  sources at runtime instead of hardcoding connectors, with a quantified
  cost/latency/accuracy comparison. High on social_science lens 6 (AI
  applied to social-science research): Banyan indexes exactly the kind of
  official statistical sources (SEC, World Bank, Eurostat, Census) that
  automated empirical research pipelines need, with attribution to
  original publishers rather than copied tables.
---

# Agentic Resource Discovery 1.0 and Banyan: Connecting Agents to the World's Open Data

## Summary

Hugging Face announced version 1.0 of Agentic Resource Discovery (ARD), a
protocol letting agents search for tools, skills, and datasets at runtime
rather than relying on hardcoded connectors or pre-configured API
documentation. ARD 1.0 adds a standard entry format built on the AI
Catalog spec (`ai-catalog.json` manifests served at
`/.well-known/ai-catalog.json`, with `urn:air` identifiers), JSON-LD
vocabularies for domain metadata, and built-in federation with source
attribution (registries expose a `POST /search` endpoint and can federate
queries while keeping credentials scoped per boundary). Alongside ARD, the
post introduces the Open Knowledge Format (OKF), which describes data
sources in Markdown with frontmatter (what a variable measures, its units
and caveats, its origin, and how to query it), and Banyan, a discovery
service built on ARD 1.0 and OKF that indexes more than 125,000 public
variables from sources including the SEC, World Bank, Eurostat, and US
Census, pointing agents to the original publisher rather than copying
their tables.

In a worked example, an agent uses Banyan to retrieve OKF records and call
the SEC and World Bank APIs directly to compare Apple's 2023 R&D spending
against Spain's GDP-scale figures. In a controlled test across 18
multi-step questions (five runs per model, 720 attempts total), using
Banyan cut average wall-clock time by 65% (130.8s → 45.9s), cut agent
context/output tokens by 56%, and cut average inference cost by 50%
(4.30¢ → 2.15¢ per question), while matching or improving accuracy on
every model tested. The public "Banyan Space" instance runs on CPU only,
using `BAAI/bge-small-en-v1.5` embeddings with in-memory float16 vectors
and no external API keys (a reranker variant is also offered); it is
reachable via an MCP endpoint with no API key required, and organizations
can host private ARD endpoints enforcing per-caller permissions.

## Why it matters

For ai_engineering readers: a concrete, benchmarked answer to a common
tool-use problem — agents wasting turns rediscovering unfamiliar schemas or
not knowing which publisher holds which indicator — with a quantified
cost/latency/accuracy comparison rather than a bare announcement, and an
open specification (not just a product) that other registries can
implement.

For social_science readers: a directly usable piece of infrastructure for
automated empirical-research pipelines (lens 6) — a standardized,
attributed way for an agent to locate and query official statistical data
(SEC, World Bank, Eurostat, Census) without building bespoke connectors to
each publisher, addressing a concrete validity concern (agents copying or
misremembering source tables) rather than just adding convenience.

## Verification notes

Read the blog post in full (primary source, Hugging Face's own
announcement). All claims reported above — the ARD 1.0 feature set, the
OKF format, Banyan's index size and sources, the worked example, the
benchmark design (18 questions, five runs per model, 720 attempts) and its
quantified results, and the technical/deployment details (embeddings
model, MCP access, private endpoint permissions) — are stated directly in
the post's own text. This is a first-party vendor announcement: the
benchmark is the publisher's own test, not independently replicated here,
and no third party corroboration of the specific percentage improvements
was attempted. No claim is flagged unverified; the load-bearing
quantitative claims come directly from the source's own reported
methodology rather than from an external or disputed source.
Consistent with `verification: verified`.

## Updates

- **2027-01-01** — Entry created from the Hugging Face blog post
  (published 2026-12-30, read in full in today's discovery run).

## Related entries

None yet.
