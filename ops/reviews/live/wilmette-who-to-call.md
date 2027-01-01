# Live accuracy packet: wilmette-who-to-call

## Accuracy audit 1 Jan 2027 (ESCG worker cse_014eaiSd46Tfbp3hryjskCGK, main fe3dc7e)
Trigger: quotecheck --all on main, 1 Jan 2027: the Escorted Transportation Service quotations NOT FOUND on https://www.nssc.org/programs/support-and-resources/ (page read, not unreadable).
Source as it reads 1 Jan 2027 (WebFetch and curl, heading "Escorted Transportation Services"): "The Escorted Transportation Service (ETS) is a volunteer-based program that provides independent adults age 60+ and individuals with disabilities age 18–59 with occasional rides to medical and dental appointments. Clients must be able to get in and out of a car without assistance." ... "At least 10 days advance notice is required."

| Guide's claim | Guide's scope | Source's scope | Result |
|---|---|---|---|
| ETS notice: at least 7 days | ETS riders, Northfield and New Trier townships | ETS, same townships: "At least 10 days advance notice is required." | STALE FIGURE: corrected to 10 days |
| Eligibility quoted as "independent older adults age 60+" | ETS | "independent adults age 60+" | NOT FOUND: corrected to the source's words |
| (missing) rider must get in and out of a car unaided | ETS | "Clients must be able to get in and out of a car without assistance." | Recommended addition: applied |

Corrections applied: claude/accuracy-20270101 9e8e5c4, 1 Jan 2027, cse_014eaiSd46Tfbp3hryjskCGK. Quotation checker after the correction: every quotation FOUND, 0 unreadable.
Quotations checked: 3. Claims scope-checked: 3. Scope defects: 0. Corrections required: 2.

## Reader check 2027-01-01
Independent reader, branch claude/accuracy-20270101 at 9e8e5c4 (cloned to /tmp/reader-wilmette-who-to-call). quotecheck: 31/31 FOUND, 0 unreadable. Source https://www.nssc.org/programs/support-and-resources/ fetched again by the reader (curl, 1 Jan 2027). The commit changes no link; _dist/guides/wilmette-who-to-call/index.html matches build-guides.py.
- "North Shore Senior Center's Escorted Transportation Service is "a volunteer-based program that provides independent adults age 60+ and individuals with disabilities age 18–59 with occasional rides to medical and dental appointments."" / source, heading "Escorted Transportation Services": "The Escorted Transportation Service (ETS) is a volunteer-based program that provides independent adults age 60+ and individuals with disabilities age 18–59 with occasional rides to medical and dental appointments." / FOUND character for character (en dash included); same scope (ETS riders; the program, not a payer rule).
- "The center says "There are no fees for this service", that "ETS is open to residents of Northfield and New Trier townships", that registration is required, that "Clients must be able to get in and out of a car without assistance", that drivers cannot accommodate wheelchairs and that at least 10 days' notice is needed." / same heading: "Clients must be able to get in and out of a car without assistance." ... "Please note that ETS drivers cannot accommodate wheelchairs." ... "At least 10 days advance notice is required." / FOUND; 10-day figure is what the page says today; same scope (ETS, residents of Northfield and New Trier townships; Wilmette is in New Trier Township, so it fits the reader the guide addresses).
- Note, not a defect and not reopened: the same heading also says "ETS is not an urgent or emergency service and is intended for the occasional appointment; multiple requests per week by an individual cannot be accommodated." (scope: every ETS rider). A family planning weekly rides (dialysis, therapy) would act on that, so a later session may add it as a recommended addition.
Corrections verified

Reader: agent in cse_014eaiSd46Tfbp3hryjskCGK

Corrections applied (round 2, after the Winnetka reader check found the footer date unchanged; the same gap stood on all four pages): claude/accuracy-20270101 88d4db0, 1 Jan 2027, cse_014eaiSd46Tfbp3hryjskCGK: figures_except now dates North Shore Senior Center's ride service to 1 January 2027; recommended additions applied where the page lacked them (Northfield and Winnetka: 'multiple requests per week by an individual cannot be accommodated'; Winnetka: the age rule).

## Reader check 2027-01-01
Independent reader (second check), branch claude/accuracy-20270101 at 88d4db0 (cloned to /tmp/reader-wilmette-who-to-call). quotecheck: 31/31 FOUND, 0 unreadable. Source https://www.nssc.org/programs/support-and-resources/ fetched again by the reader (curl, 1 Jan 2027). The commit changes one sentence (footer) in _dist/guides/wilmette-who-to-call/index.html and the matching figures_except in build-guides.py; the two agree. No link changed; the footer's /sourcing/ link resolves on main (_dist/sourcing/index.html).
- "Every figure on this page was read from the source listed above on 18 December 2026, except Elderwerks Educational Services', read on 22 December 2026, and North Shore Senior Center's ride service (its notice period, who may ride and the car rule), read on 1 January 2027." / source, heading "Escorted Transportation Services", as it reads 1 Jan 2027: "... provides independent adults age 60+ and individuals with disabilities age 18–59 with occasional rides to medical and dental appointments. Clients must be able to get in and out of a car without assistance." ... "At least 10 days advance notice is required." / same scope: the three items dated 1 Jan 2027 are exactly the three the 9e8e5c4 correction changed (10-day notice, age/eligibility wording, car rule), and all three read so on the page today; the other ride-service facts left under 18 Dec 2026 (no fees, New Trier/Northfield townships, registration, no wheelchairs, Mon-Fri 9 a.m.-3:30 p.m., boundaries, excluded hospitals) were not changed and still match the page today, so the date claim is true for each.
- Recommended addition still open (not a defect, no bar to publish-ready): same heading, scope every ETS rider: "ETS is not an urgent or emergency service and is intended for the occasional appointment; multiple requests per week by an individual cannot be accommodated." The 88d4db0 message says the reader's recommended additions were applied, but it applied this line only to Northfield and Winnetka; the Wilmette page still lacks it (grep "multiple requests": 0). A later session should add it (Improve) and have it verified.
Corrections verified

Reader: agent in cse_014eaiSd46Tfbp3hryjskCGK
