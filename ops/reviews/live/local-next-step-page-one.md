# Reader review: local-next-step-page-one (commit 7b67a8d, branch claude/local-next-step-page-one)

Reviewer: independent reader, 2026-12-24. Clone: /tmp/reader-local-next-step-page-one (no file changed, nothing committed or pushed).

## What the commit changed

There are 9 new paragraphs, one on each page. Each is a link sentence that sends readers on to the Evanston record pages. No changed sentence contains a quotation, figure, date, deadline, eligibility rule or payer claim. What I checked in each: what the link text says, where the link points, and whether it fits the scope of the section around it.

- 6 pages get: "If you are touring in Evanston, the assisted living and shared housing establishments IDPH's lookup lists in Evanston are on this site." These are assisted-living-come-and-go-illinois, assisted-living-staffing-night-illinois, camera-in-assisted-living-room-illinois, what-illinois-assisted-living-must-provide, hospice-in-assisted-living-illinois and assisted-living-doctors-illinois.
- 2 pages get: "If you are looking in Evanston, this site has how to check memory care in Evanston and the assisted living and shared housing establishments IDPH's lookup lists in Evanston." These are dementia-behavior-assisted-living-illinois and younger-onset-dementia-care-illinois.
- 1 page gets: "If you are looking in Evanston, this site has the assisted living and shared housing establishments IDPH's lookup lists in Evanston, how to check memory care in Evanston and how to check a nursing home in Evanston." This is parent-smokes-assisted-living-nursing-home-illinois.

## quotecheck.py (whole output read for every slug)

All quotations on all nine pages were FOUND. There were 0 NEAR MATCH, 0 NOT FOUND and 0 unreadable cited pages, so I had nothing to fetch by hand.
- parent-smokes 19/19
- come-and-go 32/32
- staffing-night 18/18
- camera 3/3
- must-provide 33/33
- hospice 19/19
- doctors 23/23
- dementia-behavior 30/30
- younger-onset 30/30

None of these quotations is in a changed sentence.

## Table

| # | Guide's claim (changed sentence) | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | The link /guides/licensed-assisted-living-evanston-idph-list/ is "the assisted living and shared housing establishments IDPH's lookup lists in Evanston" (all 9 pages) | Illinois; assisted living and shared housing; Evanston; a family touring or looking | Target page on main, "Which assisted living establishments does Illinois license in Evanston?" Its description reads "The four assisted living and shared housing establishments IDPH's licensing lookup lists in Evanston". Its record section reads "Read from IDPH's Facility Lookup, facility type Assisted Living/Shared Housing Establishment" | same |
| 2 | The link /guides/memory-care-evanston/ is "how to check memory care in Evanston" (dementia-behavior, younger-onset, parent-smokes) | Evanston; memory care | Target on main, H1 "Memory care in Evanston, IL: how to check, compare and pay" | same |
| 3 | The link /guides/nursing-homes-evanston/ is "how to check a nursing home in Evanston" (parent-smokes only) | Evanston; nursing home | Target on main, H1 "Nursing homes and short-term rehab in Evanston: what to check and what Medicare pays". The parent-smokes page covers both assisted living and nursing homes | same |
| 4 | Where each sentence sits | Six pages put it under a tour-questions heading ("Questions to ask on the tour", "...on a tour", "What to ask a community before you choose", "Questions to ask a community before you choose it"). Dementia-behavior puts it under "Questions to ask a memory care program before you choose it". Younger-onset puts it under "Will an assisted living or memory care community take someone under 65?" | The settings named in each sentence match the settings each page covers. No payer, person or year is implied | same |

Link check against main: all 3 targets exist on origin/main (_dist/guides/<slug>/index.html), and every href in the 9 changed sentences points to one of them. Figures, dates and "could not find" sentences: there are none in the changed sentences. The target page's "four", read 5 Dec 2026, is not repeated here. Family advice: these sentences only send readers to other pages and give no instruction about cost, deadline or whom to call. The reader each sentence addresses is the reader the target page serves.

## Required corrections

None.

## Recommended additions

None. The only page that covers nursing homes (parent-smokes) already links to the Evanston nursing-home page.

Quotations checked: 0 (in changed sentences; page-wide 207/207 FOUND). Claims scope-checked: 13. Scope defects: 0. Corrections required: 0.
Verdict: publish-ready
Reader: agent in cse_014eaiSdbgVnzRpvYkNLuMbq
