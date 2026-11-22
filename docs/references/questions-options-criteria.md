---
tags:
  - reference
aliases:
  - QOC
index: "[[_index]]"
---

# Questions, Options, and Criteria

Questions, Options, and Criteria (QOC) represents a design space with three constructs. Questions identify issues. Options propose answers, and criteria assess those answers [maclean1991].

## Native method

A QOC record connects one design question to its options. Criteria support or oppose each option. Further justification can cite empirical data or theory. Alternatively, the justification can cite requirements or analogies. The resulting graph represents design rationale in a semiformal notation [maclean1991].

Designers construct QOC alongside the artifact as a coproduct of design. The graph is not a chronological transcript. Its intended output preserves rejected alternatives. Therefore, a changed criterion can reopen an earlier choice.

## Candidate contribution

Daedala could use QOC for every genuine design choice. A question would define the choice boundary. Options would name the admissible alternatives. Criteria would state the considerations that distinguish them. Every option would remain available for later revision.

Daedala should distinguish criteria from evidence. A criterion states how to judge an option. Evidence states how that option performs. Separate status fields would distinguish open and selected options. The fields would also distinguish rejected and superseded options.

## Limits

QOC emphasizes the rationale graph more than question discovery or criterion validation. The same notation can encode either a defective or sound choice. Recording every minor choice can also cost more than it contributes. Therefore, any Daedala adaptation needs an admission rule. Downstream consequences provide one candidate threshold. Actual design work must test its adequacy.

## Sources

- Allan MacLean, Richard M. Young, Victoria M. E. Bellotti, and Thomas P. Moran. “Questions, Options, and Criteria: Elements of Design Space Analysis.” *Human–Computer Interaction* 6, 201–250, 1991. [Questions–options–criteria notation](https://doi.org/10.1080/07370024.1991.9667168). [maclean1991]
