---
tags:
  - reference
aliases:
  - MCDA
index: "[[_index]]"
---

# Multiple-criteria decision analysis

Multiple-criteria decision analysis (MCDA) compares alternatives whose consequences matter along several objectives or criteria [keeney1993] [roy1968].

## Native system

**Organization.** Multiattribute value and utility approaches aggregate authorized tradeoffs under assumptions about scales, preferential independence, and compensation. Outranking approaches use concordance and discordance to test whether one alternative is at least as good as another.

**Operation.** The decision authority selects a preference model, supplies its assumptions, and applies the resulting comparison rule to assessed alternatives.

**Output.** The method produces a ranking, choice, partial order, or incomparability relation under the selected model.

**Boundary.** The comparison presupposes admissible alternatives, criteria, assessments, and preference assumptions.

## Native elements relevant to Daedala

**Preference structures.** Value, utility, dominance, and outranking rules encode different assumptions about tradeoffs, compensation, ties, and incomparability [keeney1993] [roy1968]. ^preference-structures

## Daedala contributions

The [design-rationale contribution](../contributions/record-design-rationale.md) preserves authorized criterion relations. The [route-comparison contribution](../contributions/compare-feasible-routes.md) applies preference rules only after feasibility.

## Limits

**Excluded responsibility.** MCDA does not establish feasibility, evidence validity, or satisfaction of an obligation.

**Import boundary.** Daedala imports no fixed ELECTRE variant or threshold semantics, and no aggregation may compensate for a failed hard obligation.

## Sources

- Ralph L. Keeney and Howard Raiffa. *Decisions with Multiple Objectives: Preferences and Value Trade-Offs*. Cambridge University Press, 1993. [Publisher record](https://doi.org/10.1017/CBO9781139174084). [keeney1993]
- Bernard Roy. “Classement et choix en présence de points de vue multiples: la méthode ELECTRE.” *Revue française d'informatique et de recherche opérationnelle* 2, 57–75, 1968. [Bibliographic record](https://www.numdam.org/item/RO_1968__2_1_57_0/). [roy1968]
