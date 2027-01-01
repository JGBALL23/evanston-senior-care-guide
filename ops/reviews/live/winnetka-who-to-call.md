# winnetka-who-to-call: reader check of commit 5fdd4286 (branch claude/town-service-lines-20261224)

Read in /tmp/reader-winnetka-who-to-call on 24 Dec 2026. quotecheck: 34 quotations, 34 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 13 cited pages, 0 unreadable. I also fetched https://www.wnpld.org/home-delivery myself (HTTP 200, read 24 Dec 2026).

## Reader check 2026-12-24

| Guide's claim (changed text) | Guide's scope | Source's scope, with heading | Result |
|---|---|---|---|
| "Home delivery of library materials is available to all Winnetka-Northfield Public Library District cardholders in good standing, with priority given to individuals who are unable to visit the library for any reason." | District cardholders in good standing, priority to those who cannot visit | Same words, under "Home Delivery"; FAQ "Who is eligible?" says the same | same; FOUND |
| "Items are delivered weekly depending on staff availability." | Everyone using the service | FAQ "How often are items delivered/picked up?" | same; FOUND |
| "To sign up, fill in the form on the library's Home Delivery page" | Anyone signing up | "Home Delivery": "To get started, please complete the form below. After submission, library staff will contact you by phone or email with next steps." | same |
| "for questions it gives 847-386-5273" (tel:+18473865273) | General questions | "Home Delivery": "For more information, please contact Community Engagement Librarian Pim at (847) 386-5273." | same; the number and the tel link match |
| Sources list: "Winnetka-Northfield Public Library District — Home Delivery", https://www.wnpld.org/home-delivery | n/a | The page loads (200) and is the library district's own page about its own service | same |
| Methodology page: "the Winnetka-Northfield Public Library District for its own home delivery" | Own service only | The guide cites it only for its own service | same |
| Footer, not reworded but now applies to the new source: "Every figure on this page was read from the source listed above on 22 December 2026." | All sources, including the new one | The commit says the library page was read 24 Dec 2026 | WRONG DATE: the footer is built from the guide's "reviewed": "2026-12-22" field, and that field was not updated |

### Required correction
1. The footer date. The new paragraph was read from wnpld.org on 24 December 2026, but the footer says every figure was read on 22 December 2026. Fix: set the guide's "reviewed" date in build-guides.py to 2026-12-24 (and recheck the other 12 sources that day), or make the footer name both dates. Source behind it: the commit message, "quoting the Winnetka-Northfield Public Library District's Home Delivery page read 24 Dec 2026".

### Recommended additions (Improve; not defects)
- The form asks for a "Library Card Number", and the applicant agrees: "I give permission for WNPLD staff to use my library card to check out materials for me." This applies to everyone who signs up. The guide could say the parent needs a district library card first.
- "After submission, library staff will contact you by phone or email with next steps." This applies to everyone who signs up.
- "Please note that Library of Things items are not eligible for home delivery." This applies to all home delivery.
- The page states no cost, and the guide states none. That is consistent.

Quotations checked: 2. Claims scope-checked: 7. Scope defects: 0. Corrections required: 1.
Verdict: publish-ready after corrections (the footer read date does not cover the new 24 Dec source).
Reopened: the footer says every figure was read on 22 December 2026, but the new library home delivery paragraph was read 24 December 2026 (the guide's "reviewed" date was not updated). The changed sentences themselves are word-perfect and in scope.

Reader: agent in cse_014eaiScE4hrUeb8wF9prcnf
Corrections applied: claude/town-service-lines-20261224 d86afd8, 2026-12-24, cse_014eaiScE4hrUeb8wF9prcnf

## Reader check 2026-12-24

Check of commit d86afd8 (branch claude/town-service-lines-20261224), read in /tmp/reader-winnetka-who-to-call. quotecheck: 35 quotations, 35 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 13 cited pages, 0 unreadable. I fetched https://www.wnpld.org/home-delivery myself (HTTP 200, 24 Dec 2026). The changed sentences add no link; the page's tel:+18473865273 link and the wnpld.org source link are unchanged and match the source.

- "To sign up, fill in the form on the library's Home Delivery page, which asks for the cardholder's library card number" -- source, under "Home Delivery": "To get started, please complete the form below." followed by the form fields "Name ... Library Card Number ..." and "By applying for this service: I give permission for WNPLD staff to use my library card to check out materials for me." Same scope (everyone who signs up; the card is the applicant's own, as the guide says).
- "the library says: "After submission, library staff will contact you by phone or email with next steps."" -- source, under "Home Delivery": "After submission, library staff will contact you by phone or email with next steps." FOUND word for word; same scope (everyone who submits the form).
- "For questions it gives 847-386-5273." (reworded lead-in only) -- source, under "Home Delivery": "For more information, please contact Community Engagement Librarian Pim at (847) 386-5273." Same scope; number and tel link match.
- Footer: "Every figure on this page was read from the source listed above on 22 December 2026, except the Winnetka-Northfield Public Library District's home delivery details and number, read from its own page on 24 December 2026." -- the library paragraph was read from wnpld.org on 24 Dec 2026 (and I read it again today, unchanged); the other sources keep the 22 Dec date. Same scope; this closes the required correction from the earlier check. The footer in _dist matches the new "figures_except" field in build-guides.py.
- Recommended additions from the earlier check: the card number and the staff contact are now in; "Library of Things items are not eligible for home delivery" (applies to all home delivery) remains optional and not added -- not a defect.

Quotations checked: 1 new (35 on page). Claims scope-checked: 4. Scope defects: 0. Corrections required: 0.
Corrections verified

Reader: agent in cse_014eaiScE4hrUeb8wF9prcnf

## Reader check 2026-12-28

Check of commit da2ae5c00ad7 (branch claude/winnetka-social-worker-20261228, ACQ-1974), read in /tmp/reader-winnetka-who-to-call. quotecheck: 35 quotations, 35 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 13 cited pages, 0 unreadable. The commit changes one sentence, adds no quotation and no link (diff against origin/main: that sentence in build-guides.py and _dist only, plus a code comment); _dist matches build-guides.py. The source behind the sentence is an email, not a web page: I read it read-only in the guide's mailbox (thread "RE: Medication drop-box and sharps: one line to check", 28 Dec 2026 16:07Z, from the Winnetka Police Department's social services staff, answering the 24 Dec question "can the adult child of a Winnetka resident who lives elsewhere call the social worker on the parent's behalf?"). Nothing sent, nothing changed in the mailbox.

- "The department's social services staff confirmed to this guide on 28 December 2026 that anyone with a concern about a Winnetka resident can contact the social worker, including a son or daughter who lives elsewhere and is worried about a parent in Winnetka." -- source, the department's reply of 28 Dec 2026: "The information you indicated below is correct. Also, anyone can contact the social worker if they have a concern about a Winnetka resident (or elderly parent, as you inquired) that they would like us to follow up with." Same scope: person (anyone, the adult child elsewhere being the case asked about), place (the concern is about a Winnetka resident; the guide says "a parent in Winnetka"), service (the police social worker), date (28 Dec 2026, stated in the sentence). No quotation marks, so the paraphrase is held to meaning, which matches; no person is named on the page. The office is described accurately as the department's social services staff (the reply is signed from the Winnetka Police Department's social services). Cost and number unchanged: the following "Call 847-716-3440" and the earlier "Services are provided without charge." remain FOUND on https://www.villageofwinnetka.org/FAQ.aspx under "Does the Village provide social services?" today.
- The same reply also confirms the page's two Village lines (the social worker FAQ sentence with 847-716-3440, and the special-needs registry through Records, 847-501-6034): "The information you indicated below is correct." Consistent with the page; no change needed.
- Footer ("Every figure on this page was read ... on 22 December 2026, except ... 24 December 2026"): the new sentence carries no figure and dates itself, so the footer stays accurate.

Quotations checked: 0 new (35 on page, all FOUND). Claims scope-checked: 3. Scope defects: 0. Corrections required: 0.
Reader: independent reader agent, cse_014eaiSaZRjshyKXdEvaoXAg

Corrections verified
Reader: agent in cse_014eaiSaZRjshyKXdEvaoXAg

## Accuracy audit 1 Jan 2027 (ESCG worker cse_014eaiSd46Tfbp3hryjskCGK, main fe3dc7e)
Trigger: quotecheck --all on main, 1 Jan 2027: the Escorted Transportation Service quotations NOT FOUND on https://www.nssc.org/programs/support-and-resources/ (page read, not unreadable).
Source as it reads 1 Jan 2027 (WebFetch and curl, heading "Escorted Transportation Services"): "The Escorted Transportation Service (ETS) is a volunteer-based program that provides independent adults age 60+ and individuals with disabilities age 18–59 with occasional rides to medical and dental appointments. Clients must be able to get in and out of a car without assistance." ... "At least 10 days advance notice is required."

| Guide's claim | Guide's scope | Source's scope | Result |
|---|---|---|---|
| ETS notice: at least 7 days | ETS riders, Northfield and New Trier townships | ETS, same townships: "At least 10 days advance notice is required." | STALE FIGURE: corrected to 10 days |
| Eligibility quoted as "independent older adults age 60+" | ETS | "independent adults age 60+" | NOT FOUND: corrected to the source's words |
| (missing) rider must get in and out of a car unaided | ETS | "Clients must be able to get in and out of a car without assistance." | Recommended addition: applied |

Corrections applied: claude/accuracy-20270101 bad0474, 1 Jan 2027, cse_014eaiSd46Tfbp3hryjskCGK. Quotation checker after the correction: every quotation FOUND, 0 unreadable.
Quotations checked: 3. Claims scope-checked: 3. Scope defects: 0. Corrections required: 2.

## Reader check 2027-01-01

Check of commit bad0474 (branch claude/accuracy-20270101), read in /tmp/reader-winnetka-who-to-call. quotecheck: 36 quotations, 36 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 13 cited pages, 0 unreadable. I fetched https://www.nssc.org/programs/support-and-resources/ myself (curl, HTTP 200, 1 Jan 2027); the text below is as it reads today. The commit changes one paragraph ("Rides to the doctor or dentist"), adds no link; its two tel links (847-242-6257 register, 847-784-6053 ride requests) are unchanged from main and match the source ("Call 847.242.6257 to register ... ETS Ride Request Line at 847.784.6053"). _dist matches build-guides.py.

- "...and "At least 10 days advance notice is required."" -- source, under "Escorted Transportation Services": "ETS is not an urgent or emergency service and is intended for the occasional appointment; multiple requests per week by an individual cannot be accommodated. At least 10 days advance notice is required." FOUND word for word; same scope (every ETS ride, Northfield and New Trier township residents; the guide places it in the ETS paragraph after the township rule). Figure correct today (10 days).
- "It also says "Clients must be able to get in and out of a car without assistance."" -- source, same heading: "The Escorted Transportation Service (ETS) is a volunteer-based program that provides independent adults age 60+ and individuals with disabilities age 18–59 with occasional rides to medical and dental appointments. Clients must be able to get in and out of a car without assistance." FOUND word for word; same scope (all ETS clients; "It" is the center's ETS description, as the sentence before says).
- Footer and header, not reworded but now covering the changed figure: "Last reviewed 22 December 2026." and "Every figure on this page was read from the source listed above on 22 December 2026, except the Winnetka-Northfield Public Library District's home delivery details and number, read from its own page on 24 December 2026." -- the "10 days" figure was read from nssc.org on 1 January 2027 (commit message: "Source read 1 Jan 2027"), and the page said 7 days when the 22 Dec figures were read. WRONG DATE: the footer says the figure was read on 22 December 2026. Fix: add the ETS notice and car rule to "figures_except" in build-guides.py ("... and North Shore Senior Center's Escorted Transportation Service notice period and rider rule, read from its page on 1 January 2027"), or re-read all 13 sources and set "reviewed" to 2027-01-01. (Same defect as the 24 Dec reader check, closed then by "figures_except".)
- Recommended additions (Improve; not defects), all under "Escorted Transportation Services", scope every ETS rider: the service is for "independent adults age 60+ and individuals with disabilities age 18–59" (the guide gives no age rule); "multiple requests per week by an individual cannot be accommodated"; "ETS is not an urgent or emergency service".

Quotations checked: 2 changed (36 on page, all FOUND). Claims scope-checked: 4. Scope defects: 0. Corrections required: 1.
Reader: independent reader agent, cse_014eaiSd46Tfbp3hryjskCGK

Reopened: the footer says every figure was read on 22 December 2026 (library excepted), but the new "10 days" ETS notice figure was read from nssc.org on 1 January 2027; "figures_except" (or "reviewed") in build-guides.py was not updated. The changed sentences themselves are word-perfect and in scope.

Reader: agent in cse_014eaiSd46Tfbp3hryjskCGK

Corrections applied (round 2, after the Winnetka reader check found the footer date unchanged; the same gap stood on all four pages): claude/accuracy-20270101 81c3e47, 1 Jan 2027, cse_014eaiSd46Tfbp3hryjskCGK: figures_except now dates North Shore Senior Center's ride service to 1 January 2027; recommended additions applied where the page lacked them (Northfield and Winnetka: 'multiple requests per week by an individual cannot be accommodated'; Winnetka: the age rule).

## Reader check 2027-01-01

Check of commit 81c3e47 (branch claude/accuracy-20270101), read in /tmp/reader-winnetka-who-to-call. quotecheck: 37 quotations, 37 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 13 cited pages, 0 unreadable (whole output read). I fetched https://www.nssc.org/programs/support-and-resources/ myself (curl, HTTP 200, 1 Jan 2027); the ETS text below is as it reads today. The commit changes two sentences and the footer on this page; it adds no link (the paragraph's tel links 847-242-6257 and 847-784-6053 and the nssc.org source link are unchanged from main and match the source). Rebuilding from build-guides.py reproduces _dist with no change.

- "North Shore Senior Center runs an Escorted Transportation Service for "independent adults age 60+ and individuals with disabilities age 18–59"." -- source, under "Escorted Transportation Services": "The Escorted Transportation Service (ETS) is a volunteer-based program that provides independent adults age 60+ and individuals with disabilities age 18–59 with occasional rides to medical and dental appointments." FOUND; characters match (the source and the guide both use an en dash, U+2013, in "18–59"). Same scope: every ETS rider; the guide's next sentence keeps the township limit (Northfield and New Trier, Winnetka in New Trier).
- "The center says "ETS drivers cannot accommodate wheelchairs" and that the service "is intended for the occasional appointment; multiple requests per week by an individual cannot be accommodated"." -- source, same heading: "Please note that ETS drivers cannot accommodate wheelchairs. ETS is not an urgent or emergency service and is intended for the occasional appointment; multiple requests per week by an individual cannot be accommodated." FOUND word for word; same scope (every ETS rider).
- Footer: "Every figure on this page was read from the source listed above on 22 December 2026, except the Winnetka-Northfield Public Library District's home delivery details and number, read from its own page on 24 December 2026, and North Shore Senior Center's ride service (its notice period, who may ride and the car rule), read on 1 January 2027." -- the "10 days" notice, the age rule and the car rule are on nssc.org today as quoted ("At least 10 days advance notice is required."; "Clients must be able to get in and out of a car without assistance."); the ETS items still dated 22 Dec (no fees, 9 a.m.-3:30 p.m., townships, both phone numbers, wheelchairs, excluded hospitals) read the same today. The footer now covers the figures changed on 1 Jan; same scope. This closes the earlier reopening. _dist matches the new "figures_except" field.
- Recommended addition still open (Improve; not a defect): under "Escorted Transportation Services", "ETS is not an urgent or emergency service" (scope: every ETS rider).

Quotations checked: 2 changed (37 on page, all FOUND). Claims scope-checked: 3. Scope defects: 0. Corrections required: 0.
Reader: independent reader agent, cse_014eaiSd46Tfbp3hryjskCGK

Corrections verified

Reader: agent in cse_014eaiSd46Tfbp3hryjskCGK
