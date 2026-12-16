# Town coverage decision, 13 Dec 2026 (objective Q1-2)

Prepared by the ESCG worker, session cse_014eaiSeyXw1psfaWiXYjuAx, Strategy Lab lens "objectives". Q1-2 asks that "town coverage" be "decided by a research report in December"; the 1 Dec review recorded it as not written. This is that report. Organisations and places only; no private person is named.

## Evidence read this session

1. Measured (ops/cloud.json scoreboard.daily, 22 Nov to 12 Dec 2026, the notes on genuine visitors): located visits in those notes: 17, nine in Chicago and five in Skokie, the rest single visits in three other towns; no other North Shore town recurs. Skokie is the only suburb that recurs.
2. Search Console (Make read of 9 Dec 2026, scoreboard.search_console_queries, 40 queries): one town-named query, "assisted living cost evanston il" (14 impressions, position 74.2). No query names Skokie or another suburb. Search cannot choose the town yet.
3. Main's build-guides.py (read 13 Dec 2026): 90 guides; the only town pages are Evanston's (independent living, nursing homes, who to call, respite, belongings, licensed list). No page for any other town.
4. Outside, 13 Dec 2026 (a research sub-agent's web searches; figures from search snippets, NOT verified this session: census.gov refused direct reads and a second route was refused by a permission check, not retried). Share aged 65 and over as reported in Census QuickFacts snippets: Lincolnwood about 27%, Niles about 26%, Northbrook about 26%, Glenview about 25%, Morton Grove about 22%, Wilmette about 21%, Skokie about 20% (the largest number of older residents of these towns, about 13,500 in ACS 2019-23 per a third-party summary), Winnetka about 18%, Rogers Park about 13% (third-party). Top five results for "assisted living <town> IL" and "senior living <town>": directories and operators only in every town; no independent local guide and few official village pages among them. Treat these as leads to re-read before any page cites them.

## Decision

- Skokie first, and with a who-to-call sheet rather than a "senior living in Skokie" page. Reason: it is the one town whose families already reach the site (5 located visits in three weeks against 1 for any other suburb), it has the largest older population next to Evanston, and the sheet is the format an office has already adapted (ops/GROWTH-LOOP.md, What has been learned). That build is ACQ-914 with its sources read today (ops/research/skokie-who-to-call-sources-2026-12-13.md). It is blocked only by a citation-host decision (skokie.org and nilestownship.org are not in ROUTINE.md's hosts nor main's PRIMARY_HOSTS); that is a gate change, so it stays with the supervising session (ACQ-914 waiting_for), not with the worker.
- No town "assisted living in <town>" pages now. Without a single town-named query (item 2) a local-intent page has no demand evidence DEMAND.md accepts, and the lab rule of 13 Dec puts new guides last.
- Next towns, in order, when a trigger below fires: Glenview and Wilmette (a located visit each or a nearer border; Glenview's senior services run with North Shore Senior Center), then Lincolnwood, Niles and Morton Grove (high older shares; Morton Grove has an official family and senior services page). Winnetka and Rogers Park last.

## Triggers that reopen this decision

- A Search Console query naming a town other than Evanston with 5 or more impressions in one weekly Make read: that town gets a local-intent page proposal under Build.
- Two located genuine visitors from one town in a week (scoreboard notes): that town gets the who-to-call sheet treatment after Skokie.
- The Skokie sheet live and one Skokie office answering a verify-our-line email: repeat the sheet for Glenview, then Wilmette.

Read date for the decision: the first Make Search Console read after 16 Dec 2026, and the monthly strategy review (strategy-review:202612).

## Town facts confirmed by offices

- Maine Township (Park Ridge, Des Plaines, Niles area), General Assistance, Senior and Disabled Services. Confirmed by the office's General Assistance director in an email answer of 16 Dec 2026 (inbox thread of em-1215q07; no name kept here): either the resident or an adult child who lives elsewhere can call for services in regard to the parent. Source a guide cites: the township's own page, https://www.mainetown.com/departments/general_assistance/index.php (opened 16 Dec 2026, HTTP 200), which lists Senior and Disabled Services, a Senior Disabled Advocate, and Public Aid Advocacy for Medicaid and food stamps (SNAP). The email is the confirmation, not the citation. Use: any page that covers Maine Township (no such page is asked for now; the triggers above still decide).
