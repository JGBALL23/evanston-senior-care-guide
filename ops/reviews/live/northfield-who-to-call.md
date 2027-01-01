# Live accuracy packet: northfield-who-to-call

## Accuracy audit 1 Jan 2027 (ESCG worker cse_014eaiSd46Tfbp3hryjskCGK, main fe3dc7e)
Trigger: quotecheck --all on main, 1 Jan 2027: the Escorted Transportation Service quotations NOT FOUND on https://www.nssc.org/programs/support-and-resources/ (page read, not unreadable).
Source as it reads 1 Jan 2027 (WebFetch and curl, heading "Escorted Transportation Services"): "The Escorted Transportation Service (ETS) is a volunteer-based program that provides independent adults age 60+ and individuals with disabilities age 18–59 with occasional rides to medical and dental appointments. Clients must be able to get in and out of a car without assistance." ... "At least 10 days advance notice is required."

| Guide's claim | Guide's scope | Source's scope | Result |
|---|---|---|---|
| ETS notice: at least 7 days | ETS riders, Northfield and New Trier townships | ETS, same townships: "At least 10 days advance notice is required." | STALE FIGURE: corrected to 10 days |
| Eligibility quoted as "independent older adults age 60+" | ETS | "independent adults age 60+" | NOT FOUND: corrected to the source's words |
| (missing) rider must get in and out of a car unaided | ETS | "Clients must be able to get in and out of a car without assistance." | Recommended addition: applied |

Corrections applied: claude/accuracy-20270101 242b488, 1 Jan 2027, cse_014eaiSd46Tfbp3hryjskCGK. Quotation checker after the correction: every quotation FOUND, 0 unreadable.
Quotations checked: 3. Claims scope-checked: 3. Scope defects: 0. Corrections required: 2.

## Reader check 2027-01-01
- "North Shore Senior Center runs an Escorted Transportation Service for "independent adults age 60+ and individuals with disabilities age 18–59"." / Source, heading "Escorted Transportation Services": "The Escorted Transportation Service (ETS) is a volunteer-based program that provides independent adults age 60+ and individuals with disabilities age 18–59 with occasional rides to medical and dental appointments." (en dash matches the page, read by curl 1 Jan 2027) / same scope: ETS riders.
- "The service is for "appointments scheduled between 9 a.m. and 3:30 p.m.", Monday through Friday, and "At least 10 days advance notice is required."" / Source, heading "Escorted Transportation Services": "The service is available Monday through Friday for appointments scheduled between 9 a.m. and 3:30 p.m." ... "At least 10 days advance notice is required." / same scope: ETS rides, Northfield and New Trier township residents; 10 days is the figure on the page today.
- "It also says "Clients must be able to get in and out of a car without assistance."" / Source, heading "Escorted Transportation Services": "Clients must be able to get in and out of a car without assistance." / same scope: the ETS rider (the parent), stated as ETS's own condition.
Quotecheck on the branch: 38/38 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 15 cited pages, 0 unreadable. No "7 days" or "older adults age 60+" left on the page; the only links in the changed paragraph (tel:+18472426257, tel:+18477846053) are unchanged from main and match the source's 847.242.6257 and 847.784.6053.
Corrections verified

Reader: agent in cse_014eaiSd46Tfbp3hryjskCGK

Corrections applied (round 2, after the Winnetka reader check found the footer date unchanged; the same gap stood on all four pages): claude/accuracy-20270101 8a30bc0, 1 Jan 2027, cse_014eaiSd46Tfbp3hryjskCGK: figures_except now dates North Shore Senior Center's ride service to 1 January 2027; recommended additions applied where the page lacked them (Northfield and Winnetka: 'multiple requests per week by an individual cannot be accommodated'; Winnetka: the age rule).

## Reader check 2027-01-01
(Second reader check, commit 8a30bc0 on claude/accuracy-20270101; independent reader, repository read in /tmp/reader-northfield-who-to-call, nothing changed.)
- "The center says "ETS drivers cannot accommodate wheelchairs" and that the service "is intended for the occasional appointment; multiple requests per week by an individual cannot be accommodated"." / Source https://www.nssc.org/programs/support-and-resources/, heading "Escorted Transportation Services": "Please note that ETS drivers cannot accommodate wheelchairs. ETS is not an urgent or emergency service and is intended for the occasional appointment; multiple requests per week by an individual cannot be accommodated." (quotecheck #31 and #32 FOUND; page read by curl 1 Jan 2027, same words) / same scope: ETS riders (the parent), Northfield and New Trier township residents; stated as the center's own rule for its ride service.
- "Every figure on this page was read from the source listed above on 25 December 2026, except North Shore Senior Center's ride service (its notice period, who may ride and the car rule), read on 1 January 2027." / Same page and heading: "At least 10 days advance notice is required."; "provides independent adults age 60+ and individuals with disabilities age 18–59"; "Clients must be able to get in and out of a car without assistance." (all three on the page as read 1 Jan 2027) / same scope: the footer dates exactly the three ride-service items changed on 1 Jan 2027 (242b488) and claims nothing beyond them; the other ETS facts (9 a.m.–3:30 p.m., no fees, townships, phone lines, boundaries, hospitals) also still read as the page says today.
Quotecheck on the branch: 38/38 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 15 cited pages, 0 unreadable. Links: the page's href set is identical to main (16 web links, 5 tel: links); the commit changed no link. build-guides.py and _dist agree for both changed sentences.
Recommended addition (not a defect, no bar to publish-ready): the same source sentence begins "ETS is not an urgent or emergency service" (heading "Escorted Transportation Services", scope: ETS riders); a family arranging a ride at short notice would act on it, so the guide could quote it in the same sentence as "is intended for the occasional appointment".
Corrections verified

Reader: agent in cse_014eaiSd46Tfbp3hryjskCGK
