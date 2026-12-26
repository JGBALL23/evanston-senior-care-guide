# After the audit: what was changed on the corrected evidence (26 Dec 2026, afternoon)

The owner, 26 Dec 12:17 Chicago (owner_decisions 2026-12-26T18:17Z): "Now capitalize on every opportunity uncovered by this audit. Revisit previously underestimated channels, particularly Facebook tour checklists and memory care searches. Investigate and implement improvements based on the corrected evidence. Finish resolving the remaining measurement issues."

The audit itself: ops/research/metrics-audit-2026-12-26.md.

## Facebook, by kind of post

Every post on record (ops/state.json posts) beside the visits the tag record holds for it. Small numbers from groups of different size: a ranking of kinds, not of single posts.

| Kind of post | Visits per post | Tour-path steps |
|---|---|---|
| Tour checklist | 7 (Rogers Park), 4 (Lake Forest), 2 (North Shore, the operator's record of 15 Nov; one possibly the owner's own visit), 1 (Glenview, declined) | Checklist opens: 2 on 15 Nov by the operator's record, 1 on 29 Nov. Tour-question views on both checklist days |
| The six questions | 7, 5, 4, 3, 3 | No assessment start |
| A link to a guide | 1 to 3; 4 or more arrivals from Facebook on the page of the family-meeting post of 26 Dec, which was still with the group's admins at the last look (15:35Z): to be confirmed as members' at the operator's evening pass | None |
| A question with no link | not measurable by visits | |

The plan for 27 Dec to 8 Jan, the busy fortnight, held five guide links and no checklist until 19 Jan, because assumption 12 had read the checklist posts as 0. Changed in ops/operator/NEXT.md section 1, inside the owner's limits (one post a day, one per group in seven days, seven in seven days):

- Sun 27 Dec, Lake Forest: the tour checklist before the family flies home, in place of the pets post.
- Tue 29 Dec, Winnetka: memory care and the state's record, moved up from 25 Jan, in place of one of four after-the-visit posts.
- Sat 2 Jan, North Shore: ask two residents (the checklist PDF), moved up from 19 Jan.

Each text is an already-checked text with the group's name, the group's tag and the link's tag changed; each passes disclosure_check.py. Posting is the operator's.

## Memory care searches

Search Console, 25 Nov to 22 Dec: 11 searches for memory and dementia care in Evanston, 150 showings, place 81, no click. Every one of those showings went to the older page /assisted-living-evanston/, which did not link the memory care page (the worker's finding, PR #564, which adds the links). /guides/memory-care-evanston/ is four days old (22 Dec), has the search's words in its title and stood at place 10 on its one showing. So the page exists; what was missing is the path to it.

Queued: a one-page memory care tour checklist, a line in the home page's tour section to the Evanston page, checklist posts for January (task tour-checklists-and-memory-care-20261226).

### Read again at the source, 26 Dec, about 18:55Z

Both pages are in Google's index (URL inspection, 18:38Z): the memory care page, and the Evanston page, which Google fetched 19 minutes after it went live.

| What | Figure |
|---|---|
| The memory care page since it went live on 22 Dec (window 18 to 26 Dec, as far as Search Console's data ran, about 24 Dec) | 20 showings, place 44 on average, no click |
| The same searches on the older page | place 73 to 84 |
| Where the new page stands highest | "dementia care evanston il" 23, "memory care evanston" 24, "memory care facilities evanston il" 42 |
| Searches with "memory care", the same window | 62 showings; 41 of them also say facility, facilities, community or communities |
| The guide's title, first heading and description | none of those four words (the text has them 16 times) |
| "memory care near me", "memory care facilities near me" | 11 showings since 25 Nov at place 21, on /assisted-living-evanston/: the nearest any choosing search stands to the first page |

FACT: where Google shows the new page it stands 20 to 40 places above the old one. HYPOTHESIS, not shown yet: the links of #564 and the family's own words in the title carry it further. No click is to be expected before the first page. What a family typing "memory care facilities" wants is the places by name, and that is the owner's hold. Queued: the wording (task memory-care-family-words-20261226).

### Looked at and left: eight guides in the first ten places that nobody clicks

Eight statewide guides were shown 312 times at place 6 to 10 and not clicked once (unsafe driving 53, what assisted living must provide 44, supportive living 44, ombudsman 44, come and go 41, doctors 32, bed hold 28, incontinence supplies 26). Read page by page in Search Console: it names the search for 13 of the 312 showings, and most of those 13 stand at place 28 to 88. The other 299 come from searches too rare for Google to name; for the one page whose daily chart was read (unsafe driving) they came in a burst of a few days in early December. There is no search to write a title for, so no task was made of it.

## Measurement, finished or handed on

| Issue | State |
|---|---|
| Make's weekly Search Console read stopped at searches beginning with "n" (proposal of 17 Dec, never decided): the request asked for 500 rows and the source sorts by clicks, then by name | FIXED 26 Dec 18:36Z: the request asks for 5,000 (scenario 7147062, module 22, one number). The start message stays far under its limit of 65,536 characters. Check at the next read (about 30 Dec): searches from o to z present; the audit session has a check of its own set for 30 Dec 19:10Z. Undo: 500 |
| The scoreboard's list of searches was the first 40 of another period | FIXED: the audit's read of all 700; the scorecard prints "at least" for any list that does not say how much its source held |
| A tag no record gave out (tue-gvnb-1222) | FIXED: it is in the operator's posts record (declined, 22 Dec); the tag record now reads that record |
| A tag's history left the record after 35 days | FIXED: ops/tag_ledger.json |
| Tags and our own checks written as prose | TOOL: tagrecord.py --row writes them as figures; a method line asks each monitoring pass to use it (the worker's pass of 20:28Z is the first) |
| Our own checks counted as visits | PART: the marker is ?ref=test-do-not-count (the site already marks its beacons from it). It needs each session to use it; 24 and 25 Dec are marked as days that cannot be separated |
| New evidence, old decisions | BUILT: ops/decisions_evidence.json and EVIDENCE WATCH in every scorecard |
| "2 placements" rested on a read of 14 Dec | READ AGAIN 26 Dec 18:47Z: both pages still carry the link (the State representative's older-adults page; the 2-1-1 record, with its tagged link). ops/research/read_placements.py reads every listed page and writes the day beside it; an unread page is written as unread, never as gone. The checks ask for a new read after 14 days |
| Nobody could say whose the tour-path steps on file were | READ day by day (below) and BUILT for the days to come: tagrecord.py --row DAY --steps writes each step with the link it came by (the token the beacon already carries; a count per link, nothing about a visitor), and the scorecard's line B counts the steps a family's source brought. Handed to the monitoring passes in the measurement task and the method line |
| A post's record that said both pending and visible (Winnetka, 15 Dec) | NAMED by a new check (post-says-two-things) and left for the operator's next Facebook pass: only a look at the group settles it |
| The Search Console read rides in every timer start, and a start takes 65,536 characters | MEASURED after the row limit was raised: the read of 23 Dec was 14,818 characters (23%); with every search of three or more showings it comes to about 18,000. The parser now writes the size into each gsc-*-make.md, the checks say so from 45,000 (payload-size) and name the two settings that shorten it. A row cut in transit is left out and counted in the file instead of stopping the parser |

## A correction to the audit itself: no family visit is on record yet

The audit counted one family-facing link with visits: the 2-1-1 record, 8 and 9 Dec. Read against the listing's own dates, that was wrong. The form was sent on 6 Dec; the directory's coordinator wrote on 9 Dec that a preliminary record was built and asked for a review; the review was done that afternoon; the record was public from 11 Dec. Both landings came before it was public: the directory building the record, or our review of it. The worker's distributor note of the same day had said so (ops/proposals/first-five-distributors-2026-12-26.md); the audit's table had not.

| Kind | Today, corrected |
|---|---|
| Link activity | 5 organisations, 1 in two or more weeks; and the directory's own two visits while it built the record |
| Confirmed distribution | 2 placements, both read again today |
| Family visits | none on record. One sheet's tag stays in doubt. Since the 2-1-1 record went public: no landing on its link in 15 days, 5 of them days that were not read |

What changed with it:

- The reports leave out a landing from before a listing, sheet or family link was public (ops/tag_ledger.json, `public_from`), and say how many such tags there are. A family-facing tag with a landing and no such day is named by the checks (family-tag-no-date).
- No decision rested on the wrong figure: the first milestone already read 0 of 5, and the evidence watch holds no decision on it.
- It removes the one reason there was to press the two directory forms that wait on the owner (AgeOptions, findhelp): no directory listing has brought a family yet. They stay as they were. The owner's own measure for directories is a score at 30 and 90 days live (11 Dec); for 2-1-1 that is 10 Jan.

### The same reading, applied to the tour-path steps (19:02Z)

The audit said: tour-form views, 3 certain, up to 5 in the window. "Certain" meant a person and not a machine. It did not mean a family, and read day by day the record does not show one.

| Day | Step on file | Who, by the day's own note |
|---|---|---|
| 26 Nov | 1 checklist open | From Facebook: a group member |
| 28 Nov | 1 assessment, 1 tour-form view | One direct visitor, "possibly the owner checking the release" |
| 29 Nov | 1 checklist open | From the Lake Forest checklist post: landed, costs, tour questions, checklist |
| 8 Dec | 3 assessment starts, 3 tour-form views | The day after the verification emails. Of the four daytime visitors, three came on links sent to offices (an email's tag, the directory's link, and the tag of the email to the office that listed the guide on 7 Dec); one came directly, did the assessment and looked at the form. Who that one was is not on record |
| 16 Dec | 1 assessment start, 2 tour-form views | The pattern of the automated client left out by hand the day before |

FACT: 6 tour-form views are on file and none can be tied to a family. FACT: the two steps that can be tied to a family's source are the checklist opens of 26 and 29 Nov, both from Facebook posts. UNKNOWN, and it stays unknown under the visitors' privacy rule: who the direct visitor of 8 Dec was.

What follows: the owner's reviews of the tour form (at 25, 50 and 100 genuine views) are further off than "6 on file" reads, and nothing about the form should be concluded from these six. The tour checklist's place at the front of the Facebook plan rests on firmer ground than the audit gave it. No decision changes. The scorecard's answer to the owner's second question now says whose steps these are (ops/cloud.json, scoreboard.steps_read: read through 25 Dec; the monitoring passes do not keep it up, and it says so).

