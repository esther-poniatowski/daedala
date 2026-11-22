---
tags:
  - methodology
index: "[[_index]]"
---

# Framework assembly

Framework assembly constructs one framework from the components retained by accepted decisions.

## Assembly procedure

- [ ] Carry forward every unchanged accepted component when revising a framework.
- [ ] Declare the abstraction levels and granularity rule used for this framework.
- [ ] Create or update one component record for every retained option that changes framework content.
- [ ] Assign each component one responsibility and one primary governing hard obligation or satisficing objective.
- [ ] Add an acceptance question when the primary property derives from a declared use.
- [ ] Specify the component's required inputs, provided outputs, and interface.
- [ ] Record every dependency on another component or method object.
- [ ] Assign one authoritative owner to every accepted output.
- [ ] Declare reconciliation rules for independent production, review, or validation of the same property.
- [ ] Detect missing inputs, unresolved dependency cycles, and incompatible outputs.
- [ ] Construct the component set and its relations.
- [ ] Submit the assembled framework to the framework-assembly and compatibility gates.

## Component record

| Field | Assembly determinant |
| --- | --- |
| **Identifier** | preserves component identity across baselines |
| **Responsibility** | states the result owned by the component |
| **Abstraction level** | locates the component in the declared granularity policy |
| **Parent and children** | records containment across adjacent abstraction levels |
| **Primary governing property** | links the component to one active hard obligation or satisficing objective |
| **Secondary normative traces** | identifies other obligations or objectives served by the component |
| **Acceptance question** | links a declared-use-derived hard obligation to its required question |
| **Source decision** | links the component to the decision retaining it |
| **Required inputs** | states the information or state needed by the component |
| **Provided outputs** | states the information or state produced by the component |
| **Interface** | states how other components use the component |
| **Dependencies** | references the dependency records governing the component |
| **Status** | applies the [object status](change-control.md) to the component |

## Framework record

| Field | Assembly determinant |
| --- | --- |
| **Identity** | identifies the framework independently of one version |
| **Component set** | references every retained component |
| **Relations** | states the admitted relations among components |
| **Governing situation** | links to the accepted design situation |
| **Construction route** | links to the situated route used to produce the framework |

## Assembly rule

The framework passes assembly only when each component meets its record contract. Every component must have one responsibility at its abstraction level, one primary governing property, and satisfied inputs. A child may inherit the governing property of a composite only when the parent's scope covers the child's responsibility; otherwise, the child requires its own link. An acceptance question is required only when the primary property is a hard obligation derived from a declared use. Optimization criteria assess configurations and cannot govern the existence of a component. Every interface and dependency must be current. Every accepted output must have one authoritative owner. Declared independent validators require a reconciliation rule. The component set must have no missing output or blocking conflict.

## Delta rule

Each accepted design outcome changes the framework through typed deltas: component creation or revision, relation change, invariant change, interface change, or removal. A delta identifies its source decision and every object whose warrant it can invalidate.

## Method distinction

Method assembly constructs the route used to perform design work. Framework assembly constructs the framework produced by that work. A route can execute before its output framework exists.
