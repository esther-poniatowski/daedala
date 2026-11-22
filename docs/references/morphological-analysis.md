---
tags:
  - reference
index: "[[_index]]"
---

# Morphological analysis

General morphological analysis constructs a configuration space for a complex problem. The space combines dimensions, admitted values, and compatibility constraints [ritchey2002].

## Native method

The method first formulates parameters that cover the problem under study. Each parameter receives a discrete set of possible values. Their Cartesian product defines a morphological field. Then, cross-consistency assessment examines value pairs from different parameters and excludes incompatible combinations [ritchey2015].

The output is a reduced space of configurations that satisfy the recorded judgments. Software can infer admissible configurations from this space without assigning numerical scores. The consistency review can also expose an unclear parameter or a dependency between parameters.

## Candidate contribution

Daedala could use a morphological field to generate candidate framework architectures before selecting one. Separate dimensions might represent granularity and formalism. Other dimensions might represent lifecycle coverage and governance. Compatibility judgments would expose combinations that cannot coexist.

The adaptation must require an operational reading rule for every dimension. Parameters should be separable enough that one value does not encode another dimension. Each incompatibility judgment should also state its rationale and scope.

## Limits

Morphological analysis does not prove that its parameters are complete or independent. Pairwise checks may miss a conflict among three or more values. The method generates admissible configurations but does not select one. The [criteria and evidence](questions-options-criteria.md) can govern that later choice.

## Sources

- Tom Ritchey. “General Morphological Analysis: A General Method for Non-Quantified Modelling.” Swedish Morphological Society, 2002; revised 2013. [Morphological field construction](https://www.swemorph.com/pdf/gma.pdf). [ritchey2002]
- Tom Ritchey. “Principles of Cross-Consistency Assessment in General Morphological Modelling.” *Acta Morphologica Generalis* 4(2), 2015. [Cross-consistency assessment](https://www.swemorph.com/amg/pdf/amg-4-2-2015.pdf). [ritchey2015]
