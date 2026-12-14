# Assumption 1 tested: "The person who decides is near Evanston" (and do our counts drop the one who is not?) — 14 Dec 2026

Lab sprint, lens assumptions, session cse_014eaiSeWSGS8x4TEFCNJU6r. Beyond cadence: PJ19 (11 Dec) already found no public case of an out-of-state family deciding here, so this sprint tested the part of assumption 1 that would change the most work: whether the COUNTS would call such a family "not local" and drop them.

## What would show it false
A rule or a practice in the monitor that classes a real browser as non-genuine because of where it is, or because of something every guide reader lacks.

## What was read today
- The monitor's written rule (ops/cloud.json, pdf-opens note): genuine = a current browser agent on a residential network in the US; never a data-centre address or the US geographic-centre point. Place inside the US is not a criterion. An adult child in another state on a home connection counts. That half of the worry is FALSE.
- Live site code, fetched today: app.js (home page only) sends the /t/landed.txt beacon; nav.js says in its own comment that guide pages load nav.js only "so they fire no beacon"; guides.js has no beacon either.
- The night-watch line of 14 Dec 2026 (ops/cloud.json metrics.genuine_detail): "single hits on 6 guides with no /t/ beacon ... treated as crawlers". That reasoning cannot separate a family from a crawler on a guide: no guide visitor ever fires a beacon.
- Netlify request log, last 24 hours, browser category: 14 hits on the living-alone guide. Checked one by one: 11 within one second from one email tag (a mail security scanner), 1 from a Microsoft data-centre address in Boydton, Virginia, 1 from Hong Kong with a 2023 Chrome agent, 1 from the US geographic-centre point. All correctly excluded, by network, not by beacon. The one direct home landing with referrer ?tour=form at 16:48Z came from a Microsoft (Azure) address in San Antonio: also correctly excluded.

## Second look, same day
Three browser readers on broadband (Palatine area, Evanston, and one from Outlook on the web placed at the US centre point) read guides from tagged emails between 15:51Z and 17:00Z; none could send a beacon. They fall after the 09:43Z monitor. Details without addresses in the proposal.

## Verdict
CHANGE. Keep assumption 1 for the decision itself (PJ19 stands: no evidence of out-of-state deciders). Change how it is measured: today's classifications were right, but one stated reason ("no /t/ beacon") is invalid for guide landings and would drop a real guide reader on a home network. The test for a guide hit is the network (residential US, not data-centre, not the centre point), the agent, and whether the same address fetched /styles.css or /nav.js in the same minute; never the absence of a beacon.

## What changes from tomorrow
1. Monitor practice (proposal ops/improve/proposals/2026-12-14-guide-reader-classification.md, for the supervising session; the monitor annex is not the worker's to edit).
2. New assumption 18 in ops/GROWTH-LOOP.md.
