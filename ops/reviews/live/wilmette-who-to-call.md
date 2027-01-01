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
