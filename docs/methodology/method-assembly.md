---
tags:
  - methodology
index: "[[_index]]"
---

# Method assembly

Method assembly produces route candidates from compatible fragment instances. The [selection rule](obligation-graph.md) confirms one situated route to produce and evaluate a framework.

## Assembly procedure

- [ ] Compile the active obligations and gates from the design situation.
- [ ] Select fragments that apply in the situation and can be executed by the available agents or tools.
- [ ] Permit multiple producers only when their validation roles and reconciliation rule are declared.
- [ ] Match every required input to an existing object or an earlier output.
- [ ] Check interface compatibility between adjacent fragments.
- [ ] Check semantic compatibility among their concepts, premises, and postconditions.
- [ ] Bind inputs and order fragment instances as a partial order with explicit branches and iteration bounds.
- [ ] Refine every composite fragment until its selected implementation reaches executable or assignable operations.
- [ ] Assign each lifecycle gate to the fragment that produces its evidence.
- [ ] Construct a coverage witness for every active hard obligation and gate.
- [ ] Test each candidate for missing outputs, unjustified cycles, incompatible postconditions, and disqualifying risks.
- [ ] Compare feasible candidates and confirm one route through an explicit conclusion rule.

## Fragment contract

| Field | Assembly determinant |
| --- | --- |
| **Goal** | identifies the state change produced by the fragment |
| **Applicability** | states the applicable situations |
| **Required inputs** | names every object required before execution |
| **Procedure** | states the actions in execution order |
| **Outputs** | names the artifacts or state changes produced |
| **Postconditions** | states the properties established after successful execution |
| **Failure outcomes** | names the conditions that block completion |
| **Recovery transitions** | defines rollback, compensation, safe termination, or replanning after failure |
| **Dependencies** | identifies other fragments or decisions required by the fragment |
| **Evidence basis** | identifies the source and warrant for the fragment |
| **Capabilities** | identifies the competence and access required for execution |
| **Resource model** | estimates bounded resources required for execution |
| **Risk and reversibility** | states side effects, rollback conditions, and irreversible commitments |
| **Branch and iteration semantics** | states branch conditions and termination or convergence rules |
| **Refinement alternatives** | identifies admissible decompositions and the obligations that each decomposition preserves |
| **Refinement bounds** | gives conservative bounds for capabilities, resources, cost, predicted risk, satisficing progress, optimization performance, and assurance |
| **Contract owner** | identifies the composite that owns the abstract contract |
| **Production owner** | identifies the executable descendant or explicit delegate that produces each output |

## Compatibility rule

Interface compatibility requires matching input and output forms. Semantic compatibility requires meanings and premises that can hold together. A route passes assembly only when both conditions hold.

## Responsibility rule

A composite fragment owns its abstract contract: required inputs, promised outputs, coverage, bounds, and failure guarantees. The nearest executable descendant owns production of each mapped output unless an explicit delegation assigns one unique owner. A delegation records the parent contract, producing child or delegate, output mapping, delegated scope, applicable versions, reconciliation rule, and invalidation condition. Independent producers, reviewers, or validators may address the same obligation only when their roles remain distinct and a reconciliation rule resolves disagreement. Lifecycle projection, route selection, and fragment assembly remain separate responsibilities even when one tool implements all three.

## Refinement rule

A composite fragment may refine into alternative subroutes. Each refinement must preserve the parent fragment's required inputs, promised outputs, hard-obligation coverage, and failure guarantees. Its bounds must conservatively enclose every admitted refinement. Candidate generation may stop at the declared search depth. The search may prune a partial candidate only when admissible bounds prove infeasibility or dominance. Route confirmation requires every selected fragment to reach executable or assignable operations.

## Plan distinction

The assembled method defines reusable possibilities. A route candidate binds fragment instances into a plan for one case. A situated route confirms that plan. An execution trace records the operations that occurred under it.
