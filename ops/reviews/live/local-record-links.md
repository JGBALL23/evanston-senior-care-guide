# Reader review: local-record-links (commit df2332a, branch claude/local-record-links)

Date: 23 Dec 2026. Independent reader. Clone: /tmp/reader-local-record-links (branch claude/local-record-links, HEAD df2332a). Nothing in the repository changed, committed or pushed.

Scope of the commit: one new or extended sentence in each of five live guides, linking this site's Evanston record pages. `git diff origin/main...HEAD` touches only those five `_dist` pages and `build-guides.py`. The added sentences contain no quotation, figure, date, deadline, eligibility rule or "could not find" sentence. Their only claims are what each linked page is, and the condition "in Evanston".

## Quotecheck (whole page, all five slugs)

python3 /tmp/loop/ops/quotecheck.py --site /tmp/reader-local-record-links --slug <slug>:
- parent-nursing-home-assisted-living-closing-illinois: 22 quotations, 22 found, 0 NEAR MATCH, 0 NOT FOUND; 8 cited pages, 0 unreadable
- illinois-assisted-living-involuntary-move-out: 10 quotations, 10 found, 0 NEAR, 0 NOT FOUND; 11 cited pages, 0 unreadable
- parent-wants-to-leave-assisted-living-illinois: 16 quotations, 16 found, 0 NEAR, 0 NOT FOUND; 12 cited pages, 0 unreadable
- assisted-living-money-runs-out-illinois: 30 quotations, 30 found, 0 NEAR, 0 NOT FOUND; 16 cited pages, 0 unreadable
- assisted-living-move-in-specials-illinois: 20 quotations, 20 found, 0 NEAR, 0 NOT FOUND; 9 cited pages, 0 unreadable

There was no unreadable page, so I had nothing to fetch myself. None of the 98 quotations is inside a changed sentence. One sits in the same paragraph as a changed sentence: money-runs-out #18, "Payment for long-term nursing home services may be available from the state of Illinois." It is FOUND under the HFS heading "Long Term Care", and its text and scope did not change.

## Links (rule d), checked against origin/main

Every target exists on main as `_dist/guides/<slug>/index.html`, is in main's sitemap and has no noindex:
- /guides/licensed-assisted-living-evanston-idph-list/: "Licensed Assisted Living in Evanston, IL: The State's List". The page says: "the Illinois Department of Public Health's licensing lookup listed four Assisted Living/Shared Housing Establishments with an Evanston address" (read 5 Dec 2026).
- /guides/memory-care-evanston/: "Memory Care in Evanston, IL: How to Check, Compare and Pay"
- /guides/nursing-homes-evanston/: "Nursing Homes and Short-Term Rehab in Evanston, IL". It covers checking a facility, Medicaid for a long stay and the Evanston ombudsman.

## Table

| # | Guide (section) | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|---|
| 1 | closing (What to do in the first week) | link: "the assisted living and shared housing establishments IDPH's lookup lists in Evanston" | next place in Evanston | target page: IDPH Facility Lookup, type Assisted Living/Shared Housing Establishment, Evanston address, read 5 Dec 2026 ("The four establishments on the state's record") | same |
| 2 | closing | link: "how to check memory care in Evanston" | next place in Evanston | target: Memory Care in Evanston, IL: How to Check, Compare and Pay | same |
| 3 | closing | link: "how to check a nursing home in Evanston" | next place in Evanston; the guide covers nursing home and assisted living closures | target: Nursing Homes and Short-Term Rehab in Evanston (checking a facility, Medicare and Medicaid) | same |
| 4 | involuntary move-out (Your parent's broader rights as a resident) | link: IDPH-list page, same wording as #1 | parent needs another place in Evanston | as #1 | same (see Recommended additions) |
| 5 | involuntary move-out | link: memory care in Evanston | as #4 | as #2 | same |
| 6 | involuntary move-out | link: nursing homes in Evanston | as #4 | as #3 | same |
| 7 | parent wants to leave (When it is time to look at another place) | link: IDPH-list page | looking in Evanston | as #1 | same |
| 8 | parent wants to leave | link: memory care in Evanston | looking in Evanston | as #2 | same |
| 9 | parent wants to leave | link: nursing homes in Evanston | looking in Evanston; parent needs "more or different care" | as #3 | same |
| 10 | money runs out (When care needs are higher: a nursing home under Medicaid) | link: "how to check a nursing home in Evanston" | nursing home in Evanston, Medicaid-paid stay | target covers Medicaid for a long nursing home stay and where Evanston residents apply (Lincolnwood FCRC) | same |
| 11 | move-in specials (Questions to ask on the tour) | link: IDPH-list page | touring in Evanston | as #1. The guide is about private-pay assisted living specials, and the target says these establishments are private pay | same |

No changed sentence has a figure, date, deadline, payer rule or "could not find" sentence (rule c: nothing to check). Rule e: each sentence points the reader it addresses (a family choosing a new place, in Evanston) to the matching record pages. Each is conditioned on "in Evanston" in the same sentence and claims nothing about cost or eligibility.

## Required corrections

None.

## Recommended additions (Improve; not a defect, no bar to publish-ready)

1. illinois-assisted-living-involuntary-move-out, new sentence (#4). A parent being moved out for nonpayment, or a parent on Medicaid, is a reader this guide plainly addresses. The guide does not mention the Supportive Living Program at all (0 mentions). The linked IDPH-list page quotes IDPH's State of Illinois Alzheimer's Disease Plan 2026–2029 on this licensing program: "This is a state licensure program with no federal oversight, as the residents in both assisted living and memory care areas are private pay through an establishment contract." It adds that "Illinois Medicaid's route to assisted-living-style care is a separate program, the Supportive Living Program." Scope: Illinois, IDPH-licensed assisted living and shared housing establishments, private pay. Suggested addition: say that these establishments are private pay and that the Medicaid route is the Supportive Living Program, citing the IDPH plan and HFS's Supportive Living page. A later session must check the source text against the IDPH plan itself.

Quotations checked: 0. Claims scope-checked: 11. Scope defects: 0. Corrections required: 0.
Verdict: publish-ready
Reader: agent in cse_014eaiSdJTQyP4ML2mpQqJKf
