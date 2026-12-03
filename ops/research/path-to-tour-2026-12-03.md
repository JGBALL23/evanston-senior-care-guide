# Path to the tour request on a phone (3 Dec 2026)

ESCG worker, task ACQ-445 (session cse_014eaiSd49BhSq5BA8C72iLR). Live site, Playwright with the iPhone 13 profile (390x664 viewport), each page loaded with ?ref=walk-1203 (own visits; excluded from counts).

## Pages
The five with the most arrivals: the home page and /assisted-living-evanston/ (Facebook and direct landings), and the three guides with the most Search Console impressions or post links: does-medicare-pay-for-senior-care, assisted-living-cost-illinois, va-caregiver-support-program.

## Before (main 700bc22)
| Page | Length (screens) | First screen | Next step on first screen | Taps to the tour form | Taps to the 6 questions |
|---|---|---|---|---|---|
| / | 14.2 | "Not sure what kind of help you or someone you love needs?", 6 quick questions, quick links incl. "Ask about a tour" | yes: the assessment, and "Ask about a tour" in the quick links | 1 (quick link) | 1 |
| /assisted-living-evanston/ | 12.5 | title, START HERE paragraph | no; "Ask about a Westminster Place tour" at screen 2.0 | 1 after scrolling one screen | 1 after scrolling to screen 7.1, or the menu |
| does-medicare-pay-for-senior-care | 34.8 | eyebrow, title, byline, short answer | no; "Which care fits? 6 questions" at screen 2.7 (ACQ-333, 1 Dec) | 1 after scrolling 25 screens (tour link at 26.3) | 1 after one scroll |
| assisted-living-cost-illinois | 15.0 | eyebrow, title, byline, short answer | no; assessment card at 3.9 | 1 after scrolling to 5.5 | 1 at 3.9 |
| va-caregiver-support-program | 17.4 | eyebrow, title, byline, short answer | no; assessment card at 3.8 | none in the page body (menu only) | 1 at 3.8 |

On every guide the first phone screen is the eyebrow, title, byline and the start of the short answer: nothing to do next. The menu's "6 questions" and "Start assessment" are one tap away only after opening the menu.

## Beacon check (end to end, live)
- Home with ?ref=walk-1203: /t/landed.txt?s=walk-1203 answered 200. Tapping the first assessment answer fired /t/audience-self.txt (200). The home page's beacons work.
- Guides and /assisted-living-evanston/: no beacon fires on arrival (by design, nav.js; cloud.json guide_landing_read). A guide visitor is counted only from Netlify's request log, and counts as an assessment start or tour-form view only after going to the home page.
- So both are true: the scoreboard undercounts guide arrivals (no landing beacon there, which the privacy notice reflects), and the next step really is not visible where most search visitors land. Tour-form views of 0 fit a path where the form sits 13 screens down the home page and 5 to 26 screens down the guides, or nowhere in the body.

## Change (review PR #155, claude/guide-next-step-20261203)
The line already live on the Medicare and holiday guides since 1 Dec ("Not sure which kind of care fits? Which care fits? 6 questions, about two minutes, no email.", with a ref tag) now also appears straight after the short answer on seven guides: assisted-living-cost-illinois (g-cost), va-caregiver-support-program (g-va), illinois-benefit-access-program (g-bap), illinois-nursing-home-preadmission-screening (g-pas), illinois-medicaid-estate-recovery (g-estate), medicare-home-health-care (g-homehealth), illinois-advance-directive-power-of-attorney (g-poa). Tour form, fields, consent and privacy text untouched; nothing collected.

## After (local build of the branch, same phone profile)
The line lands at screen 2.4 to 2.9 on all seven: the first thing after the short answer. It is not on the first screen. Putting it above the answer would push the answer a searcher came for off the first screen; the answer-first order is the rule the guides follow (note F98, inverted pyramid). The Medicare guide's own line (2.7) is inside the 28-day window and was not moved.

## Measure
Per tag, 28 days after the merge: landed?s=g-* and assessment starts with s=g-* (both beacons carry the tag), against 0 before.

## Not changed, and why
- /assisted-living-evanston/: its tour link is at screen 2.0 already and the page changed on 1-2 Dec (28-day rule).
- A tour link inside guides that have none: the tour step is reached through the assessment result; adding a Westminster Place tour link to benefits guides changes how Westminster Place is presented on them, which is the owner's call (not proposed).
