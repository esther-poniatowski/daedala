---
tags:
  - methodology
index: "[[_index]]"
---

# Design decisions

The *design-decision operation* converts genuine alternatives into traceable selections without hiding rejected or deferred options.

## Admission rule

A choice enters the rationale when its alternatives can change a governed property. Governed properties fall into four groups:

- declared uses and acceptance results;
- component responsibilities, interfaces, and dependencies;
- interpretations and premises;
- evaluation results and later decisions.

The project must revise this threshold when material choices escape the record.

## Design-question topology

The *design-question topology* distinguishes prerequisites, mutually dependent choices, and exposition order through these fields:

| Field | Topology determinant |
| --- | --- |
| **Question** | states the genuine choice whose alternatives change a governed property |
| **Rationale** | states why the governed framework requires the choice |
| **Decomposition** | identifies lower design questions that delimit the choice |
| **Decision prerequisites** | identifies questions that must be decided before this question or group |
| **Joint-decision group** | identifies mutually presupposing questions decided as one configuration |
| **Exposition order** | orders the explanation of group members without creating a decision dependency |
| **Authority and status** | references the typed assignment that accepts, blocks, or reopens the topology and records the resulting status |

A joint-decision group contains design questions that mutually presuppose one another. External prerequisites determine when the group may be decided. Relations among group members determine exposition only and cannot create a sequence of separate decisions. The group does not merge the questions or add inference rules to the five [assurance strata](obligation-graph.md).

The method does not yet define whether an authority declares joint-decision groups or a dependency-graph operation derives them. The design-question authority must state the rule used.

## Procedure

The decision procedure orders discovery, admission, assessment, and selection by their prerequisites:

1. State the design question and the boundary of the choice.
2. Enumerate admissible options before selecting one.
3. When several independent choices form a configuration space, construct the dimensions of that space.
4. Exclude combinations with demonstrated pairwise or higher-order conflicts.
5. Appraise each evidence instance used for criterion work, and adjudicate each source claim proposed to warrant admission.
6. Discover criteria across the governed properties, affected perspectives, appraised sources, source-coverage profiles, and applicable constraints.
7. Define and execute a [discovery protocol](discovery-control.md), then record its stopping evidence and residual uncertainty.
8. Review criterion coverage before assessing options.
9. Validate and admit or reject each criterion against its governing property, applicability, provenance, and conflicts.
10. Record the evidence or explicit premise supporting each assessment.
11. Compare every feasible admitted option under the same applicable criteria.
12. Derive dominance, outranking, or incomparability through the declared comparison rules.
13. State the conclusion rule that converts assessments into a decision.
14. Select, reject, or defer each option, and record the rationale.

## Decision record

The *decision record* preserves one situated choice through these fields:

| Field | Decision determinant |
| --- | --- |
| **Question** | fixes the choice being made |
| **Scope** | bounds the situations governed by the decision |
| **Criteria** | states how each relevant property is read |
| **Options** | references one option record for every admitted alternative |
| **Option assessments** | references one assessment record for every applicable option–criterion pair |
| **Conclusion rule** | states how assessments and tradeoffs determine the outcome |
| **Outcome** | identifies the option or compatible configuration produced by the conclusion rule |
| **Rationale** | explains how the conclusion follows from the option assessments |
| **Reopening condition** | identifies a change that invalidates the decision |

## Criterion record

The *criterion record* defines how one relevant property affects a decision through these fields:

| Field | Decision determinant |
| --- | --- |
| **Governing property** | identifies the hard obligation, satisficing objective, or optimization criterion served by the criterion |
| **Operational reading** | states how an observed property changes feasibility or preference |
| **Provenance** | identifies the authority or evidence that warrants the criterion |
| **Applicability** | states the options and situations governed by the criterion |
| **Conflicts** | identifies criteria that cannot be applied jointly without a conclusion rule |
| **Validation status** | records proposed, admitted, rejected, or blocked state after relevance review |

An optimization criterion is a criterion subtype and must satisfy this validation contract before route comparison can use it.

Criterion discovery may consider open, defeated, or blocked source claims so that disagreement does not hide a candidate criterion. Criterion admission requires admitted evidence and a `warranted` status for every source claim used as its provenance. An admitted argument rule must support that status.

## Criterion-set record

This record binds a [discovery execution](discovery-control.md) to the criteria that can change one governed decision. The execution owns the protocol version, search state, stopping evidence, residual uncertainty, authority assignment, and verdict.

| Field | Coverage determinant |
| --- | --- |
| **Governed decision** | identifies the comparison that the set must support |
| **Criterion-set identity and version** | identifies the fixed set assessed for coverage |
| **Discovery-execution reference** | identifies the protocol-bound execution that produced the candidate set and coverage evidence |
| **Criterion-class requirements** | states which governed properties, affected perspectives, and source classes require representation |
| **Coverage status** | derives `open`, `accepted`, or `blocked` from the execution verdict and criterion-class requirements |

An accepted coverage status warrants comparison only within the protocol scope, stopping rule, and represented criterion classes. If a late criterion can change feasibility, preference, or an assessment warrant, then it reopens the earlier comparison. If a criterion applies only to choices within a confirmed route, then it remains route-local.

## Option-assessment record

The *option-assessment record* applies one criterion to one option through these fields:

| Field | Decision determinant |
| --- | --- |
| **Option** | identifies one candidate answer |
| **Criterion** | identifies the rule governing the assessment |
| **Decision effect** | records how the criterion reads the relevant property |
| **Assessment** | states how the option performs under the criterion |
| **Warrant** | references admitted evidence or an explicit premise |

## Option record

The *option record* identifies one candidate answer and its current decision state through these fields:

| Field | Decision determinant |
| --- | --- |
| **Option** | identifies one candidate answer |
| **Compatibility constraints** | states the combinations excluded by the option |
| **Assessments** | references every assessment of the option under each applicable criterion |
| **Status** | applies one authoritative option status |

## Decision effects

The decision effect states how the property observed in an assessment changes feasibility or preference:

| Effect | Reading rule |
| --- | --- |
| **Favorable** | the property increases preference for the option |
| **Unfavorable** | the property decreases preference for the option |
| **Required** | absence of the property excludes the option |
| **Disqualifying** | presence of the property excludes the option |

## Configuration rule

Morphological dimensions generate candidate configurations. Decision criteria select among the compatible configurations. Pairwise checks cannot detect every higher-order conflict. Therefore, the final configuration requires a whole-system check.

Configuration selection treats each [joint-decision group](#design-question-topology) as one configuration boundary.

## Conflict record

The *conflict record* identifies the incompatible participants, the obligation at risk, and the decision required to remove the incompatibility through these fields:

| Field | Compatibility determinant |
| --- | --- |
| **Participants** | identifies every object required for the conflict to occur |
| **Activation condition** | states when the constraint applies |
| **Affected obligation** | identifies the use or obligation placed at risk |
| **Consequence** | states what becomes infeasible or invalid |
| **Warrant** | references admitted evidence or an explicit premise |
| **Status** | records open, blocking, resolved, or inapplicable state |
| **Resolution** | states the decision or change that removes the conflict |

## Option status

The *option status* records how one option currently participates in its governed decision:

| Status | Reading rule |
| --- | --- |
| **Open** | the option remains under consideration |
| **Selected** | the decision retains the option for the current situation |
| **Rejected** | the decision excludes the option for the current situation |
| **Deferred** | a named missing condition prevents selection or rejection |
| **Superseded** | a later decision replaces the selected option |

## Deferral rule

Insufficient evidence does not force selection. A deferred option must state the missing evidence, responsible authority, and condition that will reopen the decision.

## Outcome rule

The conclusion rule assigns one status to every option record. The decision outcome must match the selected option or compatible configuration. An assessment under one criterion cannot assign option status. In addition, the outcome emits typed deltas for each component, relation, invariant, interface, or removal changed by the decision.
