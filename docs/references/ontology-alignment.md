---
tags:
  - reference
index: "[[_index]]"
---

# Ontology alignment

Ontology alignment represents correspondences between entities in distinct ontologies. These correspondences support interoperability without silently merging the source systems [euzenat2013].

## Native method

An alignment contains correspondences between entities from two ontologies. Each correspondence states a relation and may carry a confidence measure. Common relations include equivalence and subsumption. Matching methods can use lexical or structural information. Other methods can use semantic information or external resources. Evaluation uses a reference alignment. Alternatively, evaluation tests the consequences required by the intended use [euzenat2013].

Methodological guidance adds an ordered procedure. First, the project states the purpose and selects the source ontologies. Next, the project chooses background resources and configures matching methods. Finally, reviewers inspect the result and evaluate its completeness and correctness. Incorrect correspondences can propagate unwanted consequences, while missing correspondences can block required inferences [euzenat2012].

## Candidate contribution

Daedala could treat an alignment as an artifact between source frameworks. Each mapping would name two elements and the relation between them. Further fields would record its justification, confidence, and intended use. Conflicts would remain visible during synthesis.

Daedala must broaden the mapped entities and relation types. General frameworks contain procedures and criteria. General frameworks also contain records and normative claims. These objects need explicit relation semantics before Daedala can evaluate a mapping.

## Limits

Alignment presupposes two explicit source systems. Alignment also requires a purpose for relating them. The method cannot establish the internal validity of either source. Informal frameworks may also lack stable identifiers, so some mappings will remain interpretive rather than machine-checkable.

## Sources

- Jérôme Euzenat and Chan Le Duc. “Methodological Guidelines for Matching Ontologies.” In *Ontology Engineering in a Networked World*, 2012. [Ordered matching procedure](https://exmo.inria.fr/files/publications/euzenat2012a.pdf). [euzenat2012]
- Jérôme Euzenat and Pavel Shvaiko. *Ontology Matching*. Second edition, Springer, 2013. [Correspondence and evaluation model](https://book.ontologymatching.org/). [euzenat2013]
