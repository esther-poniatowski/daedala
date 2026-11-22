---
tags:
  - reference
aliases:
  - SME
index: "[[_index]]"
---

# Situational method engineering

Situational method engineering assembles a project method from reusable fragments. The project situation determines which fragments apply [harmsen1994] [brinkkemper1996].

## Native method

A method base stores fragments from existing systems-development methods. Each fragment represents part of a method and declares information needed for selection. A project profile states the current conditions. Construction rules combine suitable fragments into a method for that profile. Consistency rules test the assembled whole [harmsen1994].

The approach seeks controlled flexibility between two extremes. One extreme applies the same method to every project. The other adapts a method without an explicit basis. Method engineering also requires a language for products and processes. The language must also represent tools and their relations [brinkkemper1996].

## Candidate contribution

Daedala could treat reusable design operations as method fragments. Each fragment would declare its goal and input state. Each fragment would also declare its output artifact and procedure. Applicability conditions would constrain its use. Then, a project profile would select and order the admitted fragments.

Daedala first needs a meta-model for fragments and a test for situational fit. The fragments may come from ontology engineering or terminology work. Alternatively, fragments may come from synthesis or design rationale. Their inputs and outputs need explicit shared types before assembly.

## Limits

Situational method engineering does not establish that a fragment is epistemically sound. The assembled method may also combine incompatible premises. Daedala would need to check both interfaces and semantics before assembly.

## Sources

- Frank Harmsen, Sjaak Brinkkemper, and Han Oei. “Situational Method Engineering for Information System Project Approaches.” IFIP Working Group 8.1 Conference, 1994. [Fragment selection and assembly](https://ris.utwente.nl/ws/portalfiles/portal/172568866/Harmsen1994situational.pdf). [harmsen1994]
- Sjaak Brinkkemper. “Method Engineering: Engineering of Information Systems Development Methods and Tools.” *Information and Software Technology* 38, 275–280, 1996. [Situational method framework](https://doi.org/10.1016/0950-5849(95)01059-9). [brinkkemper1996]
