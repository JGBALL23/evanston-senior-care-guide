# F731: Whitespark Local Search Ranking Factors 2026 (Darren Shaw)

ESCG worker, 4 Dec 2026, cse_014eaiScp4Mw4gGRyzX58PRw.

## Source
- whitespark.ca/local-search-ranking-factors/ (By Darren Shaw, published 6 Nov 2025; 47 local search practitioners scored 187 factors), read in full with curl on 4 Dec 2026: the introduction, the group weightings text, the complete "Local organic ranking factors" list and the complete AI search visibility list.
- It is a survey of practitioners' judgement, not Google's own statement; the report says none of them has access to the algorithm.

## The idea
For the plain organic results that a guide like ours can win (we have no Business Profile and no address to show), the experts put on-page relevance first and links second: (1) a dedicated page for each service, (2) the city or neighbourhood named in the content, (3) quality of links to the domain, (5) links from sites in the same field, (13) links from locally relevant sites. For AI search answers the top two are being on expert-curated "best of" style lists and being named by authoritative unstructured sources (newspapers, government sites, industry associations); unlinked mentions also score (12th).

## Us today
- Local pages on main: /assisted-living-evanston/, nursing-homes-evanston, independent-living-evanston, evanston-respite-care, evanston-who-to-call (build-guides.py on main, read today). Memory care has no Evanston page; it is a section added to /assisted-living-evanston/ by PR #97 (PJ06 log, 28 Nov), because the drafts gate could not cite the City's pages.
- Search Console, Make read of 2 Dec (cloud.json): one Evanston query (assisted living cost evanston il, 14 impressions, position 74.2); /assisted-living-evanston/ 10 impressions at position 51; independent-living-evanston 1 impression.
- Links from local sites: none recorded yet (F593, F640); ~25 referrer emails and 31 more ready in growth.json ask resource pages to list the guide (PJ08).

## The gap
1. The report's first factor is the one PJ06 compromised on: memory care in Evanston is a section of another page, not its own page. Earlier autocomplete reads (ACQ-019, 28 Nov) found 'memory care evanston il' among the strongest local demand.
2. Links: PJ08 already asks exactly the sources the report weights (local government, libraries, associations, newspapers). Nothing new to build there.

## One test
At PJ06's measurement (due 4 Dec 15:00Z and at each weekly Make read): if the memory-care section on /assisted-living-evanston/ shows no Evanston memory-care or dementia query in the read covering at least 14 days after #97 went live, the next PJ06 step is a dedicated Evanston memory-care page, built as a small review PR against main (main's gate allows cityofevanston.org), not another section. Metric: impressions for Evanston memory-care queries; kill rule unchanged (PJ06 kill_when).

## Needs Joseph
Nothing.

## Not applied, and why
- Business Profile, reviews, NAP and map factors: the guide has no public address and a new account is Joseph's (no new accounts).
- "Best of" lists: the guide never ranks or recommends communities, and paying to be listed is spending.

Verdict: watch. Applied: the decision rule above is written into PJ06's log for its measurement step. Reopens at PJ06's measurement after the next weekly Make read (about 9 Dec).
