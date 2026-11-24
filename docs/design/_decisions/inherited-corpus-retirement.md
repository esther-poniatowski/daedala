---
tags:
  - decision
index: "[[_index]]"
---

# Inherited corpus retirement

This decision determines how the reconstruction removes inherited conceptual documentation without losing its exact historical state.

## Alternatives

Three routes were compared for the inherited conceptual corpus:

| Alternative | Structural anchoring | Exact-byte preservation | Active-authority clarity | Recoverability |
| --- | --- | --- | --- | --- |
| **Keep active** | Retains the inherited structure as a competing design frame | Preserves current bytes in the working tree | Leaves old and reconstructed authorities active together | Immediate through active files |
| **In-repository archive** | Retains the inherited structure inside the current documentation tree | Preserves copied or moved bytes in the repository | Separates the files by location but keeps them visible as current repository content | Immediate through archived files |
| **Git checkpoint, then remove** | Removes the inherited structure from the active design surface | Preserves the exact current bytes in Git history | Leaves the reconstruction workspace as the active conceptual authority | Available through the checkpoint commit |

## Criteria

The route must satisfy four criteria:

- avoid anchoring the reconstruction to inherited note and section boundaries
- preserve the exact bytes that exist before retirement
- make the active conceptual authority unambiguous
- keep the retired corpus recoverable

## Decision

The project will checkpoint the current bytes in Git and then remove the inherited conceptual corpus from the active tree.

The checkpoint must precede removal. Therefore, the removal cannot begin until Git records the exact current state of every file inside the retirement boundary.

## Retirement boundary

The retirement operation applies exactly to these paths:

- `docs/methodology/`
- `docs/references/`
- `docs/contributions/`
- `docs/guide/framework-design-overview.md`
- `docs/guide/framework-design-tutorial.md`

No path outside this boundary is retired by this decision.

## Retained modules

Four classes of current documentation remain active:

- software guides
- internals
- API documentation
- `docs/design/`

## Navigation implication

After the retirement operation, active navigation and README links that currently target any retired path must redirect to `docs/design/_index.md`. The redirect establishes the reconstruction workspace as the active conceptual entry point without restating retired content.
