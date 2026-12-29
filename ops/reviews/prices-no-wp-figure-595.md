# Reader review: senior-living-prices, commit 65e4443c (branch claude/prices-no-wp-figure-20261229), 2026-12-29

Independent reader. Clone: /tmp/reader-senior-living-prices at 65e4443c. No repository file changed.

## Checker
`python3 /tmp/loop/ops/quotecheck.py --site /tmp/reader-senior-living-prices --slug senior-living-prices` printed, in full:
"senior-living-prices: no built page at /tmp/reader-senior-living-prices/_dist/guides/senior-living-prices/index.html" and "SUMMARY: senior-living-prices ?/? found".
The page is built at _dist/senior-living-prices/index.html (identical to senior-living-prices/index.html), outside the path the checker reads, so it read nothing. The changed sentences hold no quotation marks around source text; I read the sources myself.
Sources fetched today: thematherevanston.com/floor-plans/ (200), viliving.com .../chicago-glenview/floor-plans (200) and .../how-pricing-works (200). All three presbyterianliving.org pages (Lake Forest Place and Westminster Place) answered 403 to a plain request; I did not try to get round that, so the Lake Forest Place figure and the Westminster Place "no price printed" lines are taken from data/printed-prices.json (read 2026-12-28) and are not re-read today.

## Changed sentences
1. Summary: "Independent living, entrance fee: 3 places print one besides Westminster Place, from $245,900 to $734,900, with a monthly fee on top"
2. "8 of the other 25 places print no amount at all. This page shows no figure for Westminster Place (see the disclosure above), and the independent living figures and this count leave it out."
3. Westminster Place card: "Independent living: this page shows no figure for it (see the disclosure above). Its own site is the place to read its prices"

## Table
| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| Q | No quotations in the changed sentences | - | - | none to check |
| 1a | 3 places besides Westminster Place print an entrance fee | the 26 places on the page, IL entrance-fee places | page data: The Mather, Vi at The Glen, Lake Forest Place carry an entrance fee (cards on the page agree) | same |
| 1b | Low end $245,900 | Lake Forest Place, one bedroom | presbyterianliving.org Lake Forest Place floor plans and pricing (403 today; data file read 2026-12-28: 245900, one bedroom) | same as recorded; not re-read today |
| 1c | Vi at The Glen within the range at $459,900 | Vi, Glenview, entrance fee | Vi floor plans: "Entrance fees starting at $459,900" (Juniper, 1 Bedroom; lowest of 22 listed); same page: "View 2026 pricing" | figure same; year 2026 |
| 1d | High end $734,900 | The Mather, Evanston, entrance fee, no year in sentence | The Mather floor plans: "They start at $734,900* and are 80% refundable ... * Prices effective January 1, 2026, and are subject to change without notice" | SCOPE DEFECT (year): the range sentence states 2026 prices without their year, three days before 2027. Corrected sentence below |
| 1e | "with a monthly fee on top" | all three | Mather: "Review monthly cost calculator"; Vi how-pricing-works: "Monthly fees These pay for a range of services..."; Lake Forest Place not re-read | same (Mather, Vi); Lake Forest Place as recorded |
| 2a | 8 of the other 25 print no amount | 25 places other than Westminster Place | page cards: 9 of 26 cards hold no "$" in their facts, one of them Westminster Place; 9 - 1 = 8 | same |
| 2b | Independent living figures and this count leave Westminster Place out | rent range, entrance-fee range, silent count | build_prices.mjs `shown()` filters rents, fees and silent; rent count unchanged at 5 (Westminster had no rent); AL "8 of 19" and MC "9 of 19" still count it as a place without a price, which the sentence correctly does not claim to exclude | same |
| 2c | "see the disclosure above" | this page | disclosure line at the top of the page (line 77), above both uses | same |
| 3 | Card shows no Westminster figure; its own site is where to read prices | Westminster Place, independent living | ops/operator/disclosure-policy.md, section 3 "Never": "Westminster Place's prices"; tools/build_records.py record page: "This page shows no figure for it (see the disclosure above). Its own site is the place to read its prices." | same (words match the record page) |
| L1 | Link /sourcing/#disclosure | site | on main: _dist/sourcing/index.html holds id="disclosure" | same |
| L2 | Link /help/ (unchanged line beside the changed text) | site | not on main; it arrives with this branch's stack (21 commits ahead of main; /senior-living-prices/ itself is not on main either) | not a defect of this commit; the page publishes only with the stack that adds /help/ |
| L3 | Westminster Place external links (assisted-living page, IL floor-plans-pricing page) | Westminster Place | 403 to a plain request today; unchanged by this commit | not verified today |

## Required corrections
1. Summary entrance-fee line (sentence 1). Source sentences: The Mather, floor plans: "They start at $734,900* and are 80% refundable ..." with "* Prices effective January 1, 2026, and are subject to change without notice"; Vi at The Glen, floor plans: "Entrance fees starting at $459,900" under "View 2026 pricing". Corrected sentence:
   "3 places print one besides Westminster Place, from $245,900 to $734,900 (The Mather and Vi at The Glen print theirs as 2026 prices), with a monthly fee on top"
   (The Mather's own card already says "prices effective 1 January 2026"; the range must carry it too. Lake Forest Place's year should be read again once its page can be read.)

## Recommended additions (Improve; not a bar to publish-ready)
- Westminster Place card, unchanged line "Starting prices as its own site prints them, read December 28, 2026." now heads a card that shows no starting price. Scope: Westminster Place only. Suggest: "What its own site prints, read December 28, 2026; this page shows no figure for it." Source: disclosure-policy.md section 3, "Never: Westminster Place's prices".
- Re-read the three presbyterianliving.org pages (Lake Forest Place $245,900, one bedroom; Westminster Place "no price printed" for assisted living and memory care) by a session that can open them, before the page goes live.
- quotecheck.py looks for _dist/guides/<slug>/ and so cannot read this page at _dist/senior-living-prices/; a later check of this page has to be done by hand or with the path fixed.

Quotations checked: 0. Claims scope-checked: 12. Scope defects: 1. Corrections required: 1.
Verdict: publish-ready after corrections (the entrance-fee range must name the 2026 year of the prices it quotes; the Westminster Place change itself is correct and matches the policy and the record page)

Reader: agent in cse_014eaiScwvtF5tCw3g8QYkmq
Corrections applied: claude/prices-no-wp-figure-20261229 b6abc5e, 29 Dec 2026, cse_014eaiScwvtF5tCw3g8QYkmq (the required correction, the reader's sentence word for word; recommended additions not applied: the card's source line is pinned by check-guides.js)

## Reader check 2026-12-29
Commit b6abc5ed (branch claude/prices-no-wp-figure-20261229), clone /tmp/reader-senior-living-prices, no repository file changed. quotecheck.py printed in full "senior-living-prices: no built page at /tmp/reader-senior-living-prices/_dist/guides/senior-living-prices/index.html" and "SUMMARY: senior-living-prices ?/? found" (it reads nothing for this page; the changed sentence holds no quotation). _dist/senior-living-prices/index.html is identical to senior-living-prices/index.html, and tools/build_prices.mjs carries the same words. Fetched today: thematherevanston.com/floor-plans/ (200), viliving.com/locations/il/chicago-glenview/floor-plans (200); presbyterianliving.org Lake Forest Place floor-plans-pricing 403.
- "3 places print one besides Westminster Place, from $245,900 to $734,900 (The Mather and Vi at The Glen print theirs as 2026 prices), with a monthly fee on top" | The Mather, Floor Plans (Entrance Fees): "They start at $734,900* and are 80% refundable ... * Prices effective January 1, 2026, and are subject to change without notice."; Vi at The Glen, Floor plans: "View 2026 pricing" above "Juniper 1 Bedroom ... Entrance fees starting at $459,900" (lowest of the listed homes) | same scope: the year is now in the sentence and limited to the two places whose pages print it; Lake Forest Place ($245,900, one bedroom, data/printed-prices.json) is not given a year, which matches what could be read (its page answered 403 again, so its figure and year remain to be re-read, as the review's recommended additions already say). No link in the changed line. The sentence is the review's corrected sentence word for word.
Corrections verified

Reader: agent in cse_014eaiScwvtF5tCw3g8QYkmq
