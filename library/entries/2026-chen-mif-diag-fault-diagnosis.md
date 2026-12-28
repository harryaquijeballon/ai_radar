---
slug: 2026-chen-mif-diag-fault-diagnosis
title: "MIF-Diag: LLM-Based Metric-Log Fusion for Metrics-Insufficient Fault Diagnosis in Big-Data Platforms"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.41219
canonical_ids: ["arxiv:2612.41219"]
publisher_or_author: "Xuewei Chen, Gou Tan, Pengfei Chen — arXiv working paper"
published: 2026-12-24
captured: 2026-12-28
relevance:
  social_science: n/a
  ai_engineering: medium
verification: partial
rationale: >-
  On-lens for lens 5 (observability and debugging) but framework-specific to
  big-data platforms (Hadoop/Spark) rather than agentic/LLM systems
  themselves — a transferable technique (log+metric fusion into an LLM
  classifier) rather than a directly agent-facing pattern, so medium rather
  than high.
---

# MIF-Diag: LLM-Based Metric-Log Fusion for Metrics-Insufficient Fault Diagnosis in Big-Data Platforms

## Summary

The paper addresses fault diagnosis in big-data platforms when the metrics
collected in a monitoring window carry too little information to
distinguish fault types ("metrics-insufficient faults," MIFs). The authors
build HadoopMIF, a dataset pairing metrics and logs from the same
monitoring window with recorded collection groups for evaluation. MIF-Diag
extracts features from both logs and metrics, converts them into a
fixed-length sequence of embeddings for a pretrained LLM, trains DoRA
adapters for fault detection, then transfers those parameters to initialize
fault classification. Reported results: metrics alone reach a mean Cause
Macro-F1 of 41.89% in group cross-validation; joint metric+log input
reaches 89.72% (11.49 points above logs alone); with detection fixed,
adapter transfer improves Cause Macro-F1 by 1.30 points over training
classification directly; and, after separate training on public Spark
data, the fault-detection model reaches 87.77% mean binary Macro-F1
(unverified beyond the abstract: full experimental protocol).

## Why it matters

A concrete, quantified demonstration that fusing metrics and logs for an
LLM-based classifier substantially outperforms either signal alone for
a hard observability problem (fault cause attribution when metrics are
underinformative) — a transferable lesson for anyone building
LLM-assisted monitoring/diagnosis tooling around data infrastructure,
even though the dataset and evaluation here are specific to Hadoop/Spark
platforms rather than agent systems.

## Verification notes

Checked via the arXiv abstract page (arXiv:2612.41219, submitted 24 Dec
2026 16:31:50 UTC, v1). Title, authors, method, and the quantified results
above are traced to the abstract text. The full HadoopMIF dataset
construction and cross-validation protocol were not independently
confirmed — verification is partial. No secondary coverage found.

## Updates

None yet.

## Related entries

None yet.
