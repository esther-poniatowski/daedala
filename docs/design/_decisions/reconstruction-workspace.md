---
tags:
  - decision
index: "[[_index]]"
---

# Reconstruction workspace

This decision establishes where the Daedala reconstruction is developed and which artifacts own its design alternatives.

## Workspace location

**Decision.** The reconstruction is developed under `docs/design/`.

**Alternatives.** A root `design/` directory would separate the reconstruction from the documentation that it governs. A `research/` directory would leave unclear whether the module owns source investigation, method design, or both.

**Basis.** The reconstruction produces six classes of reader-facing result:

- requirements
- native reference reconstructions
- synthesis results
- specifications
- validation records
- decisions

Therefore, `docs/design/` places the complete design record under the existing documentation authority while preserving a boundary from the current conceptual notes.

**Implication.** Existing conceptual documentation remains in place until a later ratified decision assigns each accepted result to its durable destination.

## Candidate artifacts

**Decision.** The workspace has no `candidates/` directory.

**Ownership.** A decision record owns each alternative, its assessments, its rejection or selection, and the implications of that outcome.

**Supporting artifacts.** If an option later requires an extensive specification or executable validation, then the applicable design submodule receives a separate supporting artifact. The decision record remains authoritative for the option and links to that artifact.

**Implication.** Candidate material cannot acquire a second decision state merely because its technical details require a separate file.
