# Monitoring against the privacy notice (ACQ-1181, 16 Dec 2026)

Rule VISITORS' PRIVACY (supervising session, 16 Dec 2026; ops/operator/NEXT.md section 5): traffic is read from totals only. This file lists every Netlify observability query the monitor pass (ANNEX monitor b and the method notes in ops/cloud.json metrics) uses or has used, what one row of its answer holds, and whether it is a total or shows one visitor. Nothing on the site changes, and nothing here proposes more tracking.

## The queries

| Query (operation, query_name) | Filter used by the pass | One row of the answer holds | Total or one visitor | Under the rule |
|---|---|---|---|---|
| get-topk urls_with_query | URL = each /t/<event>.txt beacon (tour_path_read) | a beacon address with its ?s= note, and a count | total | used |
| get-topk urls_with_query | ContentType = application/pdf (pdf_opens_read) | a PDF address with its query (?ref= tag), and a count | total | used |
| get-topk urls / urls_with_query | URL = a tagged guide address (guide_landing_read) | an address with its query, and a count | total | used |
| get-topk user_agents | URL = a tagged address, or ContentType text/html or application/pdf, often with UserAgentCategory = browser | one browser signature (user-agent string), and a count | total per signature; see note A | used, for bot sorting only |
| get-topk referrers | none | a referring address, and a count | total | used |
| get-topk user_agent_categories, status_codes, content_types | none | a category, and a count | total | may be used |
| get-counts (any) | none | a category, and a count | total | may be used |
| get-timeseries edge_requests_count | none | requests per time bucket | total | may be used |
| get-topk client_address, connection_address | none | one network address, and a count | ONE VISITOR | not used; never used for counting by the pass |
| get-topk client_countries | none | a country, and a count | total, but with very few visits a country row can stand for one person | not needed; not used |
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
