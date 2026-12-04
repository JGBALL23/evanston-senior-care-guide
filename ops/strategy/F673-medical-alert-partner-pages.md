# F673: a medical alert provider's pages for professional partners and family caregivers (Lifeline)

ESCG worker, 4 Dec 2026. Plan: today's bottleneck is reach (S11; no tour request yet; about 25 referrer emails, no human reply). This block asks who a national company reaches families through, and whether ESCG's referrer list misses one of those routes.

## Source

Read 4 Dec 2026 with WebFetch (Lifeline's own public pages):
- lifeline.com/business/ ("Partner with Lifeline"): the partner hub.
- lifeline.com/business/customers/referrers/ (page for healthcare professionals who refer).
- lifeline.com/business/refer/ (the private pay referral page and partner sign-up).
- lifeline.com/business/customers/partners/ (Healthcare Partners).
- lifeline.com/buyers-guide/caregivers-guide/ (the family caregiver's guide).
- lifeline.com/sitemap/ (to find the pages above).
- Not readable: lifeline.com/campaign/senior-living/ (the fetch returned an empty page).

To test the finding against Evanston, also read 4 Dec 2026: the Illinois Department on Aging's Community Care Program page (ilaging.illinois.gov/programs/ccp.html) and its maps page, the state's CCU map PDFs (ccu-map.pdf rev. 8/2024; psa-12-and-psa-13-map.pdf rev. 12/2023, text extracted locally), North Shore Senior Center's Support & Resources page (nssc.org/programs/support-and-resources/) and its Adult Protective Services page, and Catholic Charities' care coordination page. Search results were used only to find pages.

## The idea

- Lifeline does not sell to the professional; it sorts partners into four kinds, each with its own page: healthcare partners (hospitals, care providers), referrers (nurses, case managers), senior living communities, and government and payer agencies. Each kind meets the older person at a different moment.
- The referrer page argues one thing: a referral made directly by the professional, at the moment of need, is far more likely to be acted on than general advice. Its referral page is three steps for the professional, and an intake specialist then contacts the senior.
- A referrer who signs up gets a free welcome kit of things to hand over (product information, coupons for seniors). The professional is given something for the family, not a pitch for themselves.
- The family caregiver's guide names no professional at all: families are reached by the company directly, professionals by separate pages.
- The government and payer channel is real at the local level: Illinois's Community Care Program, coordinated by local Care Coordination Units (CCUs), itself lists emergency home response among the in-home services it can provide (NSSC's own page says so).

## Us today

- About 25 referrer emails, 0 human replies, 2 automatic replies (ops/strategy/inspect-log.md, 4 Dec; ops/state.json outreach; ops/cloud.json scoreboard.totals note says the early sends were not a fair test, ops/research/outreach-email-audit-2026-12-01.md).
- 5 Google search clicks in 28 days (the supervising brief of 4 Dec; the last stored read is ops/cloud.json scoreboard.search_console, 8 clicks for 2 to 29 Nov).
- Our referrer kinds: hospitals (phone only), home health, hospice, care managers, elder law, move managers, home care, memory programs, congregations, municipal offices and townships (ops/research/high-intent-referrers-2026-12-03.md; ops/growth.json orgs, 17 rows; ops/research/pj08-north-shore-pool-2026-12-04b.md). Care managers, elder law and home care are each at their limit of three offers without a reply; municipal offices are closed at about eight.
- Already like Lifeline: tools sorted by the family's situation for professionals (ops/proposals/for-professionals-by-situation.md, F357), and a free printable to hand over (who-to-call sheet; planner still 404 on 4 Dec).
- Missing: Lifeline's fourth kind. No referrer list holds the state-funded care coordinators. F609 (Catholic Charities care coordination) is watch because its only route was a phone. pj08-north-shore-pool-2026-12-04b.md says the next offers should go to "a new class with evidence of decision-stage reach".

## The gap

The public care coordinators are the closest thing to Lifeline's government channel, and they meet families at the exact decision ESCG is about. NSSC's own Support & Resources page (read 4 Dec) says its care coordinators run the Community Care Program and the Choices for Care program, which screens people considering nursing facility admission and tells them their long-term care options, most often in hospitals before discharge. The same page publishes a role address for its intake team, which our 18 Nov email (to the general address, with a broken link) never reached. That is the published email route F609 was waiting for. Our live guide /guides/home-care-or-assisted-living-illinois/ (200 on 4 Dec) already explains the Community Care Program's eligibility, which is the question these coordinators answer.

## One test

Address the one allowed NSSC follow-up (em-1130x, on hold) to the intake team's published role address, offering the home care or assisted living guide with its own tag, instead of the holiday-visit guide to the general address. Metric: a human reply from NSSC, or 1 or more genuine visitors on the new tag, within 14 days of sending. Kill date: 31 Dec 2026 (PJ08's kill rule). If it fails, the CCU class closes for the season with F609.

## Needs Joseph

Nothing now. (Catholic Charities and any other CCU without an email remain phone-only and wait for a reply in this class, as F609 says.)

## Not applied, and why

- The new class list is applied: ops/research/care-coordination-units-2026-12-04.md.
- The NSSC re-route needs a change to an existing file (ops/proposals/followup-north-shore-senior-center.md and its growth.json item), which this block may not edit. The text is given to the supervising session as a proposed replacement.
- Which CCU serves Evanston Township itself is not confirmed: the state map is colour-coded and its text does not say, and the state's Service Locator is a search form, which this block did not submit. NSSC's page lists the programs but not the townships for them.
- A referral form that passes a family's details to us, an intake call, coupons or a welcome kit: we never hold family data or contact a family, and we have nothing to sell. Not applied.
- Revenue-sharing partner models on the healthcare partners page: about money; out of scope for this public repository.
- Lifeline's fall statistics as a hook: fear framing, not applied.

Verdict: act (new referrer class list written; the NSSC re-route text is proposed).
