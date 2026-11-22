---
tags:
  - reference
aliases:
  - ProvONE
index: "[[_index]]"
---

# ProvONE

ProvONE extends W3C PROV with a model for scientific workflows. The extension connects planned workflow structure to records of completed runs [cuevas-vicenttin2016].

## Native model

The prospective model represents programs and workflow structure. Ports, channels, and data links specify interfaces. The retrospective model represents each run and its data. Relations connect a program to its execution and a workflow to its resulting trace [cuevas-vicenttin2016].

The combined model permits queries across design and execution. A user can compare workflow versions. The user can also locate the program responsible for a data product. Users can compare several runs against one workflow structure.

## Candidate contribution

Daedala could adapt ProvONE when framework methods become executable workflows. The prospective graph would describe steps and data interfaces. Then, the retrospective graph would record each completed step. Separate relations would identify the input and output artifacts of that step.

This import requires explicit execution semantics. A human design activity does not count as a workflow run merely because a record describes it. Daedala must first specify its inputs, outputs, and occurrence. Non-executable rationale belongs in a decision record.

## Limits

ProvONE remains a community draft rather than a standard. Its scientific workflow concepts are narrower than general framework design. Daedala should prefer PROV-O for generic provenance. ProvONE becomes relevant only when the application requires workflow structure [cuevas-vicenttin2016].

## Sources

- Víctor Cuevas-Vicenttín et al. *ProvONE: A PROV Extension Data Model for Scientific Workflow Provenance*. DataONE Cyberinfrastructure Working Group, draft, 2016. [ProvONE model specification](https://jenkins-1.dataone.org/jenkins/job/ProvONE-Documentation-1.0.0/ws/provenance/ProvONE/v1/provone.html). [cuevas-vicenttin2016]
- Yang Cao et al. “ProvONE: Extending PROV to Support the DataONE Scientific Community.” ProvenanceWeek, 2016. [ProvONE application account](https://provenanceweek.org/2016/p3yl/papers/paper_82.pdf). [cao2016]
