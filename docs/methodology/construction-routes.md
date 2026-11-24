---
tags:
  - methodology
index: "[[_index]]"
---

# Construction routes

Construction routes name recurring fragment configurations. The [conditional planning procedure](obligation-graph.md) selects the actual route after the situation and active obligations are explicit.

## Route decision

Classify each admitted contribution across independent transformation axes. Each non-default value adds one route responsibility. Source count does not select the route.

1. **Target-state modifier:** add revision when an accepted framework is the target.
2. **Contribution role:** distinguish structural, methodological, evidential, and representational inputs.
3. **Identity policy:** preserve an object, relate distinct objects, or replace them through an explicit identity decision.
4. **Structural change:** select unchanged reuse, adaptation, reengineering, or restructuring.
5. **Contextual change:** add localization when the operating context changes.
6. **Combination operation:** select none, alignment, merger, or synthesis.
7. **Evidence role:** add evidence synthesis when findings extend or challenge a prior framework.
8. **Execution semantics:** add the executable-workflow extension only when operations have defined inputs, outputs, occurrences, branches, failure recovery, and conformance rules.

The resulting route composes distinct responsibilities.

The [axis-compatibility rule](source-appraisal.md) constrains their combinations. Alignment requires correspondence, merger requires replacement, and unchanged reuse requires preservation.

## Route contracts

Each construction route has an entry condition, a set of required operations, and an exit condition that determines whether its responsibility is complete:

| Route | Entry condition | Required operations | Exit condition |
| --- | --- | --- | --- |
| **New construction** | Active obligations require an object that no admitted reference contribution can supply | requirements, semantic control, design-space construction, assembly | every component originates in a recorded decision |
| **Revision** | One existing framework is the target | impact analysis, affected semantic and design decisions, reevaluation | the new baseline supersedes the prior baseline without hidden changes |
| **Unchanged reuse** | An admitted contribution already satisfies its target contract | identity preservation, compatibility testing | the retained object remains within its warranted native scope |
| **Adaptation** | A contribution requires bounded change while retaining a relation to its native basis | source appraisal, native-to-adapted mapping, conflict checks | every departure from the source is explicit |
| **Reengineering** | A contribution's function is retained while its structure or implementation is replaced | function contract, replacement design, equivalence testing | the replacement satisfies the retained function contract |
| **Alignment** | Distinct source systems must remain identifiable | construct correspondences and test their consequences | mappings support the declared use without silent merger |
| **Merger** | One new object must replace distinct admitted source objects | alignment, identity decision, conflict checks, merged-object construction | the new object has explicit provenance and compatible premises |
| **Evidence synthesis** | A prior framework must be tested against findings | prior-framework selection, deductive coding, inductive extension, appraisal | matched and unmatched findings contribute to a revised model |
| **Synthesis across sources** | Contributions must combine into one result | appraisal, alignment, design-space construction, compatibility testing | selected contributions have compatible meanings and premises |
| **Restructuring or localization** | An admitted contribution must fit a different organization or operating context | target-context analysis, transformation mapping, consequence tests | the transformed object satisfies its target context without hidden semantic change |
| **Executable workflow** | Operations have explicit execution semantics | plan instantiation, execution records, provenance | planned and observed operations can be compared |

Routes may compose only when their responsibilities remain distinct. For example, alignment establishes correspondences before synthesis decides whether to merge their endpoints.

## Selection rule

The method assembles route candidates from applicable fragments before selecting a route. Feasibility requires complete hard-obligation and gate coverage, available capabilities and resources, and no disqualifying conflict or risk. Then, an authorized partial order compares assurance, execution cost, progress toward satisficing targets, optimization criteria, and predicted risk. Cost selects among otherwise equivalent candidates. A conclusion rule records any additional tradeoff or incomparability.

When uncertainty can change the preferred candidate, the method applies the [uncertainty policy](obligation-graph.md). A selected probe marks the route provisional. The route becomes confirmed only after the probe evidence is appraised and the active graph is recompiled.

## Scale rule

A project selects only fragments required by its active obligations and gates. When a project meets the [direct-assurance conditions](obligation-graph.md), the project may combine its planning and assurance records. Formal or automated techniques enter only when the design situation requires them.
