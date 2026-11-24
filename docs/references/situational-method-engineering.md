---
tags:
  - reference
aliases:
  - SME
index: "[[_index]]"
---

# Situational method engineering

Situational method engineering assembles a project method from reusable fragments. The project situation determines which fragments apply [harmsen1994] [brinkkemper1996].

## Native system

**Organization.** A method base stores fragments, a project profile records conditions, construction rules combine suitable fragments, and consistency rules test the assembled method.

**Operation.** Fragment selection and assembly provide a controlled alternative to one universal method or adaptation without an explicit basis.

**Output.** The method produces a situated project method represented through products, processes, tools, and their relations [brinkkemper1996].

## Native elements relevant to Daedala

**Project profile.** Project conditions are recorded in a profile that governs fragment selection for the situated method [harmsen1994]. ^project-profile

**Situational fragment assembly.** Project conditions select fragments from a method base, and construction and consistency rules assemble them into one situated method [harmsen1994]. ^situational-fragment-assembly

**Fragment contract.** A reusable fragment needs information that supports selection and combination within the method language. ^fragment-contract

## Daedala contributions

The [design-situation contribution](../contributions/frame-governed-design-situations.md) generalizes the project profile. The [situated-method contribution](../contributions/assemble-situated-methods.md) generalizes fragments from systems development to framework-design operations.

## Limits

**Excluded responsibility.** Situational method engineering does not establish that a fragment is epistemically sound or that its premises are compatible with another fragment.

**Transformation requirement.** Daedala fragments require typed goals, inputs, outputs, procedures, applicability, and assurance contracts before assembly.

## Sources

- Frank Harmsen, Sjaak Brinkkemper, and Han Oei. “Situational Method Engineering for Information System Project Approaches.” IFIP Working Group 8.1 Conference, 1994. [Fragment selection and assembly](https://ris.utwente.nl/ws/portalfiles/portal/172568866/Harmsen1994situational.pdf). [harmsen1994]
- Sjaak Brinkkemper. “Method Engineering: Engineering of Information Systems Development Methods and Tools.” *Information and Software Technology* 38, 275–280, 1996. [Situational method framework](https://doi.org/10.1016/0950-5849(95)01059-9). [brinkkemper1996]
