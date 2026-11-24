---
tags:
  - reference
aliases:
  - ProvONE
index: "[[_index]]"
---

# ProvONE

ProvONE extends W3C PROV with a model for scientific workflows. The extension connects planned workflow structure to records of completed runs [cuevas-vicenttin2016].

## Native system

**Organization.** The prospective model represents programs, workflow structure, ports, channels, and data links. The retrospective model represents runs and data, while relations connect programs and workflows to executions and traces.

**Output.** The combined model supports comparisons across workflow versions and runs and identifies the program responsible for a data product.

**Boundary.** ProvONE assumes scientific-workflow concepts and explicit execution semantics.

## Native elements relevant to Daedala

**Prospective and retrospective workflow models.** Programs and data interfaces define workflow structure, while execution and data records describe completed runs [cuevas-vicenttin2016]. ^workflow-models

## Daedala contributions

The [plan-execution representation](../contributions/represent-plan-execution.md) applies ProvONE only to Daedala activities with declared execution semantics.

## Limits

**Maturity limit.** ProvONE remains a community draft rather than a standard.

**Scope boundary.** Scientific-workflow concepts are narrower than general framework design. A human activity is not a workflow run merely because a record describes it.

**Applicability.** Generic provenance should use PROV-O, while ProvONE applies only when the target requires workflow structure.

## Sources

- Víctor Cuevas-Vicenttín et al. *ProvONE: A PROV Extension Data Model for Scientific Workflow Provenance*. DataONE Cyberinfrastructure Working Group, draft, 2016. [ProvONE model specification](https://jenkins-1.dataone.org/jenkins/job/ProvONE-Documentation-1.0.0/ws/provenance/ProvONE/v1/provone.html). [cuevas-vicenttin2016]
- Yang Cao et al. “ProvONE: Extending PROV to Support the DataONE Scientific Community.” ProvenanceWeek, 2016. [ProvONE application account](https://provenanceweek.org/2016/p3yl/papers/paper_82.pdf). [cao2016]
