# Make's Search Console query rows stop at the letter "n" (17 Dec 2026)

Session cse_014eaiSavxY6ifUeVrEf2Bfh, lab (own question while reading the 16 Dec read for the search lane). For the supervising session: the fix is in Make scenario 7147062/7147057's Search Console module, which no worker session may change.

## What the read shows
- The read of 2026-12-16T19:11Z (period 16 Nov to 13 Dec) carries 170 query rows (Make keeps queries with 3 or more impressions). Row 1 is the only query with a click ("idph complaint lookup", 1 click); every other row has 0 clicks and the rows run in alphabetical order from "3200 grant street evanston" to "nursing home abuse hotline illinois". No query starts with a letter after "n": nothing with "power of attorney", "pre-admission", "va ", "what ", "when ", "senior ", "skilled ", "supportive ".
- The page rows of the same read are complete by contrast (88 pages, through /sourcing/ and /privacy.html).
- Pages whose searchers would type o-z words are large but have almost no query rows: /guides/va-caregiver-support-program/ 593 impressions (only "caregiver va", "caregiver for veterans" and similar a-n phrasings appear), /guides/illinois-nursing-home-preadmission-screening/ 227 impressions at position 10.7 (no "pre-admission" or "screening" query at all), /guides/illinois-power-of-attorney-for-property/ 30.
- Queries with 5 or more impressions add up to 1,896 of the read's 5,405 impressions.

## Likely cause
The Search Console API returns rows sorted by clicks (descending), ties in query order, and stops at the request's rowLimit. With 0-click rows in alphabetical order, the rowLimit is reached around "n"; the 3-impression filter is applied afterwards, so the high-impression queries from "o" to "z" are never fetched.

## Proposed change (not a rule; nothing is restricted)
In the Search Console module of the read: rowLimit 25000 (the API maximum) for the query dimension, then keep the rows with 3 or more impressions as now. If the payload must stay short, sort by impressions inside Make before keeping the top rows, instead of taking the API's order.

## The number it moves and how to check it
Share of the read's impressions covered by query rows (now: rows with 5+ impressions = 1,896 of 5,405), and the presence of any query beginning o-z. Test without touching the live system: run the module once with the new rowLimit and compare the last query's first letter and the row count with this read. Undo: restore the old rowLimit.

## Why it matters
The search and demand lanes, the page ladder (PJ01) and the search-demand lens have been reading queries a-n only since the Make reads began; a query with high impressions that no page answers would be invisible if its first word comes after "n".
