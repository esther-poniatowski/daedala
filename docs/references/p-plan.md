---
tags:
  - reference
aliases:
  - P-Plan
index: "[[_index]]"
---

# P-Plan

P-Plan extends PROV-O with a vocabulary for plans. Its relations connect planned steps and variables to their execution [garijo2012].

## Native model

A plan contains steps and variables. Relations order the steps and connect them to their inputs or outputs. Other relations connect planned elements to activities or entities observed during execution. A bundle can associate one run with its plan [garijo2013_p-plan].

The model fills a deliberate gap in PROV-O. PROV-O can identify an entity as a plan, but it does not describe the internal plan structure or connect each planned element to its realization.

## Candidate contribution

Daedala could use P-Plan to represent a selected framework-development procedure before it runs. Planned steps would declare their information requirements and expected artifacts. Execution records could later reveal deviations, omissions, and repeated work.

The adaptation must distinguish a plan from a method definition. A method may permit branches, iteration, and situational selection, while one plan commits to a particular arrangement for one case. Daedala would need separate types for reusable method fragments and instantiated steps.

## Limits

P-Plan does not record why a designer chose a plan or whether its steps are epistemically adequate. The ontology also depends on PROV-O for execution provenance. Therefore, P-Plan becomes relevant after method selection and cannot supply the selection criteria.

## Sources

- Daniel Garijo and Yolanda Gil. “Augmenting PROV with Plans in P-Plan.” Linked Science Workshop, 2012. [Plan-provenance model](https://dgarijo.com/papers/p-plan-lisc2012.pdf). [garijo2012]
- Daniel Garijo. *The P-Plan Ontology*. 2013. [Ontology specification](https://www.opmw.org/model/p-plan/). [garijo2013_p-plan]
