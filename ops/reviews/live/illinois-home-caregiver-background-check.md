# Accuracy audit: illinois-home-caregiver-background-check (live, main 4dc2468)

Audited 2026-11-26 by the ESCG worker (ACQ-141, cse_014eaiSf2v59RahpHN2G6JvZ). Sources read today (all 200): IDoA In-Home Care for Seniors; IDPH Health Care Worker Registry; IDPH Home Services Agencies; IDPH Home Services licensing FAQ; IDPH Health care facility complaints. Search Console read 25 Nov: 3 impressions, position 97.7.

quotecheck: 14 quotations, 14 FOUND, 1 short term found, 0 unreadable; five "final punctuation" notes are commas or periods where the guide's sentence continues or ends, none dropping a limit.

| Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|
| Agency-employed: "the agency is responsible for background checks, training, and supervision of the caregiver." | agency caregiver | IDoA, "Hiring Caregivers" | same |
| Hired directly: "you should check the IDPH Healthcare Worker Registry ..." | family hiring directly | IDoA, "Hiring Caregivers" | same |
| "some caregivers are employed by an agency ... hired directly by you," | | IDoA, "Hiring Caregivers" (source opens "Depending on the payor of your services") | same |
| Home Services Agency: aides, any age; "Clients served by Home Services Agencies pay out-of-pocket for care." | Home Services Agencies | IDoA, ADL heading | same |
| Home Nursing "as prescribed by an individual's healthcare professional."; Home Health "skilled nursing, physical, occupational and speech therapy in the home,"; Medicare, Medicaid or private insurance may cover | Home Health | IDoA, medical heading ("These agencies ... Depending on the circumstance, Medicare, Medicaid, and/or private insurance may cover") | same (the guide states the payer line for home health only; the source gives it for both nursing kinds, so narrower, not wider) |
| "Home services are not medical."; licensing code 77 Ill. Adm. Code 245 | | IDPH Home Services; FAQ | same |
| CCP family or friend caregiver: qualifications, background check, 24 hours pre-service training, hired and supervised by an In-Home Services agency | CCP | IDoA, "Hiring a Family Member or Friend" > "IDoA Community Care Program" | same |
| Registry: background-check list, training information, administrative findings | | IDPH Registry | same |
| Act covers listed roles; prohibited "unless a waiver has been granted"; "A health care employer must verify registry status ..." | health care employers | IDPH Registry | same (the guide attributes the family's check to IDoA's advice, not to the Act) |
| "Search the Health Care Worker Registry."; Home Services Directory not checked | | IDPH Registry, Resources; Home Services page | same |
| Central Complaint Registry Hotline 800-252-4343, Mon-Fri 8:30-4:30; covers home health agencies | licensed providers | IDPH complaints page | same |
| Links: illinois-community-care-program, illinois-elder-abuse-reporting, levels-of-senior-care-explained, / | | on main | same |

Watch (not a correction): the complaints page lists the providers the Central Complaint Registry covers (hospitals, home health agencies, hospices and others); it does not reach a worker a family hired directly. The guide does not claim it does, but its heading "If something goes wrong after you hire someone" sits above it; a later improvement could say plainly that for a directly hired worker the routes are the elder-abuse channel and, for a registry-listed worker, IDPH.

Recommended additions: none.

Quotations checked: 14. Claims scope-checked: 12. Scope defects: 0. Corrections required: 0.
Verdict: holds.

Corrections applied: claude/partner-fixes-20261210 3a7e0c8, 2026-12-10, cse_014eaiScvqeZQZAHyVC7tviE (ACQ-816, from a partner reply: the registry search page, em-1209vap).

## Reader check 2026-12-10

Independent reader, branch claude/partner-fixes-20261210 at 3a7e0c8. quotecheck: 16 quotations, 16 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 6 cited pages, 0 unreadable. The changed text is one paragraph under "If you hire directly, the check is yours to make" (sources list gains dph_hcwr_search; reviewed date 2026-12-10). I read both pages myself today (200).

- "IDPH says the check can be made by contacting the department or through its website, where the link reads "Search the Health Care Worker Registry." That link opens the registry's public search page, hcwrpub.dph.illinois.gov." / IDPH Health Care Worker Registry, Resources: the link text "Search the Health Care Worker Registry" has href https://hcwrpub.dph.illinois.gov/Search.aspx (same page as the guide's https://hcwrpub.dph.illinois.gov/search.aspx, which returns 200); under "Health Care Worker Registry": "Verifications can be made by contacting us or this Web site." Same scope (anyone checking a worker; IDPH, Illinois).
- "The search page says "Last name is required" and tells you to type "just the first few letters of the last name and the first few letters of the first name"." / hcwrpub.dph.illinois.gov/search.aspx (no heading; under "Worker Registry Home"): "To see information on a specific person: type just the first few letters of the last name and the first few letters of the first name, then click on the "Search" button. ... Last name is required." Both quotations exact. Same scope (any person searching the public registry). Ending the quotation without the source's ", then click..." drops no limit.
- Link: the one new link (hcwrpub.dph.illinois.gov/search.aspx) is external and live; no internal link changed, and the guide's internal links are unchanged from the audited main version.
- Recommended addition (not a defect): the same search page says "The ability to search by social security number has been removed in an effort to prevent identity theft. However, once the individual is selected you may type in their social security number and verify that it is the correct number. If you are accessing this site to verify a health care worker for employment purposes, please print the screen with that individual's specific information, showing that the social security number has been verified." Scope: anyone verifying a worker "for employment purposes", which includes a family hiring a caregiver directly; the guide could add that step in that sentence's scope.
- Outside this page (not a correction to it): the same commit adds a 3,032-line certificate bundle, .ilga-bundle.pem, at the repository root. It is not under the publish directory (_dist), so it does not reach the site, but it is a stray file in a review pull request against main and should be dropped from the branch before packaging.

Corrections verified

Corrections applied: claude/partner-fixes-20261210 87ce5ca, 2026-12-10, cse_014eaiScvqeZQZAHyVC7tviE (the recommended addition: verify the number and print the screen for an employment check).

## Reader check 2026-12-10

Independent reader, branch claude/partner-fixes-20261210 at 87ce5ca. quotecheck: 16 quotations, 16 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 6 cited pages, 0 unreadable. The commit changes one paragraph under "If you hire directly, the check is yours to make" by adding three sentences (the same text in build-guides.py and _dist); no link was added or changed. I read https://hcwrpub.dph.illinois.gov/search.aspx myself today.

- "Once you select a worker, it says you may type in their Social Security number to confirm it is the correct one," / search.aspx (no heading; under "Worker Registry Home"): "However, once the individual is selected you may type in their social security number and verify that it is the correct number." Same scope (anyone using the public registry search); a paraphrase, no quotation marks, faithful.
- "and that anyone checking a worker "for employment purposes" should print the screen showing the verified number and keep it in that worker's employment file." / same page: "If you are accessing this site to verify a health care worker for employment purposes, please print the screen with that individual's specific information, showing that the social security number has been verified. ... This screen print should be kept in the individual's employment file." Quotation exact; same scope (a person verifying a worker for employment purposes); the guide keeps that limit in the sentence.
- "A family hiring a caregiver directly is checking for that purpose." / IDoA in-home care page, "Hiring Caregivers": "If you hire a caregiver directly, you should check the IDPH Healthcare Worker Registry to ensure the caregiver is eligible to work in-home care." Same scope (a family hiring directly, checking eligibility to work for it is an employment check); the sentence does not widen the source.
- Links: the commit adds or changes no link; internal links (illinois-community-care-program, illinois-elder-abuse-reporting, illinois-home-care-ombudsman-program, levels-of-senior-care-explained, /guides/, /) are unchanged from the earlier check. The stray .ilga-bundle.pem noted at 3a7e0c8 is no longer on the branch (removed in 6001c92).

Corrections verified

Reader: agent in cse_014eaiScvqeZQZAHyVC7tviE
Corrections verified: 2026-12-10, agent in cse_014eaiScvqeZQZAHyVC7tviE (commits 3a7e0c8 and 87ce5ca on claude/partner-fixes-20261210, PR #257).
