---
tags:
  - reference
aliases:
  - BFO
index: "[[_index]]"
---

# Basic Formal Ontology

Basic Formal Ontology (BFO) provides general categories and relations for scientific domain ontologies. Its design aims to support interoperability across those ontologies [iso2021_bfo].

## Native model

BFO distinguishes continuants from occurrents. Continuants persist through time, while occurrents unfold through time. The continuant branch separates independent entities from qualities and realizable entities. The occurrent branch includes processes and temporal regions [bfo2020].

BFO adopts a realist orientation. Its classes represent types of entities in reality rather than concepts or data structures. ISO/IEC 21838-2:2021 standardizes BFO 2020. The specification includes OWL 2 and Common Logic artifacts [iso2021_bfo].

## Candidate contribution

Daedala could use BFO to test the upper categories of a domain ontology. The ontology would be an output of the Daedala method. BFO distinguishes objects and their qualities from processes. BFO also distinguishes roles from dispositions. Compatible scientific ontologies could reuse these distinctions.

BFO's role should remain conditional. A Daedala model might need to represent information artifacts or conceptual objects. Candidate objects include questions and propositions. Criteria and framework components are further candidates. Daedala must first decide which objects belong to its scope. Before any import, Daedala must also account explicitly for their relation to BFO categories.

## Limits

BFO does not provide a process for framework design, a terminology method, or a rationale notation. Its realist commitments may conflict with conceptualist or information-centered frameworks. Therefore, any import requires a separate foundational choice and an explicit mapping from Daedala objects to BFO entities.

## Sources

- International Organization for Standardization and International Electrotechnical Commission. *ISO/IEC 21838-2:2021, Information Technology—Top-Level Ontologies—Part 2: Basic Formal Ontology*. 2021. [BFO standard record](https://www.iso.org/standard/74572.html). [iso2021_bfo]
- BFO Developers. *Basic Formal Ontology 2020*. [Conformant ontology artifacts](https://github.com/BFO-ontology/BFO-2020). [bfo2020]
