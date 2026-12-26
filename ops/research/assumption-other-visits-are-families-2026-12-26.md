# Assumption 24, read 26 Dec 2026: the visits counted as "other" are families

ESCG worker, session cse_014eaiSbXpH4c8wvMTRiQejY, lab lens "assumptions". Netlify totals only (one hourly timeseries, no logs, no single request, no client, country or user-agent list, as the adopted method of ops/improve/proposals/scoreboard-daily-row-2026-12-24.md requires).

## Why this one
The constraint's numbers (28 days to 26 Dec) give 108 qualified visitors, 68 of them (63%) "other": no referrer. Since 24 Dec a visit is a browser-class load of /styles.css. If a large share of those loads are our own sessions checking live pages, the real number of families reaching the site is smaller than the constraint says, and every lane ranked by "lane visitors" is ranked on a figure that includes ourselves. Its failure changes how every later result is read.

What would show it false: browser stylesheet loads clustered in the hours when our own sessions merge, deploy or check live pages, and few loads in hours when no session touched the live site.

## What was read (FACT)
Hourly browser-class requests for /styles.css, 25 Dec 17:00Z to 26 Dec 16:52Z (200 and 304 together): 26 in all.
- 25 Dec 18:00Z 4, 19:00Z 4, 20:00Z 2
- 26 Dec 00:00Z 2, 03:00Z 1, 05:00Z 1, 11:00Z 2
- 26 Dec 14:00Z 3, 15:00Z 6, 16:00Z 1
- every other hour 0

Session records in ops/esc-tour-loop.json (controller/sessions) and the owner_decisions applied texts for the same hours:
- 26 Dec 14:00-15:59Z (9 loads): the daily package cut (#556), the Evanston page live at 15:17Z, package #556 live at 15:32Z and the supervising session's after-merge checks.
- 25 Dec 19:00-19:59Z (4 loads): monitor session 19:42Z, "package #532/#540 live, after-merge verified".
- 25 Dec 18:00Z (4 loads): a build session (Northfield page, two readers), whose checks are normally on a local build.
- 00:00Z, 03:00Z, 05:00Z, 11:00Z 26 Dec (6 loads): night hours in Chicago (18:00 to 05:00 local), when only short monitor sessions ran (03:42Z, 08:27Z), which read Netlify totals and fetch pages with curl, not a browser.

## Decision: CHANGE (HYPOTHESIS, not proven)
- FACT: 13 of the 26 loads (50%) fall in the hours when packages went live and were checked; that share is far above those hours' share of the day (3 of 24 hours).
- HYPOTHESIS: part of "other" is our own after-merge and live checks run in a real browser (the supervising session works in the owner's Chrome). That cannot be confirmed without reading user agents or single requests, which the privacy method rules out, and it should not be.
- UNKNOWN: how many. The upper bound for the last day is about half; the night loads look like people.

## What changes from tomorrow
1. Results are read with this in mind: on a day with a package merge, treat the "other" visits of the merge hours as possibly ours, and say so in the reading (FACT for the count, HYPOTHESIS for who).
2. Proposal to the supervising session, ops/improve/proposals/2026-12-26-mark-own-live-checks.md: its own live checks mark themselves so the count can leave them out, with no new data collected about visitors.
3. Re-read when the proposal is decided, or at the next three package days, hour by hour, with the same single timeseries.
