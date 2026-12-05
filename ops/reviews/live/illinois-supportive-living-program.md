# Accuracy audit: illinois-supportive-living-program (live, main 4dc2468)

Audited 2026-11-26 by the ESCG worker (ACQ-133, cse_014eaiSf2v59RahpHN2G6JvZ). Sources read today (all 200): HFS SLP Resident Fact Sheet, HFS Provider Notice 21 Nov 2025 (prn251126a, room and board for 2026), HFS HCBS waivers page, HFS Supportive Living reimbursement page, HFS Cook County SLP sites, IDPH Dementia Capability in Illinois 2025 (PDF). Search Console read 25 Nov: 12 impressions, position 8.0.

quotecheck: 2 quotations, 2 FOUND, 0 unreadable; one "final punctuation" note is a comma where the guide's sentence continues.

| Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|
| Medicaid pays the cost of services in an approved SLF; resident pays room and board and a group care credit; keeps $120 PNA | Medicaid SLP resident | Fact sheet, "Resident's Cost of Care Liability" and "Rates" ("must contribute all but $120 (PNA)") | same |
| Room and board $874 single, $625.50 double, effective 1 January 2026 | all SLP residents, 2026 | Provider notice 21 Nov 2025 "Room and Board Amounts for 2026" | same |
| Adjusted each year with the Social Security increase | statewide | Notice: "based on the 2026 Social Security Income (SSI) increases"; fact sheet: "based on the annual Supplemental Security Income (SSI)" | same |
| Group care credit = countable income minus health insurance premiums, medical expenses, room and board, PNA; Medicaid pays the rest | Medicaid SLP resident | Fact sheet, cost of care liability | same |
| Most residents owe both; no GCC only when income equals SSI | SLP resident | Fact sheet: "The only time a SLP resident will not have a GCC is when their income is equal to the SSI amount." | same |
| "Dementia care setting that serves residents age 65+" | Cook County list | HFS Cook County, Operational SLF | same |
| "the DCS must provide three daily well-being checks and at least three daily scheduled activities,"; twenty DCS, more than 520 apartments | Illinois SLP DCS | IDPH 2025 report | same |
| No SLF in Evanston, Skokie, Wilmette, Niles, Morton Grove, Lincolnwood, Glenview, Park Ridge | Cook County list | Cook County page (0 matches for each town today) | same |
| Six Cook DCS; closest Asbury Court, Des Plaines; others far South Side or south suburbs; North Side sites not DCS | Cook County list | Cook page: Des Plaines, Tinley Park, Crestwood, Chicago Heights, 10450 S Michigan (Chicago), Hazel Crest | same |
| Bureau of Long-Term Care 217-782-0545, 844-528-8444 | | Fact sheet, Additional Information | same |
| Links: assisted-living-cost-illinois, does-medicare-pay-for-senior-care, illinois-pace-program, estate recovery, look-back | | on main | same |

## Recommended additions (not defects; applied as Improve)

- A1 (a family deciding whether the programme fits). Fact sheet, "What": "Affordable assisted living model administered by the Department of Healthcare and Family Services (HFS) that offers older persons (65 +) or persons with physical disabilities (ages 22-64) services to remain in a community setting." Scope: all SLP residents. The guide never says who the programme serves.
- A2 (a parent with savings). Fact sheet, "Resident's Cost of Care Liability": "Additionally, all excess resources will be counted towards the cost of care." Scope: Medicaid SLP resident. The guide's method counts income only.
- A3 (a parent with low income). Fact sheet, same heading: "The minimum income that a SLP participant can have should be equal to the SSI amount. This is to ensure they can pay for the room and board amount and receive their PNA." Scope: SLP participant. The guide says SSI is where the GCC ends, not that it is the floor.

Applied in PR #89 commit b95d5b2 (only this page changes; test.js 768/768; check-guides 2697/0; all tools suites pass; quotecheck 5/5). Awaiting an independent reader (task verify-live:illinois-supportive-living-program:b95d5b2).

Watch (not a correction): HFS published the 2026 room and board notice on 21 Nov 2025; no 2027 notice was found today. When it appears, the $874 and $625.50 figures and "effective 1 January 2026" need a figure refresh. The fact sheet (DCS rates "127%") and the reimbursement page ("150%") disagree; the guide states neither.

Quotations checked: 2. Claims scope-checked: 11. Scope defects: 0. Corrections required: 0.
Verdict: holds (three recommended additions applied for an independent reader to verify)

## Reader check 2026-11-26 (b95d5b2)

Independent reader, clone of claude/accuracy-20261125 at b95d5b2. quotecheck: 5 quotations, 5 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 6 cited pages, 0 unreadable. Fact sheet (https://hfs.illinois.gov/medicalprograms/slf/residentfactsheet.html) fetched and read in full today. The three changed sentences contain no links.

- A1, "What it is, and what it is not": "HFS's resident fact sheet says the programme "offers older persons (65 +) or persons with physical disabilities (ages 22-64) services to remain in a community setting."" Source, "What:": "Affordable assisted living model administered by the Department of Healthcare and Family Services (HFS) that offers older persons (65 +) or persons with physical disabilities (ages 22-64) services to remain in a community setting." Same scope: the whole programme, Illinois, attributed as the programme description. Recommended addition (not a defect): the next sentence under "What:" says the programme is for "persons who would otherwise need nursing facility care" (scope: all SLP residents). The guide never says this, so a family could read age alone as the test. Suggested text: "The fact sheet adds that the programme is for "persons who would otherwise need nursing facility care.""
- A2, "How the money actually works": "Savings count too: the fact sheet says "all excess resources will be counted towards the cost of care."" Source, "Resident's Cost of Care Liability" (which opens "An individual covered under Medicaid living in a Supportive Living Provider (SLP) will have a patient liability/group care credit (GCC)."): "Additionally, all excess resources will be counted towards the cost of care." The quotation is word for word, but the scope is wrong. The guide's own words "Savings count too" cover all savings. The source covers only "excess" resources of a Medicaid-covered resident, and the fact sheet does not say what makes a resource excess. SCOPE DEFECT. Corrected sentence: "Savings can count too: for a resident covered by Medicaid, the fact sheet says "all excess resources will be counted towards the cost of care." It does not say which savings count as excess, so ask HFS before you assume your parent's savings are safe or spent."
- A3, "How the money actually works": "That amount is also the floor. HFS says "The minimum income that a SLP participant can have should be equal to the SSI amount. This is to ensure they can pay for the room and board amount and receive their PNA." Ask the facility or HFS how your parent's income compares before you count on this setting." Source, "Resident's Cost of Care Liability": the same two sentences, word for word. The source's "Rates" section agrees: "Each Medicaid-eligible resident must have income equal to or greater than the current SSI". Same scope: SLP participant, Illinois, current SSI amount. The instruction to ask the facility or HFS fits the reader.

Quotations checked: 3. Claims scope-checked: 3. Scope defects: 1. Corrections required: 1.
Reopened: A2 "Savings count too" widens the fact sheet's "all excess resources" (Medicaid resident; "excess" is not defined) to all savings. Use the corrected sentence above. Recommended addition: "persons who would otherwise need nursing facility care".
Reader: agent in cse_014eaiSf2v59RahpHN2G6JvZ

Corrections applied: claude/accuracy-20261125 c2bac4b, 2026-11-26, cse_014eaiSf2v59RahpHN2G6JvZ (A2 rescoped as the reader wrote it; reader's addition on the programme's aim applied). Awaiting an independent reader (task verify-live:illinois-supportive-living-program:c2bac4b).

## Reader check 2026-11-26 (c2bac4b)

Independent reader, clone of claude/accuracy-20261125 at c2bac4b (commit changes only this page's paragraph text in build-guides.py and _dist). quotecheck: 6 quotations, 6 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 6 cited pages, 0 unreadable. Fact sheet (https://hfs.illinois.gov/medicalprograms/slf/residentfactsheet.html) fetched today (200) and read in full. The changed sentences contain no links.

- "What it is, and what it is not": "It adds that the aim is to serve "persons who would otherwise need nursing facility care." Age alone does not make a parent a fit." Source, "What:": "The aim of the Program is to preserve privacy and autonomy while emphasizing health and wellness for persons who would otherwise need nursing facility care." Quotation word for word, final period in the source. Same scope: the whole programme, Illinois, all SLP residents; "aim is to serve" fairly compresses "the aim ... for persons who"; "Age alone does not make a parent a fit" follows from the source naming the population as persons who would otherwise need nursing facility care in addition to the age groups. Same scope.
- "How the money actually works": "Savings can count too: for a resident covered by Medicaid, the fact sheet says "all excess resources will be counted towards the cost of care." It does not say which savings count as excess, so ask HFS before you assume your parent's savings are safe or spent." Source, "Resident's Cost of Care Liability" (opens "An individual covered under Medicaid living in a Supportive Living Provider (SLP) will have a patient liability/group care credit (GCC)."): "Additionally, all excess resources will be counted towards the cost of care." Quotation word for word. Scope now matches: Medicaid-covered resident, "excess" resources only, "can count" rather than all savings. The "could not find" claim holds: the fact sheet nowhere defines excess resources. The instruction to ask HFS fits: the fact sheet's "Additional Information" directs readers to the HFS Bureau of Long-Term Care (217-782-0545 or 844-528-8444), which the guide already lists. Same scope; this is the corrected sentence the previous reader wrote, applied verbatim.

Quotations checked: 2. Claims scope-checked: 4. Scope defects: 0. Corrections required: 0.
Reader: independent agent, 2026-11-26
Corrections verified
Reader: agent in cse_014eaiSf2v59RahpHN2G6JvZ

## Reader check 2026-12-04

Independent reader, clone of claude/accuracy-20261204 at c943b35 (commit changes only this page: one new paragraph under "Questions worth asking before you apply" and one new Sources entry, in build-guides.py and _dist). quotecheck: 7 quotations, 7 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 7 cited pages, 0 unreadable. HFS Provider Notice of 8 May 2026 (https://hfs.illinois.gov/medicalproviders/notices/notice.prn260508a.html) fetched today (200) and read in full; it is the whole source for the changed sentences. No internal links were added; the one new external link (the notice) resolves.

- "One rule to know before you sign: in a provider notice of 8 May 2026, HFS told Supportive Living providers that "any admission criteria requiring potential residents to pay privately for a set period prior to applying for Medicaid is not allowed"." Source, "Provider Notice issued 05/08/2026", "Supportive Living Program Medicaid Admission Requirements" (To: Supportive Living Program (SLP); Date: May 8, 2026): "This notice informs Supportive Living Program (SLP) providers that any admission criteria requiring potential residents to pay privately for a set period prior to applying for Medicaid is not allowed (42 CFR 447.15)." Quotation word for word; date and addressee correct. Same scope: Illinois SLP providers, potential residents applying for Medicaid, in force today.
- "The same notice says that if a person enters a Supportive Living facility as a private-pay resident and is later found to have been Medicaid-eligible at the time of admission, the facility has to refund any payment above the amount the Department of Human Services decides was the resident's share." Source, same notice: "Even if a person enters the SLP as a private pay resident and is later determined to have been Medicaid-eligible at the time of admission, the SLP would have to refund any payment in excess of the amount determined by the Department of Human Services (DHS) to be the resident's responsibility." Faithful paraphrase, not in quotation marks; condition (Medicaid-eligible at the time of admission), payer (private pay then Medicaid), setting (SLP) and the DHS-determined share all kept. Same scope.
- "If a Supportive Living facility asks your parent to pay privately for a set time before applying for Medicaid, ask it about that notice, or ask HFS's Supportive Living Program at HFS.SLF@illinois.gov." Source, same notice: "Questions regarding this notice should be directed to the Bureau of Long-Term Care Supportive Living Program via email at HFS.SLF@illinois.gov." Address correct; the trigger (a set private-pay period before applying) is the case the notice forbids; the reader addressed (a family whose parent is applying to an SLF) is the notice's "potential residents". Same scope.
- Sources entry "Illinois HFS Provider Notice, 8 May 2026 — Supportive Living Program Medicaid Admission Requirements": title and date match the notice. Same.

Recommended addition (not a defect; applied as Improve): the same notice says "CMS further states that SLP providers who choose to limit services to privately paying residents, even for a set period, cannot be a Medicaid provider. Since SLP is a Medicaid Program, this would result in the provider's SLP certification being withdrawn." Scope: Illinois SLP providers. A family pressed by a facility would act on knowing the consequence; the guide could add one clause such as "HFS adds that a provider that does this can lose its Supportive Living certification." Watch (not changed by this commit): the page footer says every figure was read on 18 October 2026, while the new paragraph was sourced later; a later session may update the review date.

Quotations checked: 1. Claims scope-checked: 4. Scope defects: 0. Corrections required: 0.
Reader: independent agent, 2026-12-04
Corrections verified

Reader: agent in cse_014eaiScTZ5XXpMqkfkYmgyp
Recommended addition applied: claude/accuracy-20261204 b07e6f5, 2026-12-04, cse_014eaiScTZ5XXpMqkfkYmgyp (cannot be a Medicaid provider; certification withdrawn). Footer date (18 Oct 2026, the library default) left unchanged: only the new paragraph was sourced today.

## Reader check 2026-12-04

Independent reader, clone of claude/accuracy-20261204 at b07e6f5 (commit changes only this page: one sentence added to the paragraph under "Questions worth asking before you apply", in build-guides.py and _dist). quotecheck: 8 quotations, 8 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 7 cited pages, 0 unreadable. HFS Provider Notice of 8 May 2026 (https://hfs.illinois.gov/medicalproviders/notices/notice.prn260508a.html) fetched today (200) and read in full. The changed sentence contains no links.

- "It adds that a provider that limits services to privately paying residents, even for a set period, "cannot be a Medicaid provider", and that this would lead to its Supportive Living certification being withdrawn." Source, "Provider Notice issued 05/08/2026", "Supportive Living Program Medicaid Admission Requirements" (To: Supportive Living Program (SLP); Date: May 8, 2026): "CMS further states that SLP providers who choose to limit services to privately paying residents, even for a set period, cannot be a Medicaid provider. Since SLP is a Medicaid Program, this would result in the provider's SLP certification being withdrawn." Quotation word for word (comma outside the quotation marks). Same scope: Illinois SLP providers, the private-pay-only/set-period case, in force today; "would lead to" fairly paraphrases "would result in" outside quotation marks. "It adds" is accurate in that the notice states it, though the notice credits the first half to CMS; not a scope defect (a later session may write "citing CMS" if wanted). The instruction that follows (ask the facility about the notice or email HFS.SLF@illinois.gov) is unchanged and still fits.

Quotations checked: 1. Claims scope-checked: 1. Scope defects: 0. Corrections required: 0.
Reader: independent agent, 2026-12-04
Corrections verified

Reader: agent in cse_014eaiScTZ5XXpMqkfkYmgyp
Corrections verified: 2026-12-04, independent reader agent (cse_014eaiScTZ5XXpMqkfkYmgyp), commits c943b35 and b07e6f5; PR #173.

## Reader check 2026-12-05 (366d682)

Independent reader (did not write the text), commit 366d682 on claude/search-titles-breadcrumbs-20261205, fresh clone at /tmp/reader-six-titles; no repository file changed. The commit changes only this page's title (title, og:title, headline; build-guides.py and _dist agree; description unchanged) and adds BreadcrumbList JSON-LD (Home and Care Guides, both on main and 200 today; last item the unchanged h1 and the page's own canonical URL). quotecheck: 8 quotations, 8 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 7 cited pages, 0 unreadable; whole output read. Body text unchanged.

- Title: "Illinois Supportive Living: Medicaid for Assisted-Living-Style Care". Sources: HFS Resident Fact Sheet (hfs.illinois.gov/medicalprograms/slf/residentfactsheet.html), under "Resident Fact Sheet": "What: Affordable assisted living model administered by the Department of Healthcare and Family Services (HFS) that offers older persons (65 +) or persons with physical disabilities (ages 22-64) services to remain in a community setting."; HFS Provider Notice issued 05/08/2026 (cited): "Since SLP is a Medicaid Program". Same scope: Illinois, Medicaid, the SLF setting ("assisted living model" = "Assisted-Living-Style"); "Medicaid for ... Care" matches the unchanged description "Illinois Medicaid pays for care, not room and board", and the person limits (65+, or 22-64 with a physical disability, who would otherwise need nursing facility care) are in the body as before. A title names the program; it states no eligibility rule beyond the source.

Corrections verified

Reader: agent in cse_014eaiSfFZqEGBSkmHRVzCYN
