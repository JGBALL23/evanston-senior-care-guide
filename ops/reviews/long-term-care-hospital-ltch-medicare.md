# Reader review: long-term-care-hospital-ltch-medicare

Reviewed at commit 73c96ed (branch drafts), clone in /tmp/reader-long-term-care-hospital-ltch-medicare. Date: 27 December 2026.
Guide text: build-guides.py entry "long-term-care-hospital-ltch-medicare" (line 15579 onward), built page _dist/guides/long-term-care-hospital-ltch-medicare/index.html.
Sources cited: m_ltch (https://www.medicare.gov/coverage/long-term-care-hospitals) and m_hosp_status (https://www.medicare.gov/what-medicare-covers/what-part-a-covers/inpatient-or-outpatient-hospital-status).

Quotecheck output: 6 quotations, 6 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 2 cited pages, 0 unreadable. I also fetched both cited pages myself (HTTP 200, read 27 Dec 2026), plus the Medicare.gov SNF page (https://www.medicare.gov/coverage/skilled-nursing-facility-snf-care), which the guide does not cite but which governs one of its claims.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| Q1 | Answer: LTCHs "typically provide care to patients with more than one serious medical condition" | LTCH, everyone | m_ltch, "Description": LTCHs generally, no payer limit | same |
| Q2 | "Long-term care hospitals typically provide care ... and eventually return home." | LTCH, everyone | m_ltch, "Description": same | same |
| Q3 | "You have a total of 60 reserve days that can be used once during your lifetime." (with days 91-150) | Original Medicare Part A, hospital/LTCH | m_ltch, "Costs": Part A lifetime reserve days, "when you're in a hospital for more than 90 days" | same |
| Q4 | With a Medicare Advantage plan, "your costs and coverage may be different. Check with your plan." | MA members, hospital care (guide says "of hospital care") | m_hosp_status, "How will Medicare pay in common hospital situations?": "If you have a Medicare Advantage Plan, ..." about hospital care | same (guide states the MA limit and that the sentence is about hospital care; the LTCH page itself is silent on MA, and the guide cites another official page for that case, as rule (b) asks) |
| Q5 | "You're transferred to a long-term hospital directly from an acute care hospital." | Part A deductible, same benefit period | m_ltch, "Costs": example of no deductible, Part A | same |
| Q6 | "You're admitted to a long-term care hospital within 60 days of being discharged from a hospital." | same | m_ltch, "Costs": same | same |
| C1 | It is a hospital, not a nursing home; Medicare Part A covers it | Part A, everyone with Medicare | m_ltch header: "Medicare Part A (Hospital Insurance) covers care in a long-term hospital. Covered by Part A" | same |
| C2 | Days 1-60: $0 a day after the $1,736 deductible in 2026 ($1,776 in 2027), each benefit period | Original Medicare, 2026/2027 | m_ltch, "Costs": "What you pay each benefit period in 2026 ... Days 1-60: After you pay the $1,736 deductible ($1,776 in 2027) you pay $0 each day." | same; figures match today |
| C3 | Days 61-90: $434 a day in 2026 ($444 in 2027) | Original Medicare, 2026/2027 | m_ltch, "Costs": "You pay $434 each day ($444 in 2027)." | same; figures match |
| C4 | Days 91-150: $868 a day in 2026 ($888 in 2027) while using lifetime reserve days | Original Medicare, 2026/2027 | m_ltch, "Costs": "You pay $868 each day ($888 in 2027) while using your 60 lifetime reserve days." | same; figures match |
| C5 | After day 150: your parent pays all costs | Original Medicare | m_ltch, "Costs": "After Day 150: You pay all costs." | same |
| C6 | "These are Original Medicare amounts." | Original Medicare vs MA | m_ltch gives Part A amounts with no plan wording; m_hosp_status says MA costs may differ | same |
| C7 | No second Part A deductible if one was already charged for an earlier hospital stay in the same benefit period (answer and section 3) | Part A, same benefit period | m_ltch, "Costs": "You don't have to pay the Part A deductible for care you get in the long-term care hospital if you were already charged a deductible for care you got in a prior authorization [sic] within the same benefit period. This is because your benefit period starts on day one of your prior hospital stay..." | same (the source's "prior authorization" is plainly a slip for the prior hospital stay named in the next sentence; the guide's paraphrase "earlier hospital stay" follows the source's own reasoning and is not inside quotation marks) |
| C8 | Services named: respiratory therapy, head trauma treatment, pain management | LTCH | m_ltch, "Description": "may offer services like: Respiratory therapy Head trauma treatment Pain management" | same |
| C9 | Different setting from SNF rehab or an inpatient rehabilitation hospital | settings | m_ltch lists SNF care as what often comes after (a separate setting); editorial, linked guide on main | same |
| C10 | After LTCH discharge many get SNF care or custodial care in a long-term care facility | everyone | m_ltch, "Description": "After being discharged from the long-term care hospital, many people get one of these: Care in a skilled nursing facility; Custodial care in a long-term care facility" | same |
| C11 | "Whether Medicare pays for the skilled nursing facility depends on its own conditions, including a qualifying inpatient hospital stay; ask the hospital whether your parent has one before the transfer." | everyone with Medicare (no payer limit), no source cited | Medicare.gov SNF page (key msnf, not cited here), "Coverage details": the qualifying stay is "at least 3 days in a row"; the ACO "Skilled Nursing Facility 3-Day Rule Waiver" may remove it; "Medicare Advantage Plans may also waive the 3-day minimum inpatient hospital stay. Contact your plan for more information." | SCOPE DEFECT: a rule that a Medicare Advantage plan may waive is given as a condition for everyone, with no source. Corrected sentence below (Correction 1) |
| C12 | Ask the hospital before the transfer | everyone | msnf, "Coverage details": "Always ask your doctor or hospital staff if Medicare will cover your SNF stay." | same (as part of corrected C11) |
| C13 | "Every figure on this page was read from the source listed above on 27 December 2026." | date | Both pages read today show the same figures | same |
| C14 | Links: /guides/rehab-hospital-or-nursing-home-rehab-medicare/, /guides/hospital-discharge-not-safe-to-go-home/, /guides/medicare-fast-appeal-hospital-rehab-discharge/, related guides (assisted-living-cost-illinois, does-medicare-pay-for-senior-care, illinois-supportive-living-program), /privacy.html, /, /guides/, favicons, styles; two Medicare.gov URLs | n/a | All internal targets exist on origin/main (_dist); the linked guides' H1s match their link text (unsafe discharge; discharged too soon/appeal; rehab hospital vs nursing home rehab). Both external URLs return 200 | same |

## Required corrections

1. Section "What usually comes after", sentence C11. Replace:
   "Whether Medicare pays for the skilled nursing facility depends on its own conditions, including a qualifying inpatient hospital stay; ask the hospital whether your parent has one before the transfer."
   with (and add "msnf" to the page's sources):
   "Medicare.gov says Medicare pays for a skilled nursing facility only after a &ldquo;qualifying inpatient hospital stay&rdquo; of at least 3 days in a row, among other conditions; it adds that &ldquo;Medicare Advantage Plans may also waive the 3-day minimum inpatient hospital stay. Contact your plan for more information.&rdquo; Before the transfer, ask the hospital (or, for a parent in a Medicare Advantage plan, the plan) whether Medicare will cover the skilled nursing facility stay."
   Source sentences (Medicare.gov, Skilled nursing facility care, heading "Coverage details"): "Medicare will only cover care you get in a SNF if you first have a "qualifying inpatient hospital stay." This means a prior medically necessary inpatient hospital stay of at least 3 days in a row (starting the day you were admitted as an inpatient, but not including the day you leave the hospital)." / "Medicare Advantage Plans may also waive the 3-day minimum inpatient hospital stay. Contact your plan for more information." / "Always ask your doctor or hospital staff if Medicare will cover your SNF stay."
   (Quotations above must be copied with the source's characters, including its curly quotation marks, when applied; run quotecheck again after.)

## Recommended additions

- SNF timing, for the family planning the next move (msnf, "Who's eligible", Medicare SNF coverage): "You enter the SNF within a short time (generally 30 days) of leaving the hospital."
- No qualifying stay, for a parent who does not meet the 3-day rule (msnf, "Coverage details", Medicare SNF coverage): "If you don't have a 3-day qualifying inpatient hospital stay and you need care after your discharge from a hospital, ask if you can get care in other settings (like home health care) or if any other programs (like Medicaid or Veterans' benefits) can cover your SNF care."
- Other insurance, for a parent with Medigap, Medicaid or retiree coverage (m_ltch, "Costs", everyone): "Specific amounts you could owe depend on: Other insurance you may have ..." Say that a supplement or Medicaid may pay some of the daily amounts listed.
- Deductible section: say "In Original Medicare" in the section "When no second deductible is due" as well, so the Medicare Advantage note in the section before is not missed (scope as C6).

Quotations checked: 6. Claims scope-checked: 20. Scope defects: 1. Corrections required: 1.
Verdict: publish-ready after corrections. Apply Correction 1 (SNF qualifying-stay sentence scoped to Medicare Advantage waivers and sourced to Medicare.gov SNF page); all quotations are FOUND, all figures match today's sources, all links resolve on main.
Reader: agent in cse_014eaiSc2qXwuceBnybbNvx2
Corrections applied: drafts ee2e05a, 2026-12-27, cse_014eaiSc2qXwuceBnybbNvx2 (correction 1; additions not applied yet).

## Reader check 2026-12-27

Checked commit ee2e05a (branch drafts), clone in /tmp/reader-long-term-care-hospital-ltch-medicare-v. Quotecheck: 8 quotations, 8 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 3 cited pages, 0 unreadable. I fetched the msnf page myself (https://www.medicare.gov/coverage/skilled-nursing-facility-snf-care now redirects 301 to /coverage/skilled-nursing-facility-care, HTTP 200, read 27 Dec 2026); the text below is on it today. Only build-guides.py lines 15599 (sources) and 15634-15643 changed; links in the changed paragraph (/guides/hospital-discharge-not-safe-to-go-home/, /guides/medicare-fast-appeal-hospital-rehab-discharge/) exist on origin/main.

- Sources line: srcs("m_ltch", "m_hosp_status", "msnf"); msnf is defined (build-guides.py line 189) and appears in the built page's source list; the URL resolves via redirect: same.
- "Medicare.gov says Medicare pays for a skilled nursing facility only after a "qualifying inpatient hospital stay" of at least 3 days in a row, among other conditions;" / msnf, "Coverage details": "Medicare will only cover care you get in a SNF if you first have a "qualifying inpatient hospital stay." This means a prior medically necessary inpatient hospital stay of at least 3 days in a row ..." : same scope (Medicare SNF coverage, everyone; quoted words FOUND).
- "it adds that "Medicare Advantage Plans may also waive the 3-day minimum inpatient hospital stay. Contact your plan for more information."" / msnf, "Coverage details", same words: same scope (limited to Medicare Advantage plans in the sentence itself; FOUND).
- "Before the transfer, ask the hospital (or, for a parent in a Medicare Advantage plan, the plan) whether Medicare will cover the skilled nursing facility stay." / msnf, "Coverage details": "Always ask your doctor or hospital staff if Medicare will cover your SNF stay." and "Contact your plan for more information." (Medicare Advantage): same scope.
- Recommended addition (not a defect, Improve): the quoted "may also waive" follows a waiver the guide does not mention. msnf, "Coverage details", Original Medicare with an ACO doctor: "You may not need a 3-day minimum inpatient hospital stay if your doctor participates in an Accountable Care Organization (ACO) that's approved for a "Skilled Nursing Facility 3-Day Rule Waiver."" Add it before the Medicare Advantage sentence. The earlier recommended additions (30-day entry, no qualifying stay, other insurance, "In Original Medicare" in the deductible section) are still not applied.
- Housekeeping (not a defect): the msnf URL in build-guides.py line 189 could be updated to its redirect target, https://www.medicare.gov/coverage/skilled-nursing-facility-care.

Corrections verified
Reader: agent in cse_014eaiSc2qXwuceBnybbNvx2
Corrections verified: 2026-12-27, agent in cse_014eaiSc2qXwuceBnybbNvx2 (ee2e05a correction 1)

## Reader check 2026-12-27 (commit c0264eb: titles and descriptions)

Checked commit c0264eb on claude/publish-batch-20261227-1 (clone /tmp/reader-publish-batch-20261227-1; no repository file changed). The commit changes only this page's title and meta description in build-guides.py plus the build. Neither contains a quotation or a link. quotecheck.py on the branch: 8 quotations, 8 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 3 cited pages, 0 unreadable (the short term "no longer improving" is in a related-guide blurb).

- Title: "Long-Term Care Hospital, Not a Nursing Home: What Medicare Pays". Source: Medicare.gov "Long-term care hospital services": "Medicare Part A (Hospital Insurance) covers care in a long-term hospital". The description narrows it to Original Medicare. Same scope.
- Description, sentence 1: "A hospital for patients with more than one serious condition." Source: Medicare.gov, "Description": "Long-term care hospitals typically provide care to patients with more than one serious medical condition." The source says "typically", and the description drops it. That makes the description say who these hospitals are for in absolute terms, while the source states only what is usual. The body quotes "typically" correctly. SCOPE DEFECT. Corrected description (158 characters, fits the 160 cap): "A hospital that typically treats more than one serious condition. What Original Medicare Part A covers, the 2026 and 2027 costs, and what usually comes after."
- Description, sentence 2: "What Original Medicare Part A covers, the 2026 and 2027 costs, and what usually comes after." Source: Medicare.gov, "Costs": "Days 61-90: You pay $434 each day ($444 in 2027). Days 91-150: You pay $868 each day ($888 in 2027)". Also "After being discharged from the long-term care hospital, many people get one of these: Care in a skilled nursing facility; Custodial care in a long-term...". The payer is Original Medicare, and the 2026 and 2027 years match the page today. Same scope.
Reopened: the description drops the source's "typically" ("Long-term care hospitals typically provide care to patients with more than one serious medical condition"). Use the corrected description above.
Reader: agent in cse_014eaiScboASAMpJ8PTKB1Qe
Corrections applied: claude/publish-batch-20261227-1 d59b689, 2026-12-27, cse_014eaiScboASAMpJ8PTKB1Qe (the reader's corrected description).

## Reader check 2026-12-27

Checked commit d59b689 on claude/publish-batch-20261227-1 (clone /tmp/reader-publish-batch-20261227-1b; no repository file changed). The commit changes only the meta description (build-guides.py "desc", and the built page's meta description, og:description and JSON-LD description, all three identical). It contains no quotation, figure or link. quotecheck.py: 8 quotations, 8 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 3 cited pages, 0 unreadable (the short term "no longer improving" is in a related-guide blurb, not in this commit). I fetched https://www.medicare.gov/coverage/long-term-care-hospitals myself today (HTTP 200). Length 158 characters, within the 160 cap. The old wording is gone from build-guides.py and _dist.

- "A hospital that typically treats more than one serious condition. What Original Medicare Part A covers, the 2026 and 2027 costs, and what usually comes after." / Medicare.gov "Long-term care hospital services", "Description": "Long-term care hospitals typically provide care to patients with more than one serious medical condition." and "Costs": "What you pay each benefit period in 2026 ... ($1,776 in 2027)"; "After being discharged from the long-term care hospital, many people get one of these: ..." : same scope ("typically" kept; payer Original Medicare Part A; years 2026 and 2027 as on the page today). This is the corrected description the c0264eb check gave, character for character.
Corrections verified
Reader: agent in cse_014eaiScboASAMpJ8PTKB1Qe
Corrections verified: 2026-12-27, agent in cse_014eaiScboASAMpJ8PTKB1Qe (claude/publish-batch-20261227-1 d59b689, description)
