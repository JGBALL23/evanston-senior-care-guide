# F723: CareScout's Cost of Care page and the search "assisted living cost evanston il"

**Source** (read 4 Dec 2026): carescout.com/cost-of-care, rendered with Playwright because the page is drawn by script; a city URL guessed for the Chicago area answered 404. Also our live titles on main (a clone of main on 4 Dec 2026) for assisted-living-cost-illinois, senior-care-cost-calculator and /assisted-living-evanston/.

**The idea.** CareScout's page, in order:
- a calculator that asks for a location, with a compare-location option, a period (hourly to annual) and future years to 2075;
- an interactive map;
- median costs by care type;
- "Print to PDF" and "Embed", which lets other sites place the tool on their own pages, a standing reason for them to link to it;
- an offer of a nurse-made care plan;
- a "why we survey" explanation with its method caveat ("The cost for any particular provider may differ significantly from the median");
- year-on-year tables.

**Us today.**
- The query has 14 impressions, 0 clicks, position 74.2 (Make read of 2 Dec, cloud.json scoreboard).
- We already have a cost page whose title targets the query ("What Assisted Living Actually Costs in Evanston and Illinois", 32 mentions of Evanston). It cites CareScout's 2025 survey.
- We also have a senior care cost calculator ("Senior Care Cost Calculator for Illinois Families").
- The local ranking problem is project ACQ-444 (local search, not national).

**The gap.** Not content: the page that answers the query exists and is cited. Position 74 is a question of authority and local links, which ACQ-444 and the LINKS lever of the CLIENT ACQUISITION FIRST addendum own. The one mechanism we lack is "Embed". A calculator that referrers can place on their own sites would be a reason for local sites to link to us. That would be a calc.js change on main with no measured demand: no referrer has asked for it, and the calculator page has no recorded visitor count that would justify the build.

**One test.** None now.

**Needs Joseph.** Nothing.

**Verdict: watch.** Reopen when a referrer or library asks to put the calculator or cost figures on its own site, or when the calculator page shows 30 genuine visitors in a month. Then an embed snippet becomes a small review PR.
