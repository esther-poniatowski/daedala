---
tags:
  - reference
aliases:
  - TMS
index: "[[_index]]"
---

# Truth-maintenance systems

A truth-maintenance system records the justifications for current beliefs and revises dependent beliefs when those justifications change [doyle1979].

## Native system

**Organization.** Belief labels remain distinct from recorded reasons, and dependency relations connect supported beliefs to their assumptions and justifications.

**Operation.** A changed assumption or justification revises the affected belief set and can trigger dependency-directed backtracking to responsible assumptions.

**Output.** The maintained belief set and its justifications support incremental revision instead of complete recomputation.

## Native elements relevant to Daedala

**Justification records.** A belief label and the reasons that currently support it remain separate, making the current basis inspectable [doyle1979]. ^justification-records

**Dependency-directed revision.** Changes propagate through recorded dependencies and can locate responsible assumptions through backtracking. ^dependency-directed-revision

## Daedala contributions

The [assurance-dependency contribution](../contributions/preserve-assurance-dependencies.md) extends justification records with authorities and versioned warrants. The [lifecycle-state contribution](../contributions/project-lifecycle-states.md) uses dependency-directed revision to preserve unaffected states.

## Limits

**Excluded responsibility.** A truth-maintenance label does not establish epistemic truth, evidence admission, satisfaction, or baseline acceptance.

**Transformation boundary.** Daedala adds explicit authorities, activation states, dormant-object handling, prerequisite versions, and baseline governance.

## Sources

- Jon Doyle. “A Truth Maintenance System.” *Artificial Intelligence* 12, 231–272, 1979. [DOI](https://doi.org/10.1016/0004-3702(79)90008-0). [doyle1979]
