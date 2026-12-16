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

## Reader check 2026-12-04 (commit c4ecb80)

Commit c4ecb80 on claude/accuracy-20261204 (adds one sentence to the "How to apply" paragraph and adds the HFS 2378M form PDF to Sources; the recommended addition from the reader check of 4159467). Quotation checker on the branch: 12 quotations, 12 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 3 short terms, 0 not found; 6 cited pages, 0 unreadable. The new sentence quotes nothing. This reader fetched the form (https://hfs.illinois.gov/content/dam/soi/en/web/hfs/sitecollectiondocuments/hfs2378m.pdf, HTTP 200 today, an XFA form whose heading is "Mail-In Application For Payment of Medicare Premiums, Deductibles and Coinsurance"), pulled its text from the XFA streams and read the checklist and "Next Steps".

- "The form itself says to mail the completed application, with copies, to your local FCRC" -- Source, HFS 2378M, the checklist just before "Next Steps": "Do you have copies of all the proofs we said you would need?" ... "Mail your application along with copies to your local Family Community Resource Center. You may call 1-800-843-6154 (TTY 1-800-447-6404) to find the office near you." Faithful. Scope: Illinois; people applying on this form for help with Medicare premiums, deductibles and coinsurance (QMB/SLMB/QI), which is the guide's reader (a parent with Medicare, or the family helping). Same scope.
- "-- not to the department's Chicago office at 401 South Clinton, which the form reserves for fair-hearing requests --" -- Source, HFS 2378M, "Next Steps": "...you have the right to a fair hearing. You can ask for a fair hearing by calling 1-800-435-0774 (TTY: 1-877-734-7429) or by writing to the Department at 401 South Clinton Street, 6th Floor, Chicago, IL 60607. ... Use this address only to ask for a fair hearing. DO NOT SEND APPLICATION TO 401 SOUTH CLINTON." Faithful (the form's other 401 South Clinton addresses are for discrimination complaints, separate offices on the 4th and 7th floors; the guide's clause is about where applications go, which is right). Same scope.
- "and to allow 45 days for a decision." -- Source, HFS 2378M, "Next Steps": "Please allow 45 days for us to make a decision." Figure matches. Scope is the same form and applicants. Same scope.
- Sources entry "Illinois HFS -- Application for Payment of Medicare Premiums, Deductibles and Coinsurance (HFS 2378M, form PDF)" -> https://hfs.illinois.gov/content/dam/soi/en/web/hfs/sitecollectiondocuments/hfs2378m.pdf: HTTP 200; it is the form the sentence describes. Every other link on the page is the same as on main (the Medical Forms page and HFS 3757 return 200 today); the internal links /guides/illinois-medicaid-estate-recovery/ and /sourcing/ exist on main. _dist matches build-guides.py.

Recommended additions (not defects; Improve, verify in a later session):
1. Say what the copies are. "with copies" follows the form's own words, but a family could read it as copies of the application. HFS 2378M checklist: "Do you have copies of all the proofs we said you would need?" then "Mail your application along with copies to your local Family Community Resource Center." Suggested wording: "with copies of the proofs it asks for". Scope: Illinois, applicants on HFS 2378M.
2. A family whose parent is turned down needs the appeal route. HFS 2378M, "Next Steps": "If you are not satisfied with the actions taken on this application, you have the right to a fair hearing. You can ask for a fair hearing by calling 1-800-435-0774 (TTY: 1-877-734-7429) or by writing to the Department at 401 South Clinton Street, 6th Floor, Chicago, IL 60607. The call is free." Scope: Illinois, applicants on this form who disagree with the decision. The guide already names the address but not the phone number or that a hearing can be requested.

Quotations checked: 0 (the changed sentence quotes nothing; all 12 page quotations re-run FOUND). Claims scope-checked: 4. Scope defects: 0. Corrections required: 0.

Corrections verified

Reader: agent in cse_014eaiSf9B7NQcPM8ttPchyx
Corrections verified: 2026-12-04, independent reader agent (cse_014eaiSf9B7NQcPM8ttPchyx), commit c4ecb80; PR #173.

## Reader check 2026-12-04 (commit b758bf9)

Commit b758bf9 on claude/accuracy-20261204 (the two recommended additions from the reader check of c4ecb80, in the "How to apply" paragraph; no link added or changed; _dist matches build-guides.py). Quotation checker on the branch: 12 quotations, 12 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 6 cited pages, 0 unreadable. The changed sentences quote nothing. This reader fetched HFS 2378M (https://hfs.illinois.gov/content/dam/soi/en/web/hfs/sitecollectiondocuments/hfs2378m.pdf, HTTP 200 today) and read the checklist and "Next Steps" from its XFA streams.

- "The form itself says to mail the completed application, with copies of the proofs it asks for, to your local FCRC — not to the department's Chicago office at 401 South Clinton, which the form reserves for fair-hearing requests — and to allow 45 days for a decision." Source, HFS 2378M, the checklist before "Next Steps": "Do you have copies of all the proofs we said you would need?" ... "Mail your application along with copies to your local Family Community Resource Center."; "Next Steps": "Please allow 45 days for us to make a decision." ... "Use this address only to ask for a fair hearing. DO NOT SEND APPLICATION TO 401 SOUTH CLINTON." Scope: Illinois, people applying on HFS 2378M for help with Medicare premiums, deductibles and coinsurance (the guide's parent/family). Same scope; "copies" now says what the copies are, as the form's checklist does.
- "If your parent is turned down or disagrees with the decision, the form says they have the right to a fair hearing, which they can ask for by calling 1-800-435-0774 (TTY 1-877-734-7429) or by writing to that Chicago address." Source, HFS 2378M, "Next Steps": "If you are not satisfied with the actions taken on this application, you have the right to a fair hearing. You can ask for a fair hearing by calling 1-800-435-0774 (TTY: 1-877-734-7429) or by writing to the Department at 401 South Clinton Street, 6th Floor, Chicago, IL 60607. The call is free." Numbers match character for character; "turned down or disagrees" is within "not satisfied with the actions taken on this application"; person is the applicant (the parent), place Illinois, same form. Same scope.
- Links: commit changes none; all page links are as verified against main in the check of c4ecb80.

Recommended addition (not a defect; Improve, verify in a later session): "that Chicago address" gives only "401 South Clinton"; a family writing for a hearing needs the full address, and the building has other floors the same form uses for discrimination complaints. HFS 2378M, "Next Steps": "writing to the Department at 401 South Clinton Street, 6th Floor, Chicago, IL 60607." Scope: Illinois, applicants on this form asking for a fair hearing. Suggested: "by writing to the Department at 401 South Clinton Street, 6th Floor, Chicago, IL 60607."

Quotations checked: 0 (the changed sentences quote nothing; all 12 page quotations re-run FOUND). Claims scope-checked: 5. Scope defects: 0. Corrections required: 0.

Corrections verified

Reader: agent in cse_014eaiSf9B7NQcPM8ttPchyx
Corrections verified: 2026-12-04, independent reader agent (cse_014eaiSf9B7NQcPM8ttPchyx), commit b758bf9; PR #173.

## Reader check 2026-12-04 (commit 120cbd1)

Commit 120cbd1 on claude/accuracy-20261204 (the recommended addition from the reader check of b758bf9: the full fair-hearing address in the "How to apply" paragraph; build-guides.py and _dist changed identically; no link added or changed). Quotation checker on the branch: 12 quotations, 12 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 3 short terms, 0 not found; 6 cited pages, 0 unreadable. The changed sentence quotes nothing. This reader fetched HFS 2378M (https://hfs.illinois.gov/content/dam/soi/en/web/hfs/sitecollectiondocuments/hfs2378m.pdf, HTTP 200 today) and read "Next Steps" from its XFA streams.

- "If your parent is turned down or disagrees with the decision, the form says they have the right to a fair hearing, which they can ask for by calling 1-800-435-0774 (TTY 1-877-734-7429) or by writing to the department at 401 South Clinton Street, 6th Floor, Chicago, IL 60607." Source, HFS 2378M, "Next Steps": "If you are not satisfied with the actions taken on this application, you have the right to a fair hearing. You can ask for a fair hearing by calling 1-800-435-0774 (TTY: 1-877-734-7429) or by writing to the Department at 401 South Clinton Street, 6th Floor, Chicago, IL 60607. The call is free. Use this address only to ask for a fair hearing. DO NOT SEND APPLICATION TO 401 SOUTH CLINTON." Street, floor (6th, the fair-hearing floor, not the 4th/7th-floor discrimination-complaint offices), city, ZIP and both phone numbers match the form; the address is not inside quotation marks, so "department" in lower case is not a wording issue. Scope: Illinois, applicants on HFS 2378M (the parent) who are not satisfied with the decision, asking for a fair hearing. Same scope. The preceding sentence still tells families not to mail the application to 401 South Clinton, matching the form.
- Links: commit changes none; page links against origin/main unchanged from the check of b758bf9 (internal /guides/illinois-medicaid-estate-recovery/ and /sourcing/ exist on main).

Quotations checked: 0 (the changed sentence quotes nothing; all 12 page quotations re-run FOUND). Claims scope-checked: 2. Scope defects: 0. Corrections required: 0.

Corrections verified

Reader: agent in cse_014eaiSf9B7NQcPM8ttPchyx
Corrections verified: 2026-12-04, independent reader agent (cse_014eaiSf9B7NQcPM8ttPchyx), commit 120cbd1; PR #173.

## Reader check 2026-12-13 (commit 04dddb1, branch claude/jan-2027-extra-help)

Quotation checker on the branch: 12 quotations, 12 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 3 short terms, 0 not found; 7 cited pages, 0 unreadable. The commit adds one sentence and one source (extra_help, https://www.medicare.gov/basics/costs/help/drug-costs); it adds no quotation. Medicare.gov page fetched 2026-12-13.

- "For 2027, Medicare.gov's Extra Help page lists, for prescriptions filled at one of a plan's participating pharmacies, up to $5.80 for each generic drug and up to $14.40 for each brand-name drug, with a $0 plan premium and deductible." Source, Medicare.gov drug-costs page, "What you'll pay under Extra Help in 2027": "Plan premium: $0", "Plan deductible: $0", "Prescriptions you fill at one of your plan's participating pharmacies: Up to $5.80 for each generic drug / Up to $14.40 for each brand-name drug". Figures, year and pharmacy condition match. SCOPE DEFECT: the same section also says "If you also get full Medicaid coverage and are in the Qualified Medicare Beneficiary (QMB) program" the cost is no more than $4.90 for each covered drug. The guide's sentence sits in a paragraph about parents in QMB, SLMB or QI and ends "So a parent approved for one of the three also gets help", so a QMB parent with full Medicaid would be told $5.80/$14.40 when the source gives $4.90. The page does not say what SLMB or QI people pay in 2027 (and the 2027 section does not say which income levels the $5.80/$14.40 tier covers), and the guide does not say so. Required: state the $4.90 QMB-with-full-Medicaid figure in that sentence, and say plainly that Medicare.gov's 2027 section does not state the amount for SLMB or QI, or cite another official source for it. Also say the amounts apply only to a person enrolled in a Part D plan.
- "So a parent approved for one of the three also gets help with prescription drug costs." (unchanged text, now follows the 2027 figures) Source: drug-costs page "Who gets Extra Help automatically?": automatic for state help paying Part B premiums through a Medicare Savings Program. Same scope.
- Stale footer: "Every figure on this page was read from the source listed above on 17 November 2026." The 2027 figures were read on 12-13 December 2026; the date line should be updated with the new figures. Required.
- Links: the new source link https://www.medicare.gov/basics/costs/help/drug-costs loads (fetched today) and is already used on another guide on main (line 494 of build-guides.py on main's source list); the other page links are unchanged.

Quotations checked: 12 (re-run FOUND). Scope defects: 1 (QMB $4.90 omitted, SLMB/QI 2027 amount not stated). Corrections required: 2 (scope; footer date).

Reopened: the 2027 sentence gives $5.80/$14.40 as what a parent in QMB, SLMB or QI pays, but Medicare.gov's same section gives $4.90 for QMB with full Medicaid and does not state SLMB or QI amounts; the guide must say so. Also update the "read on 17 November 2026" footer date.

## Reader check 2026-12-13 (round 2)

Commits 04dddb1 and 93dfee2 on claude/jan-2027-extra-help. Quotation checker: 12 quotations, 12 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 3 short terms, 0 not found; 7 cited pages, 0 unreadable. The changed sentences add no quotation. This reader fetched https://www.medicare.gov/basics/costs/help/drug-costs and https://www.medicare.gov/medicare-savings-programs on 2026-12-13.

- "For 2027, Medicare.gov's Extra Help page lists, for prescriptions filled at one of a Medicare drug plan's participating pharmacies, up to $5.80 for each generic drug and up to $14.40 for each brand-name drug, with a $0 plan premium and deductible;" Source, Medicare.gov drug-costs page, "What you'll pay under Extra Help in 2027": "Plan premium: $0"; "Plan deductible: $0"; "Prescriptions you fill at one of your plan's participating pharmacies: Up to $5.80 for each generic drug / Up to $14.40 for each brand-name drug". Same scope: year 2027, Part D plan pharmacies, federal; the sentence attributes the amounts to the page's list and does not claim they are the exact amount for each of QMB, SLMB and QI.
- "the same section says someone who also has full Medicaid coverage and is in QMB pays no more than $4.90 for each covered drug." Source, same heading: "If you also get full Medicaid coverage and are in the Qualified Medicare Beneficiary (QMB) program ... you'll pay no more than $4.90 for each covered drug." Same scope (2027; full Medicaid plus QMB). The earlier scope defect is fixed.
- "That 2027 section gives no separate amounts for SLMB or QI." Source: the 2027 section and the page name only QMB with full Medicaid; SLMB and QI do not appear on the drug-costs page, and the Medicare Savings Programs page lists no 2027 amount (only $12.65 for 2026). True as stated, and it says plainly what the source does not cover.
- "For 2026, Medicare.gov gives that cap as no more than $12.65 for each covered drug." (unchanged) Source, medicare.gov/medicare-savings-programs, under QMB, SLMB and QI: "You'll pay no more than $12.65 in 2026 for each drug ..." Same scope, still current.
- "So a parent approved for one of the three also gets help with prescription drug costs." (unchanged) Source, drug-costs page, "Who gets Extra Help automatically?": help from your state paying Part B premiums through a Medicare Savings Program. Same scope.
- Footer "Every figure on this page was read from the source listed above on 13 December 2026" and "Last reviewed 13 December 2026": the 2027 figures were read on 13 December 2026; the "listed" field keeps 17 November 2026 and is not shown as a review date. Correct.
- Advice: no call, deadline or cost instruction changed; the guide does not tell a QMB parent without full Medicaid which 2027 tier applies, and the source does not either; it states the $5.80/$14.40 figures as the page's listing, which a family can confirm with SHIP or Medicare.gov. No error for the reader addressed.
- Links: the new link https://www.medicare.gov/basics/costs/help/drug-costs loads (fetched today) and is already the "extra_help" source on main (build-guides.py line 494); all other links in the changed HTML (hfs2378m.pdf, hfs3352, hfs3757, medicalforms, ilaging chart, /sourcing/, /guides/) are unchanged from main.

Quotations checked: 12 (re-run FOUND). Claims scope-checked: 6. Scope defects: 0. Corrections required: 0.

Corrections verified

Reader: agent in cse_014eaiSbLZMYG1dJtje7PdiL
Corrections verified: 2026-12-13, agent in cse_014eaiSbLZMYG1dJtje7PdiL (round 2, claude/jan-2027-extra-help 93dfee2)


Corrections applied: claude/hfs-spousal-2027 d967d7e and a0b0fc9 (PR #356), 16 Dec 2026, cse_014eaiSf1z1gpkkL6sswfrSW (ACQ-1151): 2027 federal resource standards from CMS bulletin of 24 Nov 2026; footnote exception; methodology page names Medicaid.gov.

## Reader check 2026-12-16 (commits 322e99f..a0b0fc9, branch claude/hfs-spousal-2027)

Changed on this page: one new paragraph under "Illinois's income and asset limits for 2026", one new Sources entry (CMS bulletin) and the Sources footnote. Quotation checker on the branch: 13 quotations, 12 FOUND, 0 NEAR MATCH, 1 NOT FOUND; 3 short terms, 0 not found; 8 cited pages, 1 unreadable (https://www.medicaid.gov/federal-policy-guidance/downloads/cib11242026.pdf, HTTP 403 to scripts). This reader fetched that PDF through a browser-type fetch on 16 Dec 2026 (PDF metadata title "January 2027 SSI and Spousal CIB", created 24 Nov 2026, CMCS Informational Bulletin dated November 24, 2026, subject "2027 SSI, Spousal Impoverishment, and Medicare Savings Program Resource Standards") and read it in full. Also re-fetched the IDoA chart (HTTP 200, still headed "2026 Illinois Medicare Savings Programs", assets $9,950 / $14,910) and medicare.gov/medicare-savings-programs (still lists resource limits $9,950 individual / $14,910 married couple for all three programs, the same as the Illinois chart).

- "For 2027 the federal standards change." Source, CMS CIB 24 Nov 2026, "MSP Resource Standards": the QMB, SLMB and QI resource standard is set by statute ("three times the SSI resource standard in 2006 ... adjusted each year ... by the percentage increase in the CPI-U"). Federal, 2027, the three programs the guide covers. Same scope; the next sentence's quotation names them as resource standards.
- "A CMS informational bulletin of 24 November 2026 says: “Effective January 1, 2027, the resource standards for single and married QMBs, SLMBs, and QIs will be, respectively, $10,320 and $15,470.”" Source, same bulletin, under "MSP Resource Standards": "Effective January 1, 2027, the resource standards for single and married QMBs, SLMBs, and QIs will be, respectively, $10,320 and $15,470.4" (the trailing 4 is a footnote marker; a line break falls between "QIs" and "will"). FOUND by this reader on the cited page character for character; the checker's NOT FOUND is only because the page refused it. Bulletin date matches. Scope: federal MSP resource (asset) standard, QMB/SLMB/QI, single and married, effective 1 Jan 2027 — the guide states the year, the three programs, "single and married" and that it is a resource standard, in the same sentence. Illinois has used the federal figures (2026 chart $9,950 / $14,910 = Medicare.gov's federal 2026 limits), and the guide does not claim Illinois has adopted the 2027 figures. Same scope.
- "When this guide was checked on 16 December 2026, the Department on Aging’s chart still showed the 2026 limits, so for an application made from January, ask HFS which limit it uses." Source: IDoA chart today, "2026 Illinois Medicare Savings Programs", "$9,950 Individual $14,910 Couple". True as of today; the sentence says plainly that the state source does not yet show 2027 and tells the reader to ask. Same scope (Illinois, applications from January 2027).
- Sources entry "CMS Informational Bulletin, 24 November 2026 — 2027 Medicare Savings Program resource standards" -> https://www.medicaid.gov/federal-policy-guidance/downloads/cib11242026.pdf: the document is served (read today) and is what the label says; it blocks scripted fetches (403), not readers. New link, not on main; every other link on the page is unchanged against origin/main; /sourcing/ exists on main.
- Footnote "Every figure on this page was read from the source listed above on 13 December 2026, except the 2027 asset limits, read from CMS’s bulletin of 24 November 2026 on 16 December 2026." True; matches the bulletin's date and this reader's read.

Recommended additions (not defects; Improve, verify in a later session):
1. Whom to ask. The guide says "ask HFS", but the guide's own contact for these programs is DHS (HFS 3757, "How Do I Apply?": "To learn more about Medicare Cost Sharing or to request an application call the Department of Human Services (DHS) at 1-800-843-6154 (TTY: 1-800-447-6404)."). Scope: Illinois, QMB/SLMB/QI applicants. Suggested: "ask DHS (1-800-843-6154) which limit it uses".
2. When the full 2027 table appears. CMS bulletin, footnote 4: "Early in the calendar year following the publication of the new federal poverty levels, CMS publishes an annual informational bulletin which includes the Dual Eligible Standards chart for each calendar year. ... The resource standards for the QMBs, SLMBs, and QIs announced in this informational bulletin will be included in the 2027 Dual Eligibles Standards Chart." Scope: federal, 2027; tells a family that 2027 income limits are not in this bulletin and come later.

Quotations checked: 1 (found by this reader on the unreadable cited page; the other 12 re-run FOUND). Claims scope-checked: 5. Scope defects: 0. Corrections required: 0.

Corrections verified
Reader: agent in cse_014eaiSf1z1gpkkL6sswfrSW

Corrections applied: claude/hfs-spousal-2027 8d3138a (PR #356), 16 Dec 2026, cse_014eaiSf1z1gpkkL6sswfrSW: reader round 2 findings (footnote exceptions; MSP: ask DHS 1-800-843-6154).

## Reader check 2026-12-16 (commit 8d3138a, branch claude/hfs-spousal-2027)

Independent reader (reader3), clone at /tmp/reader3-illinois-medicare-savings-program. 8d3138a changes one sentence on this page (build-guides.py and _dist agree; the two figures_except edits in the same commit are on other guides). Checker: 13 quotations, 12 FOUND, 0 NEAR MATCH, 1 NOT FOUND (the CMS bulletin quotation, cited page cib11242026.pdf refuses scripts with 403). This reader fetched that PDF itself (title "January 2027 SSI and Spousal CIB", created 24 Nov 2026) and found the sentence: "Effective January 1, 2027, the resource standards for single and married QMBs, SLMBs, and QIs will be, respectively, $10,320 and $15,470.4" (trailing 4 is a footnote marker), so all 13 quotations are FOUND. No link changed in this commit.

- "When this guide was checked on 16 December 2026, the Department on Aging's chart still showed the 2026 limits, so for an application made from January, ask DHS (1-800-843-6154) which limit it uses." Source: HFS 3757, "How Do I Apply?": "To learn more about Medicare Cost Sharing or to request an application call the Department of Human Services (DHS) at 1-800-843-6154 (TTY: 1-800-447-6404). The call is free." (re-read today, HTTP 200). IDoA chart (no heading; notes): "IL DHS determines how to round various multiples of the poverty guidelines and what income is included. DHS posts the exact figures in Early April". The chart is still "2026 Illinois Medicare Savings Programs", "$9,950 Individual $14,910 Couple" today. Number matches the source. DHS is the agency that decides these applications. Scope: Illinois, applicants for QMB/SLMB/QI, which is the guide's reader. Same scope.

Quotations checked: 13 (12 FOUND by the checker, 1 FOUND by this reader on the cited page the checker could not read). Claims scope-checked: 1. Scope defects: 0. Corrections required: 0.

Corrections verified
Reader: agent in cse_014eaiSf1z1gpkkL6sswfrSW
