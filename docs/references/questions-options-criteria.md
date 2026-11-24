---
tags:
  - reference
aliases:
  - QOC
index: "[[_index]]"
---

# Questions, Options, and Criteria

Questions, Options, and Criteria (QOC) represents a design space with three constructs. Questions identify issues. Options propose answers, and criteria assess those answers [maclean1991].

## Native system

**Organization.** Questions identify design issues, options propose answers, and criteria support or oppose the options. Empirical data, theory, requirements, or analogies can justify those relations.

**Operation.** Designers construct the rationale graph alongside the artifact rather than recording a chronological transcript.

**Output.** The graph preserves selected and rejected alternatives so that a changed criterion can reopen an earlier choice.

## Native elements relevant to Daedala

**QOC graph.** Questions, options, criteria, and justification form a non-chronological rationale graph that preserves the design space [maclean1991]. ^qoc-graph

**Criterion relations.** A criterion supports or opposes an option under the justification attached to that relation. ^criterion-relations

## Daedala contributions

The [design-rationale contribution](../contributions/record-design-rationale.md) separates criteria from evidence and statuses. The [configuration contribution](../contributions/generate-compatible-configurations.md) uses the design-space boundary, and the [route-comparison contribution](../contributions/compare-feasible-routes.md) retains the authorized reasons for route selection.

## Limits

**Excluded responsibility.** QOC does not discover questions, validate criteria, or establish that an encoded choice is sound.

**Admission boundary.** Recording every minor choice may cost more than it contributes, so Daedala requires a consequence-based admission rule.

## Sources

- Allan MacLean, Richard M. Young, Victoria M. E. Bellotti, and Thomas P. Moran. “Questions, Options, and Criteria: Elements of Design Space Analysis.” *Human–Computer Interaction* 6, 201–250, 1991. [Questions–options–criteria notation](https://doi.org/10.1080/07370024.1991.9667168). [maclean1991]
