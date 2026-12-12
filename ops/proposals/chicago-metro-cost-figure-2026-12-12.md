# The Chicago-area assisted living median: a figure the cost guide says does not exist

Prepared 12 Dec 2026 by the ESCG worker (cse_014eaiSb26MC6TSwLuWUkwZq), strategy lab, lens seekers. Project: search (local intent). Not a change to the site by itself: it needs one yes (a new citation host) and then one small review pull request.

## What was found (read 12 Dec 2026)

- The CareScout 2025 Cost of Care Survey, which the guide already cites, publishes its figures "in 434 regions based on 387 U.S. Metropolitan Statistical Areas" (Methodology PDF, assets.carescout.com/x/e3933bfcf1/131168.pdf, p. 1). Its region list names, for Illinois, "Chicago, Naperville, Elgin" (same PDF, Regions).
- The survey's own online tool, https://www.carescout.com/cost-of-care, searched for "Evanston, IL", shows "Monthly Median Costs: Chicago Metropolitan Area, IL (2025)": Assisted Living Community $7,350 a month ($88,200 a year); nursing home semi-private $10,205, private $12,927; non-medical caregiver $7,055 (44 hours a week). Read in a browser and reproduced with: curl -s -X POST -H 'Content-Type: application/json' https://www.carescout.com/cost-of-care/api/cost-of-care -d '{"path":"/state/IL/msas/"}' (entry "Chicago Area", area "Chicago-Naperville-Elgin"). The same call returns the Illinois figure the guide prints, $6,219, so it is one dataset.
- The regional figures are not in either PDF on assets.carescout.com (the data tables are by state only; checked 12 Dec).

## Why it matters

- The guide says today: "CareScout publishes no separate median for Evanston or for the north-shore suburbs, so this guide will not tell you how local prices compare — it does not know." The survey does publish the Chicago-area figure that covers Evanston, and it is about 18% above the state median. A family near Evanston comparing a quote to $6,219 will think a normal local quote is high.
- Search: "assisted living cost evanston il" is the one local query with impressions (14, position 74.2, Make read of 9 Dec); the guide's title already uses those words (7 Dec), but the body cannot give a local number.

## What stops it

ROUTINE.md allows only the exact host assets.carescout.com (check-guides.js line 57: "the Cost of Care Survey PDF, exact host only"). www.carescout.com is a new host, and a new host is the owner's yes (ops/GROWTH-LOOP.md, What does not change).

## The decision (one word)

May the cost guide and /assisted-living-evanston/ cite www.carescout.com/cost-of-care (the survey's own regional tool) for the Chicago-area figures only, with the date read beside each figure? A yes: one review PR adds the host to the check-guides.js gate for that one path, and two sentences to the cost guide's "What the median actually measures" section (the /assisted-living-evanston/ cost paragraph follows after 5 Jan, 28 days after its 8 Dec change). About one minute to answer.

## Draft sentences (for the PR after a yes; checked again on the day)

"CareScout's survey also publishes regional medians by metropolitan area. For the Chicago, Naperville and Elgin area, which includes Evanston, its online cost tool showed <strong>$7,350 a month</strong> for assisted living in 2025 (read on <date>), against the Illinois median of $6,219. That is still a median across the whole metropolitan area, not an Evanston price."

The sentence "CareScout publishes no separate median for Evanston or for the north-shore suburbs, so this guide will not tell you how local prices compare — it does not know." becomes "CareScout publishes no separate median for Evanston itself."

Gate: check-guides.js host list gains "www.carescout.com/cost-of-care" as an exact path; a test pins the figure and its read date. Independent reader verifies the figure with the curl call above.
