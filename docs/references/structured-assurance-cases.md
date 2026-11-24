---
tags:
  - reference
aliases:
  - SACM
index: "[[_index]]"
---

# Structured assurance cases

The Structured Assurance Case Metamodel (SACM) represents claims, argument structures, evidence, and their relations in a common assurance-case model [omg2023].

## Native system

**Organization.** The metamodel separates claims, asserted argument relations, evidence artifacts, terminology, and bindings for exchanging structured assurance cases.

**Output.** A structured assurance case exposes inferential dependencies without treating evidence, inference, and conclusion as one object.

**Boundary.** The metamodel represents an assurance argument but does not decide its truth or the admissibility of its evidence.

## Native elements relevant to Daedala

**Assurance-case separation.** Claims, argument relations, evidence artifacts, and terminology retain distinct identities in the assurance structure [omg2023]. ^assurance-case-separation

## Daedala contributions

The [assurance-dependency contribution](../contributions/preserve-assurance-dependencies.md) preserves this functional separation without requiring SACM encoding. The [framework-evaluation contribution](../contributions/evaluate-and-revise-frameworks.md) uses the same separation for evaluation evidence and verdicts.

## Limits

**Excluded responsibility.** SACM does not decide whether a claim is true, whether evidence is admissible, which route should be chosen, or whether a baseline may be accepted.

**Representation boundary.** SACM is optional. Linked human-readable records conform when they preserve the functional distinctions.

## Sources

- Object Management Group. *Structured Assurance Case Metamodel*, Version 2.3, 2023. [Official specification](https://www.omg.org/spec/SACM/). [omg2023]
