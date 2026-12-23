---
slug: 2026-willison-safehttpx-url-fetching-security
title: "Fetching and streaming user-provided URLs with safehttpx"
status: accepted
domains: [ai_engineering]
source_type: commentary
source_url: https://simonwillison.net/2026/Dec/21/safehttpx-evaluation/
canonical_ids: []
publisher_or_author: "Simon Willison"
published: 2026-12-21
captured: 2026-12-23
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  High on lens 6 (security: SSRF, DNS rebinding, resource-exhaustion
  defenses for any system — including an agent's tools — that fetches
  user- or model-provided URLs): a concrete library evaluation with
  quantified memory-behavior findings and a transferable lesson that IP
  validation alone is insufficient.
---

# Fetching and streaming user-provided URLs with safehttpx

## Summary

Simon Willison evaluates safehttpx 0.2.3, a Gradio-maintained Python library reworked on top of httpx2 for safely fetching URLs supplied by an end user (or, by extension, by a model/agent). He names three threats any such fetcher faces: server-side request forgery (SSRF, e.g. reaching an internal AWS metadata endpoint), oversized or deliberately slow-trickling ("tarpit") responses that tie up the client, and DNS rebinding (a domain resolves to a safe address at check time, then to a malicious one before the actual request fires).

Findings: safehttpx's GET helpers validate and pin public IP addresses, which mitigates DNS rebinding, but they buffer entire responses rather than streaming — a 128 MiB response pushed peak memory to roughly 345–354 MiB, versus near-44 MiB when streamed with httpx2 directly (and only a 5.2 MiB peak-memory increase for a separate 1 GiB HTTPS stream). He also notes that when local DNS resolution returns only private addresses, the library may forward the hostname to Google's public DNS.

## Why it matters

Any agent tool that fetches a URL supplied by a user or produced by the model itself inherits exactly these three threats, and this evaluation shows concretely that solving one (DNS rebinding, via IP pinning) does not solve the others: full-response buffering can turn a single oversized fetch into a memory-exhaustion vector even when SSRF/rebinding defenses are solid. The quantified memory comparison (buffered ~350 MiB vs. streamed ~44 MiB for the same 128 MiB response) is a concrete number a builder can use to decide whether a given URL-fetching dependency is safe to put behind an agent's tool-calling surface without an additional streaming or size-limiting layer.

## Verification notes

Fetched and read directly from the blog post. The quantified memory figures are as reported in Willison's own benchmark (run with Codex and GPT-6.3 Astra as part of the evaluation); not independently reproduced. The post itself does not frame the threats as AI-agent-specific — that framing (tool-calling surfaces) is this entry's inference from the generic SSRF/tarpit/DNS-rebinding content, which applies unchanged to any URL-fetching tool regardless of what invokes it.

## Updates

None yet.

## Related entries

None yet.
