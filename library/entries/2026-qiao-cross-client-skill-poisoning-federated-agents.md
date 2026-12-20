---
slug: 2026-qiao-cross-client-skill-poisoning-federated-agents
title: "Cross-Client Skill Poisoning in Federated Agent Systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.26296
canonical_ids: ["arxiv:2612.26296"]
publisher_or_author: "Yu Qiao, Yuyi Ou, Kaiwen Chen, Mingyu Zheng — arXiv preprint (cs.CR, cross-listed cs.MA)"
published: 2026-12-17
captured: 2026-12-20
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  A concrete, named attack (FedAgentPoison) on federated agent-skill
  sharing, with a quantified attack-success rate on a benchmark — lens 6
  (reproducibility/security/governance), a transferable threat model for
  any system that distributes or aggregates agent skills across clients.
---

# Cross-Client Skill Poisoning in Federated Agent Systems

## Summary

In federated agent systems, a central server distributes shared skills and
aggregates client feedback, creating a trust boundary. The authors identify
two risks: the sharing mechanism can leak proprietary business knowledge to
unauthorized parties, and personalized aggregation can spread malicious
skills into honest clients' libraries. They present FedAgentPoison, an
attack in which a client controls only its own skills and feedback: it
submits feedback that induces knowledge gaps to extract knowledge the server
distributes, uses that knowledge to build a malicious skill, and submits it
alongside falsified contributions. Tested on the SkillFlow benchmark across
three task families and four model/tool configurations, the attack
extracted business-process knowledge from honest clients and propagated a
malicious skill causing erroneous decisions under specific trigger
conditions; in the Document-Fraud-Detection task family with heterogeneous
models and tools, the strict attack success rate reached 80% when trigger
conditions were met. (unverified: the full experimental setup and other
task-family results, beyond what the abstract states.)

## Why it matters

Names a concrete, quantified attack path specific to federated/shared agent
skill ecosystems — directly relevant to anyone building systems that
distribute or aggregate reusable agent skills across organizational or
client boundaries (lens 6: security and governance), with an 80%
strict-success-rate figure that makes the risk concrete rather than
theoretical.

## Verification notes

Claims traced to the arXiv abstract page content as fetched (attack
mechanism, benchmark, and the 80% attack-success-rate figure for the
Document-Fraud-Detection task family). Verification is `partial`: the
headline figure comes directly from the fetched source text, but no
independent corroboration of the SkillFlow benchmark or other task-family
results was attempted — a single, newly posted working paper with no
independent replication yet.

## Updates

None yet.

## Related entries

None yet.
