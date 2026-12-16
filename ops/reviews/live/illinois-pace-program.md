# Live accuracy audit: illinois-pace-program

- Date: 2026-11-25
- Auditor: ESCG worker, session cse_014eaiSarrUfj6PScmQNGxys (task ACQ-068, key audit:illinois-pace-program)
- Page audited: main 4dc2468 (reviewed 2026-11-17)
- Quotation checker on main: 6 quotations, 5 FOUND, 1 NOT FOUND; 4 cited pages, 0 unreadable.

## Scope table

| # | Guide's claim | Guide's scope | Source's scope (heading / context) | Result |
|---|---|---|---|---|
| 1 | HFS: PACE is "comprehensive health services for seniors living in the community" who "would otherwise qualify to live in a nursing facility" | Illinois | HFS PACE page, "What is PACE?" | same |
| 2 | Four conditions: 55+, service area, nursing-home level of care certified by the state, live safely in the community; only in some states under Medicaid | anyone | Medicare.gov PACE, "Who can get PACE?" | same |
| 3 | PACE centre with clinic, recreation, therapy, socialising, personal care, dining | Illinois | HFS PACE page | same |
| 4 | Covers all Medicare- and Medicaid-covered care plus what the team decides; drugs, adult day primary care, transport | participants | Medicare.gov PACE | same |
| 5 | Costs: Medicaid no monthly premium; Medicare-only pays LTC premium plus Part D premium; neither: pay premium; no deductible, copay or coinsurance for approved care | by payer | Medicare.gov "What does PACE cost?" | same, payer by payer |
| 6 | Separate Medicare drug plan leads to disenrollment | Medicare participants | Medicare.gov ("If you have Medicare and join PACE…") | same |
| 7 | Five regions; services "began becoming available in some regions beginning mid-2024" | Illinois | HFS PACE page "Where is PACE available in Illinois?" / "What is PACE?" | same |
| 8 | Seven designated organisations by region | Illinois | HFS Designated PACE Organizations | same |
| 9 | "The page's only date is a launch 'scheduled to begin in June 2024,'" | n/a | HFS Designated PACE Organizations, 25 Nov 2026: no such words, no launch date | WRONG TODAY (source changed). Corrected (C1). |
| 10 | Kinship described as "a new entrant into the Illinois health care delivery system"; ask whether taking participants | Kinship | same page: "While Kinship PACE of Illinois will be a new entrant…" | same; the advice to ask is a fair reading of the future tense |
| 11 | Zip tool warns PACE "may not be available in your area"; 60201, 60202, 60203, 60208 not listed | Evanston | HFS PACE Zip Code Search (150 zip codes, none of the four) | same |

Links: internal links to illinois-community-care-program and illinois-supportive-living-program are live. Advice (re-check the zip tool; CCP and SLP reach Evanston now) is right for an Evanston family.

## Corrections

C1. Was: "The page's only date is a launch 'scheduled to begin in June 2024,' and it describes Kinship specifically as 'a new entrant…'". Now: "The page describes Kinship specifically as 'a new entrant…'". Source (HFS Designated PACE Organizations, read 2026-11-25): "While Kinship PACE of Illinois will be a new entrant into the Illinois health care delivery system, …"; the page carries no launch date. Reviewed date updated to 2026-11-25 because every source was re-read.

Applied: branch claude/accuracy-20261125 commit ab58cc6, review pull request #89 against main (not merged).

Quotations checked: 6. Claims scope-checked: 11. Scope defects: 0. Corrections required: 1.

Verdict: corrections listed above (one stale date; no wrong deadline, figure or eligibility rule)

Corrections verified: 2026-11-25, main chat for Joseph (second reader): commit ab58cc6 read; HFS's Designated PACE Organizations page fetched the same day holds no 'June 2024' and still describes Kinship as 'a new entrant into the Illinois health care delivery system'; quotecheck 5/5 found. Library date kept by 50fa120 ("listed": 2026-11-17).

## Reader check 2026-12-11

Commit 0bc410eb (branch claude/partner-replies-20261211), page illinois-pace-program. Quotecheck: 6 quotations, 6 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 5 cited pages, 0 unreadable. Habitat Health's locations page, HFS's zip-code search, HFS's Designated PACE Organizations page and HFS's per-zip organization pages (anniesplace.html, stellapaceathome.html) were read again by this reader on 11 Dec 2026.

- "For two of those names the operator's own site already answers that question." Source: Habitat Health, "Find your nearest Habitat Health Center": "We currently serve older adults in Sacramento, South Los Angeles, and the East Bay, with more locations coming soon." That sentence is about the centers on Habitat Health's own site, and it says nothing about Illinois. The state's own pages say something different: HFS's Designated PACE Organizations page says "Zip Codes being served are listed below or you can conduct a Zip Code search to find if services are being offered in your community", and HFS's PACE Zip Code Search links 10 South Side zip codes to its "Annie's Place PACE" page ("Zip Codes Served in Cook County: 60615, ... 60653; Contact: info@habitathealth.com") and 49 Metro East zip codes to "Stella PACE at Home, LLC" ("Zip Codes Served in ... St. Clair County: 62059, ..."; Contact: info@habitathealth.com). HFS's PACE page adds: "You may contact any PACE organization to inquiry about its status." The operator's site does not answer the question, so the guide is applying the source outside its scope. SCOPE DEFECT.
- "Habitat Health's locations page lists centers in California only and says: 'We currently serve older adults in Sacramento, South Los Angeles, and the East Bay, with more locations coming soon.'" Source: the same page, under the same heading, with three centers listed (Sacramento CA, Compton CA, San Leandro CA). The quotation is word-perfect and the scope is the same.
- "It lists no Illinois center, so do not count on Annie's Place (South Side Chicago) or Stella's Place (East St. Louis) being open yet." The first clause is true today: the page has no Illinois address. The conclusion goes beyond the source. A list of a company's own centers that leaves out Illinois is not a statement that the Illinois centers are closed, and the guide does not mention that the state's zip-code tool lists both as serving named zip codes. This replaces the advice to ask with a conclusion the source does not support. SCOPE DEFECT. Corrected sentences for this one and the first: "Habitat Health, which runs two of those, lists only California centers on its own locations page and says: 'We currently serve older adults in Sacramento, South Los Angeles, and the East Bay, with more locations coming soon.' It lists no Illinois center, although HFS's zip-code search still lists South Side Chicago zip codes under Annie's Place and East St. Louis-area zip codes under Stella PACE at Home, both with the contact info@habitathealth.com. So before counting on either, ask Habitat Health (1-844-664-2248, or info@habitathealth.com) whether that Illinois center is enrolling participants now."
- "The HFS list above is still the state's list of designated organizations." Source: HFS Designated PACE Organizations, which lists both Habitat Health entries under South Side Chicago and East St. Louis. The scope is the same.
- Sources list: new entry "Habitat Health — Find your nearest Habitat Health Center, read 11 Dec 2026" linking to https://www.habitathealth.com/locations. The page loads and its heading matches. No internal links changed. Recommendation, not a defect: the footer still says every figure was read "on 25 November 2026", while this source was read on 11 Dec 2026.

Reopened: the new Habitat Health paragraph uses the operator's California-only "We currently serve…" page to answer an Illinois question it does not address ("already answers that question"; "do not count on … being open yet"). It also leaves out that HFS's own zip-code search lists Annie's Place and Stella PACE at Home as serving named zip codes. Replace the first and third sentences with the corrected wording above, which tells families to ask Habitat Health directly.

Reader: agent in cse_014eaiSe4VJgkSdNbamtjWxD

Corrections applied: claude/partner-replies-20261211 06c6a301, 2026-12-11, cse_014eaiSe4VJgkSdNbamtjWxD (every finding of the reader check above, in one commit)

## Reader check 2026-12-11

Commit 06c6a301 (branch claude/partner-replies-20261211), page illinois-pace-program. Quotecheck: 6 quotations, 6 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 5 cited pages, 0 unreadable. Read again by this reader on 11 Dec 2026: Habitat Health locations page (HTTP 200), HFS PACE Zip Code Search, HFS anniesplace.html and stellapaceathome.html, HFS Designated PACE Organizations. No repository file changed.

- "Habitat Health, which runs two of those, lists only California centers on its own locations page and says: 'We currently serve older adults in Sacramento, South Los Angeles, and the East Bay, with more locations coming soon.'" Source: Habitat Health, "Find your nearest Habitat Health Center": the same sentence word for word, with three centers listed (Sacramento CA, Compton CA, San Leandro CA); HFS Designated PACE Organizations lists "Habitat Health at Annie's Place" (SOUTH SIDE CHICAGO) and "Habitat Health at Stella's Place" (EAST ST. LOUIS). Same scope: the claim is now only about what the operator's own page lists.
- "It lists no Illinois center, although HFS's zip-code search still lists South Side Chicago zip codes under Annie's Place and East St. Louis-area zip codes under Stella PACE at Home, both with the contact info@habitathealth.com." Source: HFS PACE Zip Code Search links 60615, 60616, 60617, 60619 ... to anniesplace.html and 62201-62208 ... to stellapaceathome.html; HFS "South Chicago / Annie's Place PACE": "Zip Codes Served in Cook County: 60615, 60616, 60617, 60619, 60620, 60621, 60628, 60637, 60649, 60653 Contact: info@habitathealth.com"; HFS "East St. Louis / Stella PACE at Home, LLC": zip codes in Clinton, Madison, Monroe and St. Clair Counties, "Contact: Email: info@habitathealth.com". Same scope (Illinois, state listing, both regions).
- "So before counting on either, ask Habitat Health (1-844-664-2248, or info@habitathealth.com) whether that Illinois center is enrolling participants now." Source: Habitat Health locations page footer, "Contact 1-844-664-2248, TTY: 711 info@habitathealth.com" (company-wide contact, not a California center line); HFS PACE page, "What is PACE?": "You may contact any PACE organization to inquiry about its status." Same scope; the advice is right for a family looking at either Illinois Habitat center.
- "The HFS list above is still the state's list of designated organizations." Source: HFS Designated PACE Organizations, both Habitat entries listed under their regions. Same scope.
- Footer: "Every figure on this page was read from the source listed above on 25 November 2026, except Habitat Health's locations, phone and email and the HFS zip-code listings for its two Illinois centers, read on 11 December 2026." Matches what this reader found on those pages today; it closes the earlier recommendation. Same scope.
- Links: Sources entry https://www.habitathealth.com/locations loads (200) with the heading "Find your nearest Habitat Health Center"; no internal link changed against main.

Corrections verified

Reader: agent in cse_014eaiSe4VJgkSdNbamtjWxD
Corrections verified: 2026-12-11, agent in cse_014eaiSe4VJgkSdNbamtjWxD (claude/partner-replies-20261211 06c6a301)

## Audit 2026-12-16 (ACQ-1141, sweep live-accuracy, cse_014eaiSfEAjyF5y8zkn3dVkJ)

quotecheck --all on main 270e32a: illinois-pace-program 5/6 FOUND, 1 NOT FOUND. Habitat Health "Find your nearest Habitat Health Center" (https://www.habitathealth.com/locations) read 16 Dec 2026, HTTP 200.

| Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|
| "We currently serve older adults in Sacramento, South Los Angeles, and the East Bay, with more locations coming soon." | Habitat Health's own centers | "Find your nearest Habitat Health Center": "We currently serve older adults in Sacramento, South Los Angeles, San Gabriel Valley, and the East Bay." | NOT FOUND: corrected to the page's sentence |
| Lists only California centers, no Illinois center | Habitat Health's locations page | Four centers listed: Sacramento, Compton, San Leandro, West Covina (all CA); no Illinois | same |
| 1-844-664-2248, info@habitathealth.com | company-wide contact | Footer "Contact 1-844-664-2248, TTY: 711 info@habitathealth.com" | same |
| Footer date for Habitat figures | Habitat locations, phone, email | read 16 Dec 2026; HFS zip-code listings not re-read (stay 11 Dec) | footer split accordingly |

Required corrections: 1. The quotation replaced with the page's current sentence (source sentence above). Source label and footer dated 16 Dec 2026; reviewed date 2026-12-16 (listed 2026-11-17 kept).

Quotations checked: 6. Claims scope-checked: 4. Scope defects: 0. Corrections required: 1.
Corrections applied: claude/accuracy-20261216 3431f5c, 2026-12-16, cse_014eaiSfEAjyF5y8zkn3dVkJ. quotecheck 6/6 FOUND; test.js 821/821, check-guides 8673/0, check-mobile-nav pass; check-citations 4 dead, all on other pages and bot-blocked or unreachable from here (truleeevanston.com 403 x2, legalaidchicago.org 000), not changed by this commit.

## Reader check 2026-12-16

Commit 3431f5c (branch claude/accuracy-20261216), page illinois-pace-program. Quotecheck: 6 quotations, 6 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 5 cited pages, 0 unreadable. Read again by this reader on 16 Dec 2026 (all HTTP 200): Habitat Health locations page, Medicare.gov PACE, HFS Designated PACE Organizations, HFS PACE Zip Code Search, HFS anniesplace.html and stellapaceathome.html. No repository file changed.

- "Habitat Health, which runs two of those, lists only California centers on its own locations page and says: 'We currently serve older adults in Sacramento, South Los Angeles, San Gabriel Valley, and the East Bay.'" Source: Habitat Health, "Find your nearest Habitat Health Center": "We currently serve older adults in Sacramento, South Los Angeles, San Gabriel Valley, and the East Bay." The sentence matches word for word. Four centers are listed (Sacramento CA 95825, Compton CA 90221, San Leandro CA 94577, West Covina CA 91791), and the page no longer says "more locations coming soon" or mentions Illinois anywhere. Same scope: the claim is only about the operator's own page.
- Unchanged sentences in the same paragraph, checked again: "It lists no Illinois center, although HFS's zip-code search still lists South Side Chicago zip codes under Annie's Place and East St. Louis-area zip codes under Stella PACE at Home, both with the contact info@habitathealth.com." Sources: HFS zip search links 10 zip codes to anniesplace.html and 49 to stellapaceathome.html. HFS "Annie's Place": "Zip Codes Served in Cook County: 60615, ... 60653 Contact: info@habitathealth.com". "Stella PACE at Home" lists zip codes in Madison, Monroe and St. Clair Counties. "ask Habitat Health (1-844-664-2248, or info@habitathealth.com)" matches the Habitat footer, "Contact 1-844-664-2248, TTY: 711 info@habitathealth.com". Same scope.
- Sources label: "Habitat Health — Find your nearest Habitat Health Center, read 16 Dec 2026", at https://www.habitathealth.com/locations. The page loads and its heading matches. No other link changed against main.
- Byline, "Last reviewed 16 December 2026", and footer, "Every figure on this page was read from the source listed above on 16 December 2026, except Habitat Health's locations, phone and email, read on 16 December 2026, and the HFS zip-code listings for its two Illinois centers, read on 11 December 2026." The audit record above scope-checks only the four Habitat claims. This reader therefore checked the rest against the sources as they read today. Medicare.gov "Who can get PACE?" still gives the four conditions (at least 55, service area, nursing home level of care "as certified by your state", live safely in the community) and "only available in some states that offer PACE under Medicaid". "What does PACE cost?" still gives the Medicaid, Medicare-only and neither cases, plus no deductible, copayment or co-insurance. "If you have Medicare and join PACE ... separate Medicare drug plan ... disenrolled" is unchanged. On HFS Designated PACE Organizations, both Habitat entries are still listed. None of 60201, 60202, 60203 or 60208 is on the zip search. The 16 December date holds for every figure. Recommendation, not a defect: the clause "Habitat Health's locations, phone and email, read on 16 December 2026" now repeats the main date. It could be dropped from figures_except, leaving only the 11 December HFS zip-code exception.
- Advice for an Evanston family (ask Habitat before counting on either Illinois center; Evanston zip codes are not served) is unchanged and still right.

Corrections verified

Reader: agent in cse_014eaiSfEAjyF5y8zkn3dVkJ
Corrections verified: 2026-12-16, agent in cse_014eaiSfEAjyF5y8zkn3dVkJ (claude/accuracy-20261216 3431f5c)
