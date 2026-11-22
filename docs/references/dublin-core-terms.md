---
tags:
  - reference
aliases:
  - DCTERMS
index: "[[_index]]"
---

# Dublin Core Metadata Terms

Dublin Core Metadata Terms supplies stable identifiers for resource metadata. Its term set includes properties and classes. Datatypes and encoding schemes complete the set [dcmi2020].

## Native model

The vocabulary covers resource identity and responsibility. The vocabulary also covers dates, types, and relations. Further terms cover rights and provenance. Each term has a URI, definition, and term type. Some terms declare a domain or range. Further terms declare a broader property or recommended value scheme [dcmi2020].

Application profiles can combine these terms with compatible vocabularies. RDF applications can use their formal implications. Other systems can use the natural-language definitions and guidance.

## Candidate contribution

Daedala could reuse DCTERMS for metadata shared by every framework artifact. Standard properties could identify creators and versions. Other properties could identify dates and sources. A relation property could connect an artifact to its replacement. Another property could name a documented relation to a second resource without adding a local synonym.

Daedala should define an application profile rather than import every term. Each selected property needs a cardinality, value form, and usage rule. A new relation belongs outside DCTERMS when the broad source term cannot express the required dependency.

## Limits

DCTERMS describes resources. Its broad relations cannot precisely represent design questions or inferential dependencies. DCTERMS relations also cannot represent method steps or execution traces. The vocabulary complements rather than replaces [provenance relations](prov-o.md) or any future formal model of Daedala.

## Sources

- Dublin Core Metadata Initiative Usage Board. *DCMI Metadata Terms*. DCMI Recommendation, 2020. [Authoritative term specification](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/). [dcmi2020]
