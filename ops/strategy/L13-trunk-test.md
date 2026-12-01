# L13. Krug's first question on our landing pages: whose site is this? (1 Dec 2026)

## Source
Read 1 Dec 2026: Steve Krug, "Usability test script - Web sites" (sensible.com/downloads/test-script-web.pdf, reprinted from Rocket Surgery Made Easy, 2010), section "The home page tour"; the list of his free downloads (sensible.com). The trunk test itself is in Don't Make Me Think, which is not free; not read. What was applied is the script's own home page tour question.

## The idea
Before any task, the tester asks a newcomer to look at the first screen and say "whose site you think it is, what you can do here, and what it's for", without clicking. A page that fails this loses people before they read.

## Us today
Walked 1 Dec 2026 on the live site at iPhone 13 size (Playwright, /api blocked): the home page and /assisted-living-evanston/ name the site in their first screen ("Evanston Senior Care Guide"). The guide pages do not: under 480px styles.css hides the wordmark to stop sideways scrolling, and the guide eyebrow says only "Care Guides". On all 60 guides the first phone screen showed a logo icon, "Care Guides", the title and the byline, and no site name. 12 of 13 waiting post texts land on guides (I03).

## The gap
A clear fault on pages visitors reach: the first of Krug's questions cannot be answered on a phone.

## Applied today (BUILD WHAT YOU FIND)
PR #138 (claude/guide-site-name-20261201, 08218c1 from main): the guide eyebrow reads "Evanston Senior Care Guide · Care Guides" (site name links home). All suites pass; 320px and 390px show no sideways scroll. Before-number: 0 of 60 guides named the site on the first phone screen. Metric after merge: share of guide arrivals from posts that go on to a second page (request log), against the 1 Dec baseline in cloud.json.

## Needs Joseph
Nothing (his merge of the package).

## Not applied, and why
Putting the wordmark back in the phone nav: it was removed to stop the page scrolling sideways at 375px.

Verdict: act.
