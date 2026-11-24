---
tags:
  - reference
aliases:
  - HTN planning
index: "[[_index]]"
---

# Hierarchical task-network planning

Hierarchical task-network (HTN) planning constructs plans by refining compound tasks into task networks that eventually contain executable primitive tasks [erol1994].

## Native system

**Organization.** A planning problem relates compound and primitive tasks, decomposition methods, primitive operators, and constraints on the task network.

**Operation.** Refinement selects applicable methods until the retained network can be executed. Ordering constraints may leave independent tasks partially ordered [erol1994].

**Warrant.** A retained network is executable only after refinement reaches primitive tasks under the network constraints. Because expressive decomposition enlarges the search space, it requires bounded search and admissible pruning.

## Native elements relevant to Daedala

**Compound-task refinement.** Applicable methods replace a compound task with a constrained task network until executable primitive tasks remain [erol1994]. ^compound-task-refinement

**Partial ordering.** Ordering constraints preserve required dependencies while leaving independent tasks unordered. ^partial-ordering

## Daedala contributions

The [situated-method contribution](../contributions/assemble-situated-methods.md) uses refinement and partial ordering without requiring automated HTN encoding.

## Limits

**Excluded responsibility.** Task decomposition does not activate obligations, validate evidence, preserve assurance automatically, or choose among feasible routes.

**Compatibility condition.** Every refinement must preserve the parent contract, while Daedala decision rules govern route preference.

## Sources

- Kutluhan Erol, James Hendler, and Dana S. Nau. *Complexity Results for HTN Planning*. Technical Report ISR TR 94-44, University of Maryland, 1994. [Repository record](https://drum.lib.umd.edu/items/de8aba70-7f9a-4e32-bf8a-31b6a8f4a5a5/full). [erol1994]
