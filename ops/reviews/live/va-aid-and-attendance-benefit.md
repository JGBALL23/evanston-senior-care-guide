# Accuracy audit: va-aid-and-attendance-benefit (live)

- Page: main 4dc2468, /guides/va-aid-and-attendance-benefit/ (last reviewed 29 Oct 2026). Audited 2026-11-25, session cse_014eaiSaeYoez1bK3E9MFwz4, task ACQ-075.
- Quotation checker: `quotecheck.py --site /tmp/main --slug va-aid-and-attendance-benefit`: 9 quotations, 9 FOUND; 7 cited pages, 0 unreadable.

## Sources (fetched 2026-11-25)

1. VA.gov Aid and Attendance and Housebound. 2. Veterans Pension eligibility. 3. Veterans Pension rates ("From December 1, 2025, to November 30, 2026, the net worth limit ... is $163,699"; past tables listed up to "2025 rates (effective December 1, 2024)", so the current table is the one effective 1 Dec 2025). 4. Survivors Pension. 5. Survivors Pension rates. 6. How to apply. 7. $90 rate in a Medicaid-covered nursing facility.

## Scope table

| # | Guide's claim | Guide's scope | Source's scope | Result |
|---|---|---|---|---|
| 1 | A&A four conditions, quoted | pension recipients (veteran or survivor) | Src 1 | same |
| 2 | Housebound quote; not both at once | pension recipients | Src 1 | same |
| 3 | Discharge "didn't receive a dishonorable discharge"; upgrade or Character of Discharge review | veterans | Src 2 | same |
| 4 | Three service bars by start date; wartime periods | veterans | Src 2 | same |
| 5 | Veteran MAPR: $17,441/$22,839; HB $21,313/$26,710; A&A $29,093/$34,488 | veterans, no / one dependent, rates effective 1 Dec 2025 | Src 3 tables | same |
| 6 | Medical expenses: only the part above 5% of MAPR | veterans | Src 3 note ("above 5% of your MAPR amount") | same |
| 7 | Net worth limit $163,699, 1 Dec 2025 to 30 Nov 2026, includes spouse | veterans and survivors | Src 3 and Src 5 | same |
| 8 | Survivor MAPR: $11,699/$15,311; HB $14,298/$17,902; A&A $18,697/$22,304 | surviving spouse, no / one child | Src 5 tables | same (the guide omits the separate Spanish-American War survivor rate, which applies to no reader of this site) |
| 9 | $90 a month for a veteran with no dependents in a Medicaid-covered nursing facility | as source | Src 7, quoted | same |
| 10 | Five ways to apply; 21-2680; 21-0779 for nursing home residents; intent to file | claimants | Src 6 | same |
| 11 | $2,424 a month vs $6,219 Illinois median | arithmetic and the site's cost guide | 29,093 / 12 = 2,424.4 | same |

Links: va-veteran-directed-care-program, assisted-living-cost-illinois, va-nursing-home-and-respite-care, does-medicare-pay-for-senior-care live on main. Advice right for a veteran's family; no community ranking, no Westminster Place claim.

Quotations checked: 9. Claims scope-checked: 11. Scope defects: 0. Corrections required: 0.

Dated note: every rate on the page is labelled with its period, so the page stays accurate after 30 Nov 2026 but becomes out of date when VA posts the rates effective 1 Dec 2026. Follow-up queued (key technical:va-pension-dec2026-rates).

Verdict: holds


Corrections applied: claude/va-pension-dec2026-rates dd80dce (PR #355), 16 Dec 2026, cse_014eaiSf1z1gpkkL6sswfrSW (ACQ-076): 12 MAPR figures, net worth limit $169,593 and its period 1 Dec 2026 to 30 Nov 2027, rate-table date 1 December 2026.

## Reader check 2026-12-16

Independent reader; branch claude/va-pension-dec2026-rates at dd80dce, cloned to /tmp/reader-va-aid-and-attendance-benefit. `quotecheck.py --slug va-aid-and-attendance-benefit`: 9 quotations, 9 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 7 cited pages, 0 unreadable. No quotation changed in this commit. VA.gov Veterans Pension rates and Survivors Pension rates fetched 16 Dec 2026 (both "Date of cost-of-living increase: December 1, 2026", "Last updated: December 16, 2026").

- "VA.gov's rate tables (current as of the cost-of-living increase effective 1 December 2026) give the Maximum Annual Pension Rate, or MAPR ..." / Veterans Pension rates, "Find your Maximum Annual Pension Rate (MAPR) amount": "Date of cost-of-living increase: December 1, 2026". Same scope (veterans, federal, rates from 1 Dec 2026).
- "Pension alone: $18,069 a year with no dependents, $23,662 with one" / "For Veterans with no dependents": "You don't qualify for Housebound or Aid and Attendance benefits 18,069"; "For Veterans with at least 1 dependent spouse or child ... If you have 1 dependent": 23,662. Same.
- "Housebound: $22,081 a year with no dependents, $27,672 with one" / same tables: 22,081; 27,672. Same.
- "Aid and Attendance: $30,141 a year with no dependents, $35,730 with one" / same tables: 30,141; 35,730 (also VA's worked example "Your MAPR amount = $35,730" for a veteran with a dependent spouse). Same.
- "The Aid and Attendance ceiling for a veteran with no dependents — $30,141 a year ... works out to roughly $2,511 a month — against a median Illinois assisted living cost of $6,219 a month" / Veterans table, no dependents, A&A 30,141; 30,141 / 12 = 2,511.75, VA rounds monthly amounts down (its own example: $25,730 a year "or $2,144 paid each month"); $6,219 matches assisted-living-cost-illinois on main. Same.
- "Net worth is capped separately, at $169,593 for the period running 1 December 2026 through 30 November 2027, and it includes a spouse's net worth too." / Veterans Pension rates, "What's the net worth limit to be eligible for Veterans Pension benefits?": "From December 1, 2026, to November 30, 2027, the net worth limit to be eligible for Veterans Pension benefits is $169,593." Same.
- "... the same $169,593 net worth limit applies." (surviving spouse) / Survivors Pension rates, "What's the net worth limit to be eligible for Survivors Pension benefits?": "From December 1, 2026, to November 30, 2027, the net worth limit to be eligible for Survivors Pension benefits is $169,593." Same (surviving spouse, same period).
- "Basic Survivors Pension: $12,121 a year with no dependents, $15,863 with one child" / Survivors rates, "If you have no dependents and…": 12,121; "If you have 1 dependent child and…": 15,863. Same.
- "Housebound: $14,813 with no dependents, $18,547 with one child" / same tables: 14,813; 18,547. Same.
- "Aid and Attendance: $19,371 with no dependents, $23,107 with one child" / same tables: 19,371; 23,107 (the separate Spanish-American War survivor rates 20,154 / 23,807 apply to no reader of this site). Same.
- Meta/OG/JSON-LD description "A wartime veteran with no dependents can get at most $30,141 a year with Aid and Attendance" / Veterans table, no dependents, A&A 30,141. Same.
- "Every figure on this page was read from the source listed above on 16 December 2026." and "Last reviewed 16 December 2026." / all 7 cited VA.gov pages read 16 Dec 2026 (rates pages above; $90 page still gives "$90 monthly payment" for a veteran or survivor with no dependents in a Medicaid-covered nursing facility; 5% medical-expense rule still on the rates page). Same.
- Links (d): all 6 internal guide links and /sourcing/ exist on main; the 7 VA.gov links return 200. The sibling sentence changed in va-veteran-directed-care-program ("covers the $30,141 ceiling") matches the same table.
- Recommended addition (not a defect, no bar): Veterans Pension rates, "What's the 3-year look-back period for asset transfers?": "If you transfer assets for less than fair market value during the look-back period, and those assets would have pushed your net worth above the limit for a VA pension, you may be subject to a penalty period of up to 5 years." Scope: veterans applying for pension (Survivors Pension rates page says the same for survivors). The guide gives the net worth limit to families weighing eligibility but does not mention the look-back; add one sentence after the net worth paragraph.

Quotations checked: 9. Claims scope-checked: 13. Scope defects: 0. Corrections required: 0.
Corrections verified
Reader: agent in cse_014eaiSf1z1gpkkL6sswfrSW

Corrections applied: claude/va-pension-dec2026-rates 1d03613 (PR #355), 16 Dec 2026, cse_014eaiSf1z1gpkkL6sswfrSW (ACQ-1153): recommended addition, 3-year look-back and penalty period of up to 5 years.

## Reader check 2026-12-16

Independent reader (second check, of 1d03613); branch claude/va-pension-dec2026-rates at 1d03613, cloned to /tmp/reader3-va-aid-and-attendance-benefit. `quotecheck.py --slug va-aid-and-attendance-benefit`: 10 quotations, 10 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 7 cited pages, 0 unreadable. Changed: build-guides.py and _dist/guides/va-aid-and-attendance-benefit/index.html, one paragraph (net worth), three new sentences; built page matches build source. VA.gov Veterans Pension rates and Survivors Pension rates fetched 16 Dec 2026.

- "Giving money away to get under the limit does not work: VA reviews transfers made in the 3 years before the claim, and in its words, "If you transfer assets for less than fair market value during the look-back period, and those assets would have pushed your net worth above the limit for a VA pension, you may be subject to a penalty period of up to 5 years."" / Veterans Pension rates, "What's the 3-year look-back period for asset transfers?": "When we receive a pension claim, we review the terms and conditions of any assets the Veteran may have transferred in the 3 years before filing the claim. If you transfer assets for less than fair market value during the look-back period, and those assets would have pushed your net worth above the limit for a VA pension, you may be subject to a penalty period of up to 5 years. You won't be eligible for pension benefits during this time." Quotation FOUND character for character. Same scope (veteran claiming pension, federal, current page; the paragraph it sits in is about the veteran's net worth limit). "Does not work" is backed by "You won't be eligible for pension benefits during this time", and the quoted "may" and its condition (assets that would have pushed net worth above the limit) are kept in the same sentence. The 2018 start date in the source's note ("A look-back period never includes a date before October 18, 2018") no longer narrows any claim filed now, so its omission changes no reader's case.
- "The Survivors Pension rates page sets the same 3-year look-back for a surviving spouse." / Survivors Pension rates, "What's the 3-year look-back period for asset transfers?": "we review the terms and conditions of any assets the survivor may have transferred in the 3 years before filing the claim ... If you transfer assets for less than fair market value during the look-back period, and those assets would have pushed your net worth above the limit for a VA Survivors Pension, you may be subject to a penalty period of up to 5 years." Same scope (surviving spouse, same 3 years, same up-to-5-year penalty); the veteran-page quotation is not stretched to survivors, the survivor rule is attributed to its own page.
- Unchanged neighbours re-read: "$169,593 for the period running 1 December 2026 through 30 November 2027" / Veterans Pension rates: "From December 1, 2026, to November 30, 2027, the net worth limit ... is $169,593." Same.
- Links (d): no link added by 1d03613; all internal guide links, /sourcing/ and / exist on main; the 7 VA.gov links return 200 (16 Dec 2026).
- Advice (e): right for the family of a veteran or surviving spouse weighing a claim (do not give assets away to meet the limit). No further option for these readers left out that changes what they do.

Quotations checked: 10. Claims scope-checked: 3. Scope defects: 0. Corrections required: 0.
Corrections verified
Reader: agent in cse_014eaiSf1z1gpkkL6sswfrSW

## Reader check 2026-12-25

Independent reader (check of 3d1e1a4, Improve: free help and fees); branch claude/va-free-help-20261225 at 3d1e1a4, cloned to /tmp/reader-va-aid-and-attendance-benefit. `quotecheck.py --slug va-aid-and-attendance-benefit`: 12 quotations, 12 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 9 cited pages, 0 unreadable. Changed: build-guides.py (two SRC entries, sources list, reviewed date), _dist page (one new paragraph under "How to apply", two new sources, dates); built page matches build source. VA.gov accredited representative FAQs, IDVA Veteran Service Officers page, its VSO Locator County List, and the VA.gov Veterans and Survivors Pension rates and $90 pages fetched 25 Dec 2026 (all 200).

- "VA.gov says: "The services that an accredited VSO representative provides on your VA benefit claim are always free."" / VA accredited representative FAQs, "What services do accredited VSO representatives often provide?": same sentence, character for character. Same scope (any VA benefit claim, federal, accredited VSO representatives only; the guide does not stretch it to attorneys or claims agents).
- "It says an accredited attorney or claims agent can charge fees only after VA has made a decision on the initial claim, has received a fee agreement signed by both the claimant and the attorney or claims agent, and has received VA Form 21-22a appointing them as representative." / same FAQs, "Other questions you may have about accredited representatives": "An accredited attorney or claims agent can charge you fees for their services only after all of these are true: We made a decision on your initial claim, and We received a fee agreement signed by both you and the accredited attorney or claims agent, and We received your VA Form 21-22a appointing the accredited attorney or claims agent as your representative". Same scope (accredited attorneys and claims agents, all three conditions kept, joined by "and" as in the source).
- "In Illinois, the Department of Veterans' Affairs says: "Our VSOs are trained and accredited by the US Department of Veterans Affairs to provide free assistance to veterans and their dependents and survivors."" / IDVA Veteran Service Officers, "Find a Veteran Service Officer": same sentence, character for character. Same scope (IDVA's own VSOs, Illinois, the veteran and dependents and survivors, so it covers a surviving spouse this guide addresses); "In Illinois" is in the same sentence.
- "That includes applying for federal and state benefits; its Veteran Service Officers page lists the offices." / IDVA Veteran Service Officers, "Find a Veteran Service Officer": "This includes not only applying for federal and state benefits but also providing resources related to the following: Compensation and Pension ..."; and "IDVA runs full-time and part-time (itinerant) offices across the state ... To contact a VSO click here for VSO Lookup . Use our VSO Support Request to be contacted by a VSO." First clause same scope. Second clause still wrong: the cited page does not list the offices; it links to a separate page, "VSO Locator County List" (https://veterans.illinois.gov/serviceoffices/vso-locator-countylist.html: "The following are the Veteran Service Office locations in Illinois. Not all services are offered at each location."). Correction: "That includes applying for federal and state benefits; its Veteran Service Officers page links to a county list of its offices (VSO Lookup) and to a VSO Support Request form for asking a VSO to contact you." (The second half also covers the recommended addition below.)
- "Every figure on this page was read from the source listed above on 25 December 2026." and "Last reviewed 25 December 2026." / Veterans Pension rates (18,069; 23,662; 22,081; 27,672; 30,141; 35,730; 169,593; "December 1, 2026"), Survivors Pension rates (12,121; 15,863; 14,813; 18,547; 19,371; 23,107; 169,593) and the $90 page all re-read 25 Dec 2026 and unchanged. Same.
- Links (d): the two new external links return 200; no internal link added; the internal links checked 16 Dec are unchanged in this commit.
- Advice (e): right for the family of an Illinois veteran or surviving spouse (free help first, no fee on an initial claim unless all three conditions are met). Recommended addition (not a defect): IDVA Veteran Service Officers, "Find a Veteran Service Officer": "Use our VSO Support Request to be contacted by a VSO." Scope: Illinois, IDVA VSOs, any veteran, dependent or survivor; it gives a family who cannot travel a way to be called back. Folded into the corrected sentence above.

Quotations checked: 2 (changed). Claims scope-checked: 5. Scope defects: 0. Corrections required: 1.
Reopened: "its Veteran Service Officers page lists the offices" is not what the cited page does; it links to the VSO Locator County List and a VSO Support Request form. Replace with the corrected sentence above.

## Reader check 2026-12-25 (second, of 4d9fe7f)

Independent reader; branch claude/va-free-help-20261225 at 4d9fe7f, cloned to /tmp/reader-va-aid-and-attendance-benefit-v2. `quotecheck.py --slug va-aid-and-attendance-benefit`: 12 quotations, 12 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 9 cited pages, 0 unreadable. Changed: build-guides.py and _dist page, one paragraph under "How to apply" (the last clause split into two sentences); built page matches build source. IDVA Veteran Service Officers page, its VSO Locator County List and its VSO Support Request page fetched 25 Dec 2026 (all 200).

- "That includes applying for federal and state benefits." / IDVA Veteran Service Officers, "Find a Veteran Service Officer": "This includes not only applying for federal and state benefits but also providing resources related to the following: Compensation and Pension ..." Same scope (IDVA VSOs, Illinois; "That" refers to the quoted free assistance to veterans, dependents and survivors in the sentence before).
- "Its Veteran Service Officers page links to a county list of its offices and to a VSO Support Request form for asking a VSO to contact you." / IDVA Veteran Service Officers, "Find a Veteran Service Officer": "To contact a VSO click here for VSO Lookup . Use our VSO Support Request to be contacted by a VSO." The "VSO Lookup" link goes to https://veterans.illinois.gov/serviceoffices/vso-locator-countylist.html ("VSO Locator County List ... The following are the Veteran Service Office locations in Illinois. Not all services are offered at each location."); the "VSO Support Request" link goes to https://veterans.illinois.gov/serviceoffices/vso-support-request, a request form whose office choices include "Cook/Evanston". Same scope (Illinois, IDVA VSOs, any veteran, dependent or survivor); the earlier defect ("lists the offices") is gone, and the recommended addition (VSO Support Request) is in. No link was added by this commit, so (d) is unchanged from the previous check.
- Advice (e): right for the family of an Illinois veteran or surviving spouse; a family that cannot travel now knows it can ask to be called. Nothing further left out.

Quotations checked: 12. Claims scope-checked: 2. Scope defects: 0. Corrections required: 0.
Corrections verified
Reader: agent in cse_014eaiSdindUWXQ3LzjxsLSA
