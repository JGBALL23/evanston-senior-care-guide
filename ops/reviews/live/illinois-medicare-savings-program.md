# Live accuracy audit: illinois-medicare-savings-program

- Date: 2026-11-25
- Auditor: ESCG worker, session cse_014eaiSarrUfj6PScmQNGxys (task ACQ-071, key audit:illinois-medicare-savings-program)
- Page audited: main 4dc2468 (reviewed 2026-11-17)
- Quotation checker on main: 9 quotations, 9 FOUND; 2 short terms found; 3 cited pages, 0 unreadable.

## Scope table

| # | Guide's claim | Guide's scope | Source's scope (heading / context) | Result |
|---|---|---|---|---|
| 1 | MSP is a state Medicaid program that can help pay Medicare premiums and, by program, deductibles and coinsurance | Illinois Medicare beneficiaries | IDoA 2026 MSP chart header ("elderly or disabled") | same |
| 2 | Three tiers QMB, SLMB, QI; QDWI exists but is not covered | federal / Illinois | Medicare.gov Medicare Savings Programs | same |
| 3 | QMB pays Part A premium when applicable, deductibles, coinsurance, Part B premium, deductible, 20% coinsurance | QMB | HFS 3352 | same |
| 4 | "Medicare providers aren't allowed to bill you…" | people in QMB | Medicare.gov, "If you qualify for the QMB program" | same (the guide says "for people in QMB") |
| 5 | SLMB and QI pay Part B premium only | SLMB/QI | IDoA chart "Program Pays"; Medicare.gov | same |
| 6 | QI: only for people with no other Medicaid; apply every year; first-come, first-served; priority to prior-year recipients | QI | Medicare.gov, "If you qualify for the QI program" | same |
| 7 | 2026 limits: QMB $1,330 / $1,803; SLMB $1,596 / $2,164; QI $1,796 / $2,435; assets $9,950 / $14,910 | 2026, individual / couple, Illinois | IDoA 2026 chart | same; year stated in the heading |
| 8 | Figures are estimates; DHS posts exact figures in early April; $25 disregard; burial allowance $1,500/$3,000 not included | Illinois 2026 | IDoA chart notes | same |
| 9 | HFS 3352's $1,073 / $1,452 and $7,970 / $11,960, undated; not used | brochure | HFS 3352 ("These amounts change every April") | same; the guide says why it sets them aside |
| 10 | Extra Help: no more than $12.65 per covered drug in 2026 | MSP members, 2026 | Medicare.gov (stated in the QMB, SLMB and QI sections) | same |
| 11 | Apply at the nearest DHS FCRC with Medicare card or letter; written decision; DHS Helpline 1-800-843-6154, TTY 1-866-324-5553, relay 11, Mon–Fri 8:30–5:00 except state holidays | Illinois | HFS 3352 | same |
| 12 | Chart names https://abe.illinois.gov/ as a place to apply | Illinois | IDoA chart | same |

Note for the next review: the 2026 figures will be replaced by DHS in early April 2027; the guide already tells readers this.

## Corrections

None.

Quotations checked: 9. Claims scope-checked: 12. Scope defects: 0. Corrections required: 0.

Verdict: holds

## Reader check 2026-12-04

Commit 07db196 on claude/accuracy-20261204 (adds one paragraph under "What each programme actually pays for" and HFS 3757 to Sources). Quotation checker on the branch: 10 quotations, 10 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 4 cited pages, 0 unreadable. HFS 3757 page fetched and read in full by this reader (HFS 3757 (R-08-23), HTTP 200 today).

- "Families who know about Medicaid estate recovery often ask whether this help is paid back after a parent dies." Framing sentence, no source claim; it introduces the beneficiary's (parent's) estate, which is whose estate the source sentence names ("your estate", addressed to the Medicare beneficiary). Same scope.
- "HFS's brochure on these programmes (HFS 3757) answers it: “The State of Illinois will not place a claim on your estate for the amount of Medicare cost-sharing expenses paid by the state.”" Source, HFS 3757 "Medicare Savings for Qualified Beneficiaries", under "How Do I Know If I Qualify?": "The State of Illinois will not place a claim on your estate for the amount of Medicare cost-sharing expenses paid by the state." FOUND, character for character. The brochure's own table names its "Cost Sharing Program[s]" as QMB, SLIB/SLMB and QI-1, i.e. the three programmes this guide covers; payer Illinois Medicaid, place Illinois, person the beneficiary; the sentence is not tied to the brochure's 2023 figures. Same scope.
- "That covers the Medicare costs these programmes pay; it does not cover other Medicaid services, such as long-term care, which Illinois Medicaid estate recovery explains." Source limits the promise to "the amount of Medicare cost-sharing expenses paid by the state"; the guide states that limit in the same sentence and, for the cases the brochure does not address, points to /guides/illinois-medicaid-estate-recovery/ (present on main; it cites HFS for recovery of long-term-care spending). Same scope. Link resolves on main.
- "The same brochure's income figures are older than the 2026 chart, so use the chart for the limits." Source table footnote: "*2023 levels, these limits may increase slightly each year." True; the brochure's resource figures ($9,090.00 / $15,160.00) are also not current, and "use the chart for the limits" already sends the reader to the 2026 chart for both. Same scope.
- Sources entry "Illinois HFS — Medicare Savings for Qualified Beneficiaries brochure (HFS 3757)" -> https://hfs.illinois.gov/info/brochures-and-forms/brochures/hfs3757.html: title matches the page heading "HFS 3757 Medicare Savings for Qualified Beneficiaries"; URL returns 200.

Recommended addition (not a defect; Improve, verify in a later session): HFS 3757, under "How Do I Apply?", gives routes for a parent who cannot get to an FCRC, which the guide's "How to apply" section leaves out: "To learn more about Medicare Cost Sharing or to request an application call the Department of Human Services (DHS) at 1-800-843-6154 (TTY: 1-800-447-6404). The call is free. You may download an application from the Internet at Medical Programs Forms Web page. A face to face interview is not required." Scope: Illinois, QMB/SLMB/QI-1 applicants. Note the TTY there (1-800-447-6404) differs from HFS 3352's (1-866-324-5553); if added, quote each with its source or confirm which is current.

Quotations checked: 1. Claims scope-checked: 5. Scope defects: 0. Corrections required: 0.

Corrections verified

Reader: agent in cse_014eaiScTZ5XXpMqkfkYmgyp
Corrections verified: 2026-12-04, independent reader agent (cse_014eaiScTZ5XXpMqkfkYmgyp), commit 07db196; PR #173. Recommended addition (apply by phone or download; no face-to-face interview; TTY numbers differ between HFS 3757 and HFS 3352) queued for a later session.

## Reader check 2026-12-04 (commit 710b5dd)

Commit 710b5dd on claude/accuracy-20261204 (adds one paragraph under "How to apply", the recommended addition from the reader check of 07db196). Quotation checker on the branch: 11 quotations, 11 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 3 short terms, 0 not found; 4 cited pages, 0 unreadable. HFS 3757 (HTTP 200 today) and HFS's Medical Programs Forms page (https://hfs.illinois.gov/info/brochures-and-forms/medicalforms.html, HTTP 200 today) fetched and read by this reader.

- "A parent who cannot get to an FCRC does not have to." Lead-in; rests on HFS 3757, "How Do I Apply?": "To learn more about Medicare Cost Sharing or to request an application call the Department of Human Services (DHS) at 1-800-843-6154 (TTY: 1-800-447-6404). The call is free. You may download an application from the Internet at Medical Programs Forms Web page. A face to face interview is not required." Phone request, download and no interview together support it; scope Illinois, Medicare cost-sharing (QMB/SLIB/QI-1) applicants, the same programmes and place as the guide. Same scope.
- "HFS's Medicare Savings brochure (HFS 3757) says you can call DHS on 1-800-843-6154 to “request an application” or download one from HFS's Medical Programs Forms page, and that “A face to face interview is not required.”" Source: the same HFS 3757 "How Do I Apply?" sentences above. Both quotations FOUND character for character; number matches the source and the guide's DHS Helpline line; the Medical Programs Forms page today lists "Application for Payment of Medicare Premiums, Deductibles and Coinsurance HFS 2378M (pdf)", so the download route is current. TTY: the sentence gives none; the preceding paragraph's TTY 1-866-324-5553 is HFS 3352's (verified on HFS 3352 today, "Persons using a teletypewriter (TTY) can call 1-866-324-5553, relay 11"), so nothing is misattributed. Same scope.
- "After you apply, DHS sends a notice saying whether your parent can get the help." Source, HFS 3757 "How Do I Apply?": "After you apply, DHS will send you a notice to tell you if you can get help with your Medicare cost sharing expenses." Paraphrase is faithful; "the help" refers back to these programmes' Medicare cost-sharing help; person is the beneficiary (the parent). Same scope.
- Links: the paragraph adds no link; the HFS 3757 Sources link (already present) returns 200. No link changed against main.

Recommended addition (not a defect; Improve, verify in a later session): name the form so a family downloading it picks the right one among the many on that page. HFS Medical Programs Forms page (https://hfs.illinois.gov/info/brochures-and-forms/medicalforms.html), forms list: "Application for Payment of Medicare Premiums, Deductibles and Coinsurance HFS 2378M (pdf)" (Spanish: HFS 2378MS). Scope: Illinois, Medicare cost-sharing applicants. If added, link the forms page rather than the PDF.

Quotations checked: 2. Claims scope-checked: 4. Scope defects: 0. Corrections required: 0.

Corrections verified

Reader: agent in cse_014eaiSf9B7NQcPM8ttPchyx
Corrections verified: 2026-12-04, independent reader agent (cse_014eaiSf9B7NQcPM8ttPchyx), commit 710b5dd; PR #173.

## Reader check 2026-12-04 (commit 4159467)

Commit 4159467 on claude/accuracy-20261204 (names the application form in the "How to apply" paragraph and adds HFS's Medical Programs Forms page to Sources; the recommended addition from the reader check of 710b5dd). Quotation checker on the branch: 12 quotations, 12 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 3 short terms, 0 not found; 5 cited pages, 0 unreadable. This reader fetched the Medical Programs Forms page (HTTP 200 today, page title "Medical Forms | HFS") and the form itself (https://hfs.illinois.gov/content/dam/soi/en/web/hfs/sitecollectiondocuments/hfs2378m.pdf, HTTP 200, HFS 2378M (R-11-10)) and read both.

- "...or download one from HFS's Medical Programs Forms page, where it is listed as “Application for Payment of Medicare Premiums, Deductibles and Coinsurance HFS 2378M” (HFS 2378MS in Spanish), ..." Source, HFS Medical Forms page, list under the heading "Providers": "Application for Payment of Medicare Premiums, Deductibles and Coinsurance HFS 2378M (pdf)" and "Application for Payment of Medicare Premiums, Deductibles and Coinsurance Spanish HFS 2378MS (pdf)". Quotation FOUND character for character; Spanish form number correct. Scope: the form's own heading reads "Mail-In Application For Payment of Medicare Premiums, Deductibles and Coinsurance", it is HFS/DHS's (Illinois), for a Medicare beneficiary (asks "Do you have Medicare Part A?/Part B?"), and states "This is NOT an application for medical assistance, cash assistance, or food stamps" and "A face to face interview is not required for these programs", so it is the cost-sharing (QMB/SLMB/QI) application HFS 3757 points to; the "Providers" heading on the page is a listing location, not a limit on who uses the form. Same scope.
- Unchanged surrounding words in the same sentence ("call DHS on 1-800-843-6154 to “request an application”", "“A face to face interview is not required.”") re-checked: FOUND on HFS 3757 under "How Do I Apply?"; the form repeats both the number and the no-interview rule. Same scope.
- Sources entry "Illinois HFS — Medical Programs Forms (HFS 2378M, Application for Payment of Medicare Premiums, Deductibles and Coinsurance)" -> https://hfs.illinois.gov/info/brochures-and-forms/medicalforms.html: HTTP 200; the page's own heading is "Medical Forms" and HFS 3757 calls it the "Medical Programs Forms Web page", so the label is HFS's own name for it; links to the forms page, not the PDF, as recommended. Other links on the page unchanged against main; internal links /guides/illinois-medicaid-estate-recovery/ and /sourcing/ exist on main.

Recommended addition (not a defect; Improve, verify in a later session): a family that downloads the form needs to know where it goes and how long it takes. HFS 2378M (R-11-10), checklist and "Next Steps": "Mail your application along with copies to your local Family Community Resource Center." "...1-800-843-6154 (TTY 1-800-447-6404) to find the office near you." "Please allow 45 days for us to make a decision." "DO NOT SEND APPLICATION TO 401 SOUTH CLINTON." Scope: Illinois, applicants for Medicare premium/deductible/coinsurance help (the guide's reader). Also useful: on the Medical Forms page the form is listed under "Providers", not under "Applications" (which lists HFS 2378ABE, 2378H etc.), so a family scanning "Applications" will not find it. If added, cite the form PDF for the mailing sentences.

Quotations checked: 1. Claims scope-checked: 3. Scope defects: 0. Corrections required: 0.

Corrections verified

Reader: agent in cse_014eaiSf9B7NQcPM8ttPchyx
Corrections verified: 2026-12-04, independent reader agent (cse_014eaiSf9B7NQcPM8ttPchyx), commit 4159467; PR #173.
