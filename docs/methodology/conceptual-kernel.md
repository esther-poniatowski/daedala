---
tags:
  - methodology
index: "[[_index]]"
---

# Conceptual kernel

The conceptual kernel fixes the objects represented by every Daedala route. The [conditional assurance-and-planning graph](obligation-graph.md) governs their activation and relations. Their storage format and formal encoding remain open.

## Design context

| Object | Definition |
| --- | --- |
| **Design situation** | Record of the conditions governing one framework-design effort |
| **Framework** | Coordinated system of components, relations, and rules intended to support declared uses |
| **Framework baseline** | Versioned snapshot of an accepted framework and the decision state governing it |
| **Declared use** | Result that an intended user must obtain from the framework in the design situation |
| **Acceptance question** | Question whose answer demonstrates one declared use |
| **Component** | Unit governed independently at a declared abstraction level |

The granularity policy names the abstraction level and the independent responsibility, dependency set, and adequacy judgment required at that level. Components may contain components governed at a finer level.

## Normative objects

| Object | Definition |
| --- | --- |
| **Situation fact** | Typed, scoped, evidenced condition used by an activation rule |
| **Activation rule** | Rule that evaluates situation facts as `true`, `false`, or `unknown` for one governed object |
| **Obligation** | Condition that applies when its activation rule evaluates as active |
| **Hard obligation** | Obligation whose failure makes a route infeasible or blocks baseline acceptance |
| **Satisficing objective** | Non-blocking obligation with an explicit target that distinguishes full from qualified baselines |
| **Optimization criterion** | Subtype of decision criterion that orders feasible routes without receiving a satisfaction verdict |

Every declared use compiles to a hard obligation. A use can become an objective only through an authorized revision of the design situation.

## Semantic objects

| Object | Definition |
| --- | --- |
| **Concept** | Unit of meaning used to classify or characterize objects in the framework's subject matter |
| **Designation** | Sign or expression used to refer to a concept |
| **Correspondence** | Justified relation between objects from distinct sources that preserves both source identities |
| **Source contribution** | Construct, operation, evidence item, or representational resource assessed for a target transformation |
| **Dependency clause** | Conditional relation whose prerequisites combine by conjunction, disjunction, threshold, or a declared defeasible rule |
| **Conflict** | Demonstrated impossibility of an identified set of objects jointly satisfying an active obligation |
| **Tradeoff** | Difference in criterion performance between objects that can coexist |

A meaning change creates a concept change. A change confined to expression creates a designation change. A correspondence preserves its endpoints. A merger creates a new object and requires a separate conflict decision.

## Decision objects

| Object | Definition |
| --- | --- |
| **Premise** | Proposition accepted provisionally as an input to one or more decisions |
| **Evidence** | Located support for or challenge to a premise, criterion, or option |
| **Evidence instance** | Evidence item appraised under the admission profile for its evidence type |
| **Design question** | Choice whose alternatives produce materially different framework behavior or structure |
| **Option** | Candidate answer to a design question |
| **Criterion** | Validated rule assigning a [decision effect](design-decisions.md) to a relevant option property |
| **Assessment** | Claim about an option under a criterion, supported by evidence or an explicit premise |
| **Decision** | Situated selection, rejection, or deferral of an option |
| **Rationale** | Complete justification recorded for a decision |
| **Claim** | Scoped proposition supported or challenged through an explicit argument rule |

An acceptance question tests what the framework must support. A design question organizes a genuine choice about how the framework will support it. A criterion states how to judge. Evidence reports an option's observed or derived performance under that judgment. A premise enters the reasoning, while evidence supports or challenges that premise. An option remains a candidate until a decision retains it as a component or rejects it.

## Method and change objects

| Object | Definition |
| --- | --- |
| **Method fragment** | Reusable design operation conforming to the [fragment contract](method-assembly.md) |
| **Route candidate** | Partially ordered set of bound fragment instances proposed for one design situation |
| **Situated route** | Confirmed route candidate selected for one design situation |
| **Execution trace** | Record of the operations and outputs that occurred during one route execution |
| **Coverage witness** | Derivation showing how a route candidate can discharge one active obligation or gate |
| **Satisfaction witness** | Completed chain from execution through evidence or a test to an obligation verdict |
| **Gate verdict** | Result of applying one active gate's pass rule to its required evidence |
| **Predicted risk** | Bounded estimate of a failure possibility expected to remain after route execution |
| **Residual risk** | Post-execution estimate of a bounded failure possibility, updated from execution evidence |
| **Change** | Revision to an accepted object |
| **Impact set** | Structural descendants whose active or dormant warrants require classification after a change |

A method definition states reusable possibilities. A route candidate binds those possibilities into a partial order. A situated route confirms one candidate. An execution trace records completed operations and their outputs. The trace does not replace the method, route, or satisfaction witness.

## Coherence

A framework is internally coherent for a design situation only when every condition holds:

- every component traces to an active hard obligation or satisficing objective;
- every active dependency clause is satisfied;
- every accepted output has one authoritative owner;
- declared producers, reviewers, and validators have reconciliation rules when their work overlaps;
- no unresolved semantic collision affects interpretation;
- selected options are jointly compatible;
- decision inputs remain typed and distinguishable;
- no unresolved conflict blocks an active hard obligation;
- explicit dependencies permit impact analysis.

Internal coherence does not establish external adequacy. Criteria defined for the situation govern empirical and practical claims. Other criteria govern purposive and ethical claims.
