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

## Native method

The KAOS approach represents goals, agents, actions, entities, and events in a requirements model. Refinement relates a higher-level goal to subgoals until individual agents can assume operational responsibilities. Alternative refinements expose design choices [dardenne1993].

Obstacle analysis searches for exceptional behaviors and domain conditions that can defeat goals or assumptions. The resulting conflicts and obstacles prompt revised requirements, mitigations, or changed responsibility assignments [vanlamsweerde2000].

## Candidate contribution

Daedala uses goal refinement to derive operational responsibilities from active normative properties. Obstacle and conflict analysis supports activation conditions, infeasibility records, and reopening conditions. The import also supports explicit responsibility assignment during framework assembly.

Daedala maps a source goal to a hard obligation or a satisficing objective before using it. Optimization criteria remain a separate preference object.

## Limits

Goal-oriented requirements engineering does not admit evidence, select a method route, or accept a baseline. Daedala also does not assume that the framework is a software system or that every goal has one fixed formal encoding.

## Sources

- Anne Dardenne, Axel van Lamsweerde, and Stephen Fickas. “Goal-directed Requirements Acquisition.” *Science of Computer Programming* 20, 3–50, 1993. [UCLouvain record](https://research.dial.uclouvain.be/entities/publication/7a7c0ddf-bfcb-4409-9abc-9e9fd029f170). [dardenne1993]
- Axel van Lamsweerde and Emmanuel Letier. “Handling Obstacles in Goal-Oriented Requirements Engineering.” *IEEE Transactions on Software Engineering* 26, 978–1005, 2000. [DOI](https://doi.org/10.1109/32.879820). [vanlamsweerde2000]
