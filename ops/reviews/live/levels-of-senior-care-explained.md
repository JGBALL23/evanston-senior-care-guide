# Accuracy audit: levels-of-senior-care-explained (live)

Audited 2026-11-26 by the ESCG worker (ACQ-160, cse_014eaiSan3kSKEb4rtUHknYk) on main 4dc2468 under the review rules (scope rule included). Sources read 2026-11-26: CareScout 2025 Cost of Care Survey (PDF, pdftotext), Medicare.gov "Skilled nursing facility (SNF) care", IDPH Health Care Report Card (cited, no claim drawn from it). Quotation checker: 0 quotations; 1 short term ("no longer improving") sits in a related-guide card, not a claim of this page.

| Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|
| Illinois assisted living median $6,219 a month | Illinois, 2025 survey | CareScout "Assisted Living Community": Illinois $74,628 / $6,219 | same |
| Illinois nursing home median $8,304 semi-private, $9,216 private | Illinois | CareScout "Nursing Home - Semi-Private Room" $99,645 / $8,304; "Nursing Home - Private Room" $110,595 / $9,216 | same |
| CareScout publishes no separate Illinois memory care median | Illinois | CareScout survey: no memory care table | same ("could not find" still true) |
| Medicare covers a short skilled stay after a qualifying hospital admission, not long-term residence; rehab is the one Medicare may cover, under conditions (details linked) | Medicare | Medicare.gov SNF: "Qualifying inpatient hospital stay" (3 inpatient days, enter within about 30 days; 3-Day Rule waivers and Medicare Advantage plans noted on the page) | same: the page states the rule generally and sends readers to the Medicare guide for the conditions, which carries the plan and waiver scope |
| Assisted living: "Medicare does not cover it" | Medicare | Medicare.gov SNF page and the Medicare guide this page links; Medicare.gov Long-term care (read today for another audit): "Medicare doesn't pay for long-term care" | holds (the long-term-care page is not among this page's sources; no change needed for accuracy) |
| Definitions of the five care types | general | descriptive, no figure or rule | n/a |
| Links (/guides/does-medicare-pay-for-senior-care/, /, assessment) | main | live on main | same |

Required corrections: none.

Quotations checked: 0. Claims scope-checked: 6. Scope defects: 0. Corrections required: 0.
Verdict: holds

## Correction 2026-12-04 (cse_014eaiSf9B7NQcPM8ttPchyx, ACQ-567)

Found by the independent reader of ops/reviews/planner-sheet.md (row 5): the section "Short-term rehabilitation" said rehab "is delivered in a skilled nursing setting". Source: Medicare.gov, Inpatient rehabilitation care, "Coverage details": "Medicare Part A (Hospital Insurance) covers medically necessary care you get in an inpatient rehabilitation facility or unit (sometimes called an inpatient “rehab” facility, IRF, acute care rehabilitation center, or rehabilitation hospital)." Corrected on claude/accuracy-20261204 (23b95e6): "often delivered in a skilled nursing setting", plus the IRF sentence quoting Medicare.gov and a link to /guides/rehab-hospital-or-nursing-home-rehab-medicare/; mirf added to Sources. Reviewed date unchanged.

## Reader check 2026-12-04

Independent reader, commit 23b95e6 on claude/accuracy-20261204 (clone at /tmp/reader-levels-of-senior-care-explained). Quotation checker: 1 quotation, 1 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 4 cited pages, 0 unreadable. Medicare.gov "Inpatient rehabilitation care" also fetched and read directly today.

- "It is often delivered in a skilled nursing setting, which is why the two get confused." Source: Medicare.gov "Skilled nursing facility (SNF) care" (already cited) together with Medicare.gov "Inpatient rehabilitation care", "Coverage details" (rehab is also given in an IRF). Same scope: a description of where rehab happens, for any payer; softening "is delivered" to "is often delivered" removes the overstatement and adds no figure or rule.
- "It can also be given in an inpatient rehabilitation facility: Medicare.gov says Medicare Part A "covers medically necessary care you get in an inpatient rehabilitation facility or unit"." Source: Medicare.gov "Inpatient rehabilitation care", heading "Coverage details": "Medicare Part A (Hospital Insurance) covers medically necessary care you get in an inpatient rehabilitation facility or unit (sometimes called an inpatient “rehab” facility, IRF, acute care rehabilitation center, or rehabilitation hospital)." Quotation character-exact (FOUND). Same scope: the guide names the payer (Medicare Part A) and the setting (IRF or unit) in the same sentence, as the source does, and keeps "medically necessary"; it claims nothing for Medicare Advantage, Medicaid or private pay. The eligibility rule ("Who's eligible": "Your health care provider must certify that you have a medical condition requiring intensive rehabilitation, continued medical supervision, and coordinated care from your providers.") and the Medicare Advantage scope are carried by the linked guide (it quotes the certification and tells Medicare Advantage readers to ask the plan), and the next paragraph says Medicare covers rehab only "under conditions" with a link to the Medicare guide; no recommended addition.
- "Rehab hospital or nursing home rehab? explains the difference." Link /guides/rehab-hospital-or-nursing-home-rehab-medicare/ is live on main (_dist/guides/rehab-hospital-or-nursing-home-rehab-medicare/index.html on origin/main). Same.
- Sources list: "Medicare.gov — Inpatient rehabilitation care" (mirf) → https://www.medicare.gov/coverage/inpatient-rehabilitation-care, read today; matches the page quoted. No figure was drawn from it, so the "every figure ... read on 18 October 2026" line stays true. Same.

Quotations checked: 1. Claims scope-checked: 4. Scope defects: 0. Corrections required: 0.
Corrections verified

Reader: agent in cse_014eaiSf9B7NQcPM8ttPchyx
Corrections verified: 2026-12-04, independent reader agent (cse_014eaiSf9B7NQcPM8ttPchyx), commit 23b95e6; PR #173.
