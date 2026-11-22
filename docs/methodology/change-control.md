---
tags:
  - methodology
index: "[[_index]]"
---

# Change control

Change control converts a revision into an explicit impact set and reopens only the objects whose applicable warrant may have changed.

## Object status

| Status | Reading rule |
| --- | --- |
| **Open** | no accepted decision yet governs the object |
| **Accepted** | the object passed its current gates for the declared situation |
| **Reopened** | a changed determinant may invalidate the accepted state |
| **Deferred** | a named missing condition prevents a decision |
| **Rejected** | the object was assessed and excluded for the current situation |
| **Superseded** | a later accepted object replaces the object while preserving its history |

Object status governs method records and framework objects. The lifecycle uses a separate state status because a ready lifecycle state can await acceptance without becoming a framework object.

## Impact procedure

- [ ] Complete the change record.
- [ ] Recompute every affected activation rule.
- [ ] Traverse the structural dependency closure without filtering inactive clauses.
- [ ] Audit every required relation class for registered immediate dependency edges.
- [ ] Classify active descendants as `unaffected`, `review-required`, or `reopened`.
- [ ] Classify inactive descendants as `current` or `latently-stale`.
- [ ] Reopen every gate whose determinant may have changed.
- [ ] Reevaluate reopened objects in dependency order.
- [ ] Preserve accepted objects outside the impact set.
- [ ] Verify stored prerequisite versions before every dormant object reactivates.
- [ ] Accept a new baseline only after the revision gate passes.

## Change record

| Field | Impact determinant |
| --- | --- |
| **Changed object** | identifies the object under revision |
| **Previous value** | preserves the accepted value before the change |
| **New value** | states the proposed or accepted replacement |
| **Reason** | explains why the change entered the baseline |
| **Responsible agent** | identifies who proposed or accepted the change |
| **Date** | locates the change in the baseline history |

## Dependency-clause record

| Field | Impact determinant |
| --- | --- |
| **Prerequisites** | identifies every object evaluated by the clause |
| **Relying object** | identifies the object that may become invalid |
| **Dependency kind** | references one defined dependency kind |
| **Aggregator** | selects conjunction, disjunction, threshold, or a declared defeasible rule |
| **Condition** | states when the dependency applies |
| **Defeaters and precedence** | states how exceptions defeat or reinstate a defeasible dependency |
| **Failure consequence** | states what becomes uncertain or invalid when the source changes |
| **Evidence** | supports the asserted dependency |
| **Prerequisite versions** | records the versions used by the current warrant |

## Dependency kinds

| Kind | Reading rule |
| --- | --- |
| **Meaning** | the relying object's interpretation uses the prerequisites' definitions |
| **Validity** | the relying object's warrant requires the prerequisites to hold |
| **Applicability** | the relying object applies only under a condition supplied by the prerequisites |
| **Operation** | the relying object requires an input or state produced by the prerequisites |

## Dependency-completeness audit

| Field | Completeness determinant |
| --- | --- |
| **Audit identity and version** | preserves the audit across baseline revisions |
| **Scope** | identifies the records and baseline candidate examined |
| **Relation classes reviewed** | records coverage of every class required by the canonical dependency-completeness invariant |
| **Coverage evidence** | records how each relation class was searched against the current records |
| **Unresolved omissions** | identifies every missing or disputed immediate edge |
| **Completeness authority** | identifies who adjudicates the audit |
| **Verdict** | records `complete` or `blocked` state |
| **Reopening condition** | identifies changes that invalidate the audit |

A `complete` verdict requires every immediate load-bearing edge in the audit scope to be registered. An unresolved omission produces `blocked`, as required by the canonical [dependency-completeness invariant](obligation-graph.md).

## Provenance and rationale

Provenance records an artifact's origin and responsible agent. Provenance also records derivation and change. Rationale records the reasons for selecting an option. Change control requires both records and never substitutes one for the other.

## Baseline record

| Field | Acceptance determinant |
| --- | --- |
| **Identity** | identifies the framework independently of one baseline |
| **Version** | distinguishes the baseline from earlier and later baselines |
| **Governing situation** | references the accepted design situation |
| **Framework record** | references the accepted component set and relations |
| **Situated route** | references the method configuration used for this baseline |
| **Qualification** | distinguishes full and qualified baselines |
| **Compiled gate set** | identifies the active gate-set version used for acceptance |
| **Active gate results** | records each gate's identity and version, modality, activation result, verdict, evidence, authority, and waiver |
| **Dependency-completeness audit** | references the current complete audit for this baseline candidate |
| **Unmet satisficing objectives** | records each bounded deficit, consequence, risk, mitigation, owner, expiry, authority, and reopening condition |
| **Optimization status** | records Pareto status and residual route-search uncertainty |
| **Acceptance authority** | identifies who accepted the baseline |
| **Acceptance date** | locates acceptance in the baseline history |
| **Prior baseline** | identifies the baseline superseded by this version |

## Baseline rule

The acceptance authority applies the canonical [baseline rules](obligation-graph.md) to this record. Change control preserves every historical object, including superseded, rejected, dormant, and latently stale objects. A reactivated object must verify its prerequisite versions before its former warrant can govern again.
