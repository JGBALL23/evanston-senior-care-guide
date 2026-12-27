# Reader review: illinois-senior-property-tax-deferral-moving

Reviewed 2026-12-27 at commit 62f13e0 (branch drafts), read in /tmp/reader-illinois-senior-property-tax-deferral-moving. Source text in build-guides.py and the built page in _dist/guides/illinois-senior-property-tax-deferral-moving/index.html.

Checker: `quotecheck.py` found 6 of 6 quotations, with 0 NEAR MATCH, 0 NOT FOUND and 0 unreadable pages. I fetched both cited pages myself on 2026-12-27 and both returned HTTP 200:
- PIO-64: https://tax.illinois.gov/research/publications/pio-64.html. The page footer reads "(PIO-64 - November 2025)".
- Program information page: https://tax.illinois.gov/localgovernments/localtaxallocation/sctd-info.html. It links PIO-64, PTAX-1305 and PTAX-1306. The PTAX-1306 PDF returns HTTP 200.

The whole program is an Illinois state program run through the county collector, and the person it covers is the owner-taxpayer. No payer or care setting applies, except the nursing home / sheltered care exception and the move rows below.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | Q "defer all or part of their property tax and special assessment payments on their principal residences." | qualified seniors, Illinois | qualified senior citizens, principal residence (What is the Senior Citizens Real Estate Tax Deferral Program?) | same |
| 2 | Q "similar to a loan against the property's market value" | the deferral | the deferral (same heading) | same |
| 3 | Q "Deferrals may continue even if the property is unoccupied because the taxpayer is temporarily residing, for not more than one year, in a nursing or sheltered care home." Introduced with "On a move, the Department says:" | a parent who moves, on a page whose H1 is "even after a move" | only an unoccupied property whose taxpayer is temporarily in a nursing or sheltered care home, for no more than one year (What type of property is considered "qualifying property"?) | SCOPE DEFECT. The quotation is word-perfect. But the guide names only assisted living as a case the FAQ does not cover. It is silent on stays longer than one year and on moves anywhere else, for example to a relative's home. See correction 1. |
| 4 | Q "The maximum deferral each year is limited to $7,500.00." | each year, per taxpayer | each year (How much in property taxes and special assessments can be deferred?) | same |
| 5 | Q "No sale or transfer of property may be legally closed and recorded until all deferred amounts have been paid." | any sale or transfer of a deferred property | NOTE on Form IL-1018 / the program generally (How does a taxpayer apply for this program?) | same |
| 6 | Q "The annual filing period for this program is January 1 through March 1." | each year | each year (Do you need additional assistance?). This matches "available ... after January 1 and must be completed by March 1 of each year" under How does a taxpayer apply. | same |
| 7 | 3% simple interest "for the 2023 tax year and after" | tax year 2023 onward | "The three percent interest rate applies to the 2023 tax year and any tax year thereafter." (What is the program?) | same |
| 8 | The State pays the bill and files a lien | all deferrals | "borrowed" from the state of Illinois, who pays the tax bill; a lien is filed (What is the program?) | same |
| 9 | Repay immediately on sale or transfer, or within one year of death; within 90 days if the property ceases to qualify | all deferrals | When do deferred amounts have to be repaid? | same |
| 10 | "The Department's FAQ does not say the same for assisted living." | assisted living | Checked: the FAQ has no occurrence of "assisted". Occupancy exceptions name only a licensed facility under Section 1-113 of the Nursing Home Care Act (including a sheltered care home), or a nursing or sheltered care home. | true as far as it goes; incomplete, see row 3 |
| 11 | Age 65 by June 1 of the year the application is filed | taxpayer, each year | What qualifications must be met to participate in the program? | same |
| 12 | Household income no more than $75,000 (2025 tax year), $77,000 (2026), $79,000 (2027 and after) | by tax year | same heading, same years | same |
| 13 | Owned and occupied for the last three years, except for time temporarily spent in a licensed facility under the Nursing Home Care Act (including sheltered care) | taxpayer | same heading | same |
| 14 | No delinquent taxes or special assessments; adequate fire or casualty insurance | property, each year | same heading | same |
| 15 | Property must not be income-producing, "so check with the county collector before renting out a house your parent has left" | the property | "is not an income-producing property" (qualifying property); "Contact your local county collector's office if you have any questions" (Do you need additional assistance?) | same |
| 16 | Total cap is 80% of the taxpayer's equity, including interest and lien fees | taxpayer | How much ... can be deferred? | same |
| 17 | Example: $2,000 deferred carries $60 of interest after one year and $120 after the second year | 3% rate | What is the program? (the example is at the 3% rate) | same |
| 18 | Tax years 2022 and prior keep accruing at 6% | tax years up to 2022 | NOTE under What is the program? | same |
| 19 | A surviving spouse at least 55 may continue the deferral within six months of the death | spouse | When do deferred amounts have to be repaid? | same |
| 20 | Any portion can be paid at any time, including by qualifying relatives or heirs if the taxpayer does not object | taxpayer, spouse, relatives or heirs | Can payments be made ...? | same |
| 21 | Program page links PTAX-1306 (payoff request) and PTAX-1305 (payment and lien release) | participant or treasurer | Can payments be made ...? and the sctd-info page, which lists both forms | same |
| 22 | Apply to the county collector on IL-1017 and IL-1018; the collector approves or denies | taxpayer | How does a taxpayer apply for this program? | same |
| 23 | Source dated PIO-64, November 2025 | n/a | footer "(PIO-64 - November 2025)" | same |
| 24 | Link /guides/independent-living-evanston/ "covers the senior exemptions when a parent moves" | link | Exists on main. It covers the Senior Citizens Homestead Exemption, the Senior Freeze, and Section 15-170 when a parent moves to assisted living or a nursing home. | same |
| 25 | Related links: /guides/assisted-living-cost-illinois/, /guides/does-medicare-pay-for-senior-care/, /guides/illinois-supportive-living-program/ | links | all exist on main | same |

## Required corrections

1. SCOPE DEFECT, row 3 (short answer, last sentence).
   - Current sentence: "The Department's FAQ does not say the same for assisted living."
   - Source sentences: under "What type of property is considered 'qualifying property'?", "Deferrals may continue even if the property is unoccupied because the taxpayer is temporarily residing, for not more than one year, in a nursing or sheltered care home." Under "When do deferred amounts have to be repaid?", "If the property ceases to qualify for the program as defined by the statute, the deferred amount must be repaid within 90 days." Under "Do you need additional assistance?", "Contact your local county collector's office if you have any questions about the deferral program".
   - Problem: the FAQ's continuation rule covers only a temporary stay of up to one year in a nursing or sheltered care home. The guide answers "even after a move" but names only assisted living as uncovered. It does not say plainly that the FAQ also says nothing about a stay longer than a year or a move anywhere else (a relative's home, a smaller home). For those readers the 90-day repayment rule may apply.
   - Corrected sentence: "The Department's FAQ does not say the same for assisted living, for a stay longer than one year, or for a move anywhere else, such as to a relative's home; it says only that if the property ceases to qualify, the deferred amount must be repaid within 90 days, so ask the county collector before the move."

## Recommended additions (Improve; not a bar to publish-ready)

1. Ownership and trusts. Under "What qualifications must be met to participate in the program?", the source says: "Own the property, or share joint ownership with the spouse, or be the sole beneficiaries of an Illinois land trust." Under "What is a qualifying trust?", it says: "If a taxpayer is applying for the Tax Deferral Program and the property is being held in a trust, the trust must be an Illinois Land Trust with the deferral applicants being the sole beneficiaries of the trust."
   - Scope: every applicant whose home is held in a trust.
   - Why it matters: the guide's list says "including" and leaves this out. Many families have put a parent's house in a trust, so this is relevant to the readers the guide addresses.
2. Missing the filing window. Under "Can a taxpayer defer subsequent bills for property taxes and special assessments?", the source says: "A taxpayer may apply at the county collector's office each year for a deferral of the property taxes and special assessments payable in that year."
   - Scope: each year.
   - Suggested text: the FAQ gives no late-filing option, so a family that missed January 1 to March 1 applies in the next window, for that year's bill.
3. Paying it off. Under "Can payments be made ...?", the source says: "Contact the county collector for the exact settlement amount. Payments must be submitted to the county collector's office."
   - Scope: anyone paying off a deferral, for example before a sale.
   - Why it matters: this tells the family whom to pay at closing.

Quotations checked: 6. Claims scope-checked: 25. Scope defects: 1. Corrections required: 1.
Verdict: publish-ready after corrections. The single scope defect (row 3: the FAQ is also silent on stays longer than one year and on other moves) must be corrected first. All quotations, figures, dates and links hold.
Reader: agent in cse_014eaiScboASAMpJ8PTKB1Qe
Corrections applied: drafts 522b3ef, 2026-12-27, cse_014eaiScboASAMpJ8PTKB1Qe (the correction; additions 1 to 3).

## Reader check 2026-12-27

Checked drafts 522b3ef in /tmp/reader-illinois-senior-property-tax-deferral-moving-2. quotecheck: 6 of 6 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 0 unreadable pages. I fetched PIO-64 myself on 2026-12-27 (HTTP 200, footer "PIO-64 - November 2025"). The commit adds no link and changes no quotation. The built page (_dist) has the new text.

- Short answer: "The Department's FAQ does not say the same for assisted living, for a stay longer than one year, or for a move anywhere else, such as to a relative's home; it says only that if the property ceases to qualify, the deferred amount must be repaid within 90 days, so ask the county collector before the move." Source: "Deferrals may continue even if the property is unoccupied because the taxpayer is temporarily residing, for not more than one year, in a nursing or sheltered care home." (What type of property is considered "qualifying property"?) and "If the property ceases to qualify for the program as defined by the statute, the deferred amount must be repaid within 90 days." (When do deferred amounts have to be repaid?). The FAQ has no occurrence of "assisted". Same scope. Correction 1 applied as written.
- Who qualifies: "If the home is held in a trust, the FAQ says it must be an Illinois land trust with the deferral applicants as its sole beneficiaries." Source: "If a taxpayer is applying for the Tax Deferral Program and the property is being held in a trust, the trust must be an Illinois Land Trust with the deferral applicants being the sole beneficiaries of the trust." (What is a qualifying trust?). Same scope: applicants whose property is held in a trust. Addition 1 applied.
- When it must be repaid: "...the FAQ says to contact the county collector for the exact settlement amount, and payments go to the collector's office." Source: "Contact the county collector for the exact settlement amount. Payments must be submitted to the county collector's office." (Can payments be made for property taxes and special assessments that are deferred before the property is sold or the property owner dies?). Same scope: anyone paying any part of a deferral. Addition 3 applied.
- Applying: "A taxpayer may apply each year for that year's bill." Source: "A taxpayer may apply at the county collector's office each year for a deferral of the property taxes and special assessments payable in that year." (Can a taxpayer defer subsequent bills for property taxes and special assessments?). Same scope: each year, that year's bill. The application goes to the county collector, which the same paragraph already says. Addition 2 applied.

Corrections verified
Reader: agent in cse_014eaiScboASAMpJ8PTKB1Qe
Corrections verified: 2026-12-27, agent in cse_014eaiScboASAMpJ8PTKB1Qe (522b3ef the correction and additions 1 to 3)
