---
tags:
  - reference
aliases:
  - TMS
index: "[[_index]]"
---

# Truth-maintenance systems

A truth-maintenance system records the justifications for current beliefs and revises dependent beliefs when those justifications change [doyle1979].

## Native method

Doyle's system associates each belief with recorded reasons. When an assumption or justification changes, the system revises the affected belief set and can use dependency-directed backtracking to locate responsible assumptions [doyle1979].

The method separates a belief label from the reason that currently supports it. This separation permits incremental revision instead of recomputing every conclusion from the beginning.

## Candidate contribution

Daedala uses reason maintenance for versioned warrants and structural dependency closure. A change invalidates active dependents and marks inactive dependents as latently stale. Reactivation verifies prerequisite versions before an earlier warrant can govern again.

Only immediate load-bearing relations require registration. Transitive impact may be derived from those edges.

## Limits

A truth-maintenance label does not establish epistemic truth, evidence admission, satisfaction, or baseline acceptance. Daedala adds explicit authorities, activation states, dormant-object handling, and baseline governance.

## Sources

- Jon Doyle. “A Truth Maintenance System.” *Artificial Intelligence* 12, 231–272, 1979. [DOI](https://doi.org/10.1016/0004-3702(79)90008-0). [doyle1979]
