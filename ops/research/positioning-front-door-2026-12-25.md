# Positioning: is it obvious that a family can find a place here? (25 Dec 2026)

Written by the audit session on the owner's request of 25 Dec 2026 (owner_decisions 2026-12-25T22:22Z).
Figures are measurements. Proposals are marked as proposals. Nothing here is a rule.

## What was asked

Whether the site reads as an encyclopedia: a visitor reads an answer and leaves without learning that the site can help with the next step.

## What the records show

| Measure | Value | Source |
|---|---|---|
| Search clicks, 28 days to 22 Dec | 39 | Search Console |
| of them on statewide rule and benefit guides | 33 | Search Console, by page |
| of them on the homepage | 6 | Search Console, by page |
| Searches of a family choosing a place near Evanston | 14 queries, 271 showings, 0 clicks, about place 76 | scorecard, 25 Dec |
| Assessment starts, 28 days | 5 | scorecard, 25 Dec |
| Tour-form views | 6 | scorecard, 25 Dec |
| Inquiries | 0 | scorecard, 25 Dec |
| Page loads on 25 Dec, hundred most-loaded addresses | 224: homepage 17%, statewide and national guides 56%, local who-to-call and town pages 20%, local decision pages 7% | Netlify, last 24 hours |

## The finding

His concern holds, and it goes below the wording.

1. Presentation. The homepage's headline and its one button offer a quiz. On a phone, a guide's first screen holds a title and a short answer and nothing about choosing a place.
2. The offer. The live site gives a family ready to choose six questions and one community. One guide of 152 lists places (the four licensed assisted living establishments). The pages that would let a family compare places are the drafts of line D.
3. Who arrives. The visitors are readers of statewide rules. The searches of a family choosing a place near Evanston do not reach the site at all.

Clearer wording alone cannot change 2 and 3. All three change together or the wording promises something the pages do not hold.

## What the large referral sites do (read 25 Dec 2026)

A Place for Mom, Caring.com, CareScout (which now carries Seniorly) and seniorliving.org, on their Evanston pages and homepages.

- They lead with "find", name the town, and put a sorting choice first.
- Their town pages are titled as people search ("10 best", "20 best") and name places, counts and a monthly cost.
- They offer a person and a tour early, and take a phone number to do it.
- Their Evanston lists are padded with places elsewhere: 36 to 544 "near Evanston", against 4 licensed assisted living establishments with an Evanston address on the State's list. Their monthly costs disagree, from $3,930 to $6,704.

Taken: the outcome in the headline; a kind-of-care choice as the first tap; a town page that names places and real counts. Left: "best" lists, padded lists, a quiz that ends in a phone number, selling a family's contact details.

## What is prepared

- **#546, draft, owner's review.** Homepage headline and first choice; `/senior-living-evanston/` with the sixteen communities of `ops/research/evanston-community-register.json`; Communities first in the navigation; one line on every guide; a link to the level's communities on the assessment result. Held for his yes by name. Out of every package.
- **#548, for the package.** One line under the navigation of every guide linking the live local assisted living page. Names no community. Counts nothing.

## How the effect is read (from records that already exist)

Baseline: the table above.

Each week, in the scorecard's own lines:

1. The 14 choosing searches: showings, clicks and place. This moves first and is the earliest honest signal.
2. Loads of the local page (after #548) and of the communities page (after #546, if approved), from the daily totals.
3. Assessment starts, tour-form views, inquiries.

Not readable today: whether a visitor goes on from the communities page to a community's own site. The design of 19 Dec (`measurement-community-interest-design-2026-12-19.md`) counts it in totals and needs one new line in the privacy notice, which is the owner's.

Proposal, not a rule: with about three genuine visitors a day, no wording test reaches a verdict in weeks. If #546 is live for eight weeks and the choosing searches have not moved, positioning was not the limit and reach is.

## Limits

- Nothing from this work is live on 25 Dec.
- The communities' facts were read on 19 and 20 Dec and need reading again on the day of publication.
- The independent living and affordable apartment lists have no single public source and may not be complete; the page says so.
- The browser tests were not run on either branch.

## 25 December 2026, evening: his answer

He approved the direction and four of the five parts; the page that names communities is held until he has checked his employer's outside-activity rules (owner_decisions 2026-12-26T03:22Z).

- **#554** carries what he approved. The Evanston page is in its held state: by kind of care, the public list, the count on it and this guide's own page. It names no community.
- **#546** is #554 plus the named state. Draft, out of every package.
- **#548** is contained in #554.
- The "eight weeks" above is withdrawn: he asked for a weekly review that tells a traffic problem from a conversion problem. `ops/operator/scorecard.py` prints his three questions and that reading.
- Read again on 25 December: Medicare's data for the eight nursing homes. All match the register.
- `browser-test.mjs` fails in the same two places on the unchanged live build (it predates the step that asks who the questions are for). It needs repair before it can gate anything.
