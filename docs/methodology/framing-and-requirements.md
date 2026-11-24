---
tags:
  - methodology
index: "[[_index]]"
---

# Framing and requirements

The *framing operation* fixes the [design situation](glossary.md#design-situation) that governs every later meaning, choice, and adequacy claim.

## Ownership and cardinality

Four framing-record kinds divide the information required to define and test one framework-design effort. Each kind owns a different object:

- the *situation record* owns the framework's aggregate purpose, scope, and references to governing facts
- each *declared-use record* owns one result required by one role
- each *acceptance-question record* owns one test of a declared use
- each *question-relation record* owns one directed relation between two acceptance questions.

The first three record kinds form this cardinality chain:

```text
one design situation
  └── many declared uses
        └── one or more acceptance questions
```

Each value is owned by one [*canonical record*](glossary.md#canonical-record), which alone may change that value. Roles, situation facts, sources, and authority assignments have their own canonical records, so framing records reference their identities. An [*assembled view*](glossary.md#assembled-view), such as a report that displays values from several records, may present those values together but cannot change them.

The [field-provenance map](framing-record-provenance.md) identifies the source construct, Daedala transformation, added decision, and validation requirement for each record field.

## Transformation chain

Framing transforms an aggregate purpose into testable, role-specific requirements through a dependency chain:

1. The situation purpose constrains which role-specific results belong in the declared-use set.
2. Each required result becomes a declared use and compiles into one hard obligation.
3. One or more acceptance questions define the test contracts for that declared use.
4. The use's question-aggregation rule states which question pass results jointly demonstrate the required result.
5. During evaluation, each question-answer entry applies one question's pass rule.
6. The [declared-use acceptance record](evaluation.md) aggregates those entries into a satisfaction verdict.
7. The obligation contract derives the obligation status from that verdict.

## Procedure

The framing procedure orders its actions by their prerequisites:

1. State the framework's purpose and identify the authority assignment that may accept it.
2. Define each relevant role once, and assign its framing, governance, satisfaction, discovery, or question-status authority explicitly.
3. Delimit the operating context, boundary, and exclusions.
4. Record constraints, available sources, and governance conditions as canonical facts or references.
5. Record the situation facts used by activation rules, including each fact's uncertainty and authority.
6. Create one declared use for each role-specific required result, and state its activation rule over situation facts.
7. Convert each required result into one or more acceptance questions.
8. Record each dependency between acceptance questions as a typed question relation.
9. Specify the rationale, answer form, formality level, and pass rule for each question.
10. Compile every declared use into a hard obligation.
11. Execute a [discovery protocol](discovery-control.md) for missing uses, obligations, conflicts, and unrepresented roles.
12. Bind the discovery executions and their coverage verdicts to the framed use and question sets.
13. Ask the framing authority to accept the situation and question set before proposing framework components.

## Role record

The *role record* defines one governed user, authority, or affected perspective through these fields:

| Field | Role determinant |
| --- | --- |
| **Identity and version** | preserves one role definition across uses and authority assignments |
| **Designation** | names the role without identifying a particular person |
| **Responsibility scope** | states the activities or outcomes for which the role is relevant |
| **Affected perspective** | states the interests or effects represented by the role |

## Authority-assignment record

The *authority-assignment record* grants one role a typed decision right over identified objects. A person's or role's name in another record never implies authority. Therefore, every authority field elsewhere in the method references one authority-assignment identity, even when a compact table labels that field only `Authority`.

The record defines that decision right through these fields:

| Field | Authority determinant |
| --- | --- |
| **Identity and version** | preserves the assignment across revisions |
| **Role** | references the canonical role that receives the authority |
| **Authority type** | selects a declared decision right, including `framing-acceptance`, `governance-decision`, `governance-review`, `governance-change`, `use-satisfaction`, `discovery-coverage`, `question-status`, or `baseline-acceptance` |
| **Governed objects** | identifies the situations, uses, questions, executions, or decisions covered by the assignment |
| **Decision rights** | states which acceptance, rejection, reopening, or waiver acts the role may perform |
| **Mandate and scope** | identifies the source and boundary of the authority |
| **Status and reopening condition** | records whether the assignment is current and what invalidates it |

## Situation record

The *situation record* defines the aggregate purpose and boundary of one framework-design effort through these fields:

| Field | Scope determinant |
| --- | --- |
| **Identity and version** | preserves the design situation across revisions |
| **Purpose** | states the aggregate outcome that motivates the complete framework, rather than any one role-specific result |
| **Role references** | identifies the canonical roles whose uses or affected perspectives govern the framework |
| **Context-fact references** | identifies global operating conditions as versioned [situation facts](obligation-graph.md) |
| **Boundary** | separates included from excluded concerns |
| **Constraint references** | identifies situation facts that restrict admissible designs |
| **Available-source references** | identifies canonical source or evidence records already known at framing time |
| **Status** | applies the [object status](change-control.md) to the situation |

## Declared-use record

Each *declared-use record* defines one result that one role requires in one design situation through these fields:

| Field | Requirement determinant |
| --- | --- |
| **Identity** | preserves the use across question, obligation, and baseline records |
| **Governing situation** | references the one design situation in which the use applies |
| **User-role reference** | identifies the canonical role that requires the result |
| **Required result** | states what the framework must enable |
| **Activation rule** | states when the use applies by evaluating referenced situation facts |
| **Question-aggregation rule** | identifies the questions required to demonstrate the use and states how their verdicts combine |
| **Priority** | orders attention and resource assignment without weakening satisfaction |
| **Satisfaction-authority assignment** | references the typed assignment that judges whether the required result is satisfied |

The fields separate three levels of framing information. First, the situation purpose states why the complete framework exists, whereas each declared use states one role-specific result that contributes to that purpose. Second, context facts state global conditions, whereas a use's activation rule evaluates references to those facts without restating their values. Third, the boundary determines which concerns belong to the situation, whereas constraints restrict admissible designs within that boundary.

Priority orders work only after every declared use remains feasible. It cannot turn a declared use into a non-blocking objective. One canonical situation fact may serve both as a global operating condition and as a constraint because the situation record assigns those roles through references without duplicating the fact's value.

## Acceptance-question record

Each *acceptance-question record* defines one test of one declared use through these fields:

| Field | Test determinant |
| --- | --- |
| **Identity** | preserves the question across evaluations and revisions |
| **Declared-use reference** | identifies the one required result under test |
| **Question** | states the query that the completed framework must answer |
| **Rationale** | states why the declared use requires the question |
| **Answer form** | identifies the required output form |
| **Formality level** | distinguishes interpretive, computational, and formally entailed answers |
| **Pass rule** | states the observable condition for acceptance |
| **Status** | applies the [object status](change-control.md) to the question |
| **Status-authority assignment** | references the typed assignment that may accept, defer, reject, or reopen the question status |

Question status governs the acceptance-question contract. It does not report whether a framework answer passes the question. The [declared-use acceptance record](evaluation.md) owns that evaluation result.

## Question-relation record

Each *question-relation record* owns one directed relation between two acceptance questions. The record defines that relation through these fields:

| Field | Relation determinant |
| --- | --- |
| **Dependent question** | identifies the question whose answer or execution depends on another question |
| **Related question** | identifies the lower or prior question |
| **Relation type** | selects `composes-answer` or `must-precede` |
| **Rationale** | states why the relation holds |

The two relation types answer different questions. Under `composes-answer`, the answer to the related question forms part of the answer to the dependent question. Under `must-precede`, the related question must receive an answer before the dependent question can be adjudicated. Therefore, the same pair of questions may carry either relation or both relations.

## Framing-coverage record

The *framing-coverage record* binds generic [discovery executions](discovery-control.md) to one framed situation. It owns framing-specific representation requirements and references the protocol and execution fields instead of copying them. These fields determine the resulting coverage status:

| Field | Coverage determinant |
| --- | --- |
| **Governing situation** | references the design situation whose framing is reviewed |
| **Discovery-execution references** | identifies the executions whose result or reviewed sets cover roles, declared uses, acceptance questions, conflicts, exclusions, or unrepresented perspectives |
| **Representation requirements** | states which governed roles and affected perspectives require coverage and what qualifies as representation |
| **Coverage-aggregation rule** | states which execution verdicts and matrix results are required and how they determine framing coverage |
| **Coverage status** | derives `open`, `accepted`, or `blocked` through the coverage-aggregation rule |
| **Framing-acceptance assignment** | references the authority assignment that accepts or reopens the complete framing package |

The systematic-review methods underlying discovery control do not establish a stakeholder- or use-elicitation method. Applying their protocol structure here is a Daedala extension. The protocol must therefore declare and validate its population, representation rule, elicitation channels, and omission-detection method before the framing-coverage status can become `accepted`.

## Question-set rule

Answerability tests only declared uses. Before acceptance, an independent review checks coverage, conflicts, and exclusions against the framing-coverage record and its discovery executions. A completed execution establishes warranted coverage only when its protocol's stopping rule, framing representation requirements, and coverage rule pass.

A stratified acceptance-question set records the rationale and typed relations of each question. A `composes-answer` relation determines answer content. A dependent question remains blocked until its `must-precede` related question has been answered and adjudicated. The prior question need not pass unless the declared use's separate aggregation rule requires that result. These question relations neither merge nor extend the five [assurance strata](obligation-graph.md). Mutually presupposing design questions follow the separate [design-question topology](design-decisions.md#design-question-topology).

Question relations govern dependencies between questions. The declared use's question-aggregation rule separately determines which question pass results demonstrate the required result. Neither relation may be inferred from the other.
