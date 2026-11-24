---
tags:
  - contribution
index: "[[_index]]"
---

# Represent plan execution

The *contribution record* defines how Daedala connects a selected plan or executable workflow structure to its completed execution trace. ^represent-plan-execution

**Native bases.**

- [plan realization](../references/p-plan.md#^plan-realization)
- [prospective and retrospective workflow models](../references/provone.md#^workflow-models)
- [PROV-O core provenance](../references/prov-o.md#^core-provenance)

**Target use.** An implementation may need to compare planned steps and data interfaces with completed activities and produced artifacts.

**Evidence appraisals.** The source accounts support plan realization and workflow provenance. ProvONE remains a community draft, and no Daedala execution profile is yet admitted.

**Contribution role.** Optional representational resource.

**Applicability.** P-Plan applies after route selection. ProvONE applies only when method steps have explicit execution and data-interface semantics.

**Basis transformations.** Reusable Daedala method fragments remain separate from instantiated plan steps. Human design activity is represented as workflow execution only when its occurrence, inputs, and outputs are defined.

**Combination operation.** Synthesis.

**Compatibility conditions.** Plan, method, workflow structure, execution, rationale, and provenance must retain distinct identities.

**Status.** Open.

**Reopening condition.** Reopen when execution semantics, plan structure, or the selected provenance vocabulary changes.
