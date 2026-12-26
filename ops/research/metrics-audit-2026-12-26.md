# Audit of the figures that decisions rest on (26 Dec 2026)

Written by the audit session on the owner's instruction of 26 Dec 2026, 11:20 Chicago (owner_decisions 2026-12-26T17:20Z): "Reconcile the reports against their underlying records... Missing data must never silently become zero."

## What was checked, and what could not be

Checked against each other and against the daily rows: `ops/operator/scorecard.py`, `ops/operator/verify_funnel.py`, and the scoreboard in `ops/cloud.json` (daily rows, totals, the Search Console total and its two lists, the listings).

Not reconciled, because a session cannot re-read them after the fact: the host's own logs beyond 24 hours, Search Console itself, and the mailbox. Where a figure rests only on one of those, it is as good as the day it was read.

## What the records say

| Figure | What a report said | What the record says | Verdict |
|---|---|---|---|
| Visits, 28 days | "92 qualified visits", "about three visitors a day" | Counted three ways: 43 distinct visitors on 17 of 18 days to 15 Dec; 41 visits on 3 of 8 days from 16 Dec; 25 by the stylesheet estimate on 2 days from 24 Dec. Six days never read | The sum is not one series. "Three a day" was the audit's own sentence and is withdrawn |
| "28 days" | 108 in one report, 109 in another, 92 a day earlier | Two reports use two windows | One definition needed |
| Search clicks by page | "33 of 39 on statewide guides" | 36 of 39 are on a page on file: 28 on statewide and national guides, 2 on local pages, 6 on the homepage. 3 belong to no listed page | The conclusion stands (readers, not choosers). The audit's 33 was 28 |
| Choosing searches | 14 searches, 271 showings, 0 clicks, place 76.5 | Recomputed from the list: the same | Stands. The list holds 1 of 39 clicks; it says nothing about searches the source does not name |
| Assessment starts | 5 in 28 days | 5: one on 28 Nov, three on 8 Dec, one on 16 Dec. 8 days unread | Stands as a floor |
| Tour-form views | 6 | 1 on 28 Nov ("possibly the owner checking the release"), 3 on 8 Dec, 2 on 16 Dec | At most 6, perhaps 5 |
| Inquiries | 0 | Tour requests read on every day: 0. The list of family questions by email: empty | Stands |
| Emails sent | 592 and 593 | The record of actions: 592. The scoreboard's total: 593 | Off by one; to reconcile |
| Answers from people | 61 and 56 | The record of actions: 61. The scoreboard's total: 56 | To reconcile |
| "52 relationships" | 52 organisations answered | 52 offices, 42 mail domains, 37 not closed, 26 that keep something for families, 2 that list the guide | Each is true of something different |
| Visits by organisation | 0 for every one | Landings on the tags of 5 organisations | Was wrong; fixed on 26 Dec |
| Tags the monitor reads | 29 | 18 more tags have a landing in the daily rows | A tag not read is unread, not zero |

## Three kinds, kept apart

| Kind | What it is | What it proves | Today |
|---|---|---|---|
| Link activity | A landing on the tag of an email | Someone opened our link. It may be the office that got the email | 5 organisations, 1 of them in two weeks |
| Confirmed distribution | Our link read on their own page or record, or their written word that they hand a sheet out | The organisation placed it | 2 |
| Family visits | A landing on the tag of a sheet, a desk card or a listed link | A reader of that thing followed it | 2 tags (the 2-1-1 listing, the who-to-call sheet), none in two weeks |

The first milestone, five active distributors, counts confirmed distribution whose family-facing link brought visits in two or more weeks. Today that is 0. The scorecard printed 1 for a few hours on 26 Dec; that 1 was link activity.

## What now stops a missing figure from printing as zero

- `ops/operator/metrics_check.py`, with a self-test: missing fields, unread days, totals that contradict each other inside a row or between two records, one sum over several ways of counting, a search list that is unread or partial, tags the monitor does not read, and organisations that read 0 in the current window while the rows show landings.
- It runs with every scorecard; its line is printed there. An ERROR means a figure is not to be used as printed.
- `scorecard.py` and `verify_funnel.py` print "unread" where a source was not read, and say how many days a sum covers.

## Decisions to re-read

Anything that cited `metrics.per_tag`, which holds the current window only (task in the queue): rule 12 of `ops/GROWTH-LOOP.md`, the Rogers Park note and the yield check in `ops/operator/NEXT.md`, the numbered-against-prose post test in `ops/growth.json`. Each gets STANDS, UNPROVEN or REVERSED with its evidence. Nothing is paused while they are read.

Not affected, checked: the hold on nothing-for-families businesses of 24 Dec (it rests on what they keep, not on visits); the reading that search traffic is readers, not choosers (it rests on Search Console, recomputed above); the constraint named on 25 Dec, that choosing families do not reach the site.
