# Release check of pull request #581: the request for help (/help/) and the page of printed prices (/senior-living-prices/)

Task ACQ-1957, session cse_014eaiSchQWg7Rh5JbBBJzjF, 28 Dec 2026. This session built neither page and made neither second reading (ACQ-1950, ACQ-1955 part A, ACQ-1968).

Head received: 04f7a1cbab60aeb72c507e11e70c580c3ba36854 on claude/family-help-gate-20261228 (faf8b6e of #581 plus af47ce9 and 04f7a1c).
Head checked and passed: 880371731bdcca78f4533c106519aed854445aaa (04f7a1c plus this check's one correction commit, below).

## Suites at 880371731bdc
check-guides.js 12709/0 (PUBLICATION GATE passes) · test.js 863/863 · tools/test_find_help.mjs 89/89 · tools/simple_first_check.mjs 387/387 · every other tools/test_*.mjs and tools/test_*.py exits 0 · check-mobile-nav.py: skipped by the suite itself (no DevTools browser in this environment).

## 1. Every field
- State's facility lookup, read today by a fresh-context reader of this session: 39 fields in 16 entries (license status and dates in force, the next block, license kind, units by kind, beds, program, last yearly inspection, phone, address), spread over 9 towns. 39 agree, 0 differ. Read on purpose: both Arbor Terrace licenses (end 29 Dec 2026, no newer block yet), Belmont Village Glenview (block ending 28 Dec and the next block, sheltered care, 182 beds), Arden Courts (sheltered, 56 beds), Montclair (phone, units, program, no annual inspection among its three surveys), Covenant/Axelson (address, phone, units, dates).
- Own sites, read today by a second fresh-context reader: 29 values (prices with their words and period, one-time fees, campus lines, contact pages). 24 agree. Differences: (a) Northbrook Inn Memory Care and Emerald Place: the "own site" link went to the operator's company-wide contact page, not the place's own page: CORRECTED (below). (b) Montclair: the site prints a different phone number from the State's record; the entry keeps the State's, which the State shows today. (c) Covenant/Axelson: the site prints another street address (the campus address) and never the name Axelson; the entry keeps the State's address and phone, which the State shows today. (b) and (c) are not wrong facts; see notes.
- Prices on file named by the previous readings' differences and read again: Montclair assisted living and memory care starting prices with "Per month" and its community fee; Weinberg, Trulee, Sunrise, Carrington, both Arbor Terraces, Modena, Emerald Place, Artis, North Shore Place, Lincolnwood Place: all agree. Belmont's campus line [] agrees with its page.
- Links: 82 distinct links on both pages and in two printed answers (an assisted living answer for 4 towns and a memory care answer for 6 towns). Every one opens (internal ones exist in _dist), apart from montclairalmc.com, which refused this environment's requests (HTTP/2 error) but opened for the reader agent today.
- The price page's summary, by my own count from the data: assisted living 8 of 19 print a price, $4,800 to $7,875; memory care 9 of 19, $6,999 to $11,750, three for a shared room; independent living rent 5, $2,420 to $7,275; entrance fee 4, $126,200 to $734,900; 8 of 26 print no amount. All agree with the page.
- The rule against the data: 23 entries, 21 assisted living or shared housing licenses and 2 sheltered care only; none a nursing home; every town one of the 17 (10 towns hold a place); every entry has two readers for record and own site, and two for a campus record where one is used.

## 2. That it works (own harness: _dist served with the real function, stand-ins for the store and the mail)
- Phone width (390 px): no sideways scroll; empty form shows 7 errors and saves nothing; 45 combinations (3 kinds of care x 5 budget answers x 3 sets of towns, one set with no licensed place) each answered on the page with the limits part and the "passed to no community" line. Desktop (1280 px): no sideways scroll; 15 combinations, all answered.
- Keyboard only (phone width): every choice, the email, the consent and the button reached and used; request saved and answered.
- Refused with nothing stored: empty request, wrong address, no consent, a field named name, a field named diagnosis, an unknown field, the honeypot filled, a body that is not JSON, a town not on the form.
- Closed state (FIND_HELP_ENABLED unset): GET says closed, POST 503 with nothing stored; the page says requests are paused and the button cannot send.
- One entry with one reader: the function stays closed.
- A record older than 31 days: the request is saved, no answer is shown, and the mailbox message says no answer was shown.
- The answer on the page and the mail text name the same places and carry the same figures and dates.

## 3. Privacy
- Stored per request: an id, a reference, the time, the day a copy is due, the day of the later message if ticked, the fixed choices, the email address, the later-message tick, the consent sentence, its version and time. Each matches a sentence of the notice's section "If you ask for help finding a community"; nothing else is stored. Deleted after 30 days (KEEP_DAYS 30, the daily retention job covers the store).
- Mail: one message to the guide's mailbox through Resend, reply-to the family's address, as the notice says. The function made no request to any other host.
- The six counts: each of the six /t/help-*.txt files is requested at most once a page, carrying only the arrival note (?s=); they match the six steps the notice names.
- No cookie, no local or session storage after a request. The page requests only its own host, apart from Google Fonts, which every page of the site loads and the notice already names; help.js itself calls no other host. Nothing personal in any address the page requests.

## 4. Disclosures
- The short disclosure once on each page (the price page also names the two places with the same operator), once in the mail text, and a link to the full disclosure on both pages (it opens). The footer's default line on both. "No place pays to be listed" on both pages and in the answer. An answer that names Lake Forest Place says it has the same operator as Westminster Place.
- No ranking or recommending word: "recommended" and "recommendation" appear only in "Nothing here is ranked or recommended" and "Nothing here is a recommendation"; "best" only inside one place's own page address. Nothing promises an opening, a price, a visit or a placement. "What this list cannot tell you" stands on both pages and in every answer.

## 5. Consent
- Both ticks start empty. Nothing is saved or mailed without the first. The stored consent sentence is word for word the one on the page. Only the second tick sets the later message. Nothing asks for, or implies, passing a request to a community; there is no box for it.

## Correction made (one commit, 880371731bdc)
- data/help-places.json and the function's copy (built): the "own site" link of Northbrook Inn Memory Care and of Emerald Place now goes to each place's own page (both open today and print the place's address and phone) instead of the operator's company-wide contact page. No other value changed. Note: ops/tools/site-commit-guard.sh, written for guide commits, lists these two data paths as unexpected; they are the files this task names for a correction, and no other path changed.

## Notes on wording and data (written down, not changed)
1. "Phone:" prints the State's record. For five places (Montclair, Covenant/Axelson, Northbrook Inn, Artis, Westminster Place) the place's own site prints another number. A label such as "Phone (State's record)" would say where it comes from.
2. Covenant/Axelson: the address is the State's; the place's own site prints the campus address. Its campus line "a nursing home with its own license" rests on the nursing home record of the same licensee nearby; the site itself says skilled nursing and does not speak of a license.
3. The Carrington's "care charges extra" is the guide's gloss; its page says care options and rates vary with individual needs.
4. Both Arbor Terrace licenses end 29 Dec 2026 and the State shows no newer block yet. From 30 Dec their entries say "ask for the license that applies now", as built. A re-read of these two soon after 30 Dec would be worth doing before the general re-read from 18 Jan (ACQ-1960).
5. The mailbox message in the no-answer case says "a record is too old or a license has ended"; an ended license does not stop an answer (the answer is shown, with the advice to ask for the current license).
6. Belmont Village Glenview also shows a Conditional block 23 Jun to 19 Dec 2026 (ended); North Shore Place a Probationary block that ended 31 May 2026. Neither is in force.

## Not checked here
A real mail arriving through Resend; Netlify Blobs at the live site; the live switch. These belong to the one marked test after the deploy, which is not this session's. Westminster Place's sheltered care bed count was not re-read.

VERDICT: PASS at 880371731bdcca78f4533c106519aed854445aaa
