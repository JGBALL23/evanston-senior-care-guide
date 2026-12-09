# Reader review: home page (index.html), commit 07a891f on claude/home-sources-checkable

Reviewed 2026-12-04 by an independent reader. Clone: /tmp/reader-home at 07a891f. Nothing in the repository was changed.

Changed sentence (the only change to index.html in 07a891f; _dist/index.html is identical):
"Figures and links last verified October 2026. The three CareScout medians above were read again from the survey on 30 November 2026 for the senior care cost calculator, and each guide shows the day its own figures were read. How these guides are sourced and checked."

Quotecheck: `quotecheck.py --site /tmp/reader-home --slug index` reads only _dist/guides/SLUG/index.html, so it printed "no built page". I copied _dist/index.html into a scratch site at _dist/guides/index/index.html and ran the checker on that copy: "index: 0 quotations, 0 found, 0 NEAR MATCH, 0 NOT FOUND; 0 short terms; 9 cited pages, 0 unreadable". The changed sentence has no quotation marks.

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | The three CareScout medians above ($6,219 assisted living, $8,304 nursing home semi-private, $9,216 nursing home private, a month) | Illinois statewide medians, CareScout 2025 survey (the source note just above says this) | CareScout "Cost of Care Survey 2025, Ranked Median Costs by State Data Tables" (298701 03/06/26). "Assisted Living Community", Illinois: $74,628 / $6,219 / $204. "Nursing Home - Semi-Private Room", Illinois: $99,645 / $8,304 / $273. "Nursing Home - Private Room", Illinois: $110,595 / $9,216 / $303. Statewide, 2025. I fetched the PDF on 4 Dec 2026 | same |
| 2 | They "were read again from the survey on 30 November 2026 for the senior care cost calculator" | the calculator page | /guides/senior-care-cost-calculator/ on main: "Every figure on this page was read from the source listed above on 30 November 2026." Its kind-of-care options carry the same three figures ($6,219; $8,304; $9,216), as Illinois statewide medians from the CareScout 2025 survey | same |
| 3 | "each guide shows the day its own figures were read" | every page under Care Guides | All 80 pages under _dist/guides/ on main (except the index) carry "read from the source listed above on <date>" and/or "Last reviewed <date>". The landing page /assisted-living-evanston/ quotes the $6,219 median and shows no read date, but it is not a Care Guide (it is not under /guides/ and is not in the guides index) | same (see note) |
| 4 | Link: /guides/senior-care-cost-calculator/ | the senior care cost calculator | Exists on main ("Senior Care Cost Calculator for Illinois Families") | same |
| 5 | Link: /sourcing/ "How these guides are sourced and checked" | sourcing policy page | Exists on main; its h1 is "How these guides are sourced and checked" | same |
| 6 | "Figures and links last verified October 2026." (unchanged; kept in the new paragraph) | the home page's other figures and links | Not changed by this commit, so not re-verified here. The new sentence correctly limits the 30 November reading to the three CareScout medians | same |

Required corrections: none.

Recommended additions: none from a source. Note, not a defect: /assisted-living-evanston/ shows the $6,219 Illinois median but no read or review date. A later session could add a "read on" line to it, so that a reader who takes it for a guide finds the date there too.

Quotations checked: 0. Claims scope-checked: 6. Scope defects: 0. Corrections required: 0.
Verdict: publish-ready
Reader: agent in cse_014eaiScnpCojct6EnJRuXbJ

## Reader check 9 Dec 2026

Commit 4462f0a on claude/jan-2027-slp-msp-figures (home page, index.html and _dist/index.html, identical changes). quotecheck.py looks for _dist/guides/home/index.html, which does not exist for the home page; I ran it on a scratch copy of _dist/index.html: 0 quotations, 10 cited pages, 0 unreadable. I fetched both HFS notices myself (both HTTP 200 on 9 Dec 2026). The changed text quotes nothing, so the check is figures, scope and links.

- "From 1 January 2027 the amounts rise to $909 single and $652 double (HFS Provider Notice, 7 December 2026)." | HFS Provider Notice prn261207a, issued 12/07/2026, heading "Supportive Living Program Room and Board Amounts for 2027": "effective January 1, 2027, the Room and Board amounts will change based on the 2027 Social Security Income (SSI) increases. The Room and Board amounts for a single occupancy apartment will increase from $874.00 per resident per month to $909.00 per resident per month. The Room and Board amounts for a double occupancy apartment will increase from $625.50 per resident per month to $652.00 per resident per month." | same scope: Illinois Supportive Living Program, room and board paid by the resident, per resident per month, single vs double occupancy apartment, from 1 January 2027; the preceding sentence of the guide sets the SLP, the resident and "a month", and the 2026 starting amounts ($874, $625.50) match the notice's "from" figures. Link resolves to that notice.
- Sources list entry: "Illinois HFS Provider Notice, 7 December 2026 - Supportive Living room and board from 1 January 2027 ... $909 a month for a single-occupancy apartment and $652 for double occupancy, effective 1 January 2027." | same notice and sentences as above | same scope; date, title and figures match the notice.
- Advice a family acts on: the page now gives the right room-and-board charge on either side of 1 January 2027 for an Illinois SLP resident; the 2026 entry's "check for a newer notice" remains true. No recommended additions.

Corrections verified

Reader: agent in cse_014eaiSenuDNLEYpGioZdARu
