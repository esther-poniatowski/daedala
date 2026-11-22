---
tags:
  - reference
aliases:
  - SACM
index: "[[_index]]"
---

# Structured assurance cases

The Structured Assurance Case Metamodel (SACM) represents claims, argument structures, evidence, and their relations in a common assurance-case model [omg2023].

## Native method

An assurance case communicates why available evidence supports claims about a system or another subject. SACM separates argumentation from evidence and terminology. Its metamodel represents claims, asserted relations, artifacts, and the bindings needed to exchange structured cases [omg2023].

The structure makes inferential dependencies inspectable. A claim can expose its supporting argument and cited evidence without treating the evidence item, the inference, and the conclusion as one object.

## Candidate contribution

Daedala uses this separation in its epistemic and evaluation strata. Claims, argument rules, evidence, and satisfaction witnesses remain distinct records. Assurance structure also motivates an explicit validation status for each argument rule.

SACM is an optional representation. A linked set of human-readable records is sufficient when it preserves the same functional distinctions.

## Limits

SACM does not decide whether a claim is true, whether evidence is admissible, which design route should be chosen, or whether Daedala may accept a baseline. Those decisions remain governed by Daedala's authorities and rules.

## Sources

- Object Management Group. *Structured Assurance Case Metamodel*, Version 2.3, 2023. [Official specification](https://www.omg.org/spec/SACM/). [omg2023]
