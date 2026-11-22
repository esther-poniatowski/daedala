---
tags:
  - reference
aliases:
  - PROV-O
index: "[[_index]]"
---

# PROV-O

The W3C Provenance Ontology (PROV-O) relates entities to activities and agents. PROV-O expresses these relations in an OWL 2 vocabulary [w3c2013_prov-o].

## Native model

An entity has fixed properties within one provenance account. The entity may be physical or digital. A conceptual entity and other kinds are also admitted. An activity occurs over time and uses or produces entities. An agent bears responsibility for an activity or entity. Core relations record generation and use. Other core relations record derivation, attribution, and association [w3c2013_prov-o].

Qualified relations describe an influence in more detail. A qualification can identify the relevant activity or agent. The qualification can also identify a role or plan. A separate qualification can identify time. PROV-O supports incremental use. A record can begin with core terms and add only the qualifications required by its queries.

## Candidate contribution

Daedala could use PROV-O to record the history of framework artifacts. A revision could identify its source and producing activity. The revision could also identify the responsible agent and supporting evidence. These relations would support traceability across generated documents and transformations.

Daedala should preserve the difference between provenance and rationale. A relation of derivation can connect two artifacts. The derivation between those artifacts does not state why a design option was selected. QOC or another rationale model must carry that justification.

## Limits

PROV-O provides only a minimal account of plans and does not describe method structure. The vocabulary also records past influence more directly than future requirements. [P-Plan](p-plan.md) supplies a prospective plan structure. [ProvONE](provone.md) supplies a model of workflow execution.

## Sources

- World Wide Web Consortium. *PROV-O: The PROV Ontology*. W3C Recommendation, 2013. [Normative ontology specification](https://www.w3.org/TR/prov-o/). [w3c2013_prov-o]
