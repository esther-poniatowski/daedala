---
tags:
  - reference
aliases:
  - HTN planning
index: "[[_index]]"
---

# Hierarchical task-network planning

Hierarchical task-network (HTN) planning constructs plans by refining compound tasks into task networks that eventually contain executable primitive tasks [erol1994].

## Native method

An HTN planning problem supplies tasks, methods that decompose compound tasks, primitive operators, and constraints on the resulting network. Refinement selects applicable methods until the retained network can be executed. Ordering constraints may leave independent tasks partially ordered [erol1994].

The formalism makes hierarchical search explicit. Its theoretical analysis also shows that expressive decomposition languages can make planning computationally difficult, so a practical method needs bounded search and admissible pruning rules [erol1994].

## Candidate contribution

Daedala uses compound-task refinement to distinguish a composite fragment's abstract contract from the operations that realize it. A confirmed route must refine every selected fragment to executable or assignable operations. Route-search records therefore state the fragment base, refinement depth, pruning rules, and residual uncertainty.

HTN encoding and automated planning remain optional. Manual route construction conforms when it preserves refinement, ordering, and executability.

## Limits

Task decomposition does not activate obligations, validate evidence, preserve assurance automatically, or choose among feasible routes. Every refinement must preserve the parent's declared contract, and preference remains governed by Daedala's decision rules.

## Sources

- Kutluhan Erol, James Hendler, and Dana S. Nau. *Complexity Results for HTN Planning*. Technical Report ISR TR 94-44, University of Maryland, 1994. [Repository record](https://drum.lib.umd.edu/items/de8aba70-7f9a-4e32-bf8a-31b6a8f4a5a5/full). [erol1994]
