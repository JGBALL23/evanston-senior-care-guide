# Reader D: commit d2185d8 (claude/nssc-caregiver-line-20261215), North Shore Senior Center caregiver line, round 3

Independent reader D, 15 Dec 2026. I cloned the branch to /tmp/reader-nssc-D at HEAD d2185d84. I changed nothing in the repository, committed nothing, pushed nothing, sent nothing and contacted no one. I read readers A and C's files only to know what this commit answers. Every result below is from my own reading.

## Checker (quotecheck.py, run 15 Dec 2026, full output read)

- evanston-respite-care: 3 quotations, 3 FOUND; 13 cited pages, 0 unreadable.
- evanston-who-to-call: 16 quotations, 16 FOUND; 20 cited pages, 0 unreadable.
- illinois-who-to-call: 8 quotations, 8 FOUND; 1 short term (found); 14 cited pages, 0 unreadable.
- No NEAR MATCH and no NOT FOUND. d2185d8 adds no quotation and changes none.
- The checker reuses cached copies of pages. I therefore fetched all 36 distinct cited pages on the three guides fresh today, and all 36 returned HTTP 200. The 5 ftp.ilga.gov pages were fetched with the checker's ILGA intermediate certificate; openssl verify returned OK.

## What d2185d8 changes

- On each of the three guides: the byline "Last reviewed ... 2026", the footer "Every figure on this page was read from the source listed above on ... 2026", the closing "Last reviewed", and dateModified and the sitemap lastmod. All now say 15 December 2026.
- illinois-who-to-call gains "listed": "2026-12-07". build-guides.py uses that date only for newest_listed(), and the guides index is unchanged.
- The pay-plan start line (pay-plan-data.js, and the same text in _dist).
- The printable: the caregiver row's note, and its "Sources" footer.

## Figures re-read today (the basis for "every figure ... on 15 December 2026")

I checked every figure on the three pages against my fresh copies. All are on the cited page today, and each is used for the same case the source states it for:

- $17,500: ccp.html, the CCP eligibility list, non-exempt assets.
- $33,562, $44,533 and $55,500: benefitsaccess.html.
- 1-800-252-8966 and 1-866-800-1409: ilaging pages.
- 800-252-4343: dph complaints, "Monday-Friday 8:30 a.m. to 4:30 p.m.". dph nursing-homes calls it the "24-hour a day Nursing Home Hotline".
- 1-844-528-8444: hfs SLP complaint page.
- 847-866-2919, 847-448-8696, 847-448-8250 and (847) 448-8112: City of Evanston pages.
- 708-209-1500: progresscil.org.
- 708-383-0258, 847-864-3721, 847-784-6000 and 312-744-4016: crc2.html.
- 120 days: 77 Ill. Adm. Code 295.4000(a).
- "in an excess of 4 hours": 320 ILCS 10/2.
- 5%: Medicare.gov hospice, inpatient respite care.
- "one occurrence within a 12-month period", "18 years of age or older" and HUD 80%: City Emergency Assistance page.
- 0% and <80% AMI: Housing Rehab Loans.
- "winter 2025-26": Snow Shoveling page.
- "August 2026": Senior Social Services.

Reader A's 15 Dec list named the phone numbers and dollar figures. My re-read today also covers the percentages, time limits and dates.

## Reader check 2026-12-15

- **evanston-respite-care**, byline and closing line "Last reviewed 15 December 2026"; footer "Every figure on this page was read from the source listed above on 15 December 2026."
  - Source: every figure on the page is on its cited page today (list above). The new caregiver figures are on crc2.html, "Region 13 - Suburban Chicago": "All of Suburban Cook County AgeOptions, Inc. ... 708-383-0258", "Evanston & Niles Townships North Shore Senior Center - Niles ... 847-864-3721" and "Maine, New Trier & Northfield Townships North Shore Senior Center 161 Northfield Road ... 847-784-6000".
  - Result: same scope. The date is true. This closes reader C's correction 1.
- **evanston-who-to-call**, the same three date lines, 15 December 2026.
  - Source: the same crc2 rows. All 23 figures on the page are found today, including (847) 448-8112 and the 12-month period on the Emergency Assistance page.
  - Result: same scope. The date is true. This closes the page part of reader C's correction 2.
- **illinois-who-to-call**, the same three date lines, 15 December 2026, and "listed" 2026-12-07.
  - Source: crc2 "Region 13 - Suburban Chicago" (Maine, New Trier & Northfield row, 847-784-6000). All figures are found today, including the Benefit Access limits on benefitsaccess.html.
  - Result: same scope. The date is true. "listed" keeps the first-listed date and changes no page. This closes reader C's correction 3.
- **pay-plan start line**: "For Evanston and Niles Townships the state lists North Shore Senior Center's Niles office, 847-864-3721; the center told this guide on 15 December 2026 that the guide's line about it was not accurate, so you can also reach the center at its Northfield office, 847-784-6000 (which the state lists for Maine, New Trier and Northfield Townships), or AgeOptions, 708-383-0258, which the state lists for all of suburban Cook County; elsewhere, the Senior HelpLine."
  - Source: crc2 "Region 13 - Suburban Chicago", the three rows quoted above.
  - Result: same scope. Each number now carries the area the state lists it for. The text in pay-plan-data.js and _dist/pay-plan-data.js is identical. It links to /guides/illinois-family-caregiver-support-program/, which exists on main.
- **Printable caregiver row** (tools/who_to_call_sheet.mjs and _dist/downloads/evanston-who-to-call.pdf, 1 page): "North Shore Senior Center – Northfield office 847-784-6000 / State list: this office for Maine, New Trier, Northfield; Evanston: Niles office 847-864-3721 (center says our line was not accurate); AgeOptions 708-383-0258."
  - Source: crc2 "Region 13 - Suburban Chicago", the same three rows. AgeOptions is listed for "All of Suburban Cook County", which includes Evanston, the sheet's stated address.
  - Result: same scope.
- **Printable source line**: "Sources (checked 8 December 2026; caregiver row 15 Dec):"
  - Source: crc2 and crc re-read 15 Dec 2026 (both HTTP 200 today, with the rows above).
  - Result: the footer is correct. However, the sheet's lead line, which this commit did not change, still reads: "Public offices that handle each situation for an Evanston address. Every number was read on the office's own page on 8 December 2026; offices can change them."
    - That is untrue for the caregiver row. 708-383-0258 and 847-784-6000 were not on the sheet on 8 December: the base 270e32a row had only 847-864-3721. All three caregiver numbers were read on 15 December. They were read on the state's Resource Centers list, not on the office's own page, and AgeOptions is not the office named in that row.
    - The printable therefore gives two dates for the same numbers.
    - Required correction: make the lead line say, for example, "Every number was read on the office's own page on 8 December 2026, except the caregiver row, read on the Illinois Department on Aging's Resource Centers list on 15 December 2026; offices can change them." Then rebuild the PDF and confirm it stays one page.
- **Links**: all links in or beside the changed lines exist on origin/main: /sourcing/, the three guides, /guides/illinois-family-caregiver-support-program/ and /downloads/evanston-who-to-call.pdf. The tel links in the caregiver lines did not change.
- **Advice to the reader**: whom to call and what it costs are unchanged from cfb47ac and still match crc2 today. Reader C's recommended addition (the NSSC Caregiver Support line, 847-784-6041, from nssc.org/programs/caregiver-support/) is still open as an Improve item. It is not a bar.

Reopened: the printable's lead line still says "Every number was read on the office's own page on 8 December 2026", which contradicts its new footer: the caregiver row's numbers were read on the state's Resource Centers list on 15 December 2026, so the lead line needs that exception (rebuild the PDF; keep it one page).

Reader: agent in cse_014eaiSbznzf6X2VNtq1UvAW
Corrections applied: claude/nssc-caregiver-line-20261215 a6d996f, 2026-12-15, cse_014eaiSbznzf6X2VNtq1UvAW (printable lead line dates the caregiver row)
