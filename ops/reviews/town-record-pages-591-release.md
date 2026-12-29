# Release check: pull request #591 (town record pages)

Independent release checker, 29 Dec 2026. I read a fresh clone at /tmp/reader-591. I checked out 2f21a944b8cd496b06a737ee87d645749848bf85 and did a local scratch merge with origin/main (baabf6b1) on branch scratch-merge, which exists only in that clone. I changed no file of the repository except this one. I committed nothing to the repository, pushed nothing, merged nothing on GitHub and contacted no one.

Head confirmed: `gh api repos/JGBALL23/evanston-senior-care-guide/pulls/591 --jq .head.sha` printed 2f21a944b8cd496b06a737ee87d645749848bf85. GitHub reports it as mergeable, state "clean".

## (1) Changed lines since the reader packet (cab68a1..2f21a94)

What I ran:
- `git log cab68a1..HEAD` lists 17 commits: the corrections C1-C6, the merges of #590, the additions A1-A5 (8f03d30) and the titles (2f21a94).
- `git diff -U0 cab68a1 HEAD` on the eight town folders, data/town-records.json, data/printed-prices.json and tools/build_towns.py. I grouped every changed line of the 24 pages.

The reader packet's second, third and fourth checks and its check of 29 Dec already cover every changed line: C1-C6 at f22654a, abce356 and 5dda3db, A1-A5 at 8f03d30, and the titles at 2f21a94. I re-read these sources myself today:
- **Carrington**, floor-plans-and-pricing: "*Assisted Living Care Options and Rates Vary Based on Individual Needs | Independent Living Community Service Fee: First Month's Rent | Assisted Living & Memory Care Community Service Fee: $6,000." The page lines "care options and rates vary based on individual needs", "a community service fee of the first month's rent" and "Community service fee: $6,000" have the same scope.
- **Vi at The Glen**, how-pricing-works: "the cost of assisted living, memory support and skilled nursing rolled into your contract … Those fees will not increase if you need to transition into our supportive or skilled care environments". Same scope.
- **Covenant**, the independent living page: no "$", no "entrance" and no "monthly fee". "Independent living: no price printed" holds.
- **77 IAC 295.800** (ftp.ilga.gov): "may be renewed once for a second probationary license for a period not to exceed 120 days". The A1 sentences hold.
- **Titles, rule checked on all 16 pages:** "Starting Price" stands in the 11 titles whose price section prints an assisted living, memory care or unnamed-kind price. These are Weinberg, both Arbor Terrace pages, Emerald Place, Sunrise, Modena, Carrington, Lincolnwood Place, Montclair, North Shore Place and Artis. It is absent from the 5 titles that print none: Vi, Wellshire, Covenant, Inspirations and Northbrook Inn.

Final line: every changed line has the same scope as its source. No fault in (1).

## (2) Merged with origin/main: suites and build

What I ran in the merged tree (merge e733cc23, no conflicts):

- `node check-guides.js`: 14740 passed, 0 failed
- `node test.js`: 862/862 passed
- `node staged/retention.test.mjs`: 19/19
- the 12 tools/test_*.mjs and .js files: all pass. These are back_keeps_tour_form 11, checklist_click 30/30, cost_calculator 33, find_help 91, guide_ref_carry 32, inquiry_validation 36/36, pay_plan_layout all, start_source 21/21, tour_reach 65/65, tour_source 35, pay_plan 706670 and paying_nav 1046505, each with 0 failed.
- the 17 tools/test_*.py files: all PASS or 0 failed (publish 32/32, reminder_link 35).
- `python3 check-mobile-nav.py`: SKIPPED, because the `websockets` package is not installed.

The build was run in this order: `python3 tools/build_hub.py && python3 tools/build_records.py && python3 tools/build_towns.py && node tools/build_help.mjs && node tools/build_prices.mjs && python3 tools/build_llms.py && python3 build-guides.py`. It ended with "sitemap.xml regenerated with 194 URLs".

**FAULT: `git status` is not clean after the build.** 34 files change:
- All 16 record pages of this pull request change, root and _dist copies. Each gains a JSON-LD block that main's tools/build_records.py now writes (from #592, commit 0056d644):
  ```
  "about": {"@type": "Place", "name": ..., "address": {"@type": "PostalAddress", "streetAddress": ..., "addressLocality": "Evanston"}, "url": <contact url>}
  ```
- build_records.py hardcodes `"addressLocality": "Evanston"` (line 316). tools/build_towns.py does not replace it, and its town substitutions (lines 36-48) do not touch the JSON-LD.
- So once merged and rebuilt, every one of the 16 pages would state in its structured data that a place in Deerfield, Glenview, Highland Park, Lake Bluff, Lincolnwood, Morton Grove, Northbrook or Wilmette is in Evanston. For example, "The Carrington at Lincolnwood", "3501 Northeast Parkway", "addressLocality": "Evanston".
- The committed pages do not reproduce the build of the merged tree.
- The other 2 files are senior-living-evanston/the-mather/index.html and its _dist copy. The url changes from contact-us/ to the site root. This drift is already on origin/main by itself: rebuilding a clean worktree of baabf6b1 gives the same 2-file diff. It is not caused by #591.

Final line: suites PASS. Build after merge NOT reproducible: 16 record pages differ, with the wrong locality "Evanston".

## (3) Uniform treatment

What I ran: a script over the 8 town pages and the 16 record pages (dt fields, h2 order, price sections, sentences that contain "report"), and a grep for findings.

- **Fields:** all 16 record pages have the same dt fields in the same order: License, License holder, Name on the record, Address on the record, Units on the record, Alzheimer's Special Care Program, Last yearly inspection on the record.
- **Sections:** the h2 sections are in the same order on every page. "The nursing home at the same community" appears only on the 3 pages that have one (Vi, Lincolnwood Place, Covenant). "The other licensed assisted living in <town>" appears only where the town has another place.
- **Alphabetical order:**
  - Towns: Deerfield, Glenview, Highland Park, Lake Bluff, Lincolnwood, Morton Grove, Northbrook, Wilmette.
  - Places, sorted with a leading "The" ignored: for example, The Carrington before Lincolnwood Place, and Montclair before The Wellshire.
- **Inspection reports:** "What inspectors found is in each report: open it below." is on all 16 pages. No page states a finding from a report: a grep for deficiency, violation, cited, fine, penalty, substantiated and neglect finds only the rule's definitions of the violation types and the Care Compare icon sentence.
- **Prices:** a price appears only where the place prints one. Every price section says "Starting prices as its own site prints them, read 28 December 2026" and links its source: "The page it was read on" where a price is printed, "Its own site" where none is.

Final line: uniform. No fault in (3).

## (4) Disclosure check

What I ran: `python3 -I /tmp/loop/ops/operator/disclosure_check.py check --kind form` on the text of each of the 24 pages, with links made absolute.

The output on all 24 pages:
```
FAIL
- default line missing or altered
- a general text names Westminster Place or links its tour request (links a tour path: https://evanstonseniorcareguide.com/#tour; ...)
- opt-out line is not last
- signature is not the name with the guide's name on the next line
```

- **The default line, opt-out and signature items** are rules for emails and form messages. They do not apply to a web page. The page footer carries the default sentence as the site does everywhere.
- **The "#tour" item** comes from the site-wide navigation link "Tour questions" (href "/#tour", twice per page). The same link is on 188 of the 189 guides.
  - /#tour is the home page section "Twelve questions to ask on a tour". That section has no form and does not name the employer.
  - The site's own check treats only `tour=` and `#plan-visit` as the tour request (check-guides.js lines 1414-1418), and it passes.
- The policy text forbids links with `#tour`, while check-guides.js counts only `tour=` and `#plan-visit` as the tour request. The site-wide nav link is outside #591 and is named as an open point in owner_review_needed.
- **My own greps over the 24 pages:**
  - 0 mentions of Westminster.
  - 0 sentences about where the author works.
  - 0 links with `tour=` or `#plan-visit`, and 0 links to /assisted-living-evanston/, the independent living guide or the licensed-list page.
  - No neutrality or ranking claim. The only matches are "A place is not judged, scored or recommended here", "Nothing here is ranked or recommended" and "The number of visits is not a score".
  - The footer links "Disclosure" to /sourcing/#disclosure, which does name the employer. That page is not part of the 24, and the same footer is on every guide.

Final line: none of the 24 pages says where the author works, links the tour request (tour= or #plan-visit), or claims neutrality or a ranking. The tool's #tour flag is the site-wide nav link; I leave it open for the owner.

## (5) Outside links, sitemap, reachability

What I ran: `curl -sL` (Chrome user agent) on the 45 unique outside hrefs; Playwright Chromium where curl was refused.

- 34 links answer 200.
- montclairalmc.com/contact/ and /pricing/ timed out once, then answered 200.
- data.cms.gov/provider-data/dataset/4pq5-n9py answers 403 to curl and 200 in Chromium ("Provider Data Catalog").
- fonts.googleapis.com and fonts.gstatic.com are preconnect hints, not links.
- 6 ftp.ilga.gov pages (210 ILCS 9 and 45, and 77 IAC 295.800, .1050, .1070 and .2050):
  - They fail with curl error 60, and the browser gets "upstream request failed" through the proxy.
  - The cause is that the server sends only its leaf certificate. Its Sectigo OV R40 intermediate is missing from the chain.
  - With that intermediate fetched from the certificate's own AIA URL (crt.sectigo.com) and added to the CA bundle, all 6 answer 200 with verification on, and 295.800 has its quoted sentence.
  - Browsers that fetch intermediates will open them. This is a server fault of the State, not of the pages.

Sitemap and reachability:
- **Sitemap:** sitemap.xml and _dist/sitemap.xml each list all 24 URLs.
- **FAULT: the pages are not reachable from the list of towns.**
  - No page outside the 24 links to any of them. A grep over the whole tree, apart from the 24 pages and the sitemap, finds the path only in test.js.
  - /senior-living-prices/ has the town list ("Go to a town: Deerfield, Evanston, Glenview, ...") but links only to its own anchors (#glenview, ...).
  - /help/ lists the towns as checkboxes, and its answer data (netlify/functions/help-places.mjs) carries a "page" only for the Evanston record pages.
  - /senior-living-evanston/ does not link them.
  - The pages link to each other, to /help/ and to the price page, but nothing leads into them.

Final line: outside links open (ftp.ilga.gov only with its missing intermediate, a fault on the State's side). The pages are in the sitemap. NOT reachable from any list of towns.

## (6) Introductions, placements, arrangements

What I ran: a grep over the text of the 24 pages for introduce, placement, place you, arrange, connect you, put you in touch, refer, pass on/it/them, we will, I will, I can, we can, match, on your behalf, reach out, contact you and call you.

The only match is "and currently receives no referral fees or commissions", in the footer, 24 times.

Final line: no page promises an introduction, a placement or an arrangement. No fault in (6).

## Open

1. After merging main and rebuilding, the 16 record pages differ from the committed pages. Main's build_records.py adds a schema.org Place with `"addressLocality": "Evanston"` for places in eight other towns, and build_towns.py does not replace it. Two things are needed:
   - build_towns.py (or build_records.py) must write each place's own town in that block.
   - The branch must be merged with main, rebuilt and committed, so that the build reproduces the committed pages.
2. No page outside the 24 links to the town pages. The list of towns on /senior-living-prices/ (and /help/'s answers) should link /senior-living-<town>/, or the owner should decide where the link from a list of towns goes.
3. For the owner (site-wide, not caused by #591): disclosure_check.py flags the nav link "Tour questions" (/#tour) on every page, while check-guides.js treats only tour= and #plan-visit as the tour request.

VERDICT: NOT READY. Open: (1) the build is not reproducible after merging main, and the 16 record pages would get the structured-data locality "Evanston"; (2) the town pages are not reachable from any list of towns; (3) the /#tour nav link flagged by disclosure_check.py goes to the owner (site-wide).
