# S07: the first screen in five seconds (StoryBrand)

Worked 1 Dec 2026 by the ESCG worker (cse_014eaiScovS4XD9jwFboYvDL). Verdict: **watch**.

## Source
- storybrand.com (read 1 Dec 2026): the company's own page describes its process (clarify the message, fix the marketing, grow) and its Messaging Canvas; it does not set out the seven parts or the grunt test.
- Published explanations of Donald Miller's grunt test found through search on 1 Dec 2026 (Inc., impactplus, Elementor and others): within a few seconds a stranger should be able to say what is offered, how it helps them, and what the next step is. The seven-part script (a character with a problem meets a guide who gives a plan and calls them to act, which avoids failure and ends in success) is the book's framework as these accounts summarize it; no primary text was readable.

## The idea
The visitor is the hero of the story, not the business. The site's job is to be the guide: show it understands the problem, hand over a simple plan, and make one next step obvious. If a stranger cannot tell in five seconds what this is, how it helps and what to do, they leave.

## The script for this guide
1. Hero: an adult child near Evanston worried about a parent.
2. Problem: does Mom need help, which kind, what does it cost, who pays? Inside: fear of choosing wrong, guilt; outside: Medicare doesn't pay the way they assumed.
3. Guide: an independent, sourced guide that knows the Illinois rules and says plainly who writes it.
4. Plan: answer six questions, see which care fits and what it costs, compare places with the checklist.
5. Call to act: "Start the 6 questions" (direct); "Ask about a tour" (only if they want).
6. Failure: a rushed decision after a hospital discharge, surprise costs.
7. Success: a decision made in time, with the right level of care and no surprise bill.

## Us today (live first screens on an emulated iPhone 13, 664 px tall, 1 Dec 2026; beacons blocked)
| Page | What is it? | How does it help? | Next step on the first screen? |
|---|---|---|---|
| Home | yes: "Evanston Senior Care Guide"; h1 "Not sure what kind of help you or someone you love needs?" | yes: "Answer 6 quick questions. Get a clear starting point. Free. Private." | yes: "Start the 6 questions", plus shortcuts (costs, how people pay, ask about a tour) |
| /guides/does-medicare-pay-for-senior-care/ (most impressions, Facebook post 30 Nov) | partly: the question as h1 and a short answer; the site's name and Evanston do not appear in text, only the logo | yes: the short answer starts on the first screen | no: only the header's generic "Start" button |
| /guides/noticed-changes-in-parent-holiday-visit/ | partly (same template) | yes (short answer) | no (same) |
| /assisted-living-evanston/ | yes (h1 names Evanston) | yes ("You do not have to choose a community today") | not on the first screen; the tour link follows just below |

The home page passes. Guide pages pass two of three: the next step is a header button labelled only "Start", which does not say what starts.

## The gap
On guide pages, the one next step is unnamed. The script asks for the plan's first step to be named where the reader is: "Which care fits? 6 questions" in place of a bare "Start".

## One test (not started)
Rename the header button on guide pages to say what it starts (for example "Which care fits? 6 questions"). Metric: assessment starts per genuine guide-page arrival (the beacon assessment-started with its s= tag). Kill: 30 days after it goes live, or at 60 guide arrivals with no change.
Why it waits: the header is part of the site-wide navigation (nav.js), which the worker never edits on drafts; on main it would be a conversion change, which waits until 30 genuine visitors have reached the step (procedure Handoffs). PJ05 counts arrivals by landing page from 5 Dec.

## Needs Joseph
Nothing.

## Not applied, and why
Urgency or failure language that frightens families (rule: no pressure); a tour button above the answer (the tour stays optional and after the help).

## Reopens when
PJ05 shows 30 genuine arrivals on guide pages (then the test goes into the conversion lane as one review pull request).
