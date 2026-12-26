# After the audit: what was changed on the corrected evidence (26 Dec 2026, afternoon)

The owner, 26 Dec 12:17 Chicago (owner_decisions 2026-12-26T18:17Z): "Now capitalize on every opportunity uncovered by this audit. Revisit previously underestimated channels, particularly Facebook tour checklists and memory care searches. Investigate and implement improvements based on the corrected evidence. Finish resolving the remaining measurement issues."

The audit itself: ops/research/metrics-audit-2026-12-26.md.

## Facebook, by kind of post

Every post on record (ops/state.json posts) beside the visits the tag record holds for it. Small numbers from groups of different size: a ranking of kinds, not of single posts.

| Kind of post | Visits per post | Tour-path steps |
|---|---|---|
| Tour checklist | 7 (Rogers Park), 4 (Lake Forest), 2 (North Shore, the operator's record of 15 Nov; one possibly the owner's own visit), 1 (Glenview, declined) | Checklist opens: 2 on 15 Nov by the operator's record, 1 on 29 Nov. Tour-question views on both checklist days |
| The six questions | 7, 5, 4, 3, 3 | No assessment start |
| A link to a guide | 1 to 3; 4 or more for the family-meeting post of 26 Dec | None |
| A question with no link | not measurable by visits | |

The plan for 27 Dec to 8 Jan, the busy fortnight, held five guide links and no checklist until 19 Jan, because assumption 12 had read the checklist posts as 0. Changed in ops/operator/NEXT.md section 1, inside the owner's limits (one post a day, one per group in seven days, seven in seven days):

- Sun 27 Dec, Lake Forest: the tour checklist before the family flies home, in place of the pets post.
- Tue 29 Dec, Winnetka: memory care and the state's record, moved up from 25 Jan, in place of one of four after-the-visit posts.
- Sat 2 Jan, North Shore: ask two residents (the checklist PDF), moved up from 19 Jan.

Each text is an already-checked text with the group's name, the group's tag and the link's tag changed; each passes disclosure_check.py. Posting is the operator's.

## Memory care searches

Search Console, 25 Nov to 22 Dec: 11 searches for memory and dementia care in Evanston, 150 showings, place 81, no click. Every one of those showings went to the older page /assisted-living-evanston/, which did not link the memory care page (the worker's finding, PR #564, which adds the links). /guides/memory-care-evanston/ is four days old (22 Dec), has the search's words in its title and stood at place 10 on its one showing. So the page exists; what was missing is the path to it.

Queued: a one-page memory care tour checklist, a line in the home page's tour section to the Evanston page, checklist posts for January (task tour-checklists-and-memory-care-20261226).

## Measurement, finished or handed on

| Issue | State |
|---|---|
| Make's weekly Search Console read stopped at searches beginning with "n" (proposal of 17 Dec, never decided): the request asked for 500 rows and the source sorts by clicks, then by name | FIXED 26 Dec 18:36Z: the request asks for 5,000 (scenario 7147062, module 22, one number). The start message stays far under its limit of 65,536 characters. Check at the next read (about 30 Dec): searches from o to z present. Undo: 500 |
| The scoreboard's list of searches was the first 40 of another period | FIXED: the audit's read of all 700; the scorecard prints "at least" for any list that does not say how much its source held |
| A tag no record gave out (tue-gvnb-1222) | FIXED: it is in the operator's posts record (declined, 22 Dec); the tag record now reads that record |
| A tag's history left the record after 35 days | FIXED: ops/tag_ledger.json |
| Tags and our own checks written as prose | TOOL: tagrecord.py --row writes them as figures; a method line asks each monitoring pass to use it (the worker's pass of 20:28Z is the first) |
| Our own checks counted as visits | PART: the marker is ?ref=test-do-not-count (the site already marks its beacons from it). It needs each session to use it; 24 and 25 Dec are marked as days that cannot be separated |
| New evidence, old decisions | BUILT: ops/decisions_evidence.json and EVIDENCE WATCH in every scorecard |
| "2 placements" rested on a read of 14 Dec | READ AGAIN 26 Dec 18:47Z: both pages still carry the link (the State representative's older-adults page; the 2-1-1 record, with its tagged link). ops/research/read_placements.py reads every listed page and writes the day beside it; an unread page is written as unread, never as gone. The checks ask for a new read after 14 days |
| The Search Console read rides in every timer start, and a start takes 65,536 characters | MEASURED after the row limit was raised: the read of 23 Dec was 14,818 characters (23%); with every search of three or more showings it comes to about 18,000. The parser now writes the size into each gsc-*-make.md, the checks say so from 45,000 (payload-size) and name the two settings that shorten it. A row cut in transit is left out and counted in the file instead of stopping the parser |
