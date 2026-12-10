# Independent review: couple-different-care-needs-assisted-living-illinois

Page as it stands at commit dcd6d84 on main, built page `_dist/guides/couple-different-care-needs-assisted-living-illinois/index.html`. Read on 2026-12-10.

Checker run: `quotecheck.py` reported 1 of 20 quotations found and 19 NOT FOUND (plus 1 short term NOT FOUND). It could not read 7 of the 8 cited pages: all seven ftp.ilga.gov pages came back HTTP 000. The cause was the server's TLS chain, which leaves out the Sectigo OV R40 intermediate. I fetched that intermediate from its published AIA URL and added it to the trust bundle, with verification still on. I then read all seven pages myself (210 ILCS 9/10, 9/75, 9/150; 77 Ill. Adm. Code 295.200, 295.4010, 295.2030; 20 ILCS 105/4.04) and searched for every quotation character for character, with whitespace normalised. **All 21 quotations are FOUND verbatim on a cited page.** None is a near match. (Future runs: the checker needs the Sectigo intermediate to read ilga.gov.)

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | "Units shall be maintained for single occupancy except in cases in which 2 residents choose to share a unit." | Illinois assisted living; two residents (the parents) | 210 ILCS 9/10 Definitions, "Assisted living establishment", item (4), physical environment; repeated in 295.200. This sentence is in the assisted living definition only, not in the shared housing definition | same (the guide attributes it to the assisted living definition) |
| 2 | "individual living units" | assisted living definition | 9/10 and 295.200, assisted living establishment (4) | same |
| 3 | "services consistent with a social model … his or her own home" | the Act's model for AL and shared housing | 9/10, assisted living definition item (1) | same |
| 4 | "However, a facility licensed under any of those Acts may convert distinct parts of the facility to assisted living." | nursing home campus | 9/10 exclusion (2): Nursing Home Care Act, SMHRA, ID/DD, MC/DD facilities | same (the guide names the nursing home case) |
| 5 | "a life care facility may apply under this Act to convert sections of the community to assisted living" | life care communities | 9/10 exclusion (9) | same |
| 6 | "A supportive living facility as described in Section 5-5.01a of the Illinois Public Aid Code." | SLP settings fall outside the Act | 9/10 exclusion (12) | same |
| 7 | "a written service plan shall be developed and mutually agreed upon by the establishment and the resident." | each resident | 295.4010(a) Service Plan, "Based on the physician's assessment and establishment evaluation" | same |
| 8 | "shall serve as a basis for the service delivery contract between the provider and the resident" | each resident | 295.4010(d) | same |
| 9 | Plan "reviewed at least once a year" | each resident | 295.4010(d): "reviewed annually, or more often as the resident's condition, preferences, or service needs change" | same |
| 10 | "The service plan shall be reviewed and revised if necessary immediately after a significant change in the resident's physical, cognitive, or functional condition" | the parent whose condition changed | 295.4010(e) | same |
| 11 | "the other parent's plan is not part of that review" | the other parent | 295.4010(e) is about the resident whose condition changed. 295.4010(d) separately requires review when a resident's "service needs change" | same as worded ("that review"); see Recommended addition 1 |
| 12 | "The base rate to be paid by the resident and a description of the services to be provided as part of this rate" | each parent's contract, AL/SH | 295.2030(a)(7) Establishment Contracts | same |
| 13 | "The fee schedules outlining the cost of any additional services" | same | 295.2030(a)(9) | same |
| 14 | "A description of the process through which the contract may be modified, amended, or terminated" | same | 295.2030(a)(10) | same |
| 15 | "A statement that medical assistance under Article V or Article VI … not available for payment for services provided in an establishment", glossed as "in a licensed assisted living or shared housing establishment, Illinois Medicaid will not pay either parent's bill" | licensed AL/SH establishments in Illinois; both parents | 295.2030(a)(16); "establishment" = AL or SH establishment (Part 295). The guide separately sends readers to the SLP for the Medicaid-funded setting | same |
| 16 | No Illinois law or rule read sets a second-person price ("could not find") | Illinois | Nothing in 9/10, 9/75, 9/150, 295.200, 295.2030 or 295.4010 sets a price. 295.2030 requires only that the rates be stated | holds |
| 17 | "No individual shall be accepted for residency or remain in residence if the establishment cannot provide or secure appropriate services" | each individual | 9/75(a) Residency requirements; the sentence goes on with licence/staff limbs, and the conditions follow in (c) | same |
| 18 | "Residency shall be terminated when services available to the resident … needs of the resident." | each resident | 9/75(e) | same |
| 19 | "The establishment shall notify the resident and the resident's representative, if any, …" | each resident | 9/75(e) | same |
| 20 | Hospice exception applies to "the listed conditions only" | terminally ill resident, hospice coordinated by licensed hospice or home-health-agency professional, all parties agree | 9/75(f): "Subsection (d) of this Section shall not apply…" ((d) = conditions in (c)); not (e) | same |
| 21 | "A statement detailing the admission and residency termination criteria and procedures as set forth in the Act and this Part" | each contract | 295.2030(a)(17) | same |
| 22 | "No person shall be accepted for residency or remain in residence if the person's mental or physical condition has so deteriorated …" | an establishment that runs an Alzheimer and dementia program; the parent with dementia | 9/150(c) Alzheimer and dementia programs | same |
| 23 | Assessment "shall occur prior to acceptance for residency, annually, and at such time that a change in the resident's condition is identified by a family member", staff or the resident's clinician | residents in such a program | 9/150(c): "…family member, staff of the establishment, or the resident's physician, physician assistant, or advanced practice registered nurse" | same ("clinician" is a fair paraphrase outside the quotation marks) |
| 24 | "Individuals and families who are considering long-term care facility placement as a long-term care option" (checker FOUND) | families before a move | ilaging.illinois.gov LTC Ombudsman, "The Services Provided are Free of Charge" | same |
| 25 | That page "does not mention assisted living" | — | page text read today: no "assisted" anywhere | holds |
| 26 | Senior HelpLine 1-800-252-8966 (711 TRS) | Illinois | same page header: "Senior HelpLine: 1-800-252-8966 (711 TRS)" | holds |
| 27 | "investigate and resolve complaints made by or on behalf of residents of long term care facilities, supportive living facilities, and assisted living and shared housing establishments" | Illinois Ombudsman Program | 20 ILCS 105/4.04(c): "The administrative rules shall include the responsibility of the Office and designated regional programs to investigate…" | same. The guide's question to the HelpLine about pre-move help is hedged as a question, which is correct, because the statute speaks of complaints |
| 28 | Every AL contract must tell residents about the Senior HelpLine and Ombudsman Program | AL/SH contracts | 295.2030(a)(11): notice "for assistance with complaint resolution" | same |
| 29 | Act's definition excludes "twelve kinds of building" | — | 9/10 exclusions (1)–(12) | holds |
| 30 | "one campus can hold both a nursing home license and an assisted living license" | campus | 9/10 exclusion (2) convert-distinct-parts sentence | same, framed as "ask" |
| 31 | SLP settings "follow that program's own rules" | SLP | 9/10 exclusion (12); SLP guide on main | same |
| 32 | Medicaid nursing-home guide "does not say how those rules apply when the other parent lives in assisted living" | — | /guides/illinois-medicaid-long-term-care on main: speaks only of a spouse "at home" | holds; see Recommended addition 2 |
| 33 | "could not verify": SLP couples; whether a spouse without dementia may live in a memory care unit | — | none of the cited pages addresses either | holds |
| 34 | Involuntary move-out guide explains "written-notice and appeal process" | — | that guide on main (30 days' written notice, right to appeal) | holds |
| 35 | Link targets: /, /guides/, /sourcing/, /#assessment, illinois-life-plan-contracts, illinois-supportive-living-program, assisted-living-quote-checklist-illinois, illinois-assisted-living-involuntary-move-out, illinois-memory-care-assisted-living, illinois-medicaid-long-term-care | — | all exist in _dist on main; #assessment anchor present on home page; page in sitemap | holds |
| 36 | All 8 external source URLs | — | all return 200 (ilga.gov once the chain is completed) | holds |
| 37 | Sources current | — | 9/75 last amended eff. 1-1-26; 9/150 eff. 7-24-26; the quoted text matches the current text | holds |

## Required corrections

None. Every quotation matches its source character for character. No claim is used outside its source's scope.

## Recommended additions (Improve; not defects)

1. **The other parent's plan when the spouse's health changes** (section "Each parent has their own service plan and contract", after "the other parent's plan is not part of that review"). Source: 77 Ill. Adm. Code 295.4010(d), Service Plan: "The service plan, which shall be reviewed annually, or more often as the resident's condition, preferences, or service needs change, shall serve as a basis for the service delivery contract between the provider and the resident". Scope: each resident of an Illinois AL/SH establishment. Suggested sentence: "If the change means the other parent now needs help their spouse used to give, the rules also call for that parent's plan to be reviewed 'more often as the resident's condition, preferences, or service needs change'; ask for it."
2. **Spouse in assisted living when the other enters a nursing home** (section "If one parent needs a nursing home"). Source: 42 U.S.C. 1396r-5(h)(1), Definitions: "The term 'institutionalized spouse' means an individual who— (A) is in a medical institution or nursing facility … and (B) is married to a spouse who is not in a medical institution or nursing facility"; (h)(2): "The term 'community spouse' means the spouse of an institutionalized spouse." Scope: federal Medicaid spousal-impoverishment rules, which apply to Illinois nursing home Medicaid. Under 210 ILCS 9/10 exclusion (2), an Illinois assisted living establishment is not a Nursing Home Care Act facility. Suggested sentence: "Federal law defines the protected spouse as the spouse of someone in a nursing facility who is married to 'a spouse who is not in a medical institution or nursing facility'; it does not limit this to a spouse living in the family home. Ask the DHS caseworker to confirm how this applies to a parent in assisted living." Keep the existing hedge.
3. **Rent or fee change after one parent moves out or dies** (the question list in "How a second person is priced"). Source: 77 Ill. Adm. Code 295.2030(b)(4), Establishment Contracts: the contract shall include "The establishment's responsibility to provide at least 30 days written notice before the effective date of any change in a fee or charge. A licensee is not required to provide 30 days written notice of increase to a resident whose service needs change, as documented in the resident's service plan". Scope: each resident's AL/SH contract in Illinois. Suggested sentence: "Each parent's contract must promise at least 30 days' written notice before any fee change, except an increase because that parent's own service needs changed."

Quotations checked: 21. Claims scope-checked: 37. Scope defects: 0. Corrections required: 0.

Verdict: publish-ready

Reader: agent in cse_014eaiScvqeZQZAHyVC7tviE

Corrections applied: claude/accuracy-20261210-2 5776dbb, 2026-12-10, cse_014eaiScvqeZQZAHyVC7tviE (additions 1 and 3; addition 2 not applied: its only source, 42 U.S.C. 1396r-5, is on a host the citation gate does not allow; PR #258).

## Reader check 2026-12-10

Commit 5776dbb on claude/accuracy-20261210-2, read in a fresh clone. quotecheck.py again could not read the 7 ftp.ilga.gov pages (HTTP 000, incomplete TLS chain); I read 295.4010 and 295.2030 myself over HTTPS with the proxy CA bundle plus ops/certs/sectigo-public-server-authentication-ca-ov-r40.pem, verification on. Both new quotations are FOUND character for character. The commit adds no links; the other changes are only dates (byline, "read ... on 10 December 2026", footer, dateModified, sitemap lastmod).

- "If the change means the other parent now needs help their spouse used to give, the same rules say each plan is reviewed at least once a year "or more often as the resident's condition, preferences, or service needs change", so ask the community to review that parent's plan too." Source: 77 Ill. Adm. Code 295.4010(d), Section 295.4010 Service Plan: "The service plan, which shall be reviewed annually, or more often as the resident's condition, preferences, or service needs change, shall serve as a basis for the service delivery contract between the provider and the resident". Same scope: each resident of an Illinois assisted living or shared housing establishment; the guide applies it to the other parent as a resident. "At least once a year" is a fair rendering of "annually, or more often", and "the same rules" correctly points to 295.4010.
- "Section 295.2030 also makes each contract state "The establishment's responsibility to provide at least 30 days written notice before the effective date of any change in a fee or charge."" Source: 77 Ill. Adm. Code 295.2030(b)(4), Section 295.2030 Establishment Contracts, (b) "The establishment contract shall also include: ... 4) The establishment's responsibility to provide at least 30 days written notice before the effective date of any change in a fee or charge." Same scope: each Illinois AL/SH contract; the guide correctly says it is a contract term.
- "The rule adds that this notice is not required for an increase to a resident whose service needs change, as documented in that resident's service plan." Source: same item: "A licensee is not required to provide 30 days written notice of increase to a resident whose service needs change, as documented in the resident's service plan". Same scope: the resident whose own service needs changed.
- "Each parent has their own contract, so this applies to each parent's fees separately." Source: 295.2030(a): "A contract between an establishment and a resident ..."; the exception in (b)(4) is tied to "the resident's service plan". Same scope: per resident, so one parent's needs-based increase does not lift the notice for the other parent's fees.

Corrections verified

Reader: agent in cse_014eaiScvqeZQZAHyVC7tviE
Corrections verified: 2026-12-10, agent in cse_014eaiScvqeZQZAHyVC7tviE (commit 5776dbb on claude/accuracy-20261210-2, PR #258).
