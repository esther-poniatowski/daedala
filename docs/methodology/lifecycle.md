---
tags:
  - methodology
index: "[[_index]]"
---

# Lifecycle

The *lifecycle projection* groups active obligations and gates into ordered [lifecycle states](glossary.md#lifecycle-state) that readers can use to follow a design run. The projection does not activate obligations or gates. When a gate fails, its failure route returns work to the earliest invalid warrant and preserves unaffected accepted material.

## Run state

Each lifecycle state receives one lifecycle status, a responsible agent, and, after acceptance, a decision date.

The sequence orders acceptance states rather than every operation. Provisional semantic checks and probes may precede route confirmation. The `Semantics controlled` state records final semantic closure for the confirmed route.

The lifecycle states follow the dependency order of their accepted outputs:

1. **Situation framed:** the [design situation](framing-and-requirements.md), role records, authority assignments, and framing-coverage record are accepted.
2. **Uses declared:** each declared use references the situation and role, has an activation rule, and has at least one [acceptance question](framing-and-requirements.md).
3. **Situation evidence appraised:** every fact used for activation has admitted evidence or an authorized uncertainty status.
4. **Graph compiled:** situation facts activate the applicable obligations and gates.
5. **Criterion bases appraised:** every evidence instance used for criterion work has an appraisal verdict, and every source claim proposed to warrant admission has an epistemic status.
6. **Criteria admitted:** every criterion capable of changing route feasibility or preference belongs to an accepted [criterion set](design-decisions.md).
7. **Route inputs appraised:** every reference contribution and method fragment considered for route construction is admitted for an active obligation.
8. **Candidates assembled:** each [route candidate](method-assembly.md) binds compatible fragments and supplies coverage witnesses.
9. **Route confirmed:** probes are appraised and one candidate passes the route conclusion rule.
10. **Semantics controlled:** [concept records and correspondences](semantic-control.md) have no blocking ambiguity.
11. **Route-local choices resolved:** every adopted option within the confirmed route has a [decision rationale](design-decisions.md).
12. **Framework assembled:** the [component set](framework-assembly.md) satisfies every interface and dependency.
13. **Framework evaluated:** the [framework evaluation](evaluation.md) covers internal coherence and required external properties.
14. **Evaluation routed:** the evaluation episode selects revision, reevaluation, stop without acceptance, or baseline adjudication.
15. **Baseline accepted:** the [baseline record](change-control.md) preserves the accepted framework and decision state.

## Lifecycle status

The *lifecycle status* records whether one lifecycle state has the outputs and acceptance required to advance:

| Status | Reading rule |
| --- | --- |
| **Open** | the state lacks one or more required outputs |
| **Ready** | every required output exists and awaits acceptance |
| **Accepted** | the responsible authority accepted the state outputs |
| **Reopened** | a changed determinant requires another gate decision |

## Gate profile

The *gate profile* defines when one gate applies, what evidence it tests, and where failure returns the work:

| Field | Gate determinant |
| --- | --- |
| **Activation rule** | derives whether the gate applies from situation facts and active obligations |
| **Modality** | distinguishes mandatory gates from optional assurance gates |
| **Pass rule** | maps the required evidence to a gate verdict |
| **Required evidence** | identifies the satisfaction witnesses and records judged by the gate |
| **Waiver rule** | states whether a waiver is possible and which conditions permit it |
| **Authority** | references the typed assignment that may accept the verdict or waiver |
| **Failure route** | identifies the earliest warrant reopened by failure |

A waiver cannot bypass a hard obligation or declared use. Before execution, the active gate set is compiled from the accepted situation facts and active obligations. An unknown activation condition for a mandatory gate activates the gate or blocks route confirmation.

## Gate verdict

The *gate verdict* records the result of applying one active gate's pass or waiver rule:

| Verdict | Reading rule |
| --- | --- |
| **Passed** | the required evidence satisfies the gate's pass rule |
| **Failed** | the required evidence violates the pass rule |
| **Blocked** | a missing prerequisite prevents adjudication |
| **Waived** | the gate is optional and its waiver rule and authority permit omission |

## Gate catalogue

The gate catalogue assigns one pass rule and failure route to each class of design result:

| Gate | Pass rule | Failure route |
| --- | --- | --- |
| **Scope** | Accepted situation, role, authority, use, and framing-coverage records cover every required determinant | Reopen the situation or framing-coverage record |
| **Question** | Each declared use has a testable question, every question relation is typed, and the question set has an accepted coverage review | Reopen the declared use, question set, or framing-coverage record |
| **Evidence** | Each cited evidence instance has an `Admitted` appraisal verdict | Reopen the evidence item or profile |
| **Source** | Each contribution satisfies the [reference-contribution record](source-appraisal.md) | Reopen source appraisal |
| **Semantic** | Every retained designation resolves to an admitted concept and every used correspondence passed its consequence test | Reopen semantic control |
| **Choice** | The criterion set passed coverage review before genuine alternatives were assessed and selected | Reopen the criterion set or design question |
| **Compatibility** | No selected pair or higher-order combination has an unresolved blocking conflict | Reopen the conflicting decisions |
| **Method assembly** | The situated route has compatible fragments with satisfied inputs and ordered dependencies | Reopen method assembly |
| **Framework assembly** | Every component has one responsibility and all required interfaces and dependencies | Reopen framework assembly or its source decision |
| **Adequacy** | Every required acceptance question has a `Satisfied` verdict at the warranted formality | Reopen the earliest failed determinant |
| **Revision** | Every changed object has an inspected impact set and every affected decision has a current status | Reopen change control |

## Iteration rule

A change to any object in the conceptual kernel first recompiles affected activation rules. After recompilation, the [impact procedure](change-control.md) determines the affected states. An evaluation discrepancy reopens the earliest responsible determinant and returns the revised closure to evaluation. The lifecycle never restarts unaffected work merely because an earlier state reopened.

## Completion rule

The `Baseline accepted` state applies the authoritative [baseline rules](obligation-graph.md) to the declared situation. The lifecycle records the resulting transition but does not redefine baseline admissibility.
