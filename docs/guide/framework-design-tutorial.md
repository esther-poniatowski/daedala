---
tags:
  - guide
index: "[[_index]]"
---

# Worked framework-design tutorial

This tutorial applies the eight-stage [framework-design route](framework-design-overview.md) to a small fictional framework for reviewing research projects.

## Prerequisites

The example assumes no existing Daedala records. The worked problem concerns a research group with an internal project checklist and two candidate decision structures. The selected fields illustrate the method. The linked methodology notes define the complete record contracts.

## Design problem

The fictional group needs a consistent decision procedure for admitting a research project to internal review. Reviewers currently differ, and some assign a positive overall judgment despite missing governance approval.

The framework must let a researcher identify the next required action. The same framework must let a group lead distinguish projects that are ready, blocked, or still under revision.

## Frame the job

The framing stage converts the initial concern into uses that can later be tested.

The [situation record](../methodology/framing-and-requirements.md) contains these example values:

| Field | Example value |
| --- | --- |
| **Purpose** | determine whether a research project may enter internal review and identify its next required action |
| **Users** | project researcher and group lead |
| **Context** | projects prepared for an internal scientific review |
| **Boundary** | scientific readiness and required governance evidence; funding and publication venue remain excluded |
| **Authority** | group lead accepts the situation and baseline |
| **Constraints** | governance approval is mandatory for `ready`; one short review session; decisions must remain inspectable |

Two declared uses govern the framework:

| User role | Required result | Acceptance question | Pass rule |
| --- | --- | --- | --- |
| project researcher | identify the next action required before review | What must change before this project can enter review? | the framework names every blocking condition and one next action for each |
| group lead | assign a readiness state with a visible basis | Is the project ready, blocked, or under revision, and why? | `ready` is impossible while a mandatory prerequisite lacks admitted evidence |

Both uses become hard obligations because failure would defeat the framework's purpose. The second obligation makes governance approval non-compensable whenever its condition is mandatory. The group lead then checks for a missing role or required result. After that check passes, the group lead accepts the situation.

## Gather trustworthy inputs

The input stage examines the material proposed for reuse before it shapes the framework.

The fictional internal checklist covers the research question, analysis plan, and governance approval. The group reads the complete checklist and records its current version. The checklist identifies recurring review concerns. However, it defines neither readiness states nor decision rules.

The source contribution adapts checklist categories into governed conditions:

| Determinant | Example decision |
| --- | --- |
| **Native construct** | three checklist categories |
| **Target use** | supply candidate readiness conditions |
| **Identity policy** | preserve the category identities |
| **Structural change** | adapt checklist items into evidence-bearing conditions |
| **Combination operation** | combine the adapted conditions with a new status rule |
| **Limitation** | the checklist supplies concerns, not proof that the concerns are complete |

The project admits the categories for adaptation and records residual uncertainty about missing review concerns. A purposive discovery protocol continues until additional reviewer interviews produce no new concern under the declared novelty rule. This stopping result does not claim exhaustive coverage.

## Stabilize meanings

The semantic stage resolves a collision before the project compares design options. One reviewer uses *ready* to mean “suitable for discussion.” Another uses it to mean “all prerequisites satisfied.”

The target concept system separates these meanings:

| Concept | Definition | Preferred designation |
| --- | --- | --- |
| discussion candidate | project that can benefit from review despite incomplete prerequisites | under revision |
| review-ready project | project whose mandatory prerequisites have admitted supporting evidence | ready |
| blocked project | project that lacks evidence for a mandatory prerequisite | blocked |

The old uses of *ready* are not equivalent. The framework retains *ready* only for the second concept and tests imported checklist terms against these definitions.

## Make choices explicit

The decision stage compares two structures for deriving the project state:

- **Aggregate score:** assign points to all conditions and declare the project ready above a threshold.
- **Mandatory gates:** require every mandatory condition, then use non-mandatory conditions to identify improvements.

The design question asks how evidence should determine the readiness state. Three criteria govern the comparison between aggregate scores and mandatory gates:

| Criterion | Operational reading |
| --- | --- |
| **Mandatory-condition protection** | an option is disqualified when strong performance elsewhere can compensate for missing governance evidence |
| **Traceability** | an option is favored when each state identifies the rule applied and the evidence used |
| **Review effort** | lower effort favors an option only after hard obligations remain feasible |

The aggregate score fails mandatory-condition protection because enough points can hide missing governance approval. The gate structure remains feasible and provides direct traceability. Therefore, the decision selects mandatory gates. Lower review effort cannot rescue the infeasible score option.

## Plan a feasible route

The planning stage combines adaptation with new construction. The existing categories are adapted, while the readiness states and decision rules are constructed for the target situation.

The situated route contains these operations:

1. Adapt each checklist item into a condition with required evidence.
2. Classify each condition not fixed by framing as mandatory or non-mandatory under an accepted decision.
3. Define how condition results produce `ready`, `blocked`, or `under revision`.
4. Define how each unmet condition produces a next action.
5. Assemble the records and test them on sample projects.
6. Evaluate both declared uses and route any discrepancy.

The route covers both hard obligations. Its inputs are available, each operation has an owner, and the route reaches assignable actions. The group lead confirms it after verifying that no branch lacks a terminal state.

## Build the framework

The assembly stage gives each retained responsibility one component and connects their interfaces.

| Component | Responsibility | Required input | Provided output |
| --- | --- | --- | --- |
| **Project evidence record** | preserve evidence for each governed condition | project documents and reviewer observations | evidence and its provenance |
| **Condition evaluator** | compare evidence with one condition rule | condition evidence and rule | passed, failed, or blocked condition result |
| **State evaluator** | derive the project state | all mandatory and non-mandatory condition results | ready, blocked, or under revision |
| **Action generator** | identify required changes | failed or blocked condition results | next action linked to each condition |
| **Decision trace** | preserve the basis of the state and actions | results, rules, and evidence versions | reconstructible review record |

Each component has one primary responsibility. The state evaluator depends on the complete set of condition results, while the action generator depends only on unmet conditions. The decision trace records both dependencies without taking over either production responsibility.

## Evaluate and route findings

The evaluation stage tests the framework on a sample project. The sample has a clear research question and analysis plan but lacks governance approval.

The pilot observation becomes an evidence instance for evaluating this sample project. Its admission profile checks the review record and reviewer authority. The evidence instance receives an `Admitted` verdict before it supports either acceptance answer.

The condition evaluator correctly reports a blocked governance condition. The state evaluator returns `blocked`, so the group lead's acceptance question passes. The action generator initially emits “complete missing requirements.” This output does not identify the required action precisely enough for the researcher.

This discrepancy fails the researcher's acceptance question. The earliest failed determinant is the action generator's output contract. The situation, terminology, and state rule remain valid. Therefore, evaluation reopens only the action generator. Every result that uses its output also reopens.

The revised action contract requires each action to name:

- the unmet condition;
- the evidence required to satisfy it;
- the responsible role;
- the condition that triggers reevaluation.

The revised action for the sample project is explicit:

> The project researcher must attach the approved governance record; reevaluate the governance condition after the record is admitted.

The action now tells the researcher what to supply. Therefore, the first acceptance question passes.

## Accept and maintain a baseline

The acceptance stage records the evaluated version and the dependencies that later changes may invalidate.

The example baseline records:

| Field | Example value |
| --- | --- |
| **Framework version** | fictional review framework version 1 |
| **Governing situation** | accepted internal-review situation |
| **Situated route** | checklist adaptation combined with construction of the readiness rule |
| **Hard obligations** | both declared uses satisfied |
| **Gate results** | every active gate passed |
| **Qualification** | full baseline for the declared situation |
| **Acceptance authority** | group lead |

Suppose that the group later adds a reproducibility requirement. The group first revises the design situation and compiles the new use into a hard obligation. The new reproducibility condition begins with `Open` status. Impact analysis reopens every accepted component that depends on the changed situation. The affected set includes the project evidence record, each evaluator, the action generator, the decision trace, their evaluation records, and the baseline. Existing evidence remains preserved, but the affected component records must pass their gates again.

The group defines the evidence required by the reproducibility condition. Then, the group updates every affected input, interface, rule, and dependency. A second assembly and evaluation pass refreshes the satisfaction witnesses and gate results. The dependency-completeness audit confirms the revised immediate edges. After the revision gate passes, the group lead accepts fictional review framework version 2 as the successor baseline.

The completed revision demonstrates the purpose of dependency records: a changed requirement reopens and reevaluates its affected closure without discarding unrelated accepted work.

## Completion check

The fictional run is complete because every condition holds:

- each declared use has a satisfied acceptance question;
- every source contribution has an explicit transformation;
- no semantic collision changes a rule or result;
- the selected option is feasible and follows from admitted criteria;
- every component has one responsibility, owner, and current dependency set;
- every active hard obligation has a canonical satisfaction witness with a `satisfied` verdict;
- every discrepancy has been routed and resolved;
- the baseline records its authority, gate results, and reopening dependencies.

The example is a teaching projection rather than a reusable template. A new project begins with the [framework-design overview](framework-design-overview.md) and uses the authoritative record contracts linked from each stage.
