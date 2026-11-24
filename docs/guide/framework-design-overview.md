---
tags:
  - guide
index: "[[_index]]"
---

# Framework-design overview

This guide organizes a Daedala design run from the initial problem to an accepted and revisable framework.

## Prerequisites

The starting point consists of a framework to create or revise, one intended use, and an authority assignment that may accept the result. Existing inputs may be incomplete. Familiarity with the reference methodologies is not required.

Each stage states its actions and their rationale. The [methodology](../methodology/_index.md) remains authoritative for record fields, statuses, and acceptance rules.

## Route at a glance

The complete design run carries the accepted result of each stage into the question answered by the next stage:

| Stage | Question answered | Result carried forward |
| --- | --- | --- |
| **Frame the job** | What must the framework enable, for whom, and under which conditions? | accepted situation, uses, and acceptance questions |
| **Gather trustworthy inputs** | Which sources and claims may influence the framework? | appraised evidence and reference contributions |
| **Stabilize meanings** | Do imported and local terms carry compatible meanings? | concepts, designations, and tested correspondences |
| **Make choices explicit** | Which genuine alternatives exist, and how should they be compared? | admitted criteria, option assessments, and decisions |
| **Plan a feasible route** | Which sequence of design operations can produce the required result? | confirmed route with obligation and gate coverage |
| **Build the framework** | Which components, interfaces, and dependencies realize the decisions? | assembled framework record |
| **Evaluate and route findings** | Does the framework satisfy its declared uses in the stated situation? | satisfaction evidence, gate verdicts, and revision targets |
| **Accept and maintain a baseline** | Which version is accepted, and what must reopen after a change? | full or qualified baseline with change dependencies |

The stages form a dependency order rather than a rigid calendar. Source reading may reveal a terminology problem early. Then, a provisional semantic check may begin before route planning. Final acceptance still requires every applicable stage to reach its completion condition.

## Frame the job

The first stage defines the problem that the framework must solve. This boundary prevents subsequent stages from producing a coherent framework for users outside the declared roles or a context outside the declared boundary.

**Start with:** the initial design situation and its framing-acceptance assignment.

**Actions:**

- [ ] Complete the situation record.
- [ ] Define the governed roles and typed authority assignments once.
- [ ] State each result that an intended user must obtain.
- [ ] Convert each required result into an acceptance question with an observable pass rule.
- [ ] Record answer composition and adjudication order as typed question relations.
- [ ] Execute a declared discovery protocol for missing uses and perspectives.
- [ ] Bind the execution verdict to the framing-coverage record.

**Output:** an accepted [design situation and question set](../methodology/framing-and-requirements.md). Every declared use becomes a hard obligation, so its failure will block acceptance.

**Advance when:** the framing authority accepts the situation, each declared use has a testable question, and the framing-coverage record derives `accepted` from its discovery executions.

**Reopen when:** a new governing fact changes the capability required of the framework.

## Gather trustworthy inputs

The second stage decides which evidence and reusable source material may govern later choices. This appraisal prevents a source from entering the framework through reputation, convenience, or an unchecked summary.

**Start with:** the accepted situation and every candidate input to a later claim or component.

**Actions:**

- [ ] Define and execute the discovery protocol for candidate inputs.
- [ ] Record the exact parts of each source that were inspected.
- [ ] Appraise each evidence instance under a rule suited to its evidence type.
- [ ] Adjudicate each source claim used by a later decision.
- [ ] Identify each proposed reference contribution and its native bases.
- [ ] Record every change required between each native basis and the contribution's target use.
- [ ] Admit, reject, or defer each contribution before using its result.

**Output:** [appraised evidence and reference contributions](../methodology/source-appraisal.md), each with a bounded scope and explicit limitations.

**Advance when:** every typed input has reached its required state. Evidence instances need appraisal verdicts, source claims need epistemic statuses, contributions need admission decisions, and every source transformation must be explicit.

**Reopen when:** a new source appears, access changes, or a later decision relies on a claim outside the inspected source scope.

> [!WARNING] Bounded absence
> A partial source reading supports an absence claim only for the inspected parts. A summary or search result may locate a passage. Such derivative material cannot warrant a quotation or a claim that the complete source omits the specified content.

## Stabilize meanings

The third stage makes imported and local meanings comparable. Shared labels cannot establish that two concepts are equivalent, and different labels do not establish that two concepts differ.

**Start with:** the target concept system and every unresolved collision found during source appraisal.

**Actions:**

- [ ] Identify concepts independently of the labels used for them.
- [ ] Complete one term record for each admitted concept.
- [ ] Assign preferred, admitted, and deprecated designations.
- [ ] Compare every imported definition with the target definition.
- [ ] Record an explicit correspondence when the meanings of two source objects may be related.
- [ ] Test whether each correspondence preserves the interpretations required by the framework.

**Output:** a [controlled concept system](../methodology/semantic-control.md) that makes the current sources and options comparable.

**Advance when:** the current concepts are precise enough to compare candidate routes without hiding a material difference.

**Reopen when:** a later input changes a meaning or exposes an incompatible premise.

This stage may begin while sources are appraised. After route confirmation, semantic control must check the exact imports and fragments selected by that route. Framework assembly begins only after no remaining collision can change an acceptance answer or design decision.

## Make choices explicit

The fourth stage exposes alternatives before selecting one. This sequence prevents criteria from being chosen after a preferred answer is already visible.

**Start with:** the governed decision inputs and every choice that can change framework behavior or structure.

**Actions:**

- [ ] State each design question and its boundary.
- [ ] Enumerate admissible options and compatible configurations.
- [ ] Record conflicts that exclude an option or combination.
- [ ] Discover criteria through an execution of the declared discovery protocol.
- [ ] Admit criteria before comparing options.
- [ ] Assess every feasible option under the same applicable criteria.
- [ ] Apply a declared conclusion rule and assign an authoritative status to every option.

**Output:** [traceable design decisions](../methodology/design-decisions.md) whose outcomes follow from explicit assessments and warrants.

**Advance when:** every route-relevant criterion has passed coverage review and the decision authority has resolved each applicable option.

**Reopen when:** a late decision input could alter feasibility, preference, or an earlier assessment.

> [!IMPORTANT] Feasibility precedes preference
> A hard obligation excludes every option that fails it. Preference criteria compare only the options that remain feasible.

## Plan a feasible route

The fifth stage selects the design work required by the situation. A route describes how to produce the framework. Therefore, the route is not a component of the framework itself.

**Start with:** compiled route inputs and accepted comparison criteria.

**Actions:**

- [ ] Classify the required source transformations and construction route.
- [ ] Select method fragments that apply to the situation.
- [ ] Bind each required input to an available object or an earlier output.
- [ ] Refine composite fragments into executable or assignable operations.
- [ ] Define the control flow and output ownership required by the route.
- [ ] Construct a coverage witness for every active hard obligation and gate.
- [ ] Remove infeasible candidates before comparing the remaining routes.
- [ ] Confirm one route through the declared conclusion rule.
- [ ] Complete semantic control for the fragments and imports retained by the route.
- [ ] Resolve the design choices that exist only inside the confirmed route.

**Output:** a confirmed [situated route](../methodology/method-assembly.md) that can produce the required framework and its assurance evidence.

**Advance when:** the selected route is executable, semantically closed, and covers every active hard obligation and gate without a blocking conflict.

**Reopen when:** an input becomes unavailable, a criterion changes route preference, or a probe invalidates a route assumption.

Small projects may combine records only when every canonical condition of the [direct-assurance profile](../methodology/obligation-graph.md) passes. A unique feasible route is necessary but not sufficient because the combined record must preserve every assurance contract.

## Build the framework

The sixth stage turns accepted decisions into an inspectable component system. Explicit responsibilities and interfaces make later evaluation and change analysis possible.

**Start with:** the confirmed route and every accepted design outcome that changes framework content.

**Actions:**

- [ ] Declare the abstraction levels used by the framework.
- [ ] Create one component record for every retained option that changes the framework.
- [ ] Give each component one responsibility and one primary governing obligation or objective.
- [ ] Complete the component record for every retained component.
- [ ] Define reconciliation when production, review, or validation can disagree.
- [ ] Check the complete component set against the assembly rule.

**Output:** an [assembled framework](../methodology/framework-assembly.md) whose components and relations can be evaluated and revised independently.

**Advance when:** every component satisfies its record contract and the assembly and compatibility gates pass.

**Reopen when:** a component or dependency no longer satisfies the assembly rule.

## Evaluate and route findings

The seventh stage tests whether the assembled framework serves its declared situation. Producing a framework does not establish that the framework is adequate.

**Start with:** the assembled framework and its governing evaluation inputs.

**Actions:**

- [ ] Confirm that every obligation and gate has a current activation result.
- [ ] Test every internal-coherence condition.
- [ ] Answer every acceptance question at its required level of formality.
- [ ] Compare expected results with results observed or derived from framework use or analysis.
- [ ] Produce one satisfaction witness for every active hard obligation and satisficing objective.
- [ ] Record residual risks and gate verdicts.
- [ ] Route each discrepancy to its earliest failed determinant.

**Output:** an [evaluation episode](../methodology/evaluation.md) with evidence and routing decisions.

**Advance when:** every active obligation has a verdict, every active gate has a result admitted by the intended baseline rule, and the evaluation authority has routed each discrepancy.

**Reopen when:** a test fails, evidence changes, or evaluation exposes an earlier defect.

## Accept and maintain a baseline

The final stage records which framework version is accepted and why. Then, the dependency record limits future revisions to the objects with warrants that may have changed.

**Start with:** the accepted evaluation package and its authority.

**Actions:**

- [ ] Verify that every active hard obligation is satisfied.
- [ ] Verify the applicable full or qualified baseline conditions.
- [ ] Complete the dependency audit and resolve every missing immediate edge.
- [ ] Complete the baseline record.
- [ ] Preserve every historical object for later inspection.
- [ ] After a change, recompute activation and traverse the affected dependency closure.
- [ ] Reevaluate reopened objects in dependency order while preserving unaffected accepted work.

**Output:** a [framework baseline and change record](../methodology/change-control.md) whose acceptance can be reconstructed and whose revisions can be localized.

**Complete when:** every active hard obligation is satisfied and the dependency-completeness audit passes. A full baseline additionally requires every active satisficing objective to be satisfied and every active gate to pass. A qualified baseline may retain only governed satisficing deficits. Under that baseline, every active mandatory gate must pass. Each active optional gate must pass or receive an authorized waiver.

**Reopen when:** any stored prerequisite changes.

## Essential distinctions

The guide uses plain language before technical labels, but several distinctions remain necessary:

- An **acceptance question** tests what the framework must support. A **design question** asks how the framework will support it.
- A **hard obligation** blocks acceptance when it fails. A **satisficing objective** may remain below target in a qualified baseline. An **optimization criterion** orders feasible alternatives.
- **Evidence appraisal** decides whether an item can warrant a claim. **Source appraisal** includes that evidence decision and separately decides whether and how a construct may be reused.
- A **route** organizes the work that produces a framework. A **component** belongs to the framework produced by that work.
- A **coverage witness** shows that a route can attempt an obligation. A **satisfaction witness** shows that the completed result passes its satisfaction rule.
- **Internal coherence** concerns the compatibility of the component system. **External adequacy** concerns whether the framework works for its declared situation.
- A **full baseline** satisfies every active hard obligation and active satisficing objective. A **qualified baseline** may leave only explicitly governed satisficing deficits. Optimization criteria receive comparison reports rather than satisfaction verdicts.

The [worked tutorial](framework-design-tutorial.md) applies these stages to one small case and includes a revision triggered by evaluation.
