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

## Reader check 2026-12-12

Independent reader (did not write the text), commit 0dada2f on claude/benefit-access-local-link, fresh clone at /tmp/reader-illinois-benefit-access-program; no repository file changed. The commit adds one sentence (one paragraph) under "Where this fits with the rest of this site"; build-guides.py and _dist agree. quotecheck: 14 quotations, 14 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 2 short terms, 0 not found; 3 cited pages, 0 unreadable; whole output read. The new sentence carries no quotation and no figure. Link /guides/evanston-who-to-call/: present on main (_dist/guides/evanston-who-to-call/index.html) and 200 on the live site today. Sources behind the linked page's claim fetched by this reader 12 Dec 2026: progresscil.org (home, FAQ, Services and advocacy) and the City of Evanston's Senior Social Services and Benefit Access Program pages.

| # | Guide's claim (new sentence) | Guide's scope | Source's scope (heading / context) | Result |
|---|---|---|---|---|
| 1 | "who to call in Evanston lists local offices, including one that offers help working out and applying for benefits and Medicare counseling through the Senior Health Insurance Program" | any parent who "lives in or near Evanston and would rather get help in person"; no disability condition | Linked page, "Your parent needs help to keep living at home": the office is Progress Center for Independent Living, introduced "If your parent has a disability". progresscil.org/faq, "Who is eligible for services?": "Programs and services at Progress Center are open to people with any type of disability, and people with disabilities of all ages." FAQ, "What services does Progress Center provide?": "Help you determine what benefits you may qualify for / Help you apply for appropriate benefits"; Services page: "Senior Health Insurance Program (SHIP)" | SCOPE DEFECT (person): the office serves people with a disability; the guide offers it to every Benefit Access reader, most of whom qualify by age alone. Corrected sentence in C1. |
| 2 | the office is "local" and suits a parent who wants help "in person" near Evanston | place: in or near Evanston | progresscil.org home, "Contact Info": "Main Office: 7521 Madison Street Forest Park, IL 60130" and "Satellite Office in Blue Island: 12940 S. Western Ave."; home page: "Progress Center is the Center for Independent Living that serves Suburban Cook County." | SCOPE DEFECT (place), same sentence: it serves suburban Cook (Evanston included) but its offices are in Forest Park and Blue Island, not in or near Evanston; the guide must not call it local in-person help. Covered by C1. |
| 3 | Medicare counseling through "the Senior Health Insurance Program" | as above | Progress Center Services: "Senior Health Insurance Program (SHIP) Informing consumers about Medicare options, ensuring people receive all the benefits they are entitled to under the program" | same wording; person scope as in row 1. Not to be confused with the Department's "Senior Health Assistance Program" (SHAP) the guide already quotes; C1 keeps the two apart. |
| 4 | Link /guides/evanston-who-to-call/ | site link | main: page exists; live 200 | holds |
| 5 | Advice (e): where a parent near Evanston gets in-person help with Benefit Access | Evanston parent applying or renewing | City of Evanston, Levy Senior Center, Senior Social Services, under "Illinois Benefit Access Program": "Need help for applying or renewing for the State of Illinois Benefits Access Program?" ... "Need Help Apply or Renewing your benefits? Make an appointment by calling (847) 866-2919 or emailing aging@cityofevanston.org." and "What do I need to bring to my appointment? Social Security Number Government-issued ID verifying your age Current Federal 1040 Tax Return or SSI Benefit state (from SSA 1099)" | The office that helps every Evanston applicant with exactly this program is left out; the sentence instead steers age-only applicants to a disability centre outside Evanston. Folded into C1 (see also R1). |

Required correction

C1. Was: "If your parent lives in or near Evanston and would rather get help in person, who to call in Evanston lists local offices, including one that offers help working out and applying for benefits and Medicare counseling through the Senior Health Insurance Program." Corrected: "If your parent lives in Evanston and would rather get help in person, the City of Evanston's Senior Services office says it helps with applying for or renewing Benefit Access by appointment: call 847-866-2919 or email aging@cityofevanston.org, and bring your parent's Social Security number, a government-issued ID showing age, and the current federal 1040 tax return or SSA-1099. For a parent with a disability, <a href="/guides/evanston-who-to-call/">who to call in Evanston</a> also lists Progress Center for Independent Living, which serves people with disabilities of all ages in suburban Cook County from offices in Forest Park and Blue Island, and offers help applying for benefits and Medicare counseling through the Senior Health Insurance Program." Sources: City of Evanston Senior Social Services (https://cityofevanston.org/departments/prcs/facilities/levy_senior_center/senior_social_services.php), "Illinois Benefit Access Program": "Need Help Apply or Renewing your benefits? Make an appointment by calling (847) 866-2919 or emailing aging@cityofevanston.org." (add to the page's source list); progresscil.org/faq, "Who is eligible for services?": "Programs and services at Progress Center are open to people with any type of disability, and people with disabilities of all ages."; progresscil.org, "Contact Info": "Main Office: 7521 Madison Street Forest Park, IL 60130" ... "Satellite Office in Blue Island". Caution for the writer: the City's Benefit Access page says "Applications are available at the front desk of the Levy Senior Center", which conflicts with the Department's "Paper applications are not available"; do not repeat the City's paper-application line.

Recommended addition (Improve, not a bar)

R1. City of Evanston Benefit Access Program page (https://www.cityofevanston.org/departments/prcs/facilities/levy_senior_center/senior_services/benefit_access_program.php), under "Am I Eligible? Age or Disability": "applications submitted for individuals who are under the age of 65 and who do not have a disability are not processed until the applicant turns 65. Please call the Illinois Department on Aging at (800) 252-8966 , option 3 (Benefit Access) to prompt staff to process the application on or after the applicant's 65th birthday." Scope: Evanston/Illinois applicants turning 65 during the year without a disability, which is the reader the guide addresses with "a parent who turns 65 at any point this year meets the age rule". Confirm against an IDoA page before adding, since the Department's own pages checked here do not say it.

Quotations checked: 14. Claims scope-checked: 5. Scope defects: 1. Corrections required: 1.
Verdict: publish-ready after corrections (C1: the new sentence offers a disability-only centre in Forest Park and Blue Island as local in-person help to every reader and omits the City office that helps Evanston applicants with Benefit Access)
Reopened: the new sentence's "one" office (Progress Center) serves only people with a disability and has no office in or near Evanston; apply C1, which names City of Evanston Senior Services (847-866-2919, aging@cityofevanston.org) for in-person Benefit Access help and keeps Progress Center for a parent with a disability.
Reader: agent in cse_014eaiSesrcy91EM5Q8NYM2q
Corrections applied: claude/benefit-access-local-link ab8debf, 2026-12-12, cse_014eaiSesrcy91EM5Q8NYM2q (C1; R1 not applied: the under-65 processing rule is only on the City page, not yet confirmed on a Department on Aging page)

## Reader check 2026-12-12 (ab8debf)

Independent reader (did not write the text), commit ab8debf on claude/benefit-access-local-link, fresh clone at /tmp/reader2-illinois-benefit-access-program; no repository file changed. The commit replaces one paragraph under "Where this fits with the rest of this site" and adds one source (build-guides.py and _dist agree; key evanston_senior_social_services already defined in build-guides.py). quotecheck: 14 quotations, 14 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 2 short terms, 0 not found; 4 cited pages, 0 unreadable; whole output read. The new paragraph carries no quotation. City page fetched by this reader 12 Dec 2026 (200). Links: /guides/evanston-who-to-call/ present on main (_dist) and 200 live; tel:+18478662919 matches the City's number; new source URL 200.

- Sentence: "If your parent lives in Evanston, the City of Evanston's Senior Social Services page offers help with applying for or renewing Benefit Access by appointment: call 847-866-2919 or email aging@cityofevanston.org." Source: cityofevanston.org Levy Senior Center, Senior Social Services, under "Access Evanston & Illinois Benefit Access Programs" / "Illinois Benefit Access Program": "Need help for applying or renewing for the State of Illinois Benefits Access Program?" ... "Need Help Apply or Renewing your benefits? Make an appointment by calling (847) 866-2919 or emailing aging@cityofevanston.org." Same scope: the City office, the State Benefit Access program, application or renewal, by appointment; "lives in Evanston" narrows to the City's own residents and claims nothing for others; the sentence makes no paper-application claim, so the Department's "Paper applications are not available" still stands. The disability-only Progress Center and the "in or near Evanston" / "in person" claims from 0dada2f are gone, closing C1's scope defects (person, place).
- Sentence: "Who to call in Evanston lists other local offices for older adults." Source: linked page on main, short answer: "The City of Evanston's Senior Services division, 847-866-2919, knows the local options for older adults", and it lists the Levy Senior Center (300 Dodge Avenue, 847-448-8250) and the Illinois Senior HelpLine. Same scope (older adults, Evanston); no condition dropped.
- Source list: "City of Evanston — Levy Senior Center, Senior Social Services" links the page the sentence relies on; title matches the page's breadcrumb (Levy Senior Center > Senior Social Services).
- Note (not a defect in the changed sentences): the unchanged line "Every figure on this page was read from the source listed above on 25 November 2026" now sits under a source read 12 Dec 2026 (the phone number); a later session may update the read date. C1's optional "what to bring" list (Social Security number, government-issued ID verifying age, current federal 1040 or SSA-1099) was not added; still available as an Improve item. R1 stays open as recorded.

Corrections verified
Reader: agent in cse_014eaiSesrcy91EM5Q8NYM2q
Corrections verified: 2026-12-12, agent in cse_014eaiSesrcy91EM5Q8NYM2q (ab8debf)
