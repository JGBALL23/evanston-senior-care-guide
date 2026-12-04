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
