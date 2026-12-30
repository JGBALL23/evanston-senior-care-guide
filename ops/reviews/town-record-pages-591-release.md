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

## Re-check 2026-12-30 at a61773fbb279ae1d7229fad055ad7d575dc7d978

Independent release checker, same limits as before. I fetched the branch into /tmp/reader-591 and checked out a61773fb on a local branch named recheck. I changed no repository file except this one, and committed, pushed and contacted nothing.

Head confirmed: `gh api repos/JGBALL23/evanston-senior-care-guide/pulls/591 --jq .head.sha` printed a61773fbb279ae1d7229fad055ad7d575dc7d978. origin/main is still baabf6b1, and it is an ancestor of the head (`git merge-base --is-ancestor`), so the head already is the tree merged with current main.

### (1) Every changed line (git diff 2f21a944..a61773fb; git show a61773fb)

- 495824a6 merges origin/main (baabf6b1). On the 24 pages, the only lines that change since 2f21a944 are the schema.org "about" Place blocks: @type, name, address, streetAddress, addressLocality and url.
  - I filtered those keys out of `git diff 2f21a944 a61773fb` on the eight town folders, and nothing else remained.
  - The other merged lines (the price page's Westminster Place figure, its ItemList, the PDF link and the 27 rebuilt guides) are main's own, already reviewed there.
- a61773fb, tools/build_towns.py: one line, `h.replace('"addressLocality": "Evanston"', '"addressLocality": %s' % json.dumps(town))`. Its effect is checked in (3).
- a61773fb, tools/build_prices.mjs:
  - It adds TOWN_PAGE, the set of Evanston plus the towns in data/town-records.json, and townHref.
  - After each town's list it adds `<p class="place__acts"><a class="place__go" href="/senior-living-<town>/">The license and inspections of every licensed place in <town></a></p>`, in both the root and _dist copies of /senior-living-prices/.
  - There are 9 links: Deerfield, Evanston, Glenview, Highland Park, Lake Bluff, Lincolnwood, Morton Grove, Northbrook and Wilmette.
  - Lake Forest gets none, because no page is built for it (see (3)).

Final line: every changed line is accounted for. No fault in (1).

### (2) Suites and build on the merged tree (the head itself)

- `node check-guides.js`: 14740 passed, 0 failed
- `node test.js`: 862/862 passed
- `node staged/retention.test.mjs`: 19/19
- the 12 tools/test_*.mjs and .js files: all pass, 0 failed (find_help 91, tour_reach 65/65, pay_plan 706670, paying_nav 1046505, and the rest).
- the 17 tools/test_*.py files: all PASS or 0 failed (price_sheet_pdf, printables_general, publish 32/32, reminder_link 35).
- `python3 check-mobile-nav.py`: SKIPPED, because the `websockets` package is not installed.

Build, same order as before (build_hub, build_records, build_towns, build_help, build_prices, build_llms, build-guides.py): rc=0, "sitemap.xml regenerated with 194 URLs".

`git status` after the build shows only two files: senior-living-evanston/the-mather/index.html and its _dist copy. Their url changes from /contact-us/ to the site root. A clean worktree of origin/main baabf6b1 rebuilt the same way gives the same diff: `cmp` of the two diffs reports them identical. That drift is main's alone and not caused by #591.

Final line: suites PASS. The full build reproduces every page of #591. The only file left is The Mather's page, which main alone also fails to reproduce.

### (3) Uniform treatment, for what the diff touches

Structured-data town on all 16 record pages, read from the JSON-LD of each page:
- addressLocality equals the page's town on 16 of 16: Deerfield 1, Glenview 3, Highland Park 2, Lake Bluff 1, Lincolnwood 2, Morton Grove 2, Northbrook 4, Wilmette 1.
- streetAddress equals the page's own "Address on the record" on every page.
- No record page outside Evanston still says "addressLocality": "Evanston" (grep count 0).
- The root and _dist copies are identical.

Town links on /senior-living-prices/:
- The 9 links share one wording, "The license and inspections of every licensed place in <town>", and sit in one place, after the town's list of places.
- The wording is neutral: no employer, no tour= or #plan-visit, and no rank, best or recommend (grep count 0).
- Lake Forest is the one town section without a link, because no town or record page exists for it. data/town-records.json "held" records why: "Its own site is on the same operator's domain as the author's workplace; whether its page carries the disclosure sentence is held (disclosure policy, sections 0 and 4…)".
- This is a documented hold for the owner. The price page does not say every town has a page, so the missing link states nothing false. I record it as the owner's, outside this release. My first check did not mention it.

Final line: uniform. No fault in (3).

### (4) Disclosure, for what the diff touches

- The 9 new link lines name no employer and link no tour request. The /senior-living-evanston/ target is the existing Evanston list; check-guides.js checks that it has "no tour link", and that check passes.
- The JSON-LD blocks hold only each place's name, address and own contact page.
- Earlier open item (3), the site-wide nav link "Tour questions" (/#tour) that disclosure_check.py flags: check-guides.js passes (14740/0). Its tour-request rule (tour= or #plan-visit, only on the three tour pages) holds. As instructed, I record this as the owner's, outside this release.

Final line: no fault in (4).

### (5) Links, for what the diff touches

- **The 9 town links:** I served _dist locally on 127.0.0.1. Each answered 200 with the expected H1: "Assisted living and memory care in <town>: every licensed place" for the 8 towns, and "Senior living in Evanston, Illinois: the communities, by kind of care" for Evanston.
- **Evanston:** its list links the 4 Evanston record pages (The Mather, Three Crowns Park, Trulee, Westminster Place).
- **The 16 new JSON-LD place urls:**
  - 15 answered 200 to curl with a browser user agent.
  - montclairalmc.com/contact/ timed out once, then answered 200 to curl and to Chromium ("Contact Us | Schedule a Tour at Montclair Senior Living").
- **Reachability:** the 24 pages are now reached from the list of towns, the town sections of /senior-living-prices/. They are still in sitemap.xml (24 URLs). Earlier fault 2 is closed.

Final line: every new link opens. No fault in (5).

### (6) Promises, for what the diff touches

The new lines are the link texts and structured data shown above. None promises an introduction, a placement or an arrangement.

Final line: no fault in (6).

### Earlier faults

1. Build not reproducible after the merge, and the Evanston locality: closed. The build reproduces every page of #591, and all 16 localities are right.
2. Not reachable from a list of towns: closed. /senior-living-prices/ links all 8 town pages.
3. The /#tour nav link: the owner's, outside this release (check-guides.js passes).

The owner's, outside this release:
- The Mather page drift on main.
- Lake Forest Place held from the town pages (data/town-records.json "held").

VERDICT: PASS at a61773fbb279ae1d7229fad055ad7d575dc7d978
