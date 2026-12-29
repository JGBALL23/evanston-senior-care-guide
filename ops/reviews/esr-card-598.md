# Review: senior-living-evanston, Evanston Senior Redevelopment card (commit f4a185a, branch claude/esr-card-hacc-20261229)

Independent reader, 29 December 2026. Clone: /tmp/reader-senior-living-evanston (no file changed, nothing committed or pushed).

Changed sentences (senior-living-evanston/index.html, identical in _dist/senior-living-evanston/index.html; data/evanston-communities.json carries the same fact):
- Card fact: "Affordable housing. HUD's record: client group "Partially elderly handicapped" (filed under "Elderly"), 199 of 201 units assisted. The Housing Authority's page: to qualify, a one-person household's annual income cannot exceed $43,800 and a two-person household's $50,040 ("income limits are subject to change per HUD Guidelines"), and it showed no available units on 29 December 2026. Who may apply, and the wait: ask the Authority, 312-542-4786."
- Source line: "HUD's record, read 20 December 2026; the Housing Authority of Cook County's page, read 29 December 2026."
- Sources list: new item "Housing Authority of Cook County, Jane R. Perlman Apartments (Evanston Senior Redevelopment)" linking https://thehacc.org/property/evanston-senior-redevelopment-jane-r-perlman-apartments-evanston/

Checker: `python3 /tmp/loop/ops/quotecheck.py --site /tmp/reader-senior-living-evanston --slug senior-living-evanston` printed "no built page at .../_dist/guides/senior-living-evanston/index.html" (this repo builds the page at _dist/senior-living-evanston/). I copied the built page, unchanged, to /tmp/claude-0/qcsite/_dist/guides/senior-living-evanston/index.html and ran the checker on that copy: 3 quotations, 3 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 3 short terms (1 not found: "Partially elderly handicapped", whose source, HUD's dataset, has no URL); 2 unreadable cited pages (alpine-evanston.com/contact-us, data.cms.gov 4pq5-n9py), neither cited by the changed card. I read the HACC page myself (HTTP 200, 29 Dec 2026) and queried HUD's Multifamily Properties - Assisted feature service for the record.

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | Short term "Partially elderly handicapped" | HUD's record for this building | HUD Multifamily Properties - Assisted, record EVANSTON SENIOR REDEVELOPMENT, 1900 Sherman Ave: CLIENT_GROUP_NAME "Partially elderly handicapped" (read by me in the ArcGIS service; checker could not, no URL) | same; wording exact (unchanged text) |
| 2 | Short term "Elderly" (filed under) | same record | CLIENT_GROUP_TYPE "Elderly" | same |
| 3 | 199 of 201 units assisted | same record | TOTAL_ASSISTED_UNIT_COUNT 199, TOTAL_UNIT_COUNT 201 | same |
| 4 | One-person household annual income cannot exceed $43,800 | to qualify at this building, one-person household | HACC page for this property, heading "Eligibility": "To qualify, the annual income for a one-person household cannot exceed $43,800" | same |
| 5 | Two-person household $50,040 | to qualify at this building, two-person household | same heading: "the annual income for a two-person household cannot exceed $50,040" | same |
| 6 | Quotation "income limits are subject to change per HUD Guidelines" | caveat on those limits | same heading, the parenthesis closing the same sentence; checker FOUND | same; wording exact |
| 7 | Page showed no available units on 29 December 2026 | this building, dated | banner on the property page: "No Available Units" (still shown 29 Dec 2026) | same |
| 8 | Who may apply and the wait: ask the Authority, 312-542-4786 | this building's applicants | property page: "If you would like more information, please contact 312-542-4786 or [email]" | same (the guide does not claim an age rule; the page states none for this building; its program blurb "About the Program" says HACC's Affordable Communities house "persons 18 years of age and older", which the guide rightly does not present as this building's rule) |
| 9 | Source line dates: HUD read 20 Dec 2026; HACC page read 29 Dec 2026 | provenance | HUD record still matches today; HACC page matches today | same |
| 10 | Card link and new Sources link to the HACC property page | this building | URL returns 200, is the page for "Jane R. Perlman Apartments - Evanston Senior Redevelopment"; same URL as the card link already on main, so no new or broken link against main | same |

Required corrections: none.

Recommended additions (not defects; apply as Improve, verify in a later session):
1. Cost, which the card leaves out and a family would act on. Source sentence, HACC property page, above the "No Available Units" banner: "Public Housing and PBRA residents pay 30% of their income and HACC subsidizes the rest." Scope: Public Housing and PBRA (project-based rental assistance) residents only; the page does not say whether every unit here is one of those, so the guide must keep that limit, e.g. "The Authority's page says Public Housing and PBRA residents pay 30% of their income; ask whether a unit here is one of those."
2. The second contact the same page gives for this building: the email LIPH_Waitlist@thehacc.org (page: "please contact 312-542-4786 or LIPH_Waitlist@thehacc.org"). Scope: this property's information/waitlist contact.

Note for the operator (not a page defect): quotecheck.py reads _dist/guides/SLUG/index.html, but this repo builds the page at _dist/senior-living-evanston/index.html, so the checker reports "no built page" when run as written.

Quotations checked: 3. Claims scope-checked: 10. Scope defects: 0. Corrections required: 0.
Verdict: publish-ready

Reader: agent in cse_014eaiSeCG8E1RHNZucTyWCH
