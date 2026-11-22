---
tags:
  - methodology
index: "[[_index]]"
---

# Framing and requirements

Framing fixes the situation that governs every later meaning, choice, and adequacy claim.

## Procedure

- [ ] State the framework's purpose and the authority that accepts it.
- [ ] Identify intended users and their required results.
- [ ] Delimit the operating context, boundary, and exclusions.
- [ ] Record constraints, available resources, and governance conditions.
- [ ] Record the situation facts used by activation rules, including uncertainty and authority.
- [ ] Convert each required result into an acceptance question.
- [ ] Compile every declared use into a hard obligation.
- [ ] Specify the rationale, decomposition, answer form, formality level, and pass rule for each question.
- [ ] Record answer prerequisites among the acceptance questions.
- [ ] Apply a [discovery protocol](discovery-control.md) to missing uses, obligations, conflicts, and unrepresented users.
- [ ] Accept the situation and question set before proposing framework components.

## Situation record

| Field | Scope determinant |
| --- | --- |
| **Purpose** | states the result that motivates the framework |
| **Authority** | identifies who can accept or reopen the purpose |
| **Users** | identifies the roles whose uses govern the framework |
| **Context** | records the operating conditions of the framework |
| **Boundary** | separates included from excluded concerns |
| **Constraints** | records conditions that restrict admissible designs |
| **Available sources** | identifies evidence and reusable frameworks already known |
| **Governance** | assigns decision, review, and change authority |

## Declared-use record

| Field | Requirement determinant |
| --- | --- |
| **User role** | identifies who requires the result |
| **Required result** | states what the framework must enable |
| **Operating condition** | states when the use applies |
| **Priority** | orders attention and resource assignment without weakening satisfaction |
| **Acceptance authority** | identifies who judges satisfaction |

Priority orders work only after every declared use remains feasible. This ordering cannot turn a declared use into a non-blocking objective.

## Acceptance-question record

| Field | Test determinant |
| --- | --- |
| **Declared use** | identifies the required result under test |
| **Question** | states the query that the completed framework must answer |
| **Rationale** | states why the declared use requires the question |
| **Decomposition** | identifies the lower questions whose answers compose an answer |
| **Answer prerequisites** | identifies lower questions that must be answered first |
| **Answer form** | identifies the required output form |
| **Formality level** | distinguishes interpretive, computational, and formally entailed answers |
| **Pass rule** | states the observable condition for acceptance |
| **Status** | applies the [object status](change-control.md) to the question |

## Discovery record

This record specializes the [discovery protocol](discovery-control.md) for declared uses and acceptance questions.

| Field | Coverage determinant |
| --- | --- |
| **Protocol version** | identifies the governing discovery protocol |
| **Population and perspectives** | identifies the users, authorities, and affected roles considered |
| **Discovery sources** | identifies the evidence and elicitation channels searched |
| **Coverage rule** | states the required representation of each governed group or source |
| **Residual uncertainty** | records uncertainty about relevant uses not yet discovered |
| **Stopping rule** | states the evidence threshold or resource bound that ends discovery |
| **Coverage verdict** | distinguishes completed review from warranted coverage |

## Question-set rule

Answerability tests only declared uses. Before acceptance, an independent review checks coverage, conflicts, and exclusions against the discovery record. A completed review establishes warranted coverage only when its stopping and coverage rules pass.

A stratified acceptance-question set records why each question is needed and which lower answers it requires. A blocked prerequisite blocks its dependent question. These answer dependencies neither merge nor extend the five [assurance strata](obligation-graph.md). Mutually presupposing design questions follow the separate [design-question topology](design-decisions.md#design-question-topology).
