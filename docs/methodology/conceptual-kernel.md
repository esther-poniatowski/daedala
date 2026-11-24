---
tags:
  - methodology
index: "[[_index]]"
---

# Conceptual kernel

The conceptual kernel groups the [controlled objects](glossary.md) that every Daedala route may represent and states the relations that must remain coherent among them. The [conditional assurance and planning model](obligation-graph.md) governs their activation. Their storage format and formal encoding remain open.

## Design context

The design context relates the objects that state why a framework is needed, what the framework must enable, and which accepted version currently governs work:

- a [*design situation*](glossary.md#design-situation) references the relevant [*roles*](glossary.md#role), [*authority assignments*](glossary.md#authority-assignment), and [*situation facts*](glossary.md#situation-fact);
- each [*declared use*](glossary.md#declared-use) belongs to one design situation and requires one result for one role;
- each [*acceptance question*](glossary.md#acceptance-question) tests one declared use, while a [*question relation*](glossary.md#question-relation) connects two questions without merging them;
- a [*discovery protocol*](glossary.md#discovery-protocol) governs each [*discovery execution*](glossary.md#discovery-execution) that supports a bounded coverage claim;
- a [*framework*](glossary.md#framework) contains independently governed [*components*](glossary.md#component); and
- a [*framework baseline*](glossary.md#framework-baseline) preserves one accepted framework version and its governing decision state.

Each component has an explicit abstraction level, responsibility, dependency set, and adequacy judgment. A component may contain components governed at a finer level.

## Normative objects

Normative objects determine which conditions bind a design run and how strongly each condition governs acceptance. An [*activation rule*](glossary.md#activation-rule) evaluates referenced situation facts for one object. An active [*obligation*](glossary.md#obligation) then governs route feasibility or baseline acceptance according to its modality:

- a [*hard obligation*](glossary.md#hard-obligation) blocks feasibility or acceptance when its satisfaction fails;
- a [*satisficing objective*](glossary.md#satisficing-objective) distinguishes a full baseline from a qualified baseline when its target remains unmet; and
- an [*optimization criterion*](glossary.md#optimization-criterion) orders feasible routes without receiving a satisfaction verdict.

Every declared use compiles to a hard obligation. Only an authorized revision of the design situation may change that use into a satisficing objective.

## Semantic objects

Semantic objects preserve meaning while sources and framework elements are compared or transformed. A [*concept*](glossary.md#concept) carries meaning, whereas a [*designation*](glossary.md#designation) refers to that concept. Therefore, a meaning change creates a concept change, while a change confined to expression creates a designation change.

A [*correspondence*](glossary.md#correspondence) relates distinct source objects while preserving both endpoints. By contrast, a merger creates a new object and requires a separate decision about [*conflicts*](glossary.md#conflict). A *native basis* identifies one source element assessed for transformation, while a [*reference contribution*](glossary.md#reference-contribution) governs the resulting Daedala operation or resource. A [*dependency clause*](glossary.md#dependency-clause) states how prerequisite objects affect another object, while a [*tradeoff*](glossary.md#tradeoff) compares compatible options rather than declaring them inconsistent.

## Decision objects

Decision objects separate the choice to make from the support used to make it. An acceptance question tests what the framework must support. A [*design question*](glossary.md#design-question) instead asks how the framework will support it, and each [*option*](glossary.md#option) proposes one answer to that choice.

A [*criterion*](glossary.md#criterion) states how to judge a relevant property. An [*assessment*](glossary.md#assessment) applies that criterion to one option. A [*premise*](glossary.md#premise) enters the reasoning provisionally, while [*evidence*](glossary.md#evidence) supports or challenges a premise, assessment, or [*claim*](glossary.md#claim). Each [*evidence instance*](glossary.md#evidence-instance) must pass its applicable admission profile before it can supply that support.

A [*decision*](glossary.md#decision) retains, rejects, or defers an option for one situation. Its [*rationale*](glossary.md#rationale) records how the conclusion follows. Until that decision retains an option as a component, the option remains only a candidate.

## Method and change objects

Method objects distinguish reusable operations, the plan selected for one situation, and the work that actually occurred. A [*method fragment*](glossary.md#method-fragment) defines one reusable operation. A [*route candidate*](glossary.md#route-candidate) binds fragment instances into a partial order, while a [*situated route*](glossary.md#situated-route) confirms one candidate for execution. An [*execution trace*](glossary.md#execution-trace) records completed operations and outputs without replacing the method or route.

Assurance objects connect planned work to acceptance. A [*coverage witness*](glossary.md#coverage-witness) shows how a route candidate can discharge an obligation or gate. A [*satisfaction witness*](glossary.md#satisfaction-witness) instead connects an achieved result to an obligation verdict, while a [*gate verdict*](glossary.md#gate-verdict) applies one gate's pass rule. A [*predicted risk*](glossary.md#predicted-risk) estimates a failure possibility before execution, and a [*residual risk*](glossary.md#residual-risk) updates that estimate from execution evidence.

Change objects localize revision. A [*change*](glossary.md#change) revises an accepted object, and the resulting [*impact set*](glossary.md#impact-set) identifies every structural descendant whose warrant requires classification.

## Coherence

A framework is internally coherent for a design situation only when every condition holds:

- every component traces to an active hard obligation or satisficing objective;
- every active dependency clause is satisfied;
- every accepted output has one authoritative production owner;
- declared producers, reviewers, and validators have reconciliation rules when their work overlaps;
- no unresolved semantic collision affects interpretation;
- selected options are jointly compatible;
- decision inputs remain typed and distinguishable;
- no unresolved conflict blocks an active hard obligation;
- explicit dependencies permit impact analysis.

Internal coherence does not establish external adequacy. Criteria defined for the situation govern empirical and practical claims. Other criteria govern purposive and ethical claims.
