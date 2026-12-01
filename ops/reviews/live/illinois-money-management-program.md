# Accuracy audit: illinois-money-management-program (live, main 71be59e)

Audited 2026-12-01 by the ESCG worker (fallback avenue quality, cse_014eaiScuDv1EG1vhDfU1Vce). Sources read today (all HTTP 200): IDoA Money Management page (ilaging.illinois.gov/programs/money-mgmt.html), IDoA IVMMP Agency List PDF (header "IVMMP Agency List – FY27- October 22, 2026", still the linked copy), IDoA "Residents' Rights for People in Long-Term Care Facilities" brochure (ltc-resrights.pdf), IDoA home page (Senior HelpLine number).

quotecheck: 13 quotations, 13 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 2 short terms, 0 not found; 3 cited pages, 0 unreadable.

| Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|
| Program description and services (quotes 1-4, 10) | Illinois, the IVMMP | Money Management page, Program Overview / Services Provided | same |
| Eligibility: CCP participants or a substantiated APS case "in certain areas of the State" (quotes 5-7) | Illinois, served areas only | Eligibility, followed by the list of counties and townships served | same |
| Local Program Sites recruit, train, match, monitor; IDoA administers (quotes 8, 9, 13) | Illinois | Administration | same |
| Volunteers serve as Representative Payees (quote 11) | Illinois, IVMMP volunteers | Services Provided | same |
| The resident-rights brochure says a facility may not become the Social Security representative payee "without your permission" | "a care facility" | Brochure is for residents of long-term care facilities; under "Money Management": "Your facility may not become your money manager nor your Social Security representative payee without your permission." | SCOPE DEFECT (minor: the guide's "a care facility" could be read to include assisted living, which this brochure does not address): C1 |
| PSA 13 roster dated 22 October 2026: Kenneth W. Young Centers (Elk Grove, Schaumburg Townships), Oak Park Township Senior Services (Oak Park, River Forest); none for Evanston Township, none for Chicago or the rest of Cook County | Cook County / Evanston | Agency List PDF, PSA 13; the page's county and township list also names only Elk Grove, Oak Park, River Forest and Schaumburg Townships in Cook County; the Chicago address on page 3 is the IDoA program contact, not a Program Site | same |
| "could not verify" fee, screening standard, complaint process | | page states none of them | same |
| Contact the local Care Coordination Unit via the map tool; Senior HelpLine 1-800-252-8966 (711 TRS) | Illinois | Money Management page, Contact; IDoA home page | same |
| Links: CCP guide, elder-abuse guide | | live on main | same |

Required corrections
- C1. "That is the same role the Illinois Department on Aging's own resident-rights brochure warns a care facility may not take on" becomes "... warns a long-term care facility may not take on". Source (brochure "Residents' Rights for People in Long-Term Care Facilities", Money Management): "Your facility may not become your money manager nor your Social Security representative payee without your permission."

Recommended additions: none.

Quotations checked: 13. Claims scope-checked: 9. Scope defects: 1. Corrections required: 1.
Verdict: holds after one correction (C1, one word of scope; no figure, deadline or eligibility rule is wrong).

## Reader check 2026-12-01

Commit 14b585b on claude/accuracy-20261201, read in a fresh clone; quotecheck 13/13 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 3 cited pages, 0 unreadable. Brochure fetched today at the guide's link (HTTP 200, PDF titled "Residents' Rights for People in Long-Term Care Facilities", modified 17 Mar 2026). Links on the page (CCP, elder-abuse, advance-directive, levels-of-care guides) all exist on main.

- Changed sentence: "That is the same role the Illinois Department on Aging's own resident-rights brochure warns a long-term care facility may not take on "without your permission" - this programme is one way to have that role filled by a trained volunteer from a Program Site the department monitors." Source, brochure page 2 under "Money Management": "Your facility may not become your money manager nor your Social Security representative payee without your permission."; the brochure addresses residents of long-term care facilities (title; page 4: "because you live in a long-term care facility"). "without your permission" is found word for word. Same scope: the guide now names the long-term care facility the brochure is about and no longer implies the rule covers any care setting; the "role" it points back to is the Social Security representative payee quoted from the Money Management page (Services Provided), FOUND. No figure, date or link changed.
Corrections verified
Reader: agent in cse_014eaiSd6ZHoFSF4wtVLQd2v
Corrections applied: claude/accuracy-20261201 14b585b, 2026-12-01, cse_014eaiSd6ZHoFSF4wtVLQd2v
Corrections verified: 2026-12-01, reader agent in cse_014eaiSd6ZHoFSF4wtVLQd2v
