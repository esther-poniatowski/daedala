---
tags:
  - methodology
index: "[[_index]]"
---

# Source appraisal

The *source-appraisal operation* determines which evidence and reusable constructs may influence the target framework.

## Procedure

Source appraisal orders its actions from identifying a source to deciding whether a bounded contribution may govern later work:

1. Identify each source and its provenance.
2. Establish the source-reading scope before making a quotation or absence claim.
3. State the source's native design problem.
4. Record the source definitions needed to interpret a proposed contribution.
5. Test the source against the target purpose, context, and acceptance questions.
6. Apply the appraisal rule defined for its evidence type.
7. Isolate the construct or operation proposed for reuse.
8. Classify the contribution across every applicable transformation axis, and state its transformation delta.
9. Record incompatible premises, unresolved questions, and conditions of use.
10. When fixed-question synthesis is active, profile the source against the governed design-question set.
11. Admit, reject, or defer the contribution before route selection or assembly.

## Evidence-admission profile

The *evidence-admission profile* defines how one evidence type is appraised through these fields:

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

The *evidence-instance record* applies one admission profile to one exact evidence item through these fields:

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

Source discovery uses a [discovery protocol and execution](discovery-control.md) for candidate sources. The protocol's target scope identifies the governed design questions and source classes. The execution log records search strings, databases or channels, dates, selection decisions, and inaccessible sources. The source-discovery record references the execution and adds only the governed design-question set and the source-class representation requirements. Its coverage status is derived from the execution verdict and remains bounded by the selected search tradition.

## Source-coverage profile

A source-coverage profile maps one source version to one versioned design-question set. It records what the source states without admitting the statement as true.

The profile defines its scope, depth, and governed entries through these fields:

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
| **Authority and status** | references the typed assignment that accepts, blocks, or reopens the mapping and records the resulting status |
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

Each source element has one primary owning question. Other entries link to that element instead of copying it. `Not addressed` requires a warranted absence claim for its stated reading scope. If the reading scope supports none of the required coverage forms, then the entry status is `blocked` and the coverage form remains unset.

The profile sends unresolved term collisions to [semantic control](semantic-control.md), profile content to [criterion discovery](design-decisions.md), and residues from all profiles to the synthesis operation below. A residue is an unmatched finding, not a derived theme. The synthesis operation alone derives a new theme and reopens the question set or criterion set when that theme changes either set. Whether evidence admission filters residues before theme derivation remains open and must be declared by the synthesis authority.

Four profile rules remain open: the numeric depth threshold, the treatment of `partly addressed` in that threshold, the field projection for a short profile, and the selection of a primary owning question when one source element gives an inseparable answer to several questions. Each project must declare these rules before assigning profile depth or element ownership.

## Evidence verdict

The evidence verdict records the result of applying the profile's admission rule to one evidence instance:

| Verdict | Reading rule |
| --- | --- |
| **Admitted** | the appraisal result satisfies the profile's admission rule |
| **Rejected** | the appraisal result violates the profile's admission rule |
| **Blocked** | a missing input prevents appraisal |
| **Deferred** | a named condition postpones appraisal |

## Reference-contribution record

The *reference-contribution record* is the canonical contract for every independently governed Daedala contribution. Each native basis remains a source element, while the record governs the transformed operation or resource. Its fields preserve the native bases, target transformation, compatibility conditions, and admission state. ^source-contribution-record

| Field | Reuse determinant |
| --- | --- |
| **Contribution identity** | names the contribution by the Daedala operation or resource that it supplies |
| **Native bases** | references every native element on which the contribution builds, across all source identities and versions |
| **Target use** | identifies the Daedala use that may require the contribution |
| **Evidence appraisals** | references the admission profile and appraisal result for every native basis |
| **Contribution role** | distinguishes a structural input, method fragment, evidence item, or representational resource |
| **Applicability** | states the situations in which the contribution may govern the target use |
| **Basis transformations** | records the identity policy, structural change, contextual change, evidence role, and transformation delta for each native basis |
| **Combination operation** | selects none, alignment, merger, or synthesis with other contributions |
| **Compatibility conditions** | states the premises that must hold with other contributions |
| **Status** | applies the [object status](change-control.md) to the contribution |
| **Reopening condition** | identifies a source, target, evidence, or compatibility change that invalidates the current status |

## Axis compatibility

The identity policy for each native basis and the combination operation obey these constraints:

| Combination operation | Admissible identity policy |
| --- | --- |
| **None** | preservation or replacement under an explicit identity decision |
| **Alignment** | correspondence only |
| **Merger** | replacement only |
| **Synthesis** | preservation, correspondence, or replacement under an explicit synthesis decision |

Unchanged reuse requires identity preservation. A contradictory axis combination blocks contribution admission.

## Selection rule

A familiar or comprehensive source receives no priority by reputation alone. The source must address the target use, every cited evidence item must have an `Admitted` verdict, and the project must be able to evaluate the delta between each native basis and the reference contribution.

## Synthesis rule

A prior framework may supply an initial coding structure only after source selection passes. The synthesis derives new themes from unmatched findings instead of forcing them into existing themes.
