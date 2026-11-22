---
tags:
  - methodology
index: "[[_index]]"
---

# Source appraisal

Source appraisal determines which evidence and reusable constructs may influence the target framework.

## Procedure

- [ ] Identify each source and its provenance.
- [ ] Establish the source-reading scope before making a quotation or absence claim.
- [ ] State the source's native design problem.
- [ ] Record the source definitions needed to interpret a candidate contribution.
- [ ] Test the source against the target purpose, context, and acceptance questions.
- [ ] Apply the appraisal rule defined for its evidence type.
- [ ] Isolate the construct or operation proposed for reuse.
- [ ] Classify the contribution across every applicable transformation axis and state its delta.
- [ ] Record incompatible premises, unresolved questions, and conditions of use.
- [ ] Profile the source against the governed design-question set when fixed-question synthesis is active.
- [ ] Admit, reject, or defer the contribution before route selection or assembly.

## Evidence-admission profile

| Field | Admission determinant |
| --- | --- |
| **Evidence type** | selects the applicable appraisal method |
| **Authority rule** | states which provenance or review conditions qualify the evidence |
| **Relevance rule** | relates the evidence to one governed claim |
| **Appraisal method** | states how quality and limitations are judged |
| **Admission rule** | maps appraisal results to evidence verdicts |
| **Scope** | bounds the situations supported by the evidence |
| **Exclusions** | identifies uses that the evidence cannot warrant |

## Evidence-instance record

| Field | Admission determinant |
| --- | --- |
| **Identity** | identifies the exact evidence item and version |
| **Source** | records the evidence item's provenance |
| **Governed claim** | identifies the method object or framework claim supported or challenged |
| **Evidence type** | selects the applicable admission profile |
| **Appraisal result** | records the result produced by the profile's appraisal method |
| **Appraisal verdict** | applies one evidence verdict under the profile's admission rule |
| **Scope** | identifies the source version, exact parts inspected, retrieval mode, and claims or situations supported by that reading |
| **Limitations** | identifies unread, inaccessible, or derivative material and states the conditions that weaken or exclude its use |

## Source-reading rule

A source-reading scope distinguishes direct inspection of the primary text from a summary, search result, or tool extraction. A claim that content is absent from the complete source requires direct reading of the complete governed source. A partial reading warrants absence only from the enumerated parts. A derivative representation may locate candidate material, but it cannot warrant a quotation or an absence claim. The evidence authority adjudicates each absence claim through the existing evidence-admission profile.

The responsible authority must declare which components constitute the complete governed source, including the treatment of appendices, supplements, and linked resources.

## Source-discovery record

This record specializes the [discovery protocol](discovery-control.md) for candidate sources. Its target scope states the governed design questions and source classes. Its execution log records search strings, databases or channels, dates, selection decisions, and inaccessible sources. The resulting coverage judgment remains bounded by the selected search tradition.

## Source-coverage profile

A source-coverage profile maps one source version to one versioned design-question set. It records what the source states; it does not admit the statement as true.

| Field | Mapping determinant |
| --- | --- |
| **Source and version** | identifies the profiled source |
| **Question-set version** | identifies the fixed questions governing the mapping |
| **Reading scope** | references the inspected parts and access limitations |
| **Question entries** | supplies one coverage entry for every design question |
| **Element identities** | preserves each source element under one canonical identifier |
| **Term collisions** | records unresolved designation or definition conflicts for semantic control |
| **Residue** | records source elements that answer no governed question |
| **Depth rule** | states the count threshold and projection that distinguish a full profile from a short profile |
| **Depth** | records full or short under the declared depth rule |
| **Authority and status** | identifies who accepts, blocks, or reopens the mapping |
| **Reopening condition** | identifies a source or question-set change that makes the profile stale |

| Question-entry field | Mapping determinant |
| --- | --- |
| **Design question** | identifies one question in the governed set |
| **Coverage form** | selects `answered`, `partly addressed`, or `not addressed` |
| **Entry status** | records open, accepted, or blocked independently of the coverage form |
| **Source answer** | states the answer or answered part supplied by the source |
| **Open part** | states what remains unanswered when coverage is partial |
| **Reading scope** | supplies the passage for a positive statement or the warranted scope of an absence claim |
| **Primary elements** | identifies source elements stored under this question |
| **Cross-links** | references elements stored under another primary question |

Each source element has one primary owning question. Other entries link to that element instead of copying it. `Not addressed` requires a warranted absence claim for its stated reading scope. If the reading scope cannot support any required coverage form, the entry status is `blocked` and the coverage form remains unset.

The profile sends unresolved term collisions to [semantic control](semantic-control.md), profile content to [criterion discovery](design-decisions.md), and residues from all profiles to the synthesis operation below. A residue is an unmatched finding, not a derived theme. The synthesis operation alone derives a new theme and reopens the question set or criterion set when that theme changes either set. Whether evidence admission filters residues before theme derivation remains open and must be declared by the synthesis authority.

The numeric depth threshold, the treatment of `partly addressed` in that threshold, and the field projection for a short profile remain open. The method also leaves open how the authority selects a primary owner when one source element gives an inseparable answer to several questions. Each project must declare these rules before assigning profile depth or element ownership.

## Evidence verdict

| Verdict | Reading rule |
| --- | --- |
| **Admitted** | the appraisal result satisfies the profile's admission rule |
| **Rejected** | the appraisal result violates the profile's admission rule |
| **Blocked** | a missing input prevents appraisal |
| **Deferred** | a named condition postpones appraisal |

## Source-contribution record

| Field | Reuse determinant |
| --- | --- |
| **Source identity** | fixes the authoritative source and version |
| **Native purpose** | states the problem that the source addresses |
| **Native construct** | identifies the candidate object or operation under its source definition |
| **Target use** | identifies the Daedala use that may require the contribution |
| **Evidence appraisal** | references the admission profile and appraisal result |
| **Native object type** | distinguishes constructs, operations, evidence, and representational resources |
| **Contribution role** | distinguishes a structural input, method fragment, evidence item, or representational resource |
| **Identity policy** | selects preservation, correspondence, or replacement of source identity |
| **Structural change** | selects unchanged reuse, adaptation, reengineering, or restructuring |
| **Contextual change** | records localization or another change of operating context |
| **Combination operation** | selects none, alignment, merger, or synthesis with other contributions |
| **Evidence role** | states whether the contribution supports, challenges, or does not govern a claim |
| **Transformation delta** | states every change across the applicable transformation axes |
| **Compatibility conditions** | states the premises that must hold with other contributions |
| **Status** | applies the [object status](change-control.md) to the contribution |

## Axis compatibility

The identity policy and combination operation obey these constraints:

| Combination operation | Admissible identity policy |
| --- | --- |
| **None** | preservation or replacement under an explicit identity decision |
| **Alignment** | correspondence only |
| **Merger** | replacement only |
| **Synthesis** | preservation, correspondence, or replacement under an explicit synthesis decision |

Unchanged reuse requires identity preservation. A contradictory axis combination blocks contribution admission.

## Selection rule

A familiar or comprehensive source receives no priority by reputation alone. The source must address the target use. Every cited evidence item must have an `Admitted` verdict. The project must also be able to evaluate the delta between the native and target contribution.

## Synthesis rule

A prior framework may supply an initial coding structure only after source selection passes. The synthesis derives new themes from unmatched findings instead of forcing them into existing themes.
