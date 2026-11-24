---
tags:
  - reference
aliases:
  - DCTERMS
index: "[[_index]]"
---

# Dublin Core Metadata Terms

Dublin Core Metadata Terms supplies stable identifiers for resource metadata. Its term set includes properties and classes. Datatypes and encoding schemes complete the set [dcmi2020].

## Native system

**Organization.** The vocabulary contains properties, classes, datatypes, and encoding schemes. Each term has a URI, definition, and term type. Selected terms additionally define domains, ranges, broader properties, or recommended value schemes.

**Operation.** Application profiles select terms, constrain their use, and may combine them with compatible vocabularies. RDF systems can use formal implications, while other systems can use the natural-language definitions.

**Boundary.** The vocabulary describes resources through broad metadata relations rather than precise design or inferential semantics.

## Native elements relevant to Daedala

**Dublin Core term model.** Resource identity, responsibility, dates, types, sources, rights, provenance, and broad relations are expressed through stable terms whose use can be constrained by an application profile [dcmi2020]. ^dublin-core-term-model

## Daedala contributions

The [resource-metadata contribution](../contributions/describe-resource-metadata.md) evaluates an application profile. The [artifact-provenance contribution](../contributions/represent-artifact-provenance.md) can combine selected metadata with provenance relations.

## Limits

**Excluded responsibility.** DCTERMS cannot precisely represent design questions, inferential dependencies, method steps, or execution traces.

**Integration boundary.** A broad source term cannot replace a more precise Daedala relation. In particular, provenance and execution require separate models.

## Sources

- Dublin Core Metadata Initiative Usage Board. *DCMI Metadata Terms*. DCMI Recommendation, 2020. [Authoritative term specification](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/). [dcmi2020]
