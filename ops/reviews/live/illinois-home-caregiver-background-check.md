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

## Reader check 2026-12-16

Independent reader, branch claude/home-care-dementia-training at eea10d2 (ACQ-1223). quotecheck: 21 quotations, 21 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 9 cited pages, 0 unreadable. The commit adds one section, "If your parent has dementia: the training Illinois requires of agency staff" (two paragraphs, quotations 9-13), three sources and the review date; nothing else in the text changed. I read today myself: IDPH Guidance for Common Deficiency Findings (200) and 77 Ill. Adm. Code 973.100, 973.120, 973.130, 973.140 on ftp.ilga.gov (200, with the ILGA intermediate the checker uses).

| Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|
| IDPH guidance: "Staff with direct access to clients with Alzheimer's disease or related dementia must complete minimally six hours of initial training in the first 60 days of employment with the dementia related topics listed below." | staff of home services and home nursing agencies with direct access to clients with dementia | IDPH guidance, "Initial Education Requirements" > "Admin. Code 245.71 (Home Services ONLY) & 973.140 (Home Services and Home Nursing) compliance" | same (exact; the guide adds the rule's hire-date limit in the next sentence) |
| 973.140 applies it to staff "hired after June 2, 2019" | direct-access staff hired after that date | 973.140(c): "Staff with direct access to clients with Alzheimer's disease or a related dementia hired after June 2, 2019 shall complete a minimum of 6 hours of initial training in the first 60 days of employment" | same |
| Topics "Effectively communicating with individuals with dementia", "Safe environments (e.g., wandering)" | the rule's curriculum | 973.140(e)(2) and (e)(6), exact (the checker matched the first on the IDPH page; the rule has it word for word) | same |
| "It adds that such staff "shall receive 3 hours of advanced training ... each year"" | "such staff" = the staff just named, hired after June 2, 2019 | 973.140(f): "As of June 2, 2019, staff with direct access to clients with dementia shall receive 3 hours of advanced training ... each year. The initial six hours of training required in subsection (c) shall satisfy the annual training requirement for the staff member's first year of employment." (all direct-access staff, whatever their hire date) | SCOPE DEFECT (narrows: an aide hired before June 2019 also owes the 3 hours a year) |
| No six hours for someone with "at least six hours of comparable training in the year before being hired" | any comparable training | 973.140(d)(1): "Staff who received at least 6 hours of comparable training in compliance with licensure or certified training requirements within the year (previous 365 days) prior to being hired" | SCOPE DEFECT (drops the limit "in compliance with licensure or certified training requirements") |
| "The rule is written for licensed providers: its applicability section names entities licensed under the Home Health, Home Services, and Home Nursing Agency Licensing Act, among others." | licensed providers | 973.120(a): "Entities covered by the Act and this Part include, but are not limited to, health care facilities licensed or certified by the Assisted Living and Shared Housing Act; Nursing Home Care Act; Home Health, Home Services, and Home Nursing Agency Licensing Act; and Hospice Program Licensing Act"; 973.100 defines "Entity" as a facility licensed under those four Acts | same ("among others" keeps "not limited to") |
| "It says nothing about a caregiver you hire directly, so ... ask that person what dementia training they have had." | family hiring directly | 973.100, 973.120: no provision for an individual hired by a family | same; advice fits the reader |
| "If you use an agency, IDPH's guidance says its training must be documented, so you can ask the agency ..." | any licensed agency | IDPH guidance: "All training must be documented with the following: ..." sits in the paragraph citing "(Section 245.71 c)", home services agencies only; the rule that covers every covered agency's dementia training is 973.140(g): "As of June 2, 2019, all required training shall be documented ... Alzheimer's disease and related dementias services employers shall maintain training records and make them available to the Department on request." | SCOPE DEFECT (the named source states it for home services agencies; attribute it to 973.140(g), which is cited) |
| Link "what Illinois requires of memory care in assisted living" -> /guides/illinois-memory-care-assisted-living/ | | on main (_dist/guides/illinois-memory-care-assisted-living/index.html; live 200); new external sources return 200 | same |

Required corrections:
1. Replace "It adds that such staff &ldquo;shall receive 3 hours ... each year&rdquo;." with: It adds that, as of June 2, 2019, all staff with direct access to clients with dementia, whenever they were hired, &ldquo;shall receive 3 hours of advanced training on caring for individuals with Alzheimer's disease and related dementias each year&rdquo;; for a new hire, the initial six hours count as the first year's training. Source: 973.140(f), quoted above.
2. Replace "It does not require the six hours of someone who already had at least six hours of comparable training in the year before being hired." with: It does not require the six hours of someone who, in the 365 days before being hired, already had at least six hours of comparable training taken to meet licensure or certified training requirements. Source: 973.140(d)(1), quoted above.
3. Replace "If you use an agency, IDPH&rsquo;s guidance says its training must be documented, so you can ask ..." with: If you use an agency, the rule says this training &ldquo;shall be documented&rdquo; and that the agency &ldquo;shall maintain training records and make them available to the Department on request&rdquo;, so you can ask the agency whether the aide it sends has completed the dementia training. Source: 973.140(g), quoted above.

Recommended additions (not defects; apply as Improve):
- 973.130(d), scope: any licensed entity providing dementia services, which includes a home care agency a family is choosing: "Materials defining the philosophy of the services, specific services offered, and behavior management tactics and drug therapies employed shall be provided to a resident or the resident's representative upon admission or enrollment to an entity, or earlier upon request". A family can ask for these before signing.
- 973.130(c), same scope: "The entity shall have a care plan for all clients or residents with an Alzheimer's disease or related dementias diagnosis."
- 973.140(c), scope: direct-access staff hired after June 2, 2019: the six hours fall "in the first 60 days of employment", so an aide in the first two months may not have finished them yet; the guide could say so where it suggests asking.

Quotations checked: 5. Claims scope-checked: 9. Scope defects: 3. Corrections required: 3.
Reopened: three scope defects in the new dementia-training section (annual 3 hours narrowed to post-2019 hires; exemption drops "in compliance with licensure or certified training requirements"; documentation rule attributed to IDPH guidance text written for home services agencies only, should cite 973.140(g)).
Reader: agent in cse_014eaiSbwiTLukVBwsRgmG5H
Corrections applied: claude/home-care-dementia-training e63a2d7, 16 Dec 2026, cse_014eaiSbwiTLukVBwsRgmG5H (3 scope defects, 3 recommended additions)
