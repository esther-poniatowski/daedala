---
tags:
  - reference
aliases:
  - P-Plan
index: "[[_index]]"
---

# P-Plan

P-Plan extends PROV-O with a vocabulary for plans. Its relations connect planned steps and variables to their execution [garijo2012].

## Native system

**Organization.** A plan contains steps and variables. Relations order steps, connect their inputs and outputs, and relate planned elements to activities or entities observed during execution.

**Operation.** A bundle can associate one run with its plan, making deviations and realizations queryable [garijo2013_p-plan].

**Boundary.** P-Plan describes an instantiated plan rather than the reusable method definition or the rationale for selecting that plan.

## Native elements relevant to Daedala

**Plan realization.** Planned steps and variables connect to the activities and entities that realize one run [garijo2013_p-plan]. ^plan-realization

## Daedala contributions

The [plan-execution representation](../contributions/represent-plan-execution.md) conditionally combines P-Plan with workflow and provenance models.

## Limits

**Excluded responsibility.** P-Plan does not record why a plan was selected or whether its steps are epistemically adequate.

**Dependency.** The model depends on PROV-O for execution provenance and becomes relevant only after method selection.

## Sources

- Daniel Garijo and Yolanda Gil. “Augmenting PROV with Plans in P-Plan.” Linked Science Workshop, 2012. [Plan-provenance model](https://dgarijo.com/papers/p-plan-lisc2012.pdf). [garijo2012]
- Daniel Garijo. *The P-Plan Ontology*. 2013. [Ontology specification](https://www.opmw.org/model/p-plan/). [garijo2013_p-plan]
