---
tags:
  - methodology
index: "[[_index]]"
---

# Evaluation

The *evaluation operation* tests a framework's internal coherence and external adequacy for its declared situation.

## Evaluation episode

An *evaluation episode* compares declared objectives and acceptance questions with results observed or derived from framework use or analysis. These fields preserve that comparison and its routing decision:

| Field | Evaluation determinant |
| --- | --- |
| **Framework and candidate version** | identifies the artifact under evaluation |
| **Declared situation** | identifies the operating context and boundary |
| **Objectives and questions** | identifies the expected results under test |
| **Method and context of use** | states how the framework is demonstrated, analyzed, simulated, proved, or applied |
| **Observed or derived results** | records the results produced by the method |
| **Admitted evidence** | supplies the warranted basis for the comparison |
| **Comparison** | relates each expected result to the observed or derived result |
| **Evaluation dimensions** | identifies the authorized dimensions, including utility, quality, or efficacy when applicable |
| **Discrepancies** | records failed or blocked comparisons |
| **Preserved results** | identifies unaffected accepted material |
| **Revision target** | identifies the earliest determinant responsible for each discrepancy |
| **Routing decision** | selects revision, reevaluation, stop without acceptance, or baseline adjudication |
| **Authority assignment and reopening condition** | references the typed routing authority and states what invalidates its decision |

The evaluation method must match the claim: a demonstration or case can establish performance in its governed context, while a logical proof can establish only the proposition derived under its premises. Utility, quality, and efficacy are activated dimensions rather than automatic substitutes for the framework's declared uses.

## Evaluation order

Evaluation applies its checks in dependency order, because a later adequacy judgment relies on the earlier activation, meaning, and compatibility results:

1. **Determine activation:** verify that every obligation and gate has a current activation verdict.
2. **Verify traceability:** trace every component to a primary governing hard obligation or satisficing objective and a source decision. In addition, trace each component derived from a declared use to an acceptance question.
3. **Verify dependencies:** verify that every required [dependency](change-control.md) holds.
4. **Resolve terminology:** verify that every designation resolves to an admitted concept in the relevant scope.
5. **Test semantic compatibility:** verify that no unresolved meaning or premise conflict changes a required interpretation.
6. **Test configuration compatibility:** verify that no selected pair or higher-order combination has a blocking conflict.
7. **Test acceptance coverage:** answer every acceptance question at its declared level of formality.
8. **Test external adequacy:** require evidence admitted for the situation to support every required external property.
9. **Assess residual risk:** require every retained risk to have a threshold, monitoring role, authority assignment, mitigation, and reopening trigger.
10. **Verify revision readiness:** require every load-bearing object to expose its dependents for change inspection.

## Declared-use acceptance record

The *declared-use acceptance record* specializes the canonical [satisfaction-witness contract](obligation-graph.md) for a hard obligation derived from a declared use. One record evaluates one declared use and contains one answer entry for every question required by that use's question-aggregation rule. These fields determine its verdict:

| Field | Adequacy determinant |
| --- | --- |
| **Declared use and governed obligation** | references the required result and the hard obligation whose satisfaction is adjudicated |
| **Question-answer entries** | contains one entry for every acceptance question required by the use's aggregation rule |
| **Aggregation result** | applies the versioned question-aggregation rule to the question pass results |
| **Verdict** | applies the authoritative [satisfaction verdict](obligation-graph.md) to the governed obligation |

Each question-answer entry owns the observed evaluation of one accepted question contract:

| Entry field | Adequacy determinant |
| --- | --- |
| **Acceptance question and version** | references the question contract and pass rule governing the entry |
| **Answer** | states the result supplied by the framework |
| **Supporting components** | identifies the parts responsible for the answer |
| **Evidence** | supports the answer at the required level |
| **Achieved formality** | distinguishes interpretive, computational, and formally entailed answers |
| **Pass result** | records `passed`, `failed`, or `blocked` under the question's pass rule |

## Adequacy decision

Evaluation produces one canonical satisfaction witness for every active hard obligation and satisficing objective. A declared-use-derived hard obligation uses the specialized acceptance record, including all question-answer entries required by its declared use. The authoritative [baseline rules](obligation-graph.md) determine whether the resulting verdicts admit a full or qualified baseline. Optimization criteria receive assessments rather than satisfaction verdicts.

An evaluation episode routes work but does not assign satisfaction or baseline status. Proceeding to baseline adjudication is admissible only when the canonical witnesses and gates independently satisfy their rules. Deferred improvement cannot waive a failed hard obligation.

## Evidence rule

Each evidence type requires its own [admission profile](source-appraisal.md). Evidence types cannot inherit one appraisal rule merely because they support the same decision.

## Failure localization

An evaluation failure reopens its earliest failed determinant. A terminology collision returns to semantic control. Unsupported option performance returns to the assessment. A missing component interface returns to assembly. An unanswered use returns to the acceptance question or framework design.

The revision route preserves unaffected accepted results and invalidates every dependent warrant of the failed determinant. The responsible authority reevaluates the revised closure before another routing decision.

## Validity boundary

A passing evaluation supports only the declared situation, evidence scope, and formality level. Broader validity requires a new situation and another evaluation.
