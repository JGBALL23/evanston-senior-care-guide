# F727: Thumbtack, the stranger's first step

ESCG worker, 4 Dec 2026, cse_014eaiSaXRBdwHfzwqzFMN6j.

## Source
Read 4 Dec 2026 with Playwright on an iPhone 13 screen: thumbtack.com/how-it-works, /il/evanston/, /il/evanston/movers and /il/evanston/home-staging. No form touched.

## The idea
1. The first step asks nothing personal: a zip code and two or three tap answers about the job (home furnished or vacant, square footage, reason), then a list of matched pros at once.
2. The page says what happens next in three words (Search, Chat, Hire) and removes the two fears of a stranger: cost ("You'll know how much your project costs even before booking") and price of the service itself ("Free to use").
3. Every service page carries "Related cost information" links and "In other nearby areas" links (Skokie, Glenview, Northbrook, Highland Park), so a visitor who is not ready still has a next page.

## Us today
- The six-question assessment ("Which care fits? 6 questions") collects nothing and is in every page's header: the same tap-first step (live pages read 4 Dec).
- The senior care cost calculator is live (Illinois medians for assisted living, nursing home, home care and adult day). /assisted-living-evanston/ links the assisted living cost guide; the independent-living and life plan pages do not link the calculator (curl of the live pages and of main's _dist, 4 Dec).
- Search Console, Make read of 2 Dec: the only query naming a North Shore place is 'assisted living cost evanston il' (14 impressions, position 74), so nearby-town pages have no demand evidence yet.

## The gap
None that fits. The tap-first step and the cost-first answer already exist. The calculator's settings do not include independent living or a life plan fee, so linking it from those buyer pages would send the buyer to a number that is not theirs. Nearby-town pages would be keyword variants without demand evidence (DEMAND.md gate).

## One test
None.

## Needs Joseph
Nothing.

## Not applied, and why
- No link from the buyer pages to the calculator: it does not price their decision; both pages also have a change pending in package #168 (#175, #180) and 4 Dec already holds six live-page pull requests (limit three a day).
- No town pages: no Search Console or family evidence for them.
- Matching a family to providers ranks providers: excluded by the rules.

Verdict: drop. The mechanism is already on the site.
