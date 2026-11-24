---
tags:
  - methodology
index: "[[_index]]"
---

# Semantic control

The *semantic-control operation* establishes the meanings needed to compare, adapt, or combine framework components.

## Procedure

Semantic control orders its actions from identifying concepts to testing their use in a decision:

1. Delimit the subject field and state the decision role of its terminology.
2. Inventory candidate concepts independently of their labels.
3. Record defining characteristics and relations for each admitted concept.
4. Assign preferred, admitted, and deprecated designations.
5. Compare imported definitions with the target definitions.
6. Import unresolved term collisions from accepted source-coverage profiles.
7. Record correspondences between distinct source objects before any merger.
8. Test each correspondence against its intended use and consequences.
9. Resolve every collision that can change an acceptance answer or design decision.
10. When an unresolved meaning can change route selection, use a reversible semantic probe.

## Term record

The *term record* governs one concept and the designations used to refer to it through these fields:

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

The *correspondence record* relates two distinct source objects without merging their identities through these fields:

| Field | Decision determinant |
| --- | --- |
| **Source objects** | identifies both endpoints without merging them |
| **Relation** | applies one correspondence relation |
| **Justification** | supports the selected relation |
| **Confidence** | records uncertainty in the relation between the source objects |
| **Intended use** | bounds the consequences assessed for the source-object relation |
| **Consequence test** | records whether the source-object relation preserves required inferences or interpretations |

## Correspondence relations

The correspondence relation states how the meanings of two source objects compare in one scope:

| Relation | Reading rule |
| --- | --- |
| **Equivalence** | both source objects have the same meaning in the stated scope |
| **Subsumption** | one source object's meaning includes the other object's meaning |
| **Overlap** | the source objects share part of their extension without inclusion |
| **Incompatibility** | the source objects cannot jointly satisfy the intended use |
| **Project-defined** | the relation between the source objects has an explicit reading rule and consequence test |

## Merge rule

Two source objects may merge only after their correspondence, definitions, scopes, and premises are compatible for the declared use. A common label never establishes compatibility.

A semantic probe tests a discriminating interpretation without committing the framework to a merger. Its result remains provisional until its evidence is appraised and the active route is recompiled.

## Formality rule

Prose definitions can support interpretive consistency. Only explicit inference semantics can support entailment, logical completeness, or formal consistency claims.
