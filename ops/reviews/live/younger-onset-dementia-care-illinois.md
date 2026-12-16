# Reader review: younger-onset-dementia-care-illinois (commit ef4ce5a, branch claude/younger-onset-slp-dementia-2027)

Independent reader, 16 December 2026. Clone: /tmp/reader-younger-onset-dementia-care-illinois (no file changed, nothing committed or pushed).
Scope of this review: the sentences commit ef4ce5a changed (Supportive Living paragraph, AABD quotation, review dates, two new sources).

quotecheck.py: 29 quotations, 29 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 13 cited pages, 0 unreadable. I fetched the statute (ftp.ilga.gov, source line ends "104-852, eff. 8-21-26.)"), the HFS notice prn261214b and the HFS Medical Benefits page myself on 16 Dec 2026 and read the text around each changed quotation.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| Q13 | Public Aid Code "now says": "Subject to federal approval, beginning January 1, 2027, any individual age 44 to 64 who is diagnosed as having Alzheimer's disease or a related dementia and is determined to be a person with a disability by the Social Security Administration shall be eligible for services in a supportive living dementia care setting if the individual meets all other eligibility requirements" | Illinois; SLP dementia care units; ages 44-64; from 1 Jan 2027, subject to federal approval | 305 ILCS 5/5-5.01a(g-5) (statute, no heading): same, and the condition continues "...to receive services in a supportive living dementia care setting under 89 Ill. Adm. Code 146 Subpart B and E". Current text includes P.A. 104-852, eff. 8-21-26, so "now says" is right | same (FOUND; quotation stops mid-sentence but the cut does not change who it applies to) |
| Q14 | HFS notice: change is "pending approval from The Centers for Medicare & Medicaid Services (CMS)" | the 44-64 SLP dementia-unit change | Provider Notice issued 12/14/2026, "Supportive Living Program Dementia Care Admissions for Residents Under 65 Years Old": "effective January 1, 2027, pending approval from ... CMS ... SLP Dementia Care Units (DCUs) may accept individuals ages 44 through 64" | same |
| Q15 | HFS "submitted a waiver amendment to CMS" | same change | same notice: "HFS submitted a waiver amendment to CMS to allow for these changes" | same |
| C1 | Date 14 December 2026 for the notice | - | notice "Date: December 14, 2026" | same |
| C2 | "So if that approval comes, a parent aged 44 to 64 with dementia whom Social Security has found disabled may qualify for a Supportive Living dementia care unit from 1 January 2027" | every parent 44-64 with dementia and an SSA disability finding, conditional only on CMS approval | statute (g-5): eligible only "if the individual meets all other eligibility requirements to receive services in a supportive living dementia care setting under 89 Ill. Adm. Code 146 Subpart B and E"; notice: DCUs "may accept" | SCOPE DEFECT: the restatement drops the "meets all other eligibility requirements" condition (income/Medicaid/assessment rules the same paragraph quotes from HFS). Corrected sentence below |
| C3 | "ask HFS or the program whether approval has come" | family | notice addressed to SLP providers; contact HFS Bureau of Long-Term Care, HFS.SLF@illinois.gov, "with questions regarding this notice" | same (instruction is sound; see Recommended additions) |
| C4 | "A change is coming for its dementia care units" | SLP dementia care units only | statute: "supportive living dementia care setting"; notice: "SLP Dementia Care Units (DCUs)" | same |
| Q25 | HFS: "This program is sometimes called Aid to the Aged, Blind or Persons with Disabilities (AABD) medical benefits." | HFS Medical Benefits (AABD) program | benefitshfs.html, heading "Healthcare and Family Services Medical Benefits": visible body text reads exactly this today (the page's meta description still carries the old "Blind, or Disabled" wording; the body is the right text to quote) | same |
| Q26 (context of Q25, unchanged) | "You are age 65 or older, or blind or have a permanent disability" plus income and other limits | Illinois, AABD | same page, "You may qualify if you meet the following criteria" (also Illinois residence, income/asset limits, citizenship) | same |
| C5 | Review dates 16 December 2026; "Every figure ... read ... on 16 December 2026" | - | sources read 16 Dec 2026 (I re-read them the same day) | same |
| L1 | New source link https://ftp.ilga.gov/ILCS/Ch%200305/Act%200005/030500050K5-5.01a.html | - | HTTP 200, section 5-5.01a text with (g-5) | same |
| L2 | New source link https://hfs.illinois.gov/medicalproviders/notices/notice.prn261214b.html | - | HTTP 200, notice text as quoted | same |
| L3 | Internal links on the page (/, /guides/, /sourcing/, /guides/illinois-supportive-living-program/, /guides/illinois-memory-care-assisted-living/, /guides/pay-for-memory-care-illinois/, /guides/dementia-evaluation-parent-illinois/, /privacy.html) | - | all exist on origin/main | same |

## Required corrections

1. C2 (scope). Replace "So if that approval comes, a parent aged 44 to 64 with dementia whom Social Security has found disabled may qualify for a Supportive Living dementia care unit from 1 January 2027; ask HFS or the program whether approval has come." with: "So if that approval comes, a parent aged 44 to 64 with dementia whom Social Security has found disabled may qualify for a Supportive Living dementia care unit from 1 January 2027, but only if they also meet the program's other eligibility rules for those units; ask HFS or the program whether approval has come."
   Source sentence (305 ILCS 5/5-5.01a(g-5)): "...shall be eligible for services in a supportive living dementia care setting if the individual meets all other eligibility requirements to receive services in a supportive living dementia care setting under 89 Ill. Adm. Code 146 Subpart B and E."

## Recommended additions (not defects; apply as Improve, verify in a later session)

- The unit decides, and only dementia care units take this group. Source (HFS Provider Notice of 14 Dec 2026, addressed to SLP providers): "SLP Dementia Care Units (DCUs) may accept individuals ages 44 through 64 years old, diagnosed with an early-onset dementia diagnosis as defined under the Social Security Administration." Scope: Illinois SLP sites that have a dementia care unit, from 1 Jan 2027, pending CMS approval. Suggest: "Only Supportive Living sites with a dementia care unit can take this group, and HFS says those units 'may accept' them, so ask each unit."
- Contact for the question the guide tells families to ask. Source (same notice): "Please contact the Bureau of Long-Term Care via email at HFS.SLF@illinois.gov with questions regarding this notice." Scope: written to providers; a family could still use it to ask whether approval has come, and the guide should say the address is the one HFS gives providers.
- Consistency (unchanged sentences): the Short answer's age lines "(60, 22-64 with a physical disability, or 65)" and the "So the gap is real" paragraph are still correct today, but once CMS approves they will miss the 44-64 dementia-unit route; a clause such as "and, once federal approval comes, 44-64 for Supportive Living dementia care units" would keep them in step with the new paragraph.

Quotations checked: 4. Claims scope-checked: 13. Scope defects: 1. Corrections required: 1.
Verdict: publish-ready after corrections (one scope defect: the restatement of the 44-64 rule drops the statute's "meets all other eligibility requirements" condition; every quotation is found word for word and every link resolves)
Reader: agent in cse_014eaiSbwiTLukVBwsRgmG5H
Corrections applied: claude/younger-onset-slp-dementia-2027 0be9b92, 16 Dec 2026, cse_014eaiSbwiTLukVBwsRgmG5H (1 scope defect; addition: DCUs only. Not applied: HFS.SLF address, written to providers; short-answer update waits for CMS approval)
