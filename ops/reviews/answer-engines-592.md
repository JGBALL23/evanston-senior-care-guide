# Review: answer-engines-592 (commit 8acd8fca5b23, branch claude/answer-engines-20261228)

Reader: independent reader, 28 December 2026. Clone: /tmp/reader-answer-engines-592 (no file of the repository changed, nothing committed, pushed or sent). Rebuilds, mutation runs and the trial merge were done in copies in a scratch directory.

Scope of review: /llms.txt (root and _dist, the same file), the JSON-LD added to /senior-living-prices/ and to the four Evanston record pages (/senior-living-evanston/the-mather/, /three-crowns-park/, /trulee-evanston/, /westminster-place/), tools/build_llms.py, tools/build_prices.mjs, tools/build_records.py, the changed line in test.js and the six new checks in check-guides.js, the four points the pull request lists as not done, and a trial merge with the heads of #586 (ac0fdf05) and #590 (abce3569).

## Checker

`python3 /tmp/loop/ops/quotecheck.py --site /tmp/reader-answer-engines-592 --slug answer-engines-592` printed, in full:

    answer-engines-592: no built page at /tmp/reader-answer-engines-592/_dist/guides/answer-engines-592/index.html
    SUMMARY: answer-engines-592 ?/? found

The checker reads only _dist/guides/<slug>/. This pull request changes no guide, so the checker read nothing. The changed text has no quotation: llms.txt has no words in quotation marks and the JSON-LD holds only names, addresses, a town, a date and own-site links. It cites no outside page. The only outside addresses it carries are the four Place urls on the record pages. I fetched them myself (28 Dec 2026, browser user agent) and all four answered 200: thematherevanston.com/contact-us/, threecrownspark.org/contact-us/life-plan-schedule-tour/, truleeevanston.com/contact/, presbyterianliving.org/our-locations/westminster-place/contact-us/.

## Build and tests, as I ran them

- Clean rebuild of the branch (build-guides.py, tools/build_prices.mjs, tools/build_records.py, tools/build_llms.py): no file differs from the commit. The sitemap still lists 167 URLs.
- test.js: 863/863. check-guides.js: 12715 passed, 0 failed. Both match the pull request.

## Table

| # | The guide's claim | The guide's scope | The source's scope (page, heading) | Result |
|---|---|---|---|---|
| 1 | llms.txt: "an independent educational guide for families choosing assisted living, memory care and other senior care in Evanston, Illinois, and the towns around it" | Evanston and nearby towns | /help/ (Which towns?): 17 towns, Evanston included; /senior-living-prices/: 26 places in 10 towns | same |
| 2 | llms.txt: "It lists every licensed place" | every place the State licenses, of any kind | /senior-living-prices/ and /help/ (the list rule): "On the list: every place in these towns that the State licenses for assisted living or shared housing, or for sheltered care only. Not on it: nursing homes, supportive living (Medicaid's program) and independent living without care." | SCOPE DEFECT (setting): nursing homes and supportive living are licensed and are not on the list. Corrected sentence below (correction 1) |
| 3 | llms.txt: "with the same facts from the State's record" | every listed place | /help/ example: "Every one of them is below ... with the same facts for each." | same |
| 4 | llms.txt: "and the starting price each place prints on its own site" | each place | /senior-living-prices/ (Starting prices in short): "8 of the 26 places print no amount at all." | SCOPE DEFECT (which places): a price stands only for the places that print one. Corrected in the same sentence (correction 1) |
| 5 | llms.txt: "and it does not rank or recommend any place" | the whole guide | /help/: "Every place that fits, in alphabetical order. Nothing is ranked."; /senior-living-evanston/: "nothing ranked"; the price page passes its no-ranking-word check | same. Flagged for the owner below (disclosure policy, section 7) |
| 6 | llms.txt: the default line | the guide | ops/operator/disclosure-policy.md, section 1: "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions." | same, word for word |
| 7 | llms.txt line for /help/: its title and description | that page | the page's own title (without " \| Evanston Senior Care Guide") and its meta description | same, character for character after entity decoding |
| 8 | llms.txt line for /senior-living-prices/: title, description, "read December 28, 2026" | that page, the prices as read that day | the page's title and description; visible text: "Read on December 28, 2026." Every card says "read December 28, 2026"; data/printed-prices.json and help-places.json read 2026-12-28 | same |
| 9 | llms.txt line for /senior-living-evanston/: "The 16 senior communities with an Evanston address" | Evanston addresses | visible text: "Sixteen places with an Evanston address" | same |
| 10 | llms.txt line for the licensed-list guide: "The four ... establishments IDPH's licensing lookup lists in Evanston, read 5 Dec 2026" | IDPH lookup, Evanston, assisted living and shared housing, 5 Dec 2026 | visible text: "On 5 December 2026 the Illinois Department of Public Health's licensing lookup listed four Assisted Living/Shared Housing Establishments with an Evanston address" | same |
| 11 | llms.txt line for the inspection-records guide: title and description | that page | the page's own title and description | same |
| 12 | llms.txt Optional: /guides/ "the full list of guides"; /sourcing/ by its title | the site | /guides/ links every guide (check-guides.js "guides index links every guide"); /sourcing/ title equals the line | same |
| 13 | Every llms.txt link opens a built page | the published site | _dist holds index.html for all 7 links | same on the branch. On origin/main (34c66344), /help/ and /senior-living-prices/ do not exist yet: they come with #581, which this branch contains and which is not merged |
| 14 | llms.txt names, ranks or recommends no place | the file | no place is named, no ranking word | same |
| 15 | Price page WebPage: name, url, inLanguage, dateModified 2026-12-28 | the page | `<title>`, canonical, "Read on December 28, 2026." | same |
| 16 | Price page ItemList: 26 items, numberOfItems 26, alphabetical by town and name (ItemListOrderAscending) | the page's cards | 26 cards in the same order; "8 of the 26 places" | same |
| 17 | Price page: each item's name, streetAddress and addressLocality | each card | each card's h3 and its "address, town" line; data/help-places.json (23) plus printed-prices.json only_independent (3): the same 26 triples, no difference | same, 26 of 26 |
| 18 | Price page: no url, price, offer, rating, review or telephone | the page | build_prices.mjs writes only @type, name and address for an item | same |
| 19 | The Mather record page: Place "The Mather", "425 Davis St", "Evanston", url /contact-us/ | the record page | h1; "Address on the record 425 Davis St, Evanston"; the page's one own-site link; help-places.json: same address and the same contact url | same |
| 20 | Three Crowns Park: Place "Three Crowns Park", "2323 McDaniel", "Evanston", url /contact-us/life-plan-schedule-tour/ | the record page | h1; "Address on the record 2323 McDaniel, Evanston"; the page's one own-site link ("Its own visit request page"); help-places.json has the same address, but its contact is https://www.threecrownspark.org/contact-us/ | same as the page. The url differs from help-places.json: a note, not a defect of this change (the page's link comes from data/evanston-communities.json) |
| 21 | Trulee Evanston: Place "Trulee Evanston", "1815 Norwood Court", "Evanston", url /contact/ | the record page | h1; "Address on the record 1815 Norwood Court, Evanston"; the page's link; help-places.json the same | same |
| 22 | Westminster Place: Place "Westminster Place", "3131 Simpson Street", "Evanston", url /westminster-place/contact-us/ | the record page | h1 (the record's name is "Highlands at Westminster Place"; the page shows both); "Address on the record 3131 Simpson Street, Evanston"; the page's link; help-places.json the same | same |
| 23 | Record pages: no price, offer, rating, review or telephone | the four pages | the `about` object holds only @type, name, address, url; the other JSON-LD fields were there before | same |
| 24 | test.js: "llms.txt" added to the known root entries | the repository check | removing it again gives 862/863 ("unknown: llms.txt"); a stray tracked root file gives 862/863 | the check can fail, and nothing in it was weakened |
| 25 | check-guides.js: five structured-data checks (the price page and four record pages) | each value on the page | mutations, each in a copy: a changed street, a changed name, a changed date, an added offers, aggregateRating, priceRange or review field, a changed record url, all Places retyped: each failed its check | each can fail. Gaps listed below (not defects) |
| 26 | check-guides.js: the llms.txt check | built, published, default line, existing pages | mutations: default line altered, a dead link, root and _dist differ, file missing: each failed | can fail. Gaps listed below |
| 27 | Not done 1: the record pages are not named in llms.txt | | adding a Westminster Place line to llms.txt (root and _dist) fails "Westminster Place is named only on the listed pages of the published site [llms.txt]". The policy (section 0, point 9) forbids adding a page to that list to pass it | stands. Listing only three of the four would treat the places unequally |
| 28 | Not done 2: no telephone | | the four record pages' main text holds no phone number and no tel: link | stands |
| 29 | Not done 3: no Place url on the price page | | the Three Crowns Park card links https://www.threecrownspark.org/best-assisted-living-community/, and still does after #590. The page's ranking-word check strips only href="..." values, so the same address in the JSON-LD would fail it | stands |
| 30 | Not done 4: sitemap unchanged | | sitemap.xml lists /help/, /senior-living-prices/ and the four record pages; llms.txt is not a page | stands |
| 31 | Trial merge: 8acd8fc + #586 head ac0fdf05 + #590 head abce3569, rebuilt | the merged site | both merges were clean, the rebuild left no difference, test.js 863/863, check-guides.js 12715 passed, 0 failed. After #590's label changes the 26 JSON-LD items still equal the 26 cards (name, address, town, order, count) and the four record pages' Place values are still on their pages, with each url still a link. llms.txt is unchanged | same |

## Required corrections

1. **llms.txt, the second sentence of the summary** (tools/build_llms.py, ABOUT; rebuild root and _dist with `python3 tools/build_llms.py`).
   Now: "It lists every licensed place with the same facts from the State's record and the starting price each place prints on its own site, and it does not rank or recommend any place."
   Corrected: "It lists every place in these towns that the State licenses for assisted living or shared housing, or for sheltered care only, with the same facts from the State's record and the starting price each place prints on its own site where it prints one, and it does not rank or recommend any place."
   Source sentences (/senior-living-prices/ and /help/, the list rule): "On the list: every place in these towns that the State licenses for assisted living or shared housing, or for sheltered care only. Not on it: nursing homes, supportive living (Medicaid's program) and independent living without care." and (/senior-living-prices/, Starting prices in short): "8 of the 26 places print no amount at all."
   If "in these towns" reads poorly with no list of towns before it, "in Evanston and the towns around it" (the first sentence's words) will do.

## Recommended additions

None. No source gives a further option or rule for the readers this file addresses.

## Disclosure points

Two disclosure points the reader raised are held in the private table, row rec98rVz6W9bX5E5c (moved there by the worker; no other line of this packet was changed).

## Notes for the supervising session (not defects)

- Gaps in the new checks. Each would pass a wrong value:
  - A town is accepted if it appears anywhere in the visible text (Wilmette changed to Kenilworth passed).
  - Name, street and town are checked one by one, so two places' addresses swapped passed.
  - The forbidden-field list leaves out telephone, lowPrice, highPrice and geo (an added telephone and an added lowPrice both passed).
  - A Place retyped to another @type escapes the check if at least one Place remains.
  - The llms.txt check does not compare titles or descriptions with the pages, and does not look for ranking words. A changed title, a changed read date and "recommends the best place" all passed. When the prices are read again, llms.txt goes stale unless build_llms.py is run again: worth one line in the check comparing each line with its page.
  - `if (!fs.existsSync(p)) return;` skips a missing page without a failure. Other checks cover the missing page today.
- The pull request says "Built on #586" and "The only new commit is 0056d64". The branch has two new commits (0056d64 and 8acd8fc), and it lacks #586's head commit ac0fdf05 ("Carrington at Lincolnwood's note goes back to the text of #581"). The trial merge with it is clean. Merging this branch also merges #581 and #586's earlier commits.
- The /help/ meta description, which llms.txt copies as the page requires, describes an open service. The page closes its form at run time when /api/find-help says open: false. While requests are paused, an answer engine will describe a form that is closed. This is the page's own text (from #581), not this change's.
- The Three Crowns Park record page links its visit-request page (data/evanston-communities.json), while data/help-places.json gives https://www.threecrownspark.org/contact-us/. The JSON-LD follows the page, as its rule says.

Quotations checked: 0. Claims scope-checked: 31. Scope defects: 2. Corrections required: 1.
Verdict: publish-ready after corrections. One sentence of the llms.txt summary says "every licensed place" and "the starting price each place prints", but the list leaves out nursing homes and supportive living and 8 of 26 places print no price; everything else holds, and the structured data equals the cards before and after the trial merge with #586 and #590.

Reader: agent in cse_014eaiSbXJGWfE9fgJPgjFk3
Corrections applied: claude/answer-engines-20261228 203a7a4 (the reader's corrected sentence word for word; #586 head ac0fdf0 merged in), 28 Dec 2026. Test gaps the reader listed (town match anywhere, swapped addresses, telephone and lowPrice not caught, llms.txt titles not compared) are not closed here.

## Reader check 28 Dec 2026

Reader: independent reader, clone /tmp/reader-answer-engines-592-v at 203a7a4 (claude/answer-engines-20261228); no file of the repository changed, nothing committed, pushed or sent. `quotecheck.py --site /tmp/reader-answer-engines-592-v --slug answer-engines-592` printed only "no built page at .../_dist/guides/answer-engines-592/index.html" and "SUMMARY: answer-engines-592 ?/? found": the change is to llms.txt, holds no quotation and cites no outside page, so there was nothing for it or me to fetch. A clean rebuild in a scratch copy left no file different; test.js 863/863; check-guides.js 12715 passed, 0 failed.

- llms.txt summary (root and _dist identical, written by tools/build_llms.py ABOUT): "It lists every place in these towns that the State licenses for assisted living or shared housing, or for sheltered care only, ..." / source: /help/ "Which places are on the list" and /senior-living-prices/ "Which places are on this page": "On the list: every place in these towns that the State licenses for assisted living or shared housing, or for sheltered care only. Not on it: nursing homes, supportive living (Medicaid's program) and independent living without care." / same scope, word for word; "these towns" follows the first sentence's "Evanston, Illinois, and the towns around it" (/help/: 23 places in 10 of the 17 towns; data/help-places.json: 23 places, the same 10 towns; Belmont Village Glenview and Arden Courts at Northbrook are the sheltered-care-only licenses the page names). The price page also shows three Evanston places with independent living only; the sentence says "every", not "only", and the page's own rule reads the same, so no scope change.
- "... with the same facts from the State's record ..." / /help/: every place that fits, with the same facts for each, from the State's license record / same scope (the licensed places the sentence names).
- "... and the starting price each place prints on its own site where it prints one, ..." / /senior-living-prices/ "Starting prices in short": "8 of the 26 places print no amount at all." / same scope: the price is now limited to the places that print one.
- "... and it does not rank or recommend any place." (unchanged) / /help/: "Every place that fits, in alphabetical order. Nothing is ranked." / same scope.
- Merge of #586 head ac0fdf0 (aacc7e3): it changes only The Carrington at Lincolnwood's assisted living note ("studio, care charges extra") in the price card, data/help-places.json and netlify/functions/help-places.mjs; no JSON-LD field. After it, the price page ItemList has 26 items, numberOfItems 26, and the 26 (name, street, town) triples equal the 26 cards in order, with no field beyond @type, name, address; the four record pages' Place name, street and town are on each page and each url is the page's link.
- Links against main (34c66344): /senior-living-evanston/, both guides, /guides/ and /sourcing/ are built on main; /help/ and /senior-living-prices/ are not yet (they come with #581, which this branch contains), as the first review noted. Not a change of 203a7a4; llms.txt must not go live before #581 does.

Corrections verified
Reader: agent in cse_014eaiSbXJGWfE9fgJPgjFk3. Corrections verified at 203a7a4; llms.txt goes live with or after #581.
