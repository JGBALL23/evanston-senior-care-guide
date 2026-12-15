# Reader A: commit 1ed6f19 (claude/nssc-caregiver-line-20261215), North Shore Senior Center caregiver line

Independent reader, 15 Dec 2026. Clone at /tmp/reader-nssc-A, branch claude/nssc-caregiver-line-20261215 (HEAD 1ed6f19). Nothing in the repository changed, nothing committed, pushed or sent, no one contacted.

Checker: `quotecheck.py` on evanston-respite-care (1/1 FOUND, 1 unreadable page), evanston-who-to-call (14/14 FOUND), illinois-who-to-call (7/7 FOUND), illinois-family-caregiver-support-program (12/12 FOUND). No NEAR MATCH, no NOT FOUND. The unreadable page (ftp.ilga.gov 77 Ill. Adm. Code 295.4000) I fetched myself. Section 295.4000(a) reads "No more than 120 days prior to admission of a resident to any establishment, a comprehensive assessment ... shall be completed by a physician". The respite guide's 120-day sentence holds, and its scope (an establishment licensed under the Assisted Living and Shared Housing Act) is the same as the source's.

The source for every changed sentence is ilaging.illinois.gov/programs/caregiver/crc2.html, which I re-read today (HTTP 200), under the heading "Region 13 - Suburban Chicago". It reads:
- "All of Suburban Cook County AgeOptions, Inc. 1048 Lake Street Oak Park, IL 60301 708-383-0258"
- "Evanston & Niles Townships North Shore Senior Center - Niles 7900 N. Milwaukee Avenue, Suite 2-20B Niles, Illinois 60714 847-864-3721"
- "Maine, New Trier & Northfield Townships North Shore Senior Center 161 Northfield Road Northfield, Illinois 60093 847-784-6000"

The center's statement: the loop's record (ACQ-1126) gives it as info@nssc.org, 15 Dec 20:22Z, "The information listed is inaccurate." I cannot read that email. The guide reports it as the center's statement, which is fair. But the email does not tell anyone to call Northfield. That advice is the guide's own conclusion. The center's own home page (nssc.org, read today, not a cited source) gives only "161 Northfield Road, Northfield, IL 60093" and "(847) 784-6000", and names no Niles office. So the advice is sound. But the state list gives 847-784-6000 for Maine, New Trier and Northfield Townships, not for Evanston. Four places present that number as simply "the number the same list gives", without the area it is listed for.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | evanston-respite-care, short answer: the Department lists North Shore Senior Center in Niles, 847-864-3721, as the resource center for Evanston and Niles Townships | Evanston and Niles Townships caregivers | crc2 "Region 13 - Suburban Chicago": "Evanston & Niles Townships North Shore Senior Center - Niles ... 847-864-3721" | same |
| 2 | evanston-respite-care, short answer: "the center told this guide on 15 December 2026 that this listing is not accurate" | the center's statement | the center's email (ACQ-1126 log): "The information listed is inaccurate." (cannot be read by this reader) | same, as an attributed statement |
| 3 | evanston-respite-care, short answer: "...not accurate: call its Northfield office, 847-784-6000, the number the same list gives for the center in Northfield." | a caregiver in Evanston. The colon makes the call-Northfield advice read as the center's | crc2 "Region 13 - Suburban Chicago": 847-784-6000 is listed for "Maine, New Trier & Northfield Townships". The center's email gives no number | SCOPE DEFECT (correction 1) |
| 4 | evanston-respite-care, body: "the Department's list ... gives North Shore Senior Center - Niles, 7900 N. Milwaukee Avenue, Niles, 847-864-3721, for Evanston and Niles Townships" | Evanston address | same row as #1 | same |
| 5 | evanston-respite-care, body: "...call the center's Northfield office instead: the same list gives North Shore Senior Center, 161 Northfield Road, Northfield, 847-784-6000." | Evanston address | crc2: that row is for "Maine, New Trier & Northfield Townships" | SCOPE DEFECT (correction 2) |
| 6 | evanston-who-to-call, "Help for you, the caregiver": for Evanston and Niles Townships the list gives NSSC - Niles, 7900 N. Milwaukee Avenue, 847-864-3721 | Evanston and Niles Townships | same row as #1 | same |
| 7 | evanston-who-to-call: "...so call the center's Northfield office instead: the same list gives North Shore Senior Center, 161 Northfield Road, Northfield, 847-784-6000." | Evanston caregiver | crc2: row for "Maine, New Trier & Northfield Townships" | SCOPE DEFECT (correction 3) |
| 8 | illinois-who-to-call: AgeOptions, Oak Park, 708-383-0258, for all of suburban Cook; NSSC - Niles, 847-864-3721, for Evanston and Niles Townships; CDFSS, 312-744-4016, for the City of Chicago | as stated per area | crc2 Region 13 rows for #1 and AgeOptions. 312-744-4016 is found on the cited Region 7-13 list today | same |
| 9 | illinois-who-to-call: "...so for Evanston or Niles call the center's Northfield office, which the same list gives as 161 Northfield Road, Northfield, 847-784-6000." | Evanston or Niles caregiver | crc2: row for "Maine, New Trier & Northfield Townships" | SCOPE DEFECT (correction 4) |
| 10 | illinois-family-caregiver-support-program: For "Evanston & Niles Townships" (quotation FOUND) it lists the Niles office, 7900 N. Milwaukee Avenue, Suite 2-20B, Niles, 847-864-3721 | Evanston and Niles Townships | crc2 Region 13, same characters | same |
| 11 | illinois-family-caregiver-support-program: For "Maine, New Trier & Northfield Townships" (quotation FOUND) it lists the Northfield office, 161 Northfield Road, 847-784-6000 | those townships | crc2 Region 13, same | same |
| 12 | illinois-family-caregiver-support-program: "North Shore Senior Center told this guide on 15 December 2026 that the listing for Evanston and Niles Townships is not accurate, so for a parent in Evanston call the center's Northfield office, 847-784-6000." | parent in Evanston | the center's statement, plus the Northfield row, whose area the sentence before it already gives | same |
| 13 | illinois-family-caregiver-support-program: AgeOptions in Oak Park, 708-383-0258, for "All of Suburban Cook County" (quotation FOUND), with its TCARE assessment | all of suburban Cook County | crc2 Region 13 first row, with link "TCARE (Tailored Caregiver Assessment and Referral) - AgeOptions" | same |
| 14 | pay-plan-data.js start line: "For Evanston and Niles Townships, call North Shore Senior Center's Northfield office, 847-784-6000 (the center told this guide on 15 December 2026 that the state's listing of its Niles office, 847-864-3721, is not accurate); elsewhere, the Senior HelpLine." | Evanston and Niles Townships | does not claim the state lists 847-784-6000 for Evanston. The Niles listing matches crc2. 847-784-6000 is the center's own number (crc2 Northfield row, and nssc.org) | same |
| 15 | who-to-call printable, row "North Shore Senior Center - Northfield office 847-784-6000": "Caregiver help for Evanston and Niles Townships. The state lists its Niles office, 847-864-3721; the center told us on 15 Dec 2026 that is not accurate." (sources 12, 13) | the Northfield number presented as the Evanston and Niles caregiver line, citing the state pages | crc2 gives this number for "Maine, New Trier & Northfield Townships". Neither cited source, nor the center's email, says it serves Evanston and Niles | SCOPE DEFECT (correction 5) |
| 16 | "Last reviewed 15 December 2026" / "Every figure on this page was read from the source listed above on 15 December 2026" (all four pages) | every figure on each page | Per ACQ-1126, only crc2 was re-read on 15 Dec. My own re-reading today: every phone number and dollar figure on the four pages ($17,500, $33,562, $44,533, $55,500, $4.7 million, 1-800-252-8966, 1-866-800-1409, 1-800-252-4343, 1-844-528-8444, 847-866-2919, 847-448-8696/8250/8112, 708-209-1500, 708-383-0258, 312-744-4016, 847-864-3721, 847-784-6000) is on a cited page today; all 34 quotations are FOUND; the 120-day rule holds | holds as read today |
| 17 | Links in the changed lines: /guides/evanston-respite-care/, /guides/illinois-family-caregiver-support-program/, /sourcing/, tel:+18477846000, tel:+17083830258, tel:+13127444016 | n/a | all internal paths exist on main. Tel links match the printed numbers. 847-864-3721 no longer has a tel link | same |

## Required corrections

1. evanston-respite-care, short answer. Replace "but the center told this guide on 15 December 2026 that this listing is not accurate: call its Northfield office, 847-784-6000, the number the same list gives for the center in Northfield." with:
   "but the center told this guide on 15 December 2026 that this listing is not accurate, so call the center's Northfield office, 847-784-6000, which the same list gives for Maine, New Trier and Northfield Townships."
   Source, crc2.html, "Region 13 - Suburban Chicago": "Maine, New Trier & Northfield Townships North Shore Senior Center 161 Northfield Road Northfield, Illinois 60093 847-784-6000". The center's statement ("The information listed is inaccurate.") gives no number, so the advice must not read as the center's.

2. evanston-respite-care, body ("Start with the Caregiver Resource Center"). Replace "the same list gives North Shore Senior Center, 161 Northfield Road, Northfield, 847-784-6000." with:
   "the same list gives North Shore Senior Center, 161 Northfield Road, Northfield, 847-784-6000, for Maine, New Trier and Northfield Townships."
   Source: as in 1.

3. evanston-who-to-call, "Help for you, the caregiver". Make the same replacement as in 2: "...the same list gives North Shore Senior Center, 161 Northfield Road, Northfield, 847-784-6000, for Maine, New Trier and Northfield Townships."
   Source: as in 1.

4. illinois-who-to-call, "Help for you, the caregiver". Replace "which the same list gives as 161 Northfield Road, Northfield, 847-784-6000." with:
   "which the same list gives, for Maine, New Trier and Northfield Townships, as 161 Northfield Road, Northfield, 847-784-6000."
   Source: as in 1.

5. Who-to-call printable (tools/who_to_call_sheet.mjs; rebuild the PDF and keep it to one page). Replace the note "Caregiver help for Evanston and Niles Townships. The state lists its Niles office, 847-864-3721; the center told us on 15 Dec 2026 that is not accurate." with:
   "State lists this office for Maine, New Trier & Northfield Twps.; for Evanston & Niles it lists the Niles office, 847-864-3721, which the center told us on 15 Dec 2026 is not accurate."
   Source: as in 1, plus the "Evanston & Niles Townships North Shore Senior Center - Niles ... 847-864-3721" row under the same heading.

## Recommended additions (not defects; apply as Improve, verified later)

- evanston-respite-care and evanston-who-to-call: neither page names AgeOptions. Now that the Evanston and Niles row is disputed, an Evanston caregiver has a second official route. Source crc2.html, "Region 13 - Suburban Chicago": "All of Suburban Cook County AgeOptions, Inc. 1048 Lake Street Oak Park, IL 60301 708-383-0258". Its scope is every suburban Cook caregiver, Evanston included. illinois-who-to-call and illinois-family-caregiver-support-program already give it.
- Printable footer: it still reads "Sources (checked 8 December 2026)", but the caregiver row now depends on the 15 Dec re-read of crc2 and the center's 15 Dec statement. Consider giving the date on that row or in the footer.

Quotations checked: 34. Claims scope-checked: 17. Scope defects: 5. Corrections required: 5.
Verdict: publish-ready after corrections

Reader: agent in cse_014eaiSbznzf6X2VNtq1UvAW
Corrections applied: claude/nssc-caregiver-line-20261215 cfb47ac, 2026-12-15, cse_014eaiSbznzf6X2VNtq1UvAW (findings of readers A and B together)
