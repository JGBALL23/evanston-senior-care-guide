# Live accuracy packet: northbrook-who-to-call

## Accuracy audit 1 Jan 2027 (ESCG worker cse_014eaiSd46Tfbp3hryjskCGK, main fe3dc7e)
Trigger: quotecheck --all on main, 1 Jan 2027: the Escorted Transportation Service quotations NOT FOUND on https://www.nssc.org/programs/support-and-resources/ (page read, not unreadable).
Source as it reads 1 Jan 2027 (WebFetch and curl, heading "Escorted Transportation Services"): "The Escorted Transportation Service (ETS) is a volunteer-based program that provides independent adults age 60+ and individuals with disabilities age 18–59 with occasional rides to medical and dental appointments. Clients must be able to get in and out of a car without assistance." ... "At least 10 days advance notice is required."

| Guide's claim | Guide's scope | Source's scope | Result |
|---|---|---|---|
| ETS notice: at least 7 days | ETS riders, Northfield and New Trier townships | ETS, same townships: "At least 10 days advance notice is required." | STALE FIGURE: corrected to 10 days |
| Eligibility quoted as "independent older adults age 60+" | ETS | "independent adults age 60+" | NOT FOUND: corrected to the source's words |
| (missing) rider must get in and out of a car unaided | ETS | "Clients must be able to get in and out of a car without assistance." | Recommended addition: applied |

Corrections applied: claude/accuracy-20270101 944c8ff, 1 Jan 2027, cse_014eaiSd46Tfbp3hryjskCGK. Quotation checker after the correction: every quotation FOUND, 0 unreadable.
Quotations checked: 3. Claims scope-checked: 3. Scope defects: 0. Corrections required: 2.

## Reader check 2027-01-01
Independent reader, branch claude/accuracy-20270101 at 944c8ff, cloned to /tmp/reader-northbrook-who-to-call. quotecheck: 23 quotations, 23 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 14 cited pages, 0 unreadable. NSSC page text checked directly from the checker's fetch of 1 Jan 2027 12:19 (a plain curl of mine got a Cloudflare block page). The en dash in "18–59" is in the source, and the guide's &ndash; matches it. build-guides.py and _dist hold the same wording. The commit changed no links; the paragraph's tel links (847-242-6257, 847-784-6053) match the source.
- "Escorted Transportation Service gives “independent adults age 60+ and individuals with disabilities age 18–59” occasional rides to medical and dental appointments": source, under "Escorted Transportation Services": "The Escorted Transportation Service (ETS) is a volunteer-based program that provides independent adults age 60+ and individuals with disabilities age 18–59 with occasional rides to medical and dental appointments." Same scope (ETS riders; the residence limit is in the same paragraph: "ETS is open to residents of Northfield and New Trier townships").
- "The center says ... that “Clients must be able to get in and out of a car without assistance”, that drivers cannot take wheelchairs": source, same heading: "Clients must be able to get in and out of a car without assistance." ... "Please note that ETS drivers cannot accommodate wheelchairs." Same scope (every ETS rider).
- "... and that “At least 10 days advance notice is required.”": source, same heading: "ETS is not an urgent or emergency service and is intended for the occasional appointment; multiple requests per week by an individual cannot be accommodated. At least 10 days advance notice is required." Same scope (every ETS ride request). The figure matches the source as it reads today.
Corrections verified

Reader: agent in cse_014eaiSd46Tfbp3hryjskCGK

Corrections applied (round 2, after the Winnetka reader check found the footer date unchanged; the same gap stood on all four pages): claude/accuracy-20270101 31ea14e, 1 Jan 2027, cse_014eaiSd46Tfbp3hryjskCGK: figures_except now dates North Shore Senior Center's ride service to 1 January 2027; recommended additions applied where the page lacked them (Northfield and Winnetka: 'multiple requests per week by an individual cannot be accommodated'; Winnetka: the age rule).

## Reader check 2027-01-01
Independent reader, branch claude/accuracy-20270101 at 31ea14e (head 81c3e47), cloned to /tmp/reader-northbrook-who-to-call; checks of commit 31ea14e only. quotecheck: 23 quotations, 23 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 14 cited pages, 0 unreadable. A rebuild of a copy with build-guides.py reproduces the committed _dist page byte for byte; check-guides.js: 14740 passed, 0 failed (its figures_except guard accepts this page). The commit changed no link; /sourcing/ exists on main.
- "Every figure on this page was read from the source listed above on 20 December 2026, except North Shore Senior Center’s ride service (its notice period, who may ride and the car rule), read on 1 January 2027.": source https://www.nssc.org/programs/support-and-resources/, under "Escorted Transportation Services", as the checker fetched it today: "provides independent adults age 60+ and individuals with disabilities age 18–59 with occasional rides to medical and dental appointments. Clients must be able to get in and out of a car without assistance." ... "At least 10 days advance notice is required." Same scope: the three items the footer names are exactly the three ETS claims corrected from the 1 Jan 2027 reading (10 days, the age wording, the car rule; audit above); the page's other ETS details (Monday to Friday, 9 a.m. to 3:30 p.m., no fee, Northfield and New Trier residents, no wheelchairs, boundaries) were not changed and still match the source today, so the 20 December date for them is still true. The sentence dates figures only and gives no advice, payer, setting or deadline, so there is nothing else whose scope could be wrong.
Corrections verified

Reader: agent in cse_014eaiSd46Tfbp3hryjskCGK
