# Reader review: couple-different-care-needs-assisted-living-illinois

Page: "Can a Couple Share Illinois Assisted Living if Only One Needs Care?" (build-guides.py, slug couple-different-care-needs-assisted-living-illinois), branch claude/couple-different-care-needs-illinois at commit 47b12cf, read in /tmp/reader-couple-different-care-needs-assisted-living-illinois. Reviewed 2026-12-02 by an independent reader. No file of the repository was changed.

Checker: `python3 /tmp/loop/ops/quotecheck.py --site /tmp/reader-couple-different-care-needs-assisted-living-illinois --slug couple-different-care-needs-assisted-living-illinois` reported 15 quotations, 15 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 1 short term (0 not found); 7 cited pages, 0 unreadable. The checker read the six ftp.ilga.gov pages from its cache (a plain curl to ftp.ilga.gov fails certificate verification here because the server does not send its Sectigo intermediate). I fetched all seven cited pages again myself on 2026-12-02 with full certificate validation (the CA bundle plus /tmp/loop/ops/certs/sectigo-public-server-authentication-ca-ov-r40.pem); all returned 200, and I read each quotation in its surrounding text:
- 210 ILCS 9/10 (definitions: "Assisted living establishment", its exclusions (1)-(12), "Shared housing establishment")
- 77 Ill. Adm. Code 295.200 (Definitions; the "Assisted living establishment" definition repeats the shared-unit sentence; "Service plan")
- 77 Ill. Adm. Code 295.4010 (Service Plan, (a)-(i))
- 77 Ill. Adm. Code 295.2030 (Establishment Contracts, (a)(1)-(19))
- 210 ILCS 9/75 (Residency requirements, (a)-(i))
- 210 ILCS 9/150 (Alzheimer and dementia programs, (a)-(g))
- IDoA, Advocacy: Long-Term Care Ombudsman Program (heading "The Services Provided are Free of Charge"; Senior HelpLine 1-800-252-8966 (711 TRS) in the page header)
For the scope check I also read 20 ILCS 105/4.04 (Illinois Act on Aging, Long Term Care Ombudsman Program), https://ftp.ilga.gov/ILCS/Ch%200020/Act%200105/002001050K4.04.html, and the linked guide /guides/illinois-medicaid-long-term-care/ on origin/main.

Links checked against main (origin/main): /guides/illinois-supportive-living-program/, /guides/assisted-living-quote-checklist-illinois/, /guides/illinois-assisted-living-involuntary-move-out/, /guides/illinois-memory-care-assisted-living/, /guides/illinois-medicaid-long-term-care/, /sourcing/ and / (with id="assessment") all exist on main. All seven external source URLs return 200.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| Q1 | "Units shall be maintained for single occupancy except in cases in which 2 residents choose to share a unit." (short answer and body) | Illinois assisted living; two residents (here a couple) sharing | Illinois "assisted living establishment" units; any 2 residents who choose (210 ILCS 9/10, definition of "Assisted living establishment"; also 77 IAC 295.200) | same |
| Q2 | "services consistent with a social model that is based on the premise that the resident's unit in assisted living and shared housing is his or her own home" | Illinois AL | Same, item (1) of the AL establishment definition (210 ILCS 9/10) | same |
| Q3 | "However, a facility licensed under any of those Acts may convert distinct parts of the facility to assisted living." | Illinois nursing homes | Facilities licensed under the Nursing Home Care Act, SMHRA 2013, ID/DD and MC/DD Acts (210 ILCS 9/10, exclusion (2)) | same (guide names only nursing homes, a subset) |
| Q4 | "A supportive living facility as described in Section 5-5.01a of the Illinois Public Aid Code." | Illinois SLP settings | Same, exclusion (12) (210 ILCS 9/10) | same as quoted; the sentence introducing Q3/Q4 is C-2 below |
| Q5 | "a written service plan shall be developed and mutually agreed upon by the establishment and the resident." | Each AL resident in Illinois | Same; based on physician's assessment and establishment evaluation (77 IAC 295.4010(a)) | same |
| Q6 | "shall serve as a basis for the service delivery contract between the provider and the resident" | Each AL resident | Same (77 IAC 295.200 "Service plan"; also 295.4010(d)) | same |
| Q7 | "The base rate to be paid by the resident and a description of the services to be provided as part of this rate" | Illinois AL contract | AL and shared housing establishment contracts (77 IAC 295.2030(a)(7)) | same |
| Q8 | "The fee schedules outlining the cost of any additional services" | Same | Same, (a)(9) | same |
| Q9 | "A description of the process through which the contract may be modified, amended, or terminated" | Same | Same, (a)(10) | same |
| Q10 | "No individual shall be accepted for residency or remain in residence if the establishment cannot provide or secure appropriate services" | Each individual AL resident | Same (210 ILCS 9/75(a)) | same |
| Q11 | "Residency shall be terminated when services available to the resident in the establishment are no longer adequate to meet the needs of the resident." | Each resident (one parent) | Same (210 ILCS 9/75(e)) | same |
| Q12 | "The establishment shall notify the resident and the resident's representative, if any, when there is a significant change ..." | Each resident and representative | Same (210 ILCS 9/75(e)) | same |
| Q13 | "No person shall be accepted for residency or remain in residence if the person's mental or physical condition has so deteriorated ..." | Residents of an AL/shared housing establishment's Alzheimer and dementia programme | Alzheimer and dementia programs (210 ILCS 9/150(c)) | same |
| Q14 | assessment "shall occur prior to acceptance for residency, annually, and at such time that a change in the resident's condition is identified by a family member" | Residents of such a programme | Same (210 ILCS 9/150(c)) | same |
| Q15 | Ombudsman Program serves "Individuals and families who are considering long-term care facility placement as a long-term care option" — offered to families choosing assisted living | Families deciding on Illinois assisted living | "long-term care facility" placement (IDoA page, "The Services Provided are Free of Charge"); the page never mentions assisted living, and the Illinois Act on Aging defines "Long Term Care Facility" as nursing-home-type facilities and lists assisted living separately (20 ILCS 105/4.04) | SCOPE DEFECT. Corrected: see C-3 |
| C1 | 77 IAC Part 295 repeats the shared-unit sentence | IDPH rules | Present verbatim in 295.200, "Assisted living establishment" definition | same |
| C2 | "Two kinds of building are outside this Act." | All buildings excluded | 210 ILCS 9/10 lists twelve exclusions from "assisted living establishment" (including hospitals, life care facility portions, hospice facilities, shared housing), not two | inaccurate. Corrected: see C-2 |
| C3 | One campus can hold both a nursing home licence and an AL licence | Illinois campuses | Inference from exclusion (2) convert clause | same (reasonable inference, stated as an ask) |
| C4 | SLP settings follow that programme's own rules | Illinois SLP | Exclusion (12) only shows they are outside this definition; the guide sends readers to the SLP guide and says to ask | same |
| C5 | Plan "reviewed at least once a year" | Each resident | "reviewed annually, or more often as the resident's condition, preferences, or service needs change" (295.4010(d)) | same |
| C6 | "the law does not set a price for a second person" (short answer); "The law sets no price for a second person" (What this guide could not verify) | All Illinois law | Only the sections read for this guide were checked; the body itself says "No Illinois law or rule read for this guide sets ..." | overstated "could not find". Corrected: see C-4 |
| C7 | Residency limits are written about each individual | Each parent separately | 9/75(a), (c), (d), (e) all speak of "the individual", "a person", "a resident" | same |
| C8 | Hospice exception applies only to the listed conditions, where all parties agree | Terminally ill residents receiving/qualifying for hospice | "Subsection (d) of this Section shall not apply to terminally ill residents ..." (9/75(f)) | same |
| C9 | A building wanting one parent to leave must follow written notice and appeal (linked guide) | Illinois AL | 9/75(e): "The requirements of subsection (c) of Section 80 shall then apply."; linked guide covers notice and appeal | same |
| C10 | Section 150 applies to an AL or shared housing establishment running an Alzheimer and dementia programme | Such programmes | 9/150(a), (f) | same |
| C11 | Assessment triggers: family member, "staff or the resident's clinician" | Programme residents | "staff of the establishment, or the resident's physician, physician assistant, or advanced practice registered nurse" (9/150(c)) | same (fair paraphrase) |
| C12 | "When one parent moves to a nursing home and the other stays in assisted living or at home, the Medicaid rules for a spouse who stays behind are explained ... in" the Medicaid guide | Spouse staying at home OR in assisted living | Linked guide's section is "Protecting a spouse who stays at home"; it does not mention a spouse living in assisted living | SCOPE DEFECT. Corrected: see C-1 |
| C13 | Senior HelpLine 1-800-252-8966 (711 TRS) | Illinois | IDoA page header | same |
| C14 | Pages read do not say how SLP settings handle couples, or whether a spouse without dementia may live in a memory care unit | Pages read | Confirmed: none of the seven cited pages addresses either | same |
| C15 | Sources read on 2 December 2026; Last reviewed 2 December 2026 | — | Matches commit date and my reading today | same |
| C16 | Internal and external links | — | All exist on main / return 200 | same |

## Required corrections

C-1 (SCOPE DEFECT, "If one parent needs a nursing home"). The guide says the linked Medicaid guide explains the rules for a spouse who "stays in assisted living or at home". The linked guide's section is headed "Protecting a spouse who stays at home" and says nothing about a spouse who lives in assisted living. Corrected sentence: "When one parent moves to a nursing home and the other stays at home, the Medicaid rules for a spouse who stays behind are explained, with the state's current figures, in Illinois Medicaid for nursing home care. That guide does not say how those rules apply when the other parent lives in assisted living; ask the DHS caseworker before relying on them."

C-2 (accuracy, "Sharing one apartment is allowed"). "Two kinds of building are outside this Act." Source: 210 ILCS 9/10, "'Assisted living establishment' or 'establishment' does not mean any of the following:" followed by twelve numbered items, (1) to (12), including hospitals, hospice facilities, the non-licensed portion of a life care facility and shared housing establishments. Corrected sentence: "The Act's definition of an assisted living establishment excludes twelve kinds of building; two matter most here."

C-3 (SCOPE DEFECT, "Free help before you decide"). The quoted IDoA line speaks of "long-term care facility placement", and the page does not mention assisted living; the Illinois Act on Aging uses "Long Term Care Facility" for nursing-home-type facilities and names assisted living separately. Source for assisted living: 20 ILCS 105/4.04, the rules "shall include the responsibility of the Office and designated regional programs to investigate and resolve complaints made by or on behalf of residents of long term care facilities, supportive living facilities, and assisted living and shared housing establishments"; and 77 IAC 295.2030(a)(11), an assisted living contract must include "notice of the availability of the Department on Aging's Senior Helpline and the Long-Term Care Ombudsman Program for assistance with complaint resolution". Corrected passage: keep the quotation, then add: "That page speaks of long-term care facilities and does not mention assisted living. Illinois law gives the Program the job to "investigate and resolve complaints made by or on behalf of residents of long term care facilities, supportive living facilities, and assisted living and shared housing establishments", and every Illinois assisted living contract must tell residents about it. Ask the HelpLine whether an ombudsman can help you compare assisted living buildings before a move." (Add 20 ILCS 105/4.04 to Sources.)

C-4 ("could not find" overstated; short answer and "What this guide could not verify"). The body correctly says "No Illinois law or rule read for this guide sets what a second person in a shared apartment pays"; the short answer ("the law does not set a price for a second person") and the could-not-verify line ("The law sets no price for a second person") claim more than was read. Corrected: short answer "... no Illinois law or rule read for this guide sets a price for a second person."; could-not-verify "No Illinois law or rule read for this guide sets a price for a second person, so this guide gives none; prices are each building's own."

## Recommended additions

A-1 (cost; reader paying for two). 77 IAC 295.2030(a)(16): every AL or shared housing contract must include "A statement that medical assistance under Article V or Article VI of the Illinois Public Aid Code is not available for payment for services provided in an establishment". Scope: Illinois licensed AL and shared housing establishments (not Supportive Living). Add to "How a second person is priced" so families know Medicaid will not pay either parent's AL bill there.

A-2 (what happens to the other parent). 77 IAC 295.2030(a)(17): the contract must include "A statement detailing the admission and residency termination criteria and procedures as set forth in the Act and this Part". Scope: every Illinois AL/shared housing contract. Add next to "Ask before you sign what would then happen for the other parent."

A-3 (staying on one campus). 210 ILCS 9/10, exclusion (9): "a life care facility may apply under this Act to convert sections of the community to assisted living." Scope: facilities under the Life Care Facilities Act. Add beside the nursing home convert sentence, with a link to /guides/illinois-life-plan-contracts/ (exists on main).

A-4 (care changes). 77 IAC 295.4010(e): "The service plan shall be reviewed and revised if necessary immediately after a significant change in the resident's physical, cognitive, or functional condition". Scope: each resident. Add to the service plan section.

Quotations checked: 15. Claims scope-checked: 31. Scope defects: 2. Corrections required: 4.
Verdict: publish-ready after corrections (two scope defects, C-1 and C-3, plus C-2 and C-4, are open; all 15 quotations are word-perfect and every link holds).

Reader: agent in cse_014eaiSdtAwUEtdmRfmjCJAv

Corrections applied: claude/couple-different-care-needs-illinois d41cc81, 2026-12-02, cse_014eaiSdtAwUEtdmRfmjCJAv (C-1 to C-4 and A-1 to A-4, one commit)
