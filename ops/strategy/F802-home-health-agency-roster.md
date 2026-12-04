# F802 Home health agencies as referrers: where the list lives

PLAN: bottleneck is reach. Addendum of 4 Dec, CLIENT ACQUISITION FIRST (1): grow growth.json to 100 Evanston and North Shore referrers. Today there are 64 organizations; ~25 emails have had no human reply.

## Source (read 4 Dec 2026)
- Web search for the Illinois HomeCare & Hospice Council member finder: only a Family Caregiver Alliance listing that describes the finder; no current address for it was found.
- IDPH "Licensed Illinois Home Health Agencies Directories" (idph.illinois.gov/healthcarefacilities/homehealth_list.htm). It points to data.illinois.gov datasets, and those links now answer 404 (the portal has moved).
- CMS Care Compare, Home Health Care Agencies dataset 6jpm-sxkc, through the public data.cms.gov provider-data API (state = IL, 531 agencies), read in full.

## The idea
A public register of certified agencies is a complete, current and free list of one referrer class. It beats searching for agencies one by one.

## Us today
- 69 Medicare-certified agencies sit in Evanston (1), Skokie, Lincolnwood, Niles, Morton Grove, Northbrook, Northfield, Glenview and Wilmette (CMS dataset, 4 Dec).
- Shipped to this class so far: 1 email (Residential Home Health, 3 Dec, inspected under F343; no reply).
- growth.json limits.ready_stock_hold forbids new email drafts and roster proposals while 15 or more drafts are ready (32 today). It lifts when stock drops below 15 or on 11 Dec 2026.

## The gap
The class is nearly untouched, and its full list is one API call away. Nothing can be prepared from it until the hold lifts.

## One test (after the hold)
Three proposals to agencies that have their own website and a published general address, Evanston first, each offering the referrer planner (downloads/senior-living-planner.pdf). Metric: replies and tagged visits (ref=em-...). Kill: no reply and no tagged visit 21 days after the third send; then the class closes at 3.

## Applied
Opportunity map item D-medicare-home-health (status waiting, not_before 11 Dec 2026) holds the source, the selection rule and the limit, so the session after the hold does not search again.
To pull the list again: data.cms.gov/provider-data/api/1/datastore/query/6jpm-sxkc/0 with condition state = IL, then filter citytown to the towns above. Agency names are public business data. No individual's details are kept here.

## Needs Joseph
Nothing.

## Verdict: watch
Rule that stops it: growth.json limits.ready_stock_hold. Reopens on 11 Dec 2026, or sooner when ready drafts drop below 15.
