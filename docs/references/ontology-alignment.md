---
tags:
  - reference
index: "[[_index]]"
---

# Ontology alignment

Ontology alignment represents correspondences between entities in distinct ontologies. These correspondences support interoperability without silently merging the source systems [euzenat2013].

## Native system

**Organization.** An alignment contains correspondences, each relating two source entities through a stated relation and optional confidence measure. Matching may use lexical, structural, semantic, or external information.

**Operation.** The project states the purpose, selects sources and background resources, configures matching, reviews the result, and evaluates it against a reference alignment or required consequences [euzenat2012] [euzenat2013].

**Warrant.** Evaluation supports completeness and correctness only for the declared purpose and test. Incorrect correspondences can propagate unwanted consequences, while missing ones can block required inferences.

## Native elements relevant to Daedala

**Alignment correspondences.** A correspondence preserves its source entities while stating their relation, justification, confidence, and intended use [euzenat2013]. ^alignment-correspondences

**Consequence evaluation.** A mapping can be evaluated through the consequences required by its intended use rather than only against a reference alignment. ^consequence-evaluation

## Daedala contributions

The [semantic-alignment contribution](../contributions/align-source-semantics.md) broadens correspondences to framework concepts, procedures, criteria, records, and normative claims.

## Limits

**Precondition.** Alignment presupposes two explicit source systems and a purpose for relating them.

**Excluded responsibility.** The method cannot establish the internal validity of either source.

**Representation limit.** Informal frameworks may lack stable identifiers, leaving some correspondences interpretive rather than machine-checkable.

## Sources

- Jérôme Euzenat and Chan Le Duc. “Methodological Guidelines for Matching Ontologies.” In *Ontology Engineering in a Networked World*, 2012. [Ordered matching procedure](https://exmo.inria.fr/files/publications/euzenat2012a.pdf). [euzenat2012]
- Jérôme Euzenat and Pavel Shvaiko. *Ontology Matching*. Second edition, Springer, 2013. [Correspondence and evaluation model](https://book.ontologymatching.org/). [euzenat2013]
