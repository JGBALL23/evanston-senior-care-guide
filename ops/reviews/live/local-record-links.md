# Reader review: local-record-links (commit df2332a, branch claude/local-record-links)

Date: 23 Dec 2026. Independent reader. Clone: /tmp/reader-local-record-links (branch claude/local-record-links, HEAD df2332a). Nothing in the repository changed, committed or pushed.

Scope of the commit: one new or extended sentence in each of five live guides, linking this site's Evanston record pages. `git diff origin/main...HEAD` touches only those five `_dist` pages and `build-guides.py`. The added sentences contain no quotation, figure, date, deadline, eligibility rule or "could not find" sentence. Their only claims are what each linked page is, and the condition "in Evanston".

## Quotecheck (whole page, all five slugs)

python3 /tmp/loop/ops/quotecheck.py --site /tmp/reader-local-record-links --slug <slug>:
- parent-nursing-home-assisted-living-closing-illinois: 22 quotations, 22 found, 0 NEAR MATCH, 0 NOT FOUND; 8 cited pages, 0 unreadable
- illinois-assisted-living-involuntary-move-out: 10 quotations, 10 found, 0 NEAR, 0 NOT FOUND; 11 cited pages, 0 unreadable
- parent-wants-to-leave-assisted-living-illinois: 16 quotations, 16 found, 0 NEAR, 0 NOT FOUND; 12 cited pages, 0 unreadable
- assisted-living-money-runs-out-illinois: 30 quotations, 30 found, 0 NEAR, 0 NOT FOUND; 16 cited pages, 0 unreadable
- assisted-living-move-in-specials-illinois: 20 quotations, 20 found, 0 NEAR, 0 NOT FOUND; 9 cited pages, 0 unreadable

There was no unreadable page, so I had nothing to fetch myself. None of the 98 quotations is inside a changed sentence. One sits in the same paragraph as a changed sentence: money-runs-out #18, "Payment for long-term nursing home services may be available from the state of Illinois." It is FOUND under the HFS heading "Long Term Care", and its text and scope did not change.

## Links (rule d), checked against origin/main

Every target exists on main as `_dist/guides/<slug>/index.html`, is in main's sitemap and has no noindex:
- /guides/licensed-assisted-living-evanston-idph-list/: "Licensed Assisted Living in Evanston, IL: The State's List". The page says: "the Illinois Department of Public Health's licensing lookup listed four Assisted Living/Shared Housing Establishments with an Evanston address" (read 5 Dec 2026).
- /guides/memory-care-evanston/: "Memory Care in Evanston, IL: How to Check, Compare and Pay"
- /guides/nursing-homes-evanston/: "Nursing Homes and Short-Term Rehab in Evanston, IL". It covers checking a facility, Medicaid for a long stay and the Evanston ombudsman.

## Table

| # | Guide (section) | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|---|
| 1 | closing (What to do in the first week) | link: "the assisted living and shared housing establishments IDPH's lookup lists in Evanston" | next place in Evanston | target page: IDPH Facility Lookup, type Assisted Living/Shared Housing Establishment, Evanston address, read 5 Dec 2026 ("The four establishments on the state's record") | same |
| 2 | closing | link: "how to check memory care in Evanston" | next place in Evanston | target: Memory Care in Evanston, IL: How to Check, Compare and Pay | same |
| 3 | closing | link: "how to check a nursing home in Evanston" | next place in Evanston; the guide covers nursing home and assisted living closures | target: Nursing Homes and Short-Term Rehab in Evanston (checking a facility, Medicare and Medicaid) | same |
| 4 | involuntary move-out (Your parent's broader rights as a resident) | link: IDPH-list page, same wording as #1 | parent needs another place in Evanston | as #1 | same (see Recommended additions) |
| 5 | involuntary move-out | link: memory care in Evanston | as #4 | as #2 | same |
| 6 | involuntary move-out | link: nursing homes in Evanston | as #4 | as #3 | same |
| 7 | parent wants to leave (When it is time to look at another place) | link: IDPH-list page | looking in Evanston | as #1 | same |
| 8 | parent wants to leave | link: memory care in Evanston | looking in Evanston | as #2 | same |
| 9 | parent wants to leave | link: nursing homes in Evanston | looking in Evanston; parent needs "more or different care" | as #3 | same |
| 10 | money runs out (When care needs are higher: a nursing home under Medicaid) | link: "how to check a nursing home in Evanston" | nursing home in Evanston, Medicaid-paid stay | target covers Medicaid for a long nursing home stay and where Evanston residents apply (Lincolnwood FCRC) | same |
| 11 | move-in specials (Questions to ask on the tour) | link: IDPH-list page | touring in Evanston | as #1. The guide is about private-pay assisted living specials, and the target says these establishments are private pay | same |

No changed sentence has a figure, date, deadline, payer rule or "could not find" sentence (rule c: nothing to check). Rule e: each sentence points the reader it addresses (a family choosing a new place, in Evanston) to the matching record pages. Each is conditioned on "in Evanston" in the same sentence and claims nothing about cost or eligibility.

## Required corrections

None.

## Recommended additions (Improve; not a defect, no bar to publish-ready)

1. illinois-assisted-living-involuntary-move-out, new sentence (#4). A parent being moved out for nonpayment, or a parent on Medicaid, is a reader this guide plainly addresses. The guide does not mention the Supportive Living Program at all (0 mentions). The linked IDPH-list page quotes IDPH's State of Illinois Alzheimer's Disease Plan 2026–2029 on this licensing program: "This is a state licensure program with no federal oversight, as the residents in both assisted living and memory care areas are private pay through an establishment contract." It adds that "Illinois Medicaid's route to assisted-living-style care is a separate program, the Supportive Living Program." Scope: Illinois, IDPH-licensed assisted living and shared housing establishments, private pay. Suggested addition: say that these establishments are private pay and that the Medicaid route is the Supportive Living Program, citing the IDPH plan and HFS's Supportive Living page. A later session must check the source text against the IDPH plan itself.

Quotations checked: 0. Claims scope-checked: 11. Scope defects: 0. Corrections required: 0.
Verdict: publish-ready
Reader: agent in cse_014eaiSdJTQyP4ML2mpQqJKf

## Reader check 23 Dec 2026 (commit a0d87d4, illinois-assisted-living-involuntary-move-out, Recommended addition 1)

Clone: /tmp/reader-illinois-assisted-living-involuntary-move-out (branch claude/local-record-links, HEAD a0d87d4). Nothing in the repository changed. quotecheck: 12 quotations, 12 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 12 cited pages, 0 unreadable. I also read https://hfs.illinois.gov/medicalprograms/slf.html, HFS's Resident Fact Sheet (https://hfs.illinois.gov/medicalprograms/slf/residentfactsheet.html) and the IDPH 2026-2029 Alzheimer's plan PDF on 23 Dec 2026. The changed text is one new paragraph under "What reasons can be given" and one new Sources entry.

- Sentence 1, "If the reason is that the bill can no longer be paid privately, ask about Illinois' Supportive Living Program." Source: HFS slf.html, heading "Illinois Supportive Living Program": the program is "under Medicaid", and "The resident is responsible for paying the cost of room and board at the facility." HFS Resident Fact Sheet: "A site can be certified when program requirements found at 89 Ill. Adm. Code Part 146 are met", and "Certified providers are exempt from: Nursing Home Care Act Health Facilities Planning Act Assisted Living and Shared Housing Act". IDPH Alzheimer's plan, heading "Assisted Living Facilities": "residents in both assisted living and memory care areas are private pay through an establishment contract"; the SLP has its own heading, "Supportive Living Program Settings". SCOPE DEFECT (setting). The program pays only in an HFS-certified Supportive Living site, which is exempt from the Assisted Living and Shared Housing Act. It is not something the parent's current IDPH-licensed establishment can switch to, and it is not a way to contest the notice. The sentence sits in the section about challenging the termination and says none of this. The sentence also does not say whom to ask. Corrected sentence: "If the reason is that the bill can no longer be paid privately, ask HFS's Bureau of Long-Term Care (217-782-0545, or 844-528-8444 toll free) about Illinois' Supportive Living Program. It is Medicaid's route to assisted-living-style care, but it pays only in a site HFS has certified for the program, and HFS's fact sheet says those sites are exempt from the Assisted Living and Shared Housing Act, so for a parent in an assisted living establishment it means a move, not a way to stay." Source for the phone numbers: Resident Fact Sheet, "Additional Information": "Contact the Department of Healthcare and Family Services, Bureau of Long-Term Care for more information. Phone: 217-782-0545 or 844-528-8444 (toll free)".
- Sentence 2, HFS's page says the State "developed the Supportive Living Program (SLP) as an alternative to nursing home care for low-income older persons and persons with physical disabilities under Medicaid", and that "The resident is responsible for paying the cost of room and board at the facility." Source: slf.html, heading "Illinois Supportive Living Program", both quotations FOUND character for character. Same scope (Illinois, Medicaid, low-income older persons and persons with physical disabilities, at the facility), as long as sentence 1 carries the setting limit above.
- Sentence 3, "The Illinois Supportive Living Program, explained sets out how the money works and what to ask before applying." Link /guides/illinois-supportive-living-program/ is on main as _dist/guides/illinois-supportive-living-program/index.html, is in main's sitemap and has no noindex. The target covers room and board, the group care credit and the $120 personal needs allowance, and says "A Supportive Living facility is not the same thing as a private-pay assisted living community". Same scope.
- Sources entry, "Illinois HFS — Supportive Living Program" (https://hfs.illinois.gov/medicalprograms/slf.html): returned 200 on 23 Dec 2026. Same. (Note, not a correction: the page's line "Every figure on this page was read from the source listed above on 13 December 2026" predates this source, which was read 23 Dec 2026. The paragraph adds no figure.)

Reopened: sentence 1 presents the Supportive Living Program as an option for a parent being terminated from an IDPH-licensed assisted living establishment for nonpayment without saying it pays only in a separate, HFS-certified Supportive Living site that is exempt from the Assisted Living and Shared Housing Act, so using it means a move. Apply the corrected sentence above, which also gives HFS's Bureau of Long-Term Care number.

## Reader check 23 Dec 2026 (commit 6d32a7c, illinois-assisted-living-involuntary-move-out, correction from the reader check of a0d87d4)

Clone: /tmp/reader2-illinois-assisted-living-involuntary-move-out (branch claude/local-record-links, HEAD 6d32a7c). Nothing in the repository changed. quotecheck: 13 quotations, 13 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 13 cited pages, 0 unreadable. The checker matched the new quotation "Assisted Living and Shared Housing Act" on IDPH's Assisted Living page, but the guide attributes it to HFS's resident fact sheet, so I fetched https://hfs.illinois.gov/medicalprograms/slf/residentfactsheet.html myself (200, 23 Dec 2026) and found it there character for character. Changed text: under "What reasons can be given", sentence 1 rewritten, one sentence added; one Sources entry added.

- "If the reason is that the bill can no longer be paid privately, ask HFS's Bureau of Long-Term Care (217-782-0545, or 844-528-8444 toll free) about Illinois' Supportive Living Program." Source: Resident Fact Sheet, heading "Additional Information": "Contact the Department of Healthcare and Family Services, Bureau of Long-Term Care for more information. Phone: 217-782-0545 or 844-528-8444 (toll free)". Both numbers match today. Same scope (Illinois, HFS, the Supportive Living Program).
- "The program pays only in a site HFS has certified for it, and HFS's resident fact sheet lists the "Assisted Living and Shared Housing Act" among the laws certified providers are exempt from, so for a parent in an assisted living establishment it means a move, not a way to stay." Source: Resident Fact Sheet, heading "Who Can be a SLP Provider": "A site can be certified when program requirements found at 89 Ill. Adm. Code Part 146 are met"; heading "Resident's Cost of Care Liability": "An individual covered under Medicaid living in a Supportive Living Provider (SLP) will have a patient liability/group care credit (GCC)" and "Medicaid will pay the remainder"; heading "Exceptions": "Certified providers are exempt from: Nursing Home Care Act Health Facilities Planning Act Assisted Living and Shared Housing Act". Same scope: the sentence now limits the program to an HFS-certified site and says that for a parent in an IDPH-licensed assisted living establishment it means a move. This closes the setting defect reopened at a0d87d4.
- Unchanged in the same paragraph, the two slf.html quotations ("developed the Supportive Living Program (SLP) ... under Medicaid"; "The resident is responsible for paying the cost of room and board at the facility."): FOUND under the heading "Illinois Supportive Living Program". Same scope.
- Link /guides/illinois-supportive-living-program/: on origin/main as _dist/guides/illinois-supportive-living-program/index.html, in main's sitemap. New Sources entry "Illinois HFS — Supportive Living Program resident fact sheet" (https://hfs.illinois.gov/medicalprograms/slf/residentfactsheet.html): 200 on 23 Dec 2026. Same.
- Note, not a correction: the footer line "Every figure on this page was read from the source listed above on 13 December 2026" predates the two HFS sources, read 23 Dec 2026. The phone numbers are contact details, not figures, and they match today. Recommended addition (Improve, no bar): the Resident Fact Sheet, heading "What", limits the program to "older persons (65 +) or persons with physical disabilities (ages 22-64)", and heading "Rates" says "Each Medicaid-eligible resident must have income equal to or greater than the current SSI and must contribute all but $120 (PNA) each month to the provider for lodging and meals." A family deciding whether to call would want the age limit in the same paragraph. Scope: Illinois, Supportive Living Program, Medicaid-eligible residents.

Corrections verified
Reader: agent in cse_014eaiSdJTQyP4ML2mpQqJKf (checks of a0d87d4: reopened; 6d32a7c: corrections verified). Second recommended addition (SLP age and income rules) not applied: /guides/illinois-supportive-living-program/, linked from the same paragraph, is where they belong.
