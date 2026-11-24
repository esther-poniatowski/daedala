---
tags:
  - contribution
index: "[[_index]]"
---

# Compare feasible routes

The *contribution record* defines how Daedala compares feasible route candidates under an authorized partial order that can preserve incomparability. ^compare-feasible-routes

**Native bases.**

- [preference structures](../references/multiple-criteria-decision-analysis.md#^preference-structures)
- [criterion relations](../references/questions-options-criteria.md#^criterion-relations)

**Target use.** Method assembly must choose among feasible routes without allowing preference scores to compensate for failed hard obligations.

**Evidence appraisals.** The source accounts support explicit preference assumptions, outranking, and criterion-to-option relations. Separate evidence-instance identifiers remain to be assigned.

**Contribution role.** Method fragment for route comparison.

**Applicability.** The contribution applies only after hard obligations and gates have removed infeasible candidates.

**Basis transformations.** MCDA comparison rules become declared route-conclusion rules, while QOC preserves the criteria and reasons that support or oppose each route option.

**Combination operation.** Synthesis.

**Compatibility conditions.** Compensation, value scales, dominance, outranking, ties, and incomparability require explicit authorized semantics.

**Status.** Accepted.

**Reopening condition.** Reopen when feasibility, criteria, assessments, or the comparison rule changes.
