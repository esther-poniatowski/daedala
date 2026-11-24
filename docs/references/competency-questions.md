---
tags:
  - reference
index: "[[_index]]"
---

# Competency questions

Competency questions state required ontology queries. The construct belongs to the larger Grüninger–Fox method and does not supply a complete development lifecycle [gruninger1995].

## Native system

**Organization.** A motivating scenario yields informal questions, the ontology vocabulary restates them, formal questions express entailment or consistency problems, and completeness results test the axioms. Stratification relates higher questions to the lower answers they require [gruninger1995] [uschold1996].

**Operation.** Each proposed object, relation, or axiom traces to an informal question that requires it. Rationale and decomposition constrain the ontology design space without determining one ontology.

**Output.** The method produces a stratified question set and formal adequacy tests for an ontology.

**Boundary.** Question answerability does not establish the completeness, neutrality, or consistency of the question set.

## Native elements relevant to Daedala

**Competency-question sequence.** The sequence from intended use through informal and formal questions traces required representational commitments to their motivating problems [gruninger1995]. ^competency-question-sequence

**Competency-question adequacy.** Formal entailment or consistency questions test whether ontology axioms answer a declared query. A prose framework can support only interpretive answerability unless it declares inference semantics. ^competency-question-adequacy

**Question stratification.** Higher questions can depend on lower answers, while the accompanying rationale explains the decomposition [uschold1996]. Daedala separates answer composition from adjudication order. ^question-stratification

## Daedala contributions

The [acceptance-question derivation](../contributions/derive-acceptance-questions.md) generalizes question-based adequacy beyond ontologies. The [framework-evaluation contribution](../contributions/evaluate-and-revise-frameworks.md) uses the questions as adequacy tests.

## Limits

**Excluded responsibility.** Competency questions leave terminology, evidence, lifecycle control, question-set discovery, and design-choice validity untested.

**Extension boundary.** The source does not define `composes-answer`, `must-precede`, mutually presupposing design-question groups, or their authority semantics. Those relations are Daedala decisions.

## Sources

- Michael Grüninger and Mark S. Fox. “Methodology for the Design and Evaluation of Ontologies.” IJCAI Workshop on Basic Ontological Issues in Knowledge Sharing, 1995. [Questions-to-axioms procedure](https://eil.mie.utoronto.ca/wp-content/uploads/enterprise-modelling/papers/gruninger-ijcai95.pdf). [gruninger1995]
- Mike Uschold and Michael Grüninger. “Ontologies: Principles, Methods and Applications.” *The Knowledge Engineering Review* 11, no. 2 (1996): 93–136. [Stratified competency questions, section 6.4](https://maxapress.com/data/article/ker/preview/pdf/S0269888900007797.pdf). [uschold1996]
