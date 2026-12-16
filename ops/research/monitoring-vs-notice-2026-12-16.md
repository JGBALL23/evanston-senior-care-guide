# Monitoring against the privacy notice (ACQ-1181, 16 Dec 2026)

Rule VISITORS' PRIVACY (supervising session, 16 Dec 2026; ops/operator/NEXT.md section 5): traffic is read from totals only. This file lists every Netlify observability query the monitor pass (ANNEX monitor b and the method notes in ops/cloud.json metrics) uses or has used, what one row of its answer holds, and whether it is a total or shows one visitor. Nothing on the site changes, and nothing here proposes more tracking.

## The queries

| Query (operation, query_name) | Filter used by the pass | One row of the answer holds | Total or one visitor | Under the rule |
|---|---|---|---|---|
| get-topk urls_with_query | URL = each /t/<event>.txt beacon (tour_path_read) | a beacon address with its ?s= note, and a count | total | used |
| get-topk urls_with_query | ContentType = application/pdf (pdf_opens_read) | a PDF address with its query (?ref= tag), and a count | total | used |
| get-topk urls / urls_with_query | URL = a tagged guide address (guide_landing_read) | an address with its query, and a count | total | used |
| get-topk user_agents | URL = a tagged address, or ContentType text/html or application/pdf, often with UserAgentCategory = browser | one browser signature (user-agent string), and a count | total per signature; see note A | used, for bot sorting only |
| get-topk referrers | none | a referring address, and a count | total | used; only the referring site's NAME is kept in any file, never the address of the page (rule, 16 Dec) |
| get-topk user_agent_categories, status_codes, content_types | none | a category, and a count | total | may be used |
| get-counts (any) | none | a category, and a count | total | may be used |
| get-timeseries edge_requests_count | none | requests per time bucket | total | may be used |
| get-topk client_address, connection_address | none | one network address, and a count | ONE VISITOR | never read (rule, 16 Dec: no client list) |
| get-topk client_countries | none | a country, and a count | total, but with very few visits a country row can stand for one person | never read (rule, 16 Dec: no country list) |
| get-request-logs | e.g. ContentType = application/pdf, UserAgentCategory = browser (old pdf_opens_read) | one request: time, address, path, agent | ONE VISITOR | removed from the notes on 16 Dec; not used |
| get-request-detail | a request id from the logs (old pdf_tag_read, pdf_opens_read, tag_read.py detail input) | one request: client address, region and city, agent, time | ONE VISITOR | removed from the notes on 16 Dec; tag_read.py now refuses it |
| get-request-logs, LogText filter | FunctionName = the inquiry function (a fault on the site) | one function log line | one request | only status and path of a failing function, nothing about the client (rule, point 5) |

Note A. A user_agents list is a total per browser signature, but when a filter narrows it to a page that one person opened, the single row is that person's browser and version. The pass uses these rows only to sort bots, previews and its own phone walks from browsers; no row is copied into the repository, and tag_read.py prints agents only as short hashes.

## What else was read about visitors that the privacy page does not describe

Said plainly, from the files on this branch before 16 Dec:
- metrics.genuine_detail and some scoreboard notes and log lines named the area a single visit came from (a town or "area"), its device kind and its clock time, read from get-request-detail. The one current genuine_detail text was replaced on 16 Dec with a counts line; two older texts that named an area (log line of the 15 Dec night watch, the 15 Dec scoreboard row) had the place words removed in the same commit. Older lines in the repository history still hold them; this commit does not rewrite history.
- tag_read.py kept a list of hashed network addresses of a known crawler and counted distinct (address, agent) pairs as visitors. Both are gone.
- pdf_opens_read judged a PDF open genuine by its network (residential or data centre) and by the US geographic-centre point. That judgement needed one request's address and place; it is gone, and PDF opens are now browser-agent fetches, counted as visits.

## The first pass under the rule (16 Dec 2026, 09:15Z to 15:25Z)

Queries: urls_with_query on the eight /t/ beacons; user_agents on /t/landed.txt; referrers; urls_with_query on ContentType application/pdf; user_agents on text/html with UserAgentCategory browser. Counts: 2 landed beacons with the note direct; no checklist, assessment, form-view or inquiry beacon; 1 HTML request with a google.com referrer and no landed beacon; 1 fetch of the rate-letter PDF; 63 HTML requests with browser-category agents, 18 of them one old Chrome signature. Gmail: no tour request.

What could no longer be told apart:
- whether the 2 direct landings were one reader who loaded the page twice or two readers (same browser signature; before 16 Dec the address would have settled it);
- whether the Google-referred request was a person whose browser did not run the page's script, or a fetcher with a referrer header;
- whether the rate-letter PDF fetch was a person, our own link check or a crawler (its agent was not read; a user_agents read would sort bots only);
- whether browser-signature HTML requests from cloud crawlers (old Chrome versions, iPhone OS 13) are people: they are not counted, as before, but no address check can now rescue a real reader among them.

The scoreboard says so from 16 Dec (scoreboard.note): rows hold visits, the series breaks there.

## Scrub

16 Dec 2026, ESCG worker (ACQ-1184, session cse_014eaiSdC1ieoM2xkpzReazQ). Texts that described one visit or one request by place, device or phone model, kind of network or clock time now give only its count and its tag or source. No count changed. History was not rewritten.

- ops/cloud.json: 16 texts (per-tag and daily notes of 17 Nov to 13 Dec).
- ops/esc-tour-loop.json: 5 texts (finished-task results on em-1207q, em-1210i twice, em-1209g03).
- ops/strategy/F-email-landings-2026-12-09.md: 2 texts (em-1207q, em-1207v).
- ops/experiments.md: 1 text (X07 note): the crawler's network address, location and request times are removed; it now says "a cloud crawler".
- ops/operator/NEXT.md: 1 text (hol-lf-1213 first read).
- ops/research/town-coverage-2026-12-13.md: 1 text (the device and network of the recurring Skokie visits).
- Not changed: ops/state.json, the outreach operator's own file, which this worker may only read. Two texts there (lines 89 and 674) still name a phone and clock times beside a tag; the operator session should scrub them.
- Kept: rule texts that define the genuine-visitor test (a US residential network, any state) describe no visit; the worker's own Playwright phone walks are not visitors; bot and crawler notes keep no address.

Checks after the scrub: no IPv4 address in ops/ except 127.0.0.1 in a finished task about a local test server; no suburb or "residential" beside a tag in the files above.

Second pass, 16 Dec 2026 (supervising session). A wider search of the current files found texts the first pass had left: in ops/cloud.json sixteen fragments (a town, a network kind, a browser version or a clock time beside one visit, and two that spoke of one client returning), in ops/esc-tour-loop.json two (one beside an email's tag), in one proposal and two research files one each. Each now gives its count and its tag or source only. One first name in a quoted instruction is replaced by '[a staff member]'. No count changed. History is not rewritten.
