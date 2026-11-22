---
tags:
  - methodology
index: "[[_index]]"
---

# Design decisions

Design decisions convert genuine alternatives into traceable selections without hiding rejected or deferred options.

## Admission rule

A choice enters the rationale when its alternatives can change a governed property. Governed properties fall into four groups:

- declared uses and acceptance results;
- component responsibilities, interfaces, and dependencies;
- interpretations and premises;
- evaluation results and later decisions.

The project must revise this threshold when material choices escape the record.

## Design-question topology

| Field | Topology determinant |
| --- | --- |
| **Question** | states the genuine choice whose alternatives change a governed property |
| **Rationale** | states why the governed framework requires the choice |
| **Decomposition** | identifies lower design questions that delimit the choice |
| **Decision prerequisites** | identifies questions that must be decided before this question or group |
| **Joint-decision group** | identifies mutually presupposing questions decided as one configuration |
| **Exposition order** | orders the explanation of group members without creating a decision dependency |
| **Authority and status** | identifies who accepts, blocks, or reopens the topology |

A joint-decision group contains design questions that mutually presuppose one another. External prerequisites determine when the group may be decided. Relations among group members determine exposition only and cannot create a sequence of separate decisions. The group does not merge the questions or add inference rules to the five [assurance strata](obligation-graph.md).

The method does not yet define whether an authority declares joint-decision groups or a dependency-graph operation derives them. The design-question authority must state the rule used.

## Procedure

- [ ] State the design question and the boundary of the choice.
- [ ] Enumerate admissible options before selecting one.
- [ ] Construct dimensions when several independent choices form a configuration space.
- [ ] Exclude combinations with demonstrated pairwise or higher-order conflicts.
- [ ] Appraise each evidence instance used for criterion work and adjudicate each source claim proposed to warrant admission.
- [ ] Discover criteria across the governed properties, affected perspectives, appraised sources, source-coverage profiles, and applicable constraints.
- [ ] Record a [discovery protocol](discovery-control.md), including its search tradition, stopping evidence, and residual uncertainty.
- [ ] Review criterion coverage before assessing options.
- [ ] Validate and admit or reject each criterion against its governing property, applicability, provenance, and conflicts.
- [ ] Record the evidence or explicit premise supporting each assessment.
- [ ] Compare every feasible admitted option under the same applicable criteria.
- [ ] Derive dominance, outranking, or incomparability through the declared comparison rules.
- [ ] State the conclusion rule that converts assessments into a decision.
- [ ] Select, reject, or defer each option and record the rationale.

## Decision record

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

This record specializes the [discovery protocol](discovery-control.md) for criteria that can change the governed decision.

| Field | Coverage determinant |
| --- | --- |
| **Governed decision** | identifies the comparison that the set must support |
| **Protocol version** | identifies the governing discovery protocol |
| **Search tradition** | selects the stopping rule and admissible coverage conclusion |
| **Discovery scope** | bounds the situations, alternatives, and properties searched |
| **Sources and perspectives** | identifies the authorities, evidence, and affected viewpoints examined |
| **Discovery procedure** | states how candidate criteria were elicited and screened |
| **Stopping rule** | states the tradition-specific bounded condition that ends discovery |
| **Stopping evidence** | records the execution facts that satisfy the stopping rule |
| **Unresolved criterion classes** | records classes that remain unsearched, disputed, or unknown |
| **Residual uncertainty** | states how an omitted criterion could change the decision |
| **Coverage authority** | identifies who accepts or blocks the coverage judgment |
| **Coverage status** | records open, accepted, or blocked state |

An accepted coverage status warrants comparison only within the declared scope and stopping rule. A late criterion reopens an earlier comparison when it can change feasibility, preference, or an assessment warrant. A criterion whose applicability is confined to choices within a confirmed route remains route-local.

## Option-assessment record

| Field | Decision determinant |
| --- | --- |
| **Option** | identifies one candidate answer |
| **Criterion** | identifies the rule governing the assessment |
| **Decision effect** | records how the criterion reads the relevant property |
| **Assessment** | states how the option performs under the criterion |
| **Warrant** | references admitted evidence or an explicit premise |

## Option record

| Field | Decision determinant |
| --- | --- |
| **Option** | identifies one candidate answer |
| **Compatibility constraints** | states the combinations excluded by the option |
| **Assessments** | references every assessment of the option under each applicable criterion |
| **Status** | applies one authoritative option status |

## Decision effects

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

The conclusion rule assigns one status to every option record. The decision outcome must match the selected option or compatible configuration. An assessment under one criterion cannot assign option status. The outcome also emits typed deltas for each component, relation, invariant, interface, or removal changed by the decision.
