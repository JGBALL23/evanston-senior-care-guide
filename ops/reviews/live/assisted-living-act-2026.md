# Live-page audit: statements resting on the Assisted Living and Shared Housing Act (210 ILCS 9) after P.A. 104-191

Audit ACQ-349, ESCG worker session cse_014eaiSeHp11XgMNnJ9in5uP, 1 Dec 2026. Main at a376f81. Section texts read on 1 Dec 2026 from ILGA's public file repository (https://ftp.ilga.gov/ILCS/Ch%200210/Act%200009/021000090K<n>.html, plain curl with the verified intermediate certificate; see ops/research/ilga-reading-route-2026-12-01.md). Live pages that cite 210 ILCS 9 (grep of _dist): assisted-living-cost-illinois and check-illinois-inspection-records.

## Source lines today

| Section | Source line |
|---|---|
| 9/10 | (Source: P.A. 103-844, eff. 7-1-25; 103-886, eff. 8-9-24; 104-191, eff. 1-1-26; 104-417, eff. 8-15-25.) |
| 9/15 | (Source: P.A. 104-191, eff. 1-1-26; 104-589, eff. 7-24-26; 104-641, eff. 7-24-26.) |
| 9/85 | (Source: P.A. 91-656, eff. 1-1-01.) |
| 9/90 | (Source: P.A. 104-191, eff. 1-1-26.) |
| 9/110 | (Source: P.A. 103-1, eff. 4-27-23.) |

## Statements

| Page | Guide's claim | Source sentence (section) | Scope | Result |
|---|---|---|---|---|
| cost | "Before anyone moves into a licensed assisted living establishment, Illinois requires a comprehensive assessment." | "Prior to admission to any establishment covered by this Act, a comprehensive assessment ... shall be completed by a physician, a physician assistant, or an advanced practice registered nurse." (9/15) | establishments under the Act (assisted living and shared housing), Illinois | same |
| cost | "The service plan built from it is a basis for the contract." | "The service plan ... shall serve as a basis for the service delivery contract between the provider and the resident." (9/15) | same | same |
| cost | "The contract must state the base rate and what it includes." | "(7) the base rate to be paid by the resident and a description of the services to be provided as part of this rate" (9/90) | same | same |
| cost | "It must also say whether there is a community fee, how much it is and whether it is refundable." | "(20) a statement outlining whether the establishment charges a community fee and, if so, the amount of the fee and whether it is refundable; if the fee is refundable, the contract must describe the conditions under which it is refundable and how the amount of the refund is determined." (9/90, P.A. 104-191) | same | same |
| cost | written contract and copy (9/85 cited) | "a written service delivery contract is executed between the establishment and each resident or resident's representative in accordance with Section 90" (9/85) | same | same |
| inspection | "the law calls for an unannounced state visit to each establishment every year" | "The Department shall conduct an annual unannounced on-site visit at each assisted living and shared housing establishment ... except that, during a statewide public health emergency ... to the extent feasible." (9/110) | same (the emergency exception does not apply today) | same |

No quotation of 210 ILCS 9 appears on either page; nothing to compare word for word.

## Not visitor-facing (noted, no pull request)
- build-guides.py comments above SRC "ilcs_al_15" say "the compiled page has not caught up" and "Sections 85 and 90 are unamended since 2005". Both are stale: 9/15 now lists P.A. 104-589, and 9/90 was amended by P.A. 104-191 (eff. 1-1-26). The guide's sentences match the amended text. Fix the comment with the next change to that file.
- The registered addresses of these sections (www.ilga.gov/legislation/ilcs/documents/...) need a browser check (see ops/research/ilga-reading-route-2026-12-01.md, NEW FINDING).

Verdict: holds
