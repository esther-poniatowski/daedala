---
tags:
  - reference
aliases:
  - GORE
  - KAOS
index: "[[_index]]"
---

# Goal-oriented requirements engineering

Goal-oriented requirements engineering derives operational requirements from higher-level goals and assigns the resulting responsibilities to agents [dardenne1993] [vanlamsweerde2000].

## Native system

**Organization.** A requirements model relates goals, agents, actions, entities, and events. The *refinement operation* connects higher-level goals to subgoals, operational requirements, and responsible agents. The *obstacle relation* connects exceptional behavior or domain conditions to the goals and assumptions that they can defeat.

**Operation.** The refinement operation continues until agents can assume operational responsibilities. Alternative refinements expose design choices. When obstacle analysis identifies a condition that can defeat a goal or assumption, it prompts a revised requirement, mitigation, or responsibility assignment [dardenne1993] [vanlamsweerde2000].

**Output.** The method produces a requirements model with refined goals, operational requirements, responsibility assignments, and recorded obstacle resolutions.

**Boundary.** The native method concerns an envisioned system and its environment. It does not supply Daedala governance or evidence admission.

## Native elements relevant to Daedala

**Goal refinement.** The native *goal-refinement operation* decomposes higher-level goals into subgoals and operational requirements until responsibility can be assigned. Alternative refinements expose design choices [dardenne1993]. ^goal-refinement

**Responsibility assignment.** Operational requirements are assigned to agents that can discharge them under the requirements model [dardenne1993]. ^responsibility-assignment

**Obstacle handling.** Exceptional behavior and domain conditions that defeat goals or assumptions prompt conflict analysis, mitigation, or revised requirements [vanlamsweerde2000]. ^obstacle-handling

## Daedala contributions

The [design-situation contribution](../contributions/frame-governed-design-situations.md) uses responsibility assignment and obstacle handling without importing governance authority. The [acceptance-question contribution](../contributions/derive-acceptance-questions.md) uses goal refinement.

## Limits

**Excluded responsibility.** The method does not admit evidence, select a Daedala method route, or accept a baseline.

**Transformation boundary.** Daedala does not assume that a framework is a software system or that every normative property has one fixed formal encoding.

## Sources

- Anne Dardenne, Axel van Lamsweerde, and Stephen Fickas. “Goal-directed Requirements Acquisition.” *Science of Computer Programming* 20, 3–50, 1993. [UCLouvain record](https://research.dial.uclouvain.be/entities/publication/7a7c0ddf-bfcb-4409-9abc-9e9fd029f170). [dardenne1993]
- Axel van Lamsweerde and Emmanuel Letier. “Handling Obstacles in Goal-Oriented Requirements Engineering.” *IEEE Transactions on Software Engineering* 26, 978–1005, 2000. [DOI](https://doi.org/10.1109/32.879820). [vanlamsweerde2000]
