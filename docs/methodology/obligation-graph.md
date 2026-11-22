---
tags:
  - methodology
index: "[[_index]]"
---

# Conditional assurance and planning

The conditional assurance-and-planning graph derives the method required by one design situation. Its five strata share typed objects without sharing inference rules.

## Control procedure

- [ ] Record the situation facts, including their evidence, authority, version, scope, and uncertainty.
- [ ] Appraise the evidence that supports or challenges each situation fact.
- [ ] Evaluate each activation rule as `true`, `false`, or `unknown`.
- [ ] Compile the active hard obligations, satisficing objectives, optimization criteria, and gates.
- [ ] Appraise each evidence instance used for criterion work and adjudicate each source claim proposed to warrant criterion admission.
- [ ] Discover the criteria that can change route feasibility or preference.
- [ ] Review criterion coverage, then validate and admit or reject every discovered criterion.
- [ ] Appraise the source contributions and method fragments considered for route construction.
- [ ] Generate route candidates that cover every active hard obligation.
- [ ] Record the candidate search scope, pruning rules, stopping rule, and residual search uncertainty.
- [ ] Reject infeasible candidates before comparing preferred candidates.
- [ ] Run reversible probes when unresolved uncertainty can change the preferred route.
- [ ] Confirm one route through an explicit conclusion rule.
- [ ] Resolve route-local choices, reopening route comparison when a later criterion can change route feasibility or preference.
- [ ] Execute the route and collect separate witnesses for produced outputs and satisfied obligations.
- [ ] Evaluate every active gate and record residual risks.
- [ ] Accept a full or qualified baseline under the applicable acceptance rule.
- [ ] Recompile the affected graph closure after a change.

## Strata

| Stratum | Objects | Governing question |
| --- | --- | --- |
| **Normative** | situation facts, activation rules, hard obligations, satisficing objectives, optimization criteria | what must or should hold in this situation? |
| **Epistemic** | claims, evidence, support, challenge, defeaters | what warrants each proposition? |
| **Operational** | fragments, capabilities, resources, route candidates, production | which feasible actions can produce the required outputs? |
| **Evaluation** | satisfaction witnesses, gates, verdicts, residual risks | do the outputs discharge the active obligations? |
| **Artifact** | decisions, components, baselines, traces, invalidations | what accepted design state exists and what can change it? |

The strata may use one physical graph. Every implementation mechanism remains optional. A set of linked records conforms when it preserves the distinctions and rules defined here.

## Situation facts and activation

| Situation-fact field | Activation determinant |
| --- | --- |
| **Identity** | preserves the fact across revisions |
| **Type and value** | supplies a typed operand to activation rules |
| **Scope** | bounds the situations in which the value applies |
| **Evidence** | supports or challenges the value |
| **Authority** | identifies who can accept or revise the value |
| **Version** | locates the value in the situation history |
| **Uncertainty** | records what remains unknown about the value |

An activation rule maps situation facts to `true`, `false`, or `unknown`. A `true` rule activates its object. A `false` rule keeps the object dormant. An `unknown` rule cannot silently deactivate a hard obligation: the responsible authority must conservatively activate it or block route confirmation.

Every declared use compiles to a hard obligation. Reclassifying that obligation requires an authorized revision of the design situation.

## Epistemic contracts

| Claim field | Warrant determinant |
| --- | --- |
| **Proposition** | states the claim in a form that can be supported or challenged |
| **Scope** | bounds the situations and objects governed by the proposition |
| **Applicable evidence** | identifies the admitted evidence evaluated by the argument rule |
| **Argument rule** | identifies the inference that converts evidence into support or challenge |
| **Required evidence strength** | fixes the minimum warrant admitted for the proposition |
| **Defeaters** | states the conditions that defeat the current warrant |
| **Status** | records open, warranted, defeated, or blocked state |
| **Authority** | identifies who adjudicates the status |
| **Prerequisite versions** | records the evidence, premise, and rule versions used by the warrant |

| Argument-rule field | Inference determinant |
| --- | --- |
| **Premises** | identifies the claims and evidence required by the inference |
| **Inference rule** | states how the premises support or challenge the conclusion |
| **Applicability** | states the situations in which the inference is licensed |
| **Defeaters and precedence** | states how contrary evidence defeats or reinstates the inference |
| **Conclusion** | identifies the claim whose status may change |
| **Adjudication rule** | maps the evaluated inference to a claim status |
| **Rule version** | identifies the inference definition used by each warrant |
| **Semantic basis** | identifies the logic, method, or interpretive principle that licenses the inference |
| **Provenance** | identifies the source or decision that supplies the rule |
| **Validation method** | states how the inference rule is checked |
| **Validation status** | records proposed, admitted, rejected, or blocked state |
| **Validation authority** | identifies who can admit the rule |
| **Primitive scope** | states the bounded scope of a rule admitted without derivation |

The version fields apply to every warrant, including assessments, satisfaction witnesses, and gate verdicts. A warrant becomes latently stale when any recorded prerequisite or inference rule changes.

Only an argument rule with `admitted` validation status may change a claim status. A proposed, rejected, or blocked rule leaves its conclusion open or blocked.

## Obligation contract

| Field | Obligation determinant |
| --- | --- |
| **Identity** | preserves the obligation across routes and baselines |
| **Authority** | identifies the source entitled to impose or revise it |
| **Scope** | bounds the governed situations and objects |
| **Activation rule** | derives whether the obligation applies |
| **Modality** | distinguishes a hard obligation from a satisficing objective |
| **Satisfaction rule** | states the observable test for discharge |
| **Required formality** | fixes the strength of the admissible satisfaction witness |
| **Comparison rule** | orders objective performance or states incomparability |
| **Status** | derives dormant, active, satisfied, failed, or blocked state |
| **Reopening condition** | identifies a change that invalidates the current status |

A hard obligation constrains feasibility and blocks baseline acceptance when unsatisfied. A satisficing objective has an explicit target and can distinguish a full baseline from a qualified baseline. Its comparison rule may also order progress toward that target. No aggregate score is valid without an authorized utility rule.

An obligation is discharged only with status `satisfied`. A `failed` or `blocked` hard obligation blocks acceptance. An unmet satisficing objective remains active and is governed by the qualified-baseline rule.

## Optimization-criterion contract

| Field | Preference determinant |
| --- | --- |
| **Identity and authority** | identifies the criterion and who can revise it |
| **Scope and activation rule** | bounds the situations and candidates governed by the criterion |
| **Comparison rule** | defines dominance, ties, and incomparability |
| **Evidence rule** | states the warrant required for each candidate assessment |
| **Activation status** | records dormant, active, or unknown state under the activation rule |
| **Admission status** | records proposed, admitted, rejected, or blocked state under the criterion-validation contract |

An optimization criterion receives no satisfaction verdict and does not distinguish full from qualified baselines. Route comparison uses only criteria that are active and admitted. The baseline records their Pareto status and residual search uncertainty.

## Uncertainty policy

An unknown activation condition requires conservative activation, a blocking verdict, or a probe. The decision considers the worst-case consequence, reversibility, probe cost, deadline, and responsible authority. A potential safety-critical obligation activates by default. Otherwise, an authorized conclusion rule must state how those determinants rank the three outcomes without assuming a common scale.

## Typed relations

Relations preserve the inference boundary of their stratum:

- **logical aggregators** combine prerequisites by conjunction, disjunction, or a declared threshold;
- **epistemic relations** support or challenge a claim under an argument rule;
- **operational relations** bind inputs, order actions, and record production;
- **evaluative relations** connect a satisfaction witness to a verdict and an obligation;
- **documentary relations** record provenance, trace, correspondence, and invalidation.

A binary dependency is shorthand for a one-prerequisite logical aggregator. A defeasible dependency must state its default condition, defeaters, precedence rule, and reinstatement rule.

An n-ary conflict is a constraint over a set of participants. Its record states the participants, activation condition, affected obligation or use, consequence, warrant, status, and resolution. Pairwise compatibility does not establish compatibility of the complete set.

## Warrant order

The warrant order is well founded:

1. admitted evidence supports or challenges scoped claims, including claims about situation facts;
2. the responsible authority accepts warranted situation facts;
3. accepted situation facts activate obligations and gates;
4. fragment execution produces outputs and operational claims;
5. tests or admitted evidence support satisfaction witnesses;
6. satisfaction rules produce authoritative satisfaction verdicts;
7. declared functions derive obligation status and aggregate gate verdicts from those satisfaction verdicts;
8. satisfied obligations and passed gates support the baseline decision.

Production never implies satisfaction. Trace never implies warrant. A gate cannot support its own prerequisite, and a fragment cannot establish its capability through self-attestation. An iterative process may contain a cycle only when its termination or convergence rule is explicit.

## Route candidates

| Field | Planning determinant |
| --- | --- |
| **Fragment instances** | identifies the primitive or composite operations proposed for this situation |
| **Refinement bindings** | selects an admitted decomposition for each composite fragment |
| **Input bindings** | connects required inputs to available objects or earlier outputs |
| **Ordering constraints** | defines the partial order of execution |
| **Branch conditions** | states which situation or execution facts select each branch |
| **Terminal states** | identifies every reachable success, failure, and safe-termination state |
| **Path obligations** | distinguishes universal safety from conditional or existential success obligations |
| **Iteration bounds** | states the stopping or convergence rule for repeated fragments |
| **Recovery transitions** | defines rollback, compensation, safe termination, or replanning after failure |
| **Fairness assumptions** | states assumptions required for branch reachability or convergence |
| **Capability assignments** | identifies qualified agents or tools for each operation |
| **Resource estimates** | records the required time, access, and other bounded resources |
| **Coverage witnesses** | shows how the candidate can discharge each active hard obligation and gate |
| **Objective assessments** | records progress toward each active satisficing target |
| **Optimization assessments** | records performance under each active optimization criterion |
| **Predicted risks** | estimates the failure possibilities expected to remain after execution |

Terminal states, path obligations, recovery transitions, and fairness assumptions are required only when a route branches, iterates, or executes automatically. A universal safety obligation must hold on every reachable branch. A conditional or existential success obligation must name the branch assumption under which its coverage witness applies.

Route selection separates feasibility from preference. A candidate is infeasible under any condition in this list:

- incomplete coverage of hard obligations;
- unavailable capabilities;
- violated resource limits;
- disqualifying risks;
- active conflicts.

An authorized partial order compares each feasible candidate by four determinants:

- progress toward satisficing targets and performance under optimization criteria;
- predicted risk;
- assurance;
- execution cost.

A candidate dominates another only under that declared order. Cost selects among otherwise equivalent candidates. Pareto-incomparable candidates remain open until an authority records an additional conclusion rule or an explicit tradeoff.

Route comparison begins only after the [criterion-set record](design-decisions.md) has an accepted coverage judgment. A criterion discovered after route confirmation reopens comparison when it can change feasibility, dominance, outranking, Pareto membership, or the warrant of an earlier route assessment. A criterion confined to choices within the confirmed route does not reopen cross-route comparison.

## Route-search record

| Field | Search determinant |
| --- | --- |
| **Fragment base** | identifies the fragments and refinements available to candidate generation |
| **Composition depth** | bounds hierarchical expansion and route length |
| **Generation method** | states how candidates are constructed |
| **Pruning rules** | states which infeasible or dominated partial candidates are removed |
| **Stopping rule** | states the evidence, resource, or saturation condition that ends search |
| **Residual uncertainty** | records the possibility of an unexamined dominating route |

The conclusion identifies the route as preferred among admitted candidates. A broader optimality claim requires a warranted completeness result for the declared search space.

The search depth may bound candidate generation, but it cannot leave a confirmed route partly refined. A candidate that does not reach executable or assignable operations remains incomplete. Route confirmation must increase the depth or reject that candidate.

## Provisional routes and probes

A provisional route is permitted when uncertainty can change route selection. A probe is a reversible fragment chosen by its expected discrimination value. This value depends on:

- the probability that its result changes the route decision;
- the assurance gained by resolving the uncertainty;
- its execution cost;
- its risk and side effects;
- its reversibility.

Probe outputs remain provisional until their evidence is appraised. When a probe mutates an artifact, that mutation requires rollback or explicit preservation of the prior state. The route must be recompiled after the probe before confirmation.

## Satisfaction and risk

A coverage witness only shows that a route can attempt an obligation. A satisfaction witness records the completed chain:

`fragment execution → output or claim → admitted evidence or test → satisfaction verdict → obligation`

| Satisfaction-witness field | Adjudication determinant |
| --- | --- |
| **Identity** | preserves the witness across evaluation and revision |
| **Governed obligation and version** | identifies the normative property being adjudicated |
| **Activation-rule version** | identifies the rule that made the obligation active |
| **Satisfaction-rule version** | identifies the test applied to the achieved state |
| **Output or achieved state** | states the result whose adequacy is claimed |
| **Evidence or test result** | supplies the admitted basis for adjudication |
| **Achieved formality** | records the strength of the supplied witness |
| **Adjudication authority** | identifies who assigns the verdict |
| **Prerequisite versions** | records every input, premise, rule, and evidence version used |
| **Verdict** | applies the satisfaction-verdict semantics defined below |
| **Reopening conditions** | identifies changes that invalidate the verdict |

Evaluation procedures may produce evidence for this contract. They cannot redefine its fields or verdict semantics.

| Residual-risk field | Acceptance determinant |
| --- | --- |
| **Failure mode** | states the remaining failure possibility |
| **Likelihood and impact** | estimates probability and consequence under declared scales |
| **Uncertainty** | records the limits of those estimates |
| **Affected obligation** | identifies the property placed at risk |
| **Mitigation** | states the action that bounds likelihood or impact |
| **Owner** | identifies who monitors the risk and applies mitigation |
| **Acceptance threshold** | states when the risk is tolerable |
| **Acceptance authority** | identifies who can accept the risk |
| **Reopening trigger** | identifies evidence or change that ends acceptance |
| **Prediction** | references the predicted risk used during route selection |
| **Update evidence** | identifies the execution evidence used to revise the prediction |
| **Estimate delta** | explains every update from predicted to post-execution values |

A predicted risk supports route comparison before execution. A residual risk is the post-execution estimate updated from execution evidence.

## Satisfaction verdict

| Verdict | Reading rule |
| --- | --- |
| **Satisfied** | the witness meets the governed satisfaction rule at the required formality |
| **Failed** | the witness contradicts or falls short of the satisfaction rule |
| **Blocked** | a missing prerequisite prevents adjudication |

The satisfaction verdict is authoritative for the governed proposition. The obligation status is derived from its activation result and satisfaction verdict. A gate verdict aggregates the satisfaction verdicts named by its pass rule and remains a governance decision rather than another truth value.

## Baseline rules

A **full baseline** requires every active hard obligation and satisficing objective to be `satisfied`. The full baseline also requires every active gate to be `passed`. A **qualified baseline** requires every active hard obligation to be `satisfied` and every active mandatory gate to be `passed`. Each active optional gate in a qualified baseline must be `passed` or `waived` under its waiver rule and authority. The qualified baseline may leave only satisficing objectives unmet. Optimization criteria receive Pareto and search-status reports in both baseline types.

Each unmet satisficing objective in a qualified baseline uses this record:

| Field | Qualification determinant |
| --- | --- |
| **Bounded deficit** | states the objective performance not achieved |
| **Consequence** | states the effects of the deficit |
| **Residual risk** | identifies the accepted risk created by the deficit |
| **Mitigation** | states how the project bounds the consequence or risk |
| **Owner** | identifies who monitors the deficit and applies mitigation |
| **Acceptance authority** | identifies who accepts the qualification |
| **Expiry** | states the accepted duration of the qualification |
| **Reopening condition** | identifies the change that ends acceptance |

Incompatible hard obligations or a warranted proof that no feasible route exists blocks baseline acceptance and produces an infeasibility record. An incomplete search that finds no route produces only a `no-admitted-route` result with its residual search uncertainty.

| Infeasibility field | Repair determinant |
| --- | --- |
| **Conflicting core** | identifies a locally minimal set of obligations, capabilities, resources, risks, or dependencies that cannot hold together |
| **Warrant** | states the evidence and rules that establish infeasibility |
| **Authorized repairs** | identifies the changes that the responsible authority may consider |
| **Prohibited relaxation** | preserves hard obligations until an authorized situation revision changes them |
| **Authority** | identifies who may revise the situation or accept a repair |

## Change semantics

A change invalidates warrants instead of deleting descendants. The impact procedure traverses the structural dependency closure independently of current activation. The procedure classifies active descendants as invalidated and inactive descendants as latently stale. Every warrant stores the versions of its prerequisites and verifies them upon reactivation. A change to an activation or inference rule recompiles its affected closure.

The structural closure registers every immediate load-bearing relation used by an activation operand, inference premise, assessment warrant, satisfaction witness, gate aggregate, fragment input, or component dependency. Derived transitive relations may be computed from those registered immediate edges. A named authority audits every relation class against the current records. An omitted required edge makes dependency completeness `blocked` and prevents baseline acceptance. The audit remains representation-neutral: linked records may satisfy it without a graph database or automated checker.

## Direct-assurance profile

A project may combine route, coverage, execution, and satisfaction fields in one record when all conditions hold:

- an applicability scan over a declared bounded fragment base proves one feasible candidate unique;
- no branch, iteration, or unresolved activation exists;
- no source contribution requires transformation;
- no unresolved conflict or route preference remains.

The combined record must preserve the uniqueness witness, hard obligations, evidence, production, satisfaction, and change dependencies. An open fragment base or residual route-search uncertainty excludes this profile. Discovery of a second feasible route, a branch, a transformation, or an unresolved conflict activates the full planning profile.

## Projections

The [lifecycle](lifecycle.md) projects the active graph into readable states and gates. The [construction routes](construction-routes.md) project recurring fragment configurations into named routes. Neither projection adds obligations or overrides the graph.
