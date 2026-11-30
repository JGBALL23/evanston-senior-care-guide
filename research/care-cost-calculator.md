# Care-cost calculator: specification (project PJ09)

Written 30 November 2026 by the ESCG worker (session cse_014eaiSbwnAhTex9F4wbvQ1d) for project PJ09, "A care-cost calculator families share". This file settles what the calculator may show before anything is built. It changes the plan in one respect: the project assumed "survey medians for the Chicago area"; the survey the live cost guide cites has none (finding 1).

## Evidence read for this file (30 November 2026)

- The live guide `/guides/assisted-living-cost-illinois/` on main (build-guides.py, `F` block and the guide dict), as built on 30 Nov 2026.
- CareScout 2025 Cost of Care Survey, published 2026, state tables (PDF 298701, dated 03/06/26): https://assets.carescout.com/x/5c90319b6a/298701.pdf, the source the live guide cites.
- CareScout 2025 Cost of Care Survey, Methodology: https://assets.carescout.com/x/e3933bfcf1/131168.pdf.

## Findings

1. **No Chicago-area or Evanston figure is available from the cited source.** The state tables PDF lists states only. The live guide already says so: "CareScout publishes no separate median for Evanston or for the north-shore suburbs" and "Its PDF tables are statewide and its regional figures follow metropolitan areas, so none covers Evanston alone." The calculator therefore uses the **Illinois statewide medians** and says in the result that they are not Evanston figures.
2. **Illinois figures in the state tables** (survey period "July through November 2025"):

   | Care type (survey's label) | Annual | Monthly | Basis printed in the table's footnotes |
   |---|---|---|---|
   | Assisted Living Community | $74,628 | $6,219 | monthly "As reported, monthly rate, private, one bedroom"; annual "Based on 12 months of care" |
   | Nursing Home - Semi-Private Room | $99,645 | $8,304 | monthly "As reported, monthly rate, semi-private" |
   | Nursing Home - Private Room | $110,595 | $9,216 | monthly as reported, private |
   | Non-Medical Caregiver (In-Home Care) | $82,368 | $6,864 | annual "Based on 44 hours per week by 52 weeks"; hourly $36 "As reported" |
   | Adult Day Health Care Services | $23,725 | $1,977 | annual "Based on 5 days a week for 52 weeks"; daily $91 "As reported" |

   The three facility figures ($6,219, $8,304, $9,216) are the ones the live guide already prints (`F["al_median"]`, `F["nh_semi"]`, `F["nh_private"]`). The in-home and adult day figures are not yet printed on any live guide; they come from the same PDF and are read the same way. The private-duty-nurse table is left out: its annual basis is "1 hour per week by 52 weeks", which no family would read correctly as a cost.
3. **The survey publishes no rate of increase.** Neither PDF gives a year-on-year change. The live guide tells families to "Ask what the rate rose by in each of the last three years." So the calculator must not supply a default increase taken from anywhere: the yearly increase is the family's own entry, default 0%, labelled as their assumption, with the guide's advice beside it.

## Specification

- **Where:** one new page, `/guides/care-cost-calculator/` (title "Care Cost Calculator for Illinois Families"), built by build-guides.py like any guide (GUIDES dict, CARDS entry, SRC entry for the two CareScout PDFs), with a small script file of its own (`/calc.js`, not inline). Built as a review pull request against main on a Chicago day with a free page slot, through every reader and gate of a new page.
- **Inputs:** kind of care (the five rows above); number of years (1 to 10); hours a week for in-home care (default 44, the survey's basis; the annual $82,368 times hours / 44, which equals the hourly $36 times hours times 52) and days a week for adult day (default 5; the annual $23,725 times days / 5. The daily $91 times 5 times 52 gives $23,660, not the survey's $23,725, because the survey's daily figure is rounded, so the annual figure is the base); the family's own yearly increase in percent (default 0).
- **Result:** the first-year cost and the total over the years, computed as the yearly figure times the sum of (1 + increase)^k for k = 0 to years minus 1, rounded to the dollar; the monthly median it came from; the line "Illinois statewide median, CareScout 2025 Cost of Care Survey (rates collected July to November 2025). Not an Evanston figure; ask each provider for a written quote."
- **Beside the result:** the tour checklist download block (`TOUR_CHECKLIST`) and the standard `TOUR_ASK` sentence; links to the cost guide, the Medicare guide ("Medicare does not pay for assisted living") and the Medicaid long-term care guide. No community's own price (the Trulee example stays on the cost guide only), no ranking.
- **Privacy:** nothing entered is stored, sent or counted; no new beacon, no form, no network request from `calc.js`. The page says so in one sentence, as the assessment does.
- **Tests:** a check-guides.js block (or `tools/test_cost_calculator.mjs`) that the five figures in `calc.js` equal the ones in this file and in `F`, that the arithmetic matches a worked example (assisted living, 3 years, 0% = $223,884; 3 years, 3% = $230,668 by the formula above), and that the script makes no network request.
- **For the operator:** one Facebook post text that uses the calculator as the hook, with a clean `?ref=` tag, prepared only after the page is live (kill rule: three such posts with fewer than 10 genuine visitors in total by 15 Jan 2027).

## Recommendation

Build the page from this specification on the next Chicago day with a free new-page slot (at most two new pages a Chicago day, the 6 AM routine's page included). Before building, add the in-home and adult day figures to `F` with a dated comment, so the cost guide and the calculator read one definition each.
