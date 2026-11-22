---
tags:
  - methodology
index: "[[_index]]"
---

# Semantic control

Semantic control establishes the meanings needed to compare, adapt, or combine framework components.

## Procedure

- [ ] Delimit the subject field and terminology's decision role.
- [ ] Inventory candidate concepts independently of their labels.
- [ ] Record defining characteristics and relations for each admitted concept.
- [ ] Assign preferred, admitted, and deprecated designations.
- [ ] Compare imported definitions with the target definitions.
- [ ] Import unresolved term collisions from accepted source-coverage profiles.
- [ ] Record correspondences between distinct source objects before any merger.
- [ ] Test each correspondence against its intended use and consequences.
- [ ] Resolve every collision that can change an acceptance answer or design decision.
- [ ] Use a reversible semantic probe when an unresolved meaning can change route selection.

## Term record

| Field | Decision determinant |
| --- | --- |
| **Concept identifier** | preserves identity across designation changes |
| **Definition** | fixes the admitted meaning |
| **Defining characteristics** | distinguishes the concept from neighboring concepts |
| **Relations** | locates the concept in the concept system |
| **Designations** | records preferred, admitted, and deprecated expressions |
| **Scope** | states the applicable situations |
| **Source** | distinguishes imported meaning from local adaptation |
| **Status** | applies the [object status](change-control.md) to the term record |

## Correspondence record

| Field | Decision determinant |
| --- | --- |
| **Source objects** | identifies both endpoints without merging them |
| **Relation** | applies one correspondence relation |
| **Justification** | supports the selected relation |
| **Confidence** | records uncertainty in the relation between the source objects |
| **Intended use** | bounds the consequences assessed for the source-object relation |
| **Consequence test** | records whether the source-object relation preserves required inferences or interpretations |

## Correspondence relations

| Relation | Reading rule |
| --- | --- |
| **Equivalence** | both source objects have the same meaning in the stated scope |
| **Subsumption** | one source object's meaning includes the other object's meaning |
| **Overlap** | the source objects share part of their extension without inclusion |
| **Incompatibility** | the source objects cannot jointly satisfy the intended use |
| **Project-defined** | the relation between the source objects has an explicit reading rule and consequence test |

## Merge rule

Two source objects may merge only after their correspondence and definitions are compatible for the declared use. Their scopes and premises must also be compatible. A common label never establishes compatibility.

A semantic probe tests a discriminating interpretation without committing the framework to a merger. Its result remains provisional until its evidence is appraised and the active route is recompiled.

## Formality rule

Prose definitions can support interpretive consistency. Only explicit inference semantics can support entailment, logical completeness, or formal consistency claims.
