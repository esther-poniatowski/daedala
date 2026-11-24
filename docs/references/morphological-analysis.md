---
tags:
  - reference
index: "[[_index]]"
---

# Morphological analysis

General morphological analysis constructs a configuration space for a complex problem. The space combines dimensions, admitted values, and compatibility constraints [ritchey2002].

## Native system

**Organization.** Parameters cover the problem, each parameter has discrete values, their Cartesian product forms a morphological field, and cross-consistency judgments exclude incompatible value combinations.

**Operation.** The method formulates parameters and values, constructs the field, and examines value pairs from distinct parameters [ritchey2015].

**Output.** The reduced field contains configurations that satisfy the recorded pairwise judgments and can expose unclear parameters or hidden dependencies.

## Native elements relevant to Daedala

**Morphological field.** Separable parameters and their admitted values define the configuration space before selection [ritchey2002]. ^morphological-field

**Cross-consistency assessment.** Pairwise judgments exclude incompatible values from different parameters and record the reduced space [ritchey2015]. ^cross-consistency-assessment

## Daedala contributions

The [configuration-generation contribution](../contributions/generate-compatible-configurations.md) adapts the field and consistency assessment to framework options.

## Limits

**Warrant boundary.** The method does not prove that its parameters are complete or independent, and pairwise checks may miss higher-order conflicts.

**Excluded responsibility.** The reduced field generates configurations but does not choose among them.

## Sources

- Tom Ritchey. “General Morphological Analysis: A General Method for Non-Quantified Modelling.” Swedish Morphological Society, 2002; revised 2013. [Morphological field construction](https://www.swemorph.com/pdf/gma.pdf). [ritchey2002]
- Tom Ritchey. “Principles of Cross-Consistency Assessment in General Morphological Modelling.” *Acta Morphologica Generalis* 4(2), 2015. [Cross-consistency assessment](https://www.swemorph.com/amg/pdf/amg-4-2-2015.pdf). [ritchey2015]
