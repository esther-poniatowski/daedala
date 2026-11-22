---
tags:
  - reference
aliases:
  - MCDA
index: "[[_index]]"
---

# Multiple-criteria decision analysis

Multiple-criteria decision analysis (MCDA) compares alternatives whose consequences matter along several objectives or criteria [keeney1993] [roy1968].

## Native method

Multiattribute value and utility approaches elicit a decision maker's preferences and represent authorized tradeoffs among objectives. Their aggregation rules require substantive assumptions about value scales, preferential independence, and compensation [keeney1993].

Outranking approaches instead test whether the evidence is sufficient to assert that one alternative is at least as good as another. Concordance and discordance rules can preserve incomparability and can prevent a severe disadvantage on one criterion from disappearing inside a total score [roy1968].

## Candidate contribution

Daedala first removes candidates that violate hard obligations. It then compares feasible candidates through an authorized partial order. The default comparison preserves incomparability and permits dominance or outranking only under a declared rule. A compensatory value or utility model is valid only when its authority and assumptions are explicit.

Criterion records also separate the operational reading of a property from the evidence supporting each option assessment.

## Limits

MCDA does not establish feasibility, evidence validity, or satisfaction of an obligation. No aggregation rule may compensate for a failed hard obligation. Daedala imports no fixed ELECTRE variant or threshold semantics by default.

## Sources

- Ralph L. Keeney and Howard Raiffa. *Decisions with Multiple Objectives: Preferences and Value Trade-Offs*. Cambridge University Press, 1993. [Publisher record](https://doi.org/10.1017/CBO9781139174084). [keeney1993]
- Bernard Roy. “Classement et choix en présence de points de vue multiples: la méthode ELECTRE.” *Revue française d'informatique et de recherche opérationnelle* 2, 57–75, 1968. [Bibliographic record](https://www.numdam.org/item/RO_1968__2_1_57_0/). [roy1968]
