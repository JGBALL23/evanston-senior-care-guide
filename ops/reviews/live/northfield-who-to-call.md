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
