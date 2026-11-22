---
tags:
  - methodology
index: "[[_index]]"
---

# Evaluation

Evaluation tests internal coherence and external adequacy for the declared situation.

## Evaluation episode

An evaluation episode compares declared objectives and acceptance questions with results observed or derived from framework use or analysis.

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
| **Authority and reopening condition** | identifies who accepts the route and what invalidates it |

The evaluation method must match the claim: a demonstration or case can establish performance in its governed context, while a logical proof can establish only the proposition derived under its premises. Utility, quality, and efficacy are activated dimensions rather than automatic substitutes for the framework's declared uses.

## Evaluation order

- [ ] **Activation:** every obligation and gate has a current activation verdict.
- [ ] **Traceability:** every component traces to a primary governing hard obligation or satisficing objective and a source decision; declared-use-derived components also trace to an acceptance question.
- [ ] **Dependency satisfaction:** every required [dependency](change-control.md) holds.
- [ ] **Terminology:** every designation resolves to an admitted concept in the relevant scope.
- [ ] **Semantic compatibility:** no unresolved meaning or premise conflict changes a required interpretation.
- [ ] **Configuration compatibility:** no selected pair or higher-order combination has a blocking conflict.
- [ ] **Acceptance coverage:** every acceptance question receives an answer at its declared level of formality.
- [ ] **External adequacy:** evidence admitted for the situation supports every required external property.
- [ ] **Residual risk:** every retained risk has a threshold, owner, authority, mitigation, and reopening trigger.
- [ ] **Revision readiness:** every load-bearing object exposes its dependents for change inspection.

## Declared-use acceptance record

This record specializes the canonical [satisfaction-witness contract](obligation-graph.md) for a hard obligation derived from a declared use.

| Field | Adequacy determinant |
| --- | --- |
| **Acceptance question** | links to the question governing this evaluation |
| **Answer** | states the result supplied by the framework |
| **Supporting components** | identifies the parts responsible for the answer |
| **Evidence** | supports the answer at the required level |
| **Achieved formality** | distinguishes interpretive, computational, and formally entailed answers |
| **Verdict** | applies the authoritative [satisfaction verdict](obligation-graph.md) |

## Adequacy decision

Evaluation produces one canonical satisfaction witness for every active hard obligation and satisficing objective. A declared-use-derived hard obligation uses the specialized acceptance record. The authoritative [baseline rules](obligation-graph.md) determine whether the resulting verdicts admit a full or qualified baseline. Optimization criteria receive assessments rather than satisfaction verdicts.

An evaluation episode routes work but does not assign satisfaction or baseline status. Proceeding to baseline adjudication is admissible only when the canonical witnesses and gates independently satisfy their rules. Deferred improvement cannot waive a failed hard obligation.

## Evidence rule

Each evidence type requires its own [admission profile](source-appraisal.md). Evidence types cannot inherit one appraisal rule merely because they support the same decision.

## Failure localization

An evaluation failure reopens its earliest failed determinant. A terminology collision returns to semantic control. Unsupported option performance returns to the assessment. A missing component interface returns to assembly. An unanswered use returns to the acceptance question or framework design.

The revision route preserves unaffected accepted results and invalidates every dependent warrant of the failed determinant. The responsible authority reevaluates the revised closure before another routing decision.

## Validity boundary

A passing evaluation supports only the declared situation, evidence scope, and formality level. Broader validity requires a new situation and another evaluation.
