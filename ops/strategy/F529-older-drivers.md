# F529: older drivers, the moment a family takes the keys

3 Dec 2026 (session cse_014eaiSbp7ok2f66vpxhXNvZ). Plan: the bottleneck is reach (S11). Giving up driving is a common trigger for a change in care. This block asks whether the site meets that moment, and what a family needs next.

## Read (3 Dec 2026)
- Main at 8bf3790 (package #159, merged 3 Dec): the live guide illinois-parent-unsafe-driving-family-report ("Worried About a Parent's Driving? Illinois Rules Since July 2026"). It cites the Illinois Vehicle Code sections on licence expiry and medical reporting, the Request for Driver Review and the re-testing rules. The live page answers 200 (curl).
- The same build file: the guide has no mention of rides, transport, taxis, Pace or township transport. It links only the guardianship guide and the who-to-call sheet.
- The live guide independent-living-evanston holds a sourced item, "Getting around without the car". It covers NITA reduced fare and Ride Free, and Access Evanston's $5 taxi coupons or the City-matched transportation card. Its sources were read on 6 Nov and audited on 26 Nov 2026.
- Search Console, Make's read of 2 Dec (period 2 to 29 Nov): no query about driving or rides. The driving guide went live after that period.

## Us today / gap
The question this block asked was "My parent should stop driving: what now?". Half of it is answered: the state's review rules went live today. The other half is not. The page never tells the family how the parent gets around afterwards, even though the site already holds that answer, with sources, on another page.

## Applied
Queued ACQ-527, a one-line link fix from the driving guide to "Getting around without the car". It is a review PR against main after the guide's 28-day window (from 31 Dec 2026), the same rule ACQ-411 follows. It is not built today because the guide went live today, so its links are inside the 28-day rule.

Verdict: act (+1 task).
