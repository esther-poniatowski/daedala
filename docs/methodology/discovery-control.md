---
tags:
  - methodology
index: "[[_index]]"
---

# Discovery control

The *discovery-control operation* bounds searches for uses, sources, criteria, and other candidate objects before their results govern a decision.

## Discovery protocol

The *discovery protocol* owns the planned search. An execution references one protocol version and cannot override its search tradition, scope, sources, selection rules, stopping rule, or authority assignment. These fields define the plan:

| Field | Planning determinant |
| --- | --- |
| **Identity and version** | identifies the protocol used by each execution and dependent result |
| **Governed task** | identifies the objects sought and the decision that will use them |
| **Search tradition** | selects protocol-bounded exhaustive search or purposive search with a saturation stop |
| **Target scope** | bounds the questions, populations, perspectives, or object classes searched |
| **Sources and channels** | identifies the locations and elicitation channels examined |
| **Search strategy** | states how candidates are located |
| **Selection rules** | states the inclusion and exclusion conditions |
| **Stopping rule** | states the tradition-specific condition that ends discovery |
| **Coverage rule** | maps the coverage matrix, stopping evidence, and residual uncertainty to an execution verdict |
| **Discovery-authority assignment** | references the typed assignment that may accept, reject, or reopen the protocol and its execution verdicts |
| **Status** | records `open`, `accepted`, `reopened`, or `rejected` for the protocol plan |
| **Reopening condition** | identifies a change that invalidates the coverage judgment |

## Discovery execution

The *discovery execution* owns the observed search state. Several executions may instantiate one protocol version, but each execution records its own result or reviewed set, evidence, uncertainty, and verdict. These fields define one execution:

| Field | Coverage determinant |
| --- | --- |
| **Identity** | preserves the execution across review and revision |
| **Protocol and version** | references the complete plan that governs the execution |
| **Result or reviewed set and version** | identifies the candidates produced by discovery or the fixed set reviewed for coverage |
| **Execution log** | records searches, elicitation events, selections, dates, and inaccessible sources or perspectives |
| **Stopping evidence** | records the observations or resource facts evaluated by the protocol's stopping rule |
| **Coverage matrix** | maps each required group, source, perspective, or object class to its representation requirement, evidence, and `covered`, `uncovered`, or `unknown` result |
| **Residual uncertainty** | states what a further search could still change |
| **Coverage verdict** | records `open`, `accepted`, or `blocked` under the accepted protocol's coverage rule, stopping rule, and discovery-authority assignment |
| **Prerequisite versions** | records the protocol, result or reviewed set, evidence, and authority versions used by the verdict |

## Search traditions

The protocol must select one of two search traditions, which license different coverage conclusions:

| Tradition | Operational reading | Admissible conclusion                                                                                                         |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| **Protocol-bounded exhaustive** | attempts to identify every relevant object within the declared sources, strategy, and selection rules | supports completeness only for the declared protocol and accessible search space                                              |
| **Purposive with saturation stop** | selects objects for relevant conceptual variation and stops under a declared novelty rule | supports the observed saturation result, not exhaustive coverage or a guarantee that another object adds an important aspect |

One discovery protocol selects one tradition. If a project combines the traditions, then it must record two linked protocols. This requirement remains until a future rule defines a valid mixed protocol.

## Coverage rule

The execution log and stopping evidence must expose the evidence required by the selected stopping rule. Inaccessible governed sources remain residual uncertainty under an exhaustive protocol. A saturation stop records the novelty observations, synthesis purpose, and adjudicating authority. Neither tradition may inherit the conclusion licensed by the other.

Framing, source appraisal, and criterion discovery bind executions to their governed sets and downstream decisions. Their local records may add task-specific coverage requirements, but they must reference the canonical protocol and execution instead of copying their fields.

## Transfer limit

The cited systematic-review methods establish protocol and stopping principles for evidence discovery. They do not establish that the same protocol structure is valid for stakeholder elicitation, use discovery, or criterion discovery. Daedala transfers that structure to those tasks as a methodological extension. Each transferred application must state its population or object classes, representation rule, elicitation channels, and a validation method that tests whether the selected protocol can expose omissions material to the downstream decision. Until that validation receives an admitted result, the affected coverage verdict remains `blocked`.
