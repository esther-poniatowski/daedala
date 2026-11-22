---
tags:
  - reference
index: "[[_index]]"
---

# Competency questions

Competency questions state required ontology queries. The construct belongs to the larger Grüninger–Fox method and does not supply a complete development lifecycle [gruninger1995].

## Native method

The method begins with a motivating scenario. Problems in that scenario yield informal competency questions. The ontology must contain enough terminology to restate each question. Then, formal questions express entailment or consistency problems over the ontology's axioms. Completeness results test whether those axioms answer the formal questions [gruninger1995].

Uschold and Grüninger recommend stratifying competency questions so that answering a higher question requires answers to lower questions. A rationale or decomposition explains the relation and constrains the ontology's design space without determining one ontology [uschold1996].

This sequence traces each ontological commitment to a use requirement. Every proposed object, relation, or axiom needs an informal question that requires it. The formal questions also distinguish ontologies by their respective problems.

## Candidate contribution

Daedala could adapt competency questions into acceptance questions for any framework. Each question would declare a required decision, explanation, or operation. The completed framework would need to support that result. Each proposed construct would also need a trace to an accepted question.

Daedala must separate informal answerability from formal entailment. A prose framework may supply a defensible answer without a logic that proves completeness. Therefore, only a representation with explicit inference semantics can support a formal adequacy claim.

Daedala extends stratification by distinguishing answer prerequisites from mutually presupposing design questions. The latter are decided as one configuration; any order among their members governs exposition only. This joint-decision rule is a Daedala extension rather than a claim imported from the source.

## Limits

Competency questions test declared uses. The test does not establish the completeness, neutrality, or consistency of the question set. Answerability also leaves terminology and evidence untested. Lifecycle control remains untested as well. An [ontology lifecycle](methontology.md) or a set of [reuse scenarios](neon-methodology.md) would still govern construction and revision.

The source does not define how to detect mutually presupposing groups or how such groups interact with a method's decision authority.

## Sources

- Michael Grüninger and Mark S. Fox. “Methodology for the Design and Evaluation of Ontologies.” IJCAI Workshop on Basic Ontological Issues in Knowledge Sharing, 1995. [Questions-to-axioms procedure](https://eil.mie.utoronto.ca/wp-content/uploads/enterprise-modelling/papers/gruninger-ijcai95.pdf). [gruninger1995]
- Mike Uschold and Michael Grüninger. “Ontologies: Principles, Methods and Applications.” *The Knowledge Engineering Review* 11, no. 2 (1996): 93–136. [Stratified competency questions, section 6.4](https://maxapress.com/data/article/ker/preview/pdf/S0269888900007797.pdf). [uschold1996]
