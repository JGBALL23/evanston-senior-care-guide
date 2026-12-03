# Local-intent search near Evanston: who ranks, what our pages do, what a directory needs (3 Dec 2026)

ESCG worker, task ACQ-444 (session cse_014eaiSd49BhSq5BA8C72iLR). Part 1 of the project "local search, not national".

## Evidence
- Make Search Console read of 2 Dec (period 2-29 Nov, cloud.json): 2,461 impressions, 8 clicks. The only local query with 3+ impressions is "assisted living cost evanston il" (14 impressions, 0 clicks, position 74.2). /assisted-living-evanston/ had 10 impressions at position 51.0. No "near me", Skokie, Wilmette or North Shore query reached 3 impressions.
- Web search of 3 Dec for "assisted living Evanston IL": every result is a directory (seniorliving.org, Caring.com, A Place for Mom, Seniorly, Care.com) or a directory's page for one community. The project-discovery benchmarks lens of 28 Nov found the same for "memory care Evanston Illinois". Directories win by listing every community in the town, each with its own page, and by many links.

## Our page for these searches (main 700bc22)
/assisted-living-evanston/: title "Assisted Living in Evanston, IL: Compare Options and Tours"; H2 "What does assisted living cost in Evanston?" (the Illinois median with its source, written estimate advice, link to the cost guide); "How to find and check Evanston communities" (license checks). On-page the page already answers the cost query and names Evanston in title, H1 and headings. What it lacks against the directories is the list itself: it names no Evanston setting except Westminster Place.

## The directory the project asks for
A neutral page of every licensed assisted living, memory care and nursing home setting in Evanston: alphabetical, license type, latest inspection date with the official link, no ranking, Westminster Place listed like the rest with the employment disclosure.

### Data, tried 3 Dec 2026
- Nursing homes: CMS Provider Data (data.cms.gov, dataset 4pq5-n9py, processing date 1 Nov 2026), city = Evanston, state IL: 8 certified nursing homes, each with its CMS number and its latest standard health survey date: Alden Estates of Evanston (2520 Gross Point Rd; survey 19 Dec 2025), Aliya of Evanston (1300 Oak Ave; 20 Nov 2025), Alpine Care of Evanston (500 Asbury St; 5 Dec 2025), Dobson Plaza (120 Dodge Ave; 7 Aug 2025), The Mather Evanston (425 Davis St; 20 Mar 2025), The Pearl of Evanston (820 Foster St; 14 May 2026), Three Crowns Park (2323 McDaniel Ave; 11 Jun 2026), Westminster Place (3200 Grant St; 15 Aug 2025). Each has an official Care Compare page (medicare.gov/care-compare, by CMS number). Usable.
- Assisted living and shared housing: IDPH's only current list is its licensing portal (llcs.dph.illinois.gov, facility-lookup). From this session it does not load: curl gets the shell only, and a real Chromium gets HTTP 400 for the portal's own scripts (ERR_BLOCKED_BY_ORB), so no row can be read. The state open-data copy (data.illinois.gov) is dated May 2019: too old to publish. IDPH's data catalog says the tracking data has "no public access to source data". Memory care in Illinois is licensed inside assisted living (Alzheimer's/dementia programs), so it depends on the same list.
- Without the assisted living rows the page would not be "every licensed setting", which is its promise; a nursing-home-only page would mislead a family looking for assisted living.

## What unblocks it
The IDPH facility lookup read in a normal browser (the supervising session's Chrome): search city "Evanston", license types Assisted Living, Shared Housing and Alzheimer's/dementia program; save the rows (name, address, license type, license number, expiry) to ops/research/idph-evanston-al-2026-12.csv. Then the worker builds the page on drafts (Build), with the eight nursing homes above, and an independent reader reviews it.

## Look at this before merging (when built)
The page lists Westminster Place among the others, as the owner asked on 2 Dec; it is a change to how Westminster Place appears on the site and goes under "Look at these before merging" in the package.
