# Live accuracy audit: illinois-benefit-access-program

- Date: 2026-11-25
- Auditor: ESCG worker, session cse_014eaiSarrUfj6PScmQNGxys (task ACQ-072, key audit:illinois-benefit-access-program)
- Page audited: main 4dc2468 (reviewed 2026-11-17)
- Quotation checker on main: 11 quotations, 11 FOUND; 2 short terms found; 3 cited pages, 0 unreadable.

## Sources (read 2026-11-25)

1. IDoA Benefit Access Program (benefitsaccess.html): "License Plate Discount Qualifications", "Income Requirements", "Important Notes".
2. IDoA Benefit Access, Eligibility and Frequently Asked Questions.
3. IDoA Benefit Access, Ride Free Transit Benefit.

## Scope table

| # | Guide's claim | Guide's scope | Source's scope (heading / context) | Result |
|---|---|---|---|---|
| 1 | Answer: "To qualify, a person must be 65 or older before January 1 … (or turning 65 this year), live in Illinois, and have had gross household income below…" | every applicant | Src 1 "Age Requirements": 65 before Jan 1; or become 65 this year; "or You must be 16 years of age or older before January 1 of the current year and qualify as disabled" | SCOPE DEFECT (person): the answer drops the disability route it mentions a sentence earlier. Corrected (C1). |
| 2 | Body: age rule and the alternative 16+ totally and permanently disabled route; FAQ "by December 31 of the current year" | applicants | Src 1, Src 2 | same |
| 3 | Proof of disability (SSA, VA, Civil Service, Railroad Retirement; Class 2 card; Attachment A) | disability route | Src 2 "Who qualifies as disabled?" | same |
| 4 | Income limits $33,562 / $44,533 / $55,500 by household of 1/2/3, last closed tax year; "income limit increase effective 1/1/2020" | Illinois applicants | Src 1 "Income Requirements"; Src 2; Src 3 | same |
| 5 | Spouse income counts if married and living together on Dec 31; QAR income excluded; QAR definition | households | Src 1, Src 2 | same |
| 6 | Not a citizen: eligible with a Social Security number | non-citizens | Src 2 | same |
| 7 | Online only, "Paper applications are not available"; joint application; separate if a nursing home or legally separated | applicants | Src 1, Src 2 | same |
| 8 | Status after 48 hours; up to 8 weeks; plate discount 10 business days after approval; Ride Free "the following day you are approved" | approved applicants | Src 1 "Important Notes"; Src 3 | same, each timeline tied to its benefit |
| 9 | Eligibility good for two years; reapply from 90 days before expiry; "every other year" | approved applicants | Src 2 "Expiration"; Src 3 | same |
| 10 | Senior HelpLine 1-800-252-8966 (711 TRS) | all | IDoA pages | same |
| 11 | No dollar value for the plate discount; no description of paratransit interaction | n/a | Srcs 1–3 | holds |

## Corrections

C1. Answer. Was: "To qualify, a person must be 65 or older before January 1 of the current year (or turning 65 this year), live in Illinois, and have had gross household income below a published limit…". Now: "… (or turning 65 this year) or be at least 16 and totally and permanently disabled before January 1, live in Illinois, and have had gross household income below a published limit…". Source (Src 1, Age Requirements): "65 years of age or older before January 1 of the current year; You must become 65 years of age this year; or You must be 16 years of age or older before January 1 of the current year and qualify as disabled." Src 1, Disability Requirements: "be determined totally and permanently disabled (as defined by program requirements) prior to January 1 of the current year."

Applied: branch claude/accuracy-20261125 commit ad00940, rolling review pull request #89 (not merged). Reviewed date updated to 2026-11-25.

Quotations checked: 11. Claims scope-checked: 11. Scope defects: 1. Corrections required: 1.

Verdict: corrections listed above (eligibility route missing from the short answer)

Corrections verified: 2026-11-25, main chat for Joseph (second reader): commit ad00940 read; the Department's page reads 'To qualify as disabled, you must be at least 16 years of age prior to January 1 of the current year and be determined totally and permanently disabled (as defined by program requirements) prior to January 1 of the current year'; quotecheck 11/11 found. Library date kept by 50fa120 ("listed": 2026-11-17).

## Reader check 2026-12-03

Independent reader (did not write the text), commit 6226e1f on claude/bap-apply-link, clone at /tmp/reader-illinois-benefit-access-program. quotecheck: 11 quotations, 11 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 3 cited pages, 0 unreadable. The commit changes two sentences only (adds a link to an already-cited page); no quotation, figure or rule changed. Link https://ilaging.illinois.gov/benefitsaccess.html: 200 today, the same URL main (2b35400) already cites in the source list.

- Short answer: "Applications are online only, from the Department's Benefit Access page, and eligibility can take up to eight weeks to determine." Source, ilaging.illinois.gov/benefitsaccess.html, under "Income Requirements": "To be determined eligible for these benefits, you must submit a Benefit Access Application on the internet. Paper applications are not available." followed by "Apply Online ... Start Your Application Now!" (link to /benefitsaccess/benefit-access-online-application.html); under "Important Notes": "Processing times to determine eligibility may take up to 8 weeks, depending on documentation." Same scope (every Benefit Access applicant, Illinois, both benefits); the linked page does carry the application link.
- How to apply: "The Department is explicit that the Benefit Access Application must be filed online, from its Benefit Access page — "Paper applications are not available."" Source: same page and heading, "you must submit a Benefit Access Application on the internet. Paper applications are not available." Same scope; quotation FOUND word for word.
- Note (not a defect in these sentences): on 3 Dec 00:49 UTC the Department's "Apply Now" target (/benefitsaccess/benefit-access-online-application.html) redirects to webapps.illinois.gov/AGE/BAA/BaaStart.aspx, which for this automated reader redirects on to the Department's home page. The guide links the Benefit Access page, which is up; a later session should open the application in a browser to confirm it is reachable for families.
- Recommended addition (Improve, not a bar): for a parent who cannot apply online, the same page, under "For Information or Help Applying", says: "Visit a local office of the following: Senior Health Assistance Program or Area Agency on Aging" and "Call toll-free: 1-800-252-8966 ... Note: Have your Social Security number ready when you call." Scope: any applicant needing help, statewide. The guide gives only the HelpLine; add the local SHAP / Area Agency on Aging office option (and the Social Security number note) to its help paragraph, next to "online only".

Corrections verified
Reader: agent in cse_014eaiSdei4zfJPK3orpgSSv

## Newer-source check 2026-12-04 (ACQ-545, cse_014eaiScTZ5XXpMqkfkYmgyp)
Current. Web search for newer HFS or IDoA material (4 Dec 2026): the IDoA eligibility page still states $33,562 / $44,533 / $55,500, matching the guide; SB1302 (104th GA), which would set the program in statute, last action 28 Jan 2025 (referred to Assignments), not law.

## Reader check 2026-12-05

Independent reader (did not write the text), commit 8152616 on claude/bap-help-applying, clone at /tmp/reader-illinois-benefit-access-program. quotecheck: 14 quotations, 14 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 3 cited pages, 0 unreadable. The commit changes one paragraph (build-guides.py and the built page agree); it adds no link, so no link changed against main; the source page was fetched again by this reader on 5 Dec 2026 and reads as quoted.

- Sentence: "For a parent who cannot apply online alone, the Benefit Access page, under "For Information or Help Applying", also says: "Visit a local office of the following: Senior Health Assistance Program or Area Agency on Aging"." Source: ilaging.illinois.gov/benefitsaccess.html, under "For Information or Help Applying": "Visit a local office of the following: Senior Health Assistance Program or Area Agency on Aging". Same scope: the source offers local-office help to any Illinois Benefit Access applicant; the guide applies it to a subset of those (a parent who cannot apply online alone) and does not claim the office takes paper applications, so the "online only" rule beside it still stands. Heading quoted exactly.
- Sentence: "It adds: "Have your Social Security number ready when you call."" Source: same page and heading, after "Call toll-free: 1-800-252-8966. For deaf and speech-impaired communication over the telephone, dial Illinois Relay at 711.": "Note: Have your Social Security number ready when you call." Same scope: the quoted words keep "when you call", and the paragraph opens with the same HelpLine number (1-800-252-8966, 711), so the note reads as tied to calling, as in the source.
- The earlier recommended addition (2026-12-03: local SHAP / Area Agency on Aging office and the Social Security number note) is now applied as recommended.

Corrections verified

## Reader check 2026-12-05 (366d682)

Independent reader (did not write the text), commit 366d682 on claude/search-titles-breadcrumbs-20261205, fresh clone at /tmp/reader-six-titles; no repository file changed. The commit changes only this page's title and description (title, og:title, headline; meta/og/JSON-LD description; build-guides.py and _dist agree) and adds BreadcrumbList JSON-LD (Home https://evanstonseniorcareguide.com/ and Care Guides /guides/, both on main and 200 today; last item the unchanged h1 and the page's own canonical URL). quotecheck: 14 quotations, 14 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 3 cited pages, 0 unreadable; whole output read. Body text unchanged. IDoA Benefit Access, License Plate Discount and Ride Free Transit pages fetched again 5 Dec 2026.

- Title: "Illinois Benefit Access Program: License Plate Discount, Free Rides". Source: ilaging.illinois.gov/benefitsaccess.html, under "Benefit Access Program": "The Benefit Access Program offers two benefits for seniors and persons with disabilities." with the items "Seniors Ride Free", "Persons with Disabilities Ride Free" (under "Transit Benefit") and "Secretary of State License Plate Discount". Same scope (Illinois program, the two benefits it names; "Free Rides" is the program's "Ride Free" transit benefit, stated as transit in the description and the body).
- Description: "Illinois Benefit Access: a license plate sticker discount and free transit rides for qualifying seniors and people with disabilities. Who qualifies." Sources: same page and heading as above; License Plate Discount page, under "Do I qualify for Benefit Access Benefits?": "If your Benefit Access Application is approved, the Illinois Secretary of State's office will allow you a license plate fee discount for one vehicle."; Ride Free Transit Benefit page: "Seniors and persons with disabilities who wish to qualify for the ride free transit benefit must apply using the Benefit Access Application and meet the eligibility requirements for benefits." Same scope: Illinois, approved applicants ("qualifying") who are seniors or people with disabilities; "sticker" repeats the unchanged short answer's "discounted license plate sticker" for the Department's "license plate fee discount" (registration renewal), no new rule; the one-vehicle limit and local transit requirements stay in the body.
- Not a defect: dropping "under an income limit" and "how to apply" narrows nothing the source limits; "qualifying" keeps the eligibility condition, and the body gives the age, residency and income tests as before.

Corrections verified

Reader: agent in cse_014eaiSfFZqEGBSkmHRVzCYN
