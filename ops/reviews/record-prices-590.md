# Review: record-prices-590 (commit 70b77f6, branch claude/record-prices-20261228)

Reader: independent reader, 28 December 2026. Clone: /tmp/reader-record-prices-590 (no file changed, nothing committed or pushed).
Scope of review: the new section id="price" on /senior-living-evanston/the-mather/, /three-crowns-park/, /trulee-evanston/, /westminster-place/ (source and _dist are the same, checked by diff), against each place's card on /senior-living-prices/ in the same branch and against the own-site pages the section links.

## Checker

`python3 /tmp/loop/ops/quotecheck.py --site /tmp/reader-record-prices-590 --slug record-prices-590` printed, in full:

    record-prices-590: no built page at /tmp/reader-record-prices-590/_dist/guides/record-prices-590/index.html
    SUMMARY: record-prices-590 ?/? found

The checker only reads _dist/guides/<slug>/; the record pages are not guides, so it read no page and checked nothing. I fetched every cited page myself (all answered 200 to a browser user agent on 28 Dec 2026): thematherevanston.com/ , /floor-plans/ , /about-the-mather/financial-plans/ , /about-the-mather/life-plan-community/ , /about-the-mather/ , /life-at-the-mather/health-care/ ; threecrownspark.org/best-assisted-living-community/ , /independent-living-community/ , /senior-living-community/life-plan-community-cost-evanston-il/ , /best-assisted-living-community/memory-care-center-evanston-il/ ; truleeevanston.com/floor-plans/ ; presbyterianliving.org/.../westminster-place/assisted-living/ , /independent-living/floor-plans-pricing/ , /memory-care/.

The only quotation in the four sections is the two-word term "a month" (Trulee: "Its page does not say “a month”."). It is a claim of absence: the Trulee floor plans page contains no "month" at all. Holds.

## Table

| # | Guide's claim | Guide's scope | Source's scope (page, heading) | Result |
|---|---|---|---|---|
| 1 | Mather: "Assisted living: no price printed" | Mather AL | Home page and Health Care page (ASSISTED LIVING): no amount | same; matches card |
| 2 | Mather: "Memory care: no price printed" | Mather MC | Health Care page (MEMORY SUPPORT): no amount | same; matches card |
| 3 | Mather: "Independent living: entrance fee from $734,900" | Mather IL, no year | /floor-plans/: "They start at $734,900* ..." with "* Prices effective January 1, 2026, and are subject to change without notice." | SCOPE DEFECT (year). Corrected: "Independent living: entrance fee from $734,900, its price from 1 January 2026 (its floor plans page calls 80% of it refundable, another page of its site 90%). It also has a monthly fee, amount not printed" |
| 4 | Mather: "its floor plans page calls 80% of it refundable, another page of its site 90%" | Mather entrance fee | /floor-plans/: "are 80% refundable with a guaranteed refund within a maximum of 150 days"; /about-the-mather/life-plan-community/: "which is guaranteed 90% refundable" (also financial-plans and about pages say 80%) | same; matches card |
| 5 | Mather: "It also has a monthly fee, amount not printed" | Mather IL | /financial-plans/: "We have an Entrance Fee and a Monthly Fee, which vary based on the size and location of the apartment home you select." No amount | same |
| 6 | Mather link "The page with its care prices" -> thematherevanston.com/ | page holds AL/MC prices | Home page prints no price (only "Review our monthly cost calculator") | label false: correction required |
| 7 | Three Crowns: "Assisted living: no price printed" | TCP AL | /best-assisted-living-community/ and its floor plans page: no amount | same; matches card |
| 8 | Three Crowns: "Memory care: no price printed" | TCP MC | memory care page: no amount | same; matches card |
| 9 | Three Crowns: "Independent living: an entrance fee and a monthly fee, no amount printed" | TCP IL | /independent-living-community/: "included in your monthly fee" (no entrance fee named there); /life-plan-community-cost-evanston-il/: "you pay a one-time Entrance Fee and a Monthly Service Fee", no amount | same (holds for the site; the entrance fee is on a page the section does not link: see additions) |
| 10 | Three Crowns links "The page with its care prices" / "The page with its independent living price" | pages hold prices | neither page prints an amount | labels false: correction required |
| 11 | Trulee: "Assisted living: from $7,575 (studio)" | Trulee AL | /floor-plans/, Assisted Living Floor Plans: "Studio / Prices starting at $7,575" | same; matches card |
| 12 | Trulee: "Memory care: from $11,750 (studio, care included)" | Trulee MC | Memory Care Floor Plans: "Rates listed include the cost of care for each memory care floor plan." "Private Studio / Prices starting at $11,750" | same; matches card |
| 13 | Trulee: "Independent living: from $7,275 (one bedroom)" | Trulee IL | Independent Living Floor Plans: "1 bedroom / Prices starting at $7,275" | same; matches card |
| 14 | Trulee: "Its page does not say “a month”." | Trulee page | no "month" anywhere on /floor-plans/ | same |
| 15 | Westminster: "This page shows no figure for it (see the disclosure above). Its own site is the place to read its prices." + one link "Its own site" -> /assisted-living/ | Westminster, all kinds | disclosure is above (line 118). /assisted-living/ prints no price; the one price its site prints is on /independent-living/floor-plans-pricing/: "Entrance fees for our beautifully appointed Independent Living homes start at $126,200 for a one-bedroom apartment" (the card on /senior-living-prices/ links both pages) | link sends the reader to a page with no price: correction required (no figure need be added) |
| 16 | "Starting prices as its own site prints them, read 28 December 2026." | Mather, TCP, Trulee | all figures above read the same on 28 Dec 2026 | same; matches cards ("read December 28, 2026") |
| 17 | "A starting price is not the total cost. It is the lowest price a place prints, usually for its smallest apartment and often before care." | every place | same sentence as /senior-living-prices/ dek; consistent with Trulee MC "care included" ("often") | same |
| 18 | "See every licensed place that fits, in 17 towns" -> /help/ | the /help/ form | /help/ in this branch offers 17 towns (Bannockburn ... Winnetka); licensed places in data are in 10 of them | same (the form covers 17 towns) |
| 19 | Links /senior-living-prices/ and /help/ | site pages | not on origin/main (git ls-tree: absent) and 404 on evanstonseniorcareguide.com today; they exist only on this and the family-help branches (commits 6b8a6449, 4adea5f5, b8bdc683) | dead against main: correction required (ordering) |
| 20 | Own-site links (7 URLs) | | all answer 200 | same |

## Required corrections

1. Mather, independent living line (scope: year). Source, /floor-plans/: "They start at $734,900* and are 80% refundable with a guaranteed refund within a maximum of 150 days." "* Prices effective January 1, 2026, and are subject to change without notice." Write: "Independent living: entrance fee from $734,900, its price from 1 January 2026 (its floor plans page calls 80% of it refundable, another page of its site 90%). It also has a monthly fee, amount not printed". (The same line on the /senior-living-prices/ card comes from the same data and should be corrected with it.)
2. Mather, link label. The home page prints no care price (only "Review our monthly cost calculator"). Change "The page with its care prices" to a label that does not say it holds prices, e.g. "The page where its care prices were looked for".
3. Three Crowns Park, both link labels. /best-assisted-living-community/ prints no amount; /independent-living-community/ prints no amount ("these and many more regular services are included in your monthly fee"). Change both labels as in 2, e.g. "The page where its care prices were looked for" / "The page where its independent living price was looked for". (Same labels on the /senior-living-prices/ card.)
4. Westminster Place, the link. "Its own site is the place to read its prices" links only /assisted-living/, which prints no price; its site prints a price only on the independent living page: "Entrance fees for our beautifully appointed Independent Living homes start at $126,200 for a one-bedroom apartment". Keep "no figure" if that is the rule, but say what the reader will find and link both pages as the card does, e.g. "This page shows no figure for it (see the disclosure above). Its own site prints no price for assisted living or memory care; it prints its independent living entrance fee on its floor plans and pricing page." with links to /assisted-living/ and /independent-living/floor-plans-pricing/.
5. Links against main. /senior-living-prices/ and /help/ are not on main and answer 404 on the live site. This commit can be published only after the branch commits that add those pages are on main (or the two links held back until then).

## Recommended additions (not defects; apply like a correction and verify later)

- Mather, a second person: /about-the-mather/financial-plans/, footnote under "Entrance Fee": "Second Person Fee applies to Entrance Fee and Monthly Fee." Scope: a couple moving in. Add to the IL line or the note: "a second person pays a further fee".
- Three Crowns Park, the entrance fee and its refund: /senior-living-community/life-plan-community-cost-evanston-il/: "you pay a one-time Entrance Fee and a Monthly Service Fee (based on the apartment style you select)"; options "90 Percent Refundable (Higher Entrance Fee)", "50 Percent Refundability (Lower Monthly Fee)", "0% Refundable (Lower Entrance Fee)". Scope: independent living residents (Type A Residency Agreements). Link this page as the independent living page, since it is the page that names the entrance fee.
- Three Crowns Park, a parent who needs assisted living or memory care only: memory care page: "you do not have to be a current resident of our senior community to benefit from our Assisted Living, Assisted Living Memory Care, Skilled Nursing or short-term Rehabilitation services, nor will you have to pay an entrance fee to enter one of the areas noted above." Scope: AL, MC, SNF, rehab, non-residents. Worth one sentence beside the entrance fee line so a family looking for assisted living does not think it owes an entrance fee.

Quotations checked: 1. Claims scope-checked: 20. Scope defects: 1. Corrections required: 5.
Verdict: publish-ready after corrections

Reader: agent in cse_014eaiSbXJGWfE9fgJPgjFk3
Corrections applied: claude/record-prices-20261228 6041d2b, 28 Dec 2026, cse_014eaiSbXJGWfE9fgJPgjFk3 (1 Mather date, 2 and 3 link labels, 4 Westminster Place second page; 5 waits for #581 to merge; recommended additions not applied)

## Reader check 28 December 2026

Reader: independent reader, clone /tmp/reader-record-prices-590-v at 6041d2b (no file changed, nothing committed or pushed). `python3 /tmp/loop/ops/quotecheck.py --site /tmp/reader-record-prices-590-v --slug record-prices-590` printed in full: "record-prices-590: no built page at /tmp/reader-record-prices-590-v/_dist/guides/record-prices-590/index.html" / "SUMMARY: record-prices-590 ?/? found" (it reads only guides). I fetched every cited page myself on 28 Dec 2026 (all 200). Source and _dist copies of the five pages are identical. The changed sentences hold no quotation.

- Mather record page and /senior-living-prices/ Mather card, "Independent living: entrance fee from $734,900 (prices effective 1 January 2026; its floor plans page calls 80% of it refundable, another page of its site 90%). It also has a monthly fee, amount not printed". Source, thematherevanston.com/floor-plans/: "They start at $734,900* and are 80% refundable with a guaranteed refund within a maximum of 150 days. * Prices effective January 1, 2026, and are subject to change without notice." Same scope (Mather independent living, 2026 prices); correction 1 verified on both pages.
- Mather record page, link label "Its own site" -> thematherevanston.com/. Source: the home page prints no amount, only "Review our monthly cost calculator". Same scope; correction 2 verified on the record page.
- Three Crowns Park record page, labels "Its own site" -> /best-assisted-living-community/ and "The page on its independent living" -> /independent-living-community/. Source: neither page prints an amount; the second says only "these and many more regular services are included in your monthly fee". Same scope; correction 3 verified on the record page.
- Westminster Place record page, second link "Its independent living floor plans and pricing page" -> presbyterianliving.org/.../westminster-place/independent-living/floor-plans-pricing/ beside "Its own site" -> /assisted-living/, under "This page shows no figure for it (see the disclosure above). Its own site is the place to read its prices." Source, floor plans and pricing page: "Entrance fees for our beautifully appointed Independent Living homes start at $126,200 for a one-bedroom apartment"; /assisted-living/ prints no amount. Same scope (the reader is now sent to the one page that prints a price, labelled for independent living); correction 4 verified.
- /senior-living-prices/ Mather card, link label "The page with its care prices" -> thematherevanston.com/ (unchanged by 6041d2b). Source: the home page prints no price ("Review our monthly cost calculator"). Still wrong: correction 2 applies to this card too (it is the same link as the record page's), the label claims a care price the page does not print.
- /senior-living-prices/ Three Crowns Park card, labels "The page with its care prices" -> /best-assisted-living-community/ and "The page with its independent living price" -> /independent-living-community/ (unchanged). Source: neither page prints an amount. Still wrong: correction 3 said "(Same labels on the /senior-living-prices/ card.)"; not applied. The Westminster Place card's "The page with its care prices" -> /assisted-living/ (no amount on that page) is the same defect.
- Links /senior-living-prices/ and /help/ on all four record pages: not in origin/main (34c66344) and 404 on evanstonseniorcareguide.com today. Still wrong against main: correction 5 waits for #581, as the applied line says.

Reopened: the /senior-living-prices/ cards still label own-site pages that print no price as "The page with its care prices" (The Mather, Three Crowns Park, Westminster Place) and "The page with its independent living price" (Three Crowns Park), corrections 2 and 3 not applied to the cards; and /senior-living-prices/ and /help/ are still absent from main (correction 5, waiting for #581).

Corrections applied: claude/record-prices-20261228 f8feaae, 28 Dec 2026, cse_014eaiSbXJGWfE9fgJPgjFk3 (the price page cards: the same label rule)
