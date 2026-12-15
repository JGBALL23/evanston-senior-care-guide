# Reader C: commits 1ed6f19 + cfb47ac (claude/nssc-caregiver-line-20261215), North Shore Senior Center caregiver line

Independent reader C, 15 Dec 2026. I cloned the branch to /tmp/reader-nssc-C at HEAD cfb47acf. I changed nothing in the repository, committed nothing, pushed nothing, sent nothing and contacted no one. I judged the text as it stands at cfb47ac. Readers A and B reviewed 1ed6f19 before me; I read their files only to know what cfb47ac was answering. Every result below is from my own reading.

## Checker (quotecheck.py, run 15 Dec 2026, full output read)

- evanston-respite-care: 3 quotations, 3 FOUND; 13 cited pages, 0 unreadable.
- evanston-who-to-call: 16 quotations, 16 FOUND; 20 cited pages, 0 unreadable.
- illinois-who-to-call: 8 quotations, 8 FOUND; 1 short term; 14 cited pages, 0 unreadable.
- illinois-family-caregiver-support-program: 12 quotations, 12 FOUND; 3 short terms; 5 cited pages, 0 unreadable.
- There was no NEAR MATCH and no NOT FOUND, and every cited page could be read. The quotations inside the changed sentences are "Maine, New Trier & Northfield Townships" (respite, evanston-who-to-call, illinois-who-to-call) and "All of Suburban Cook County" (respite, evanston-who-to-call). All are FOUND on crc2 under "Region 13 - Suburban Chicago".

## Sources read today

1. https://ilaging.illinois.gov/programs/caregiver/crc2.html (cited; HTTP 200, fetched by me). Under the heading "Region 13 - Suburban Chicago" (Area Served / Resource Center):
   - "All of Suburban Cook County AgeOptions, Inc. 1048 Lake Street Oak Park, IL 60301 708-383-0258"
   - "Evanston & Niles Townships North Shore Senior Center - Niles 7900 N. Milwaukee Avenue, Suite 2-20B Niles, Illinois 60714 847-864-3721"
   - "Maine, New Trier & Northfield Townships North Shore Senior Center 161 Northfield Road Northfield, Illinois 60093 847-784-6000"
   - Region 12, City of Chicago: "Chicago Department of Family and Support Services ... (312) 744-4016"
2. The center's statement. I cannot read the email. The ops record (state.json, 15 Dec 22:00Z) says: "North Shore Senior Center said (20:22Z) that our Caregiver Resource Center line is inaccurate". The guide's question about which part is wrong (proposal ACQ-1125) has no answer on record.
3. nssc.org. This site is not cited. curl gets 403, so I read it through a fetch tool, and its quotations below are as that tool returned them.
   - The home page gives "161 Northfield Road, Northfield, IL 60093" and main phone "(847) 784-6000".
   - /contact/ lists "Niles Senior & Family Services Office ... 7900 Milwaukee Ave. Suite 2-20B Niles, IL 60714 847.864.3721" and "Senior Family Services (Northfield Office): 847.784.6040".
   - /programs/caregiver-support/ says "contact our Caregiver Support line at 847.784.6041 or caregiversupport@nssc.org". Its Respite section gives these eligibility rules: the person is 60 or older, or has dementia or another degenerative condition; lives with, or gets significant care from, a family caregiver; "Must reside in Evanston, or the townships of Maine, New Trier, Niles, or Northfield"; shows caregiver stress; and has had an NSSC care coordination assessment in the past 12 months.
   So 847-784-6000 really is the center's own main line, which supports "to reach the center itself". The center's own site also gives a dedicated caregiver line that the guide does not give (see Recommended additions).

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | respite, short answer: the Department lists NSSC in Niles, 847-864-3721, as the resource center for Evanston and Niles Townships | Evanston and Niles Townships | crc2 "Region 13 - Suburban Chicago": "Evanston & Niles Townships North Shore Senior Center - Niles ... 847-864-3721" | same |
| 2 | respite, short answer: "the center told this guide on 15 December 2026 that the guide's line about it was not accurate, without yet saying which part" | the guide's line, attributed to the center | center's email per ops record: "our Caregiver Resource Center line is inaccurate"; the question of which part is still open | same (attributed statement) |
| 3 | respite, short answer: "The same list gives the center's Northfield office, 847-784-6000, for Maine, New Trier and Northfield Townships, and AgeOptions, 708-383-0258, for all of suburban Cook County." | as stated, per area | crc2 Region 13, Maine/New Trier/Northfield row and All of Suburban Cook County row | same |
| 4 | respite, body: list gives NSSC - Niles, 7900 N. Milwaukee Avenue, Niles, 847-864-3721, for Evanston and Niles Townships | Evanston address | as #1 | same |
| 5 | respite, body: center's statement, "without yet saying which part" | as #2 | as #2 | same |
| 6 | respite, body: "To reach the center itself, call its Northfield office, which the same list gives for "Maine, New Trier & Northfield Townships" as 161 Northfield Road, Northfield, 847-784-6000" | any reader who wants the center; the area the state lists is stated | crc2 Region 13 Maine/New Trier/Northfield row; nssc.org home page: main phone (847) 784-6000 at 161 Northfield Road | same |
| 7 | respite, body: "the list also gives AgeOptions, Oak Park, 708-383-0258, for "All of Suburban Cook County"" | all of suburban Cook (Evanston included) | crc2 Region 13 first row | same |
| 8 | evanston-who-to-call: NSSC - Niles listing for Evanston and Niles Townships | as #1 | as #1 | same |
| 9 | evanston-who-to-call: the center's statement and "To reach the center itself, call its Northfield office ..." with the area; AgeOptions for "All of Suburban Cook County" | as #5-#7 | as #5-#7 | same |
| 10 | illinois-who-to-call: AgeOptions 708-383-0258, all of suburban Cook; NSSC - Niles 847-864-3721, Evanston and Niles Townships; CDFSS 312-744-4016, City of Chicago | per area | crc2 Regions 12 and 13 | same |
| 11 | illinois-who-to-call: center's statement; "To reach the center itself, call its Northfield office, which the same list gives for "Maine, New Trier & Northfield Townships" as 161 Northfield Road, Northfield, 847-784-6000" | as #6 | as #6 | same |
| 12 | illinois-family-caregiver-support-program: Niles office for "Evanston & Niles Townships"; Northfield office for "Maine, New Trier & Northfield Townships"; AgeOptions for "All of Suburban Cook County" | as quoted | crc2 Region 13, same characters and figures | same |
| 13 | illinois-family-caregiver-support-program: center's statement; "to reach the center itself, call its Northfield office, 847-784-6000" (the area is given in the sentence before) | as #6 | as #6 | same |
| 14 | "Last reviewed" / "Every figure on this page was read from the source listed above on [date]": respite 11 Dec, evanston-who-to-call 8 Dec, illinois-who-to-call 7 Dec, illinois-family-caregiver 13 Dec | every figure on the page | These commits newly put 847-784-6000 and 708-383-0258 on respite, 847-784-6000 and 708-383-0258 on evanston-who-to-call, and 847-784-6000 on illinois-who-to-call. Those figures were read from crc2 on 15 Dec, not on the stated date, and no figures_except was added (build-guides.py has that field). illinois-family-caregiver already carried both figures as of its 13 Dec review. | date wrong on 3 pages: corrections 1-3 (not a scope defect; the figures themselves hold today) |
| 15 | Who-to-call printable: row "North Shore Senior Center - Northfield office 847-784-6000", with the note "State list: this office for Maine, New Trier, Northfield; for Evanston, Niles office 847-864-3721 (center says our line was not accurate); AgeOptions 708-383-0258." Footer: "Sources (checked 8 December 2026)". The PDF is 1 page. | Evanston caregiver | crc2 Region 13 rows, as #1, #3. The note gives the area. The footer date does not cover this row, which was read 15 Dec. | scope same; footer date: part of correction 2 |
| 16 | pay-plan-data.js start line: "For Evanston and Niles Townships the state lists North Shore Senior Center's Niles office, 847-864-3721; the center told this guide ... not accurate, so you can also reach the center at its Northfield office, 847-784-6000, or AgeOptions, 708-383-0258, which the state lists for all of suburban Cook County; elsewhere, the Senior HelpLine." (outside the four pages) | Evanston and Niles caregiver | crc2 rows; nssc.org main line 847-784-6000 | same. It presents 847-784-6000 as a way to reach the center, not as the state's Evanston listing. Unlike the pages, it does not name the Northfield office's listed area, although cfb47ac's message says every mention does. Not a defect. |
| 17 | Links in the changed lines: /guides/evanston-respite-care/, /guides/illinois-family-caregiver-support-program/, tel:+18477846000, tel:+17083830258, tel:+13127444016 | n/a | All four guide pages exist on origin/main. Each tel link matches its printed number. 847-864-3721 no longer has a tel link. The sitemap is unchanged against the base 270e32a. | same |

## Required corrections

1. evanston-respite-care: the footer says "Every figure on this page was read from the source listed above on 11 December 2026", but 847-784-6000 and 708-383-0258 were added on 15 December from crc2. Add a figures_except, for example: "the Caregiver Resource Center listings for the Northfield office and AgeOptions, read from the Department on Aging's Resource Centers list on 15 December 2026". Source: crc2.html, "Region 13 - Suburban Chicago": "Maine, New Trier & Northfield Townships North Shore Senior Center 161 Northfield Road Northfield, Illinois 60093 847-784-6000" and "All of Suburban Cook County AgeOptions, Inc. 1048 Lake Street Oak Park, IL 60301 708-383-0258" (both still there today).
2. evanston-who-to-call: same as correction 1, for the page's "... on 8 December 2026", covering 847-784-6000 and 708-383-0258. Also give the date on the printable row or in its footer ("Sources (checked 8 December 2026)"), for example "Caregiver row: 15 Dec 2026". Keep the PDF to one page. Source: as in 1.
3. illinois-who-to-call: same as correction 1, for "... on 7 December 2026", covering 847-784-6000. Source: as in 1 (the Maine, New Trier & Northfield row).

No quotation needs a wording change, and there is no scope defect. Every mention of 847-784-6000 on the four pages now gives the area the state lists it for, or calls it the way to reach the center itself, which nssc.org confirms is its main line. The center's statement is reported as being about the guide's own line, with which part still unknown.

## Recommended additions (not defects; apply as Improve, verified by a later session)

- evanston-respite-care (body), evanston-who-to-call, and the pay-plan line. An Evanston family caregiver wants caregiver help or respite, and the center's own caregiver page gives a direct line for exactly that. Source: https://www.nssc.org/programs/caregiver-support/ (not yet cited, a new source host): "contact our Caregiver Support line at 847.784.6041 or caregiversupport@nssc.org". Under "Respite", the eligibility list includes "Must reside in Evanston, or the townships of Maine, New Trier, Niles, or Northfield". The scope is the center's own caregiver programs, open to Evanston residents, and the respite program has the other conditions listed above (60+ or dementia, caregiver stress, an NSSC care coordination assessment in the past 12 months). A later session should re-read the page in full, cite it, and quote it exactly. If the center answers the guide's open question first, follow its answer.

Quotations checked: 39. Claims scope-checked: 17. Scope defects: 0. Corrections required: 3.
Verdict: publish-ready after corrections

Reader: agent in cse_014eaiSbznzf6X2VNtq1UvAW
Corrections applied: claude/nssc-caregiver-line-20261215 d2185d8, 2026-12-15, cse_014eaiSbznzf6X2VNtq1UvAW (reviewed dates 2026-12-15 on the three pages instead of figures_except, which check-guides.js allows only on six named guides; printable source line dated; pay-plan area named)
