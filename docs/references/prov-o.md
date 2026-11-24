---
tags:
  - reference
aliases:
  - PROV-O
index: "[[_index]]"
---

# PROV-O

The W3C Provenance Ontology (PROV-O) relates entities to activities and agents. PROV-O expresses these relations in an OWL 2 vocabulary [w3c2013_prov-o].

## Native system

**Organization.** Entities retain fixed properties within one provenance account, activities occur over time and use or produce entities, and agents bear responsibility. Core relations express generation, use, derivation, attribution, and association.

**Operation.** Qualified relations add an activity, agent, role, plan, or time to an influence. A provenance record can begin with core terms and add only the qualifications required by its queries.

**Boundary.** PROV-O records influence and responsibility rather than design rationale, method structure, or future requirements.

## Native elements relevant to Daedala

**Core provenance.** Entities, activities, agents, and their core relations can trace framework artifacts to sources, producing activities, and responsible agents [w3c2013_prov-o]. ^core-provenance

**Qualified influence.** A qualified relation adds the role, plan, activity, agent, or time required by a provenance query. ^qualified-influence

## Daedala contributions

The [artifact-provenance contribution](../contributions/represent-artifact-provenance.md) evaluates a PROV-O application profile. The [plan-execution contribution](../contributions/represent-plan-execution.md) uses its execution provenance with plan and workflow models.

## Limits

**Excluded responsibility.** PROV-O supplies only a minimal account of plans and does not describe method structure, rationale, or future requirements.

**Integration boundary.** Derivation between artifacts does not state why a design option was selected. Rationale requires a distinct model.

## Sources

- World Wide Web Consortium. *PROV-O: The PROV Ontology*. W3C Recommendation, 2013. [Normative ontology specification](https://www.w3.org/TR/prov-o/). [w3c2013_prov-o]
