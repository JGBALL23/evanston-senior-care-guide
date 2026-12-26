# Audit of the figures that decisions rest on (26 Dec 2026)

Written by the audit session on the owner's instruction of 26 Dec 2026, 11:20 Chicago (owner_decisions 2026-12-26T17:20Z): "Reconcile the reports against their underlying records. Add automated checks that detect missing fields, contradictory totals and false zeros. Missing data must never silently become zero. Reevaluate any previous strategic decisions affected by incorrect measurements. Distinguish recurring link activity from confirmed distribution and genuine family visits."

The worker took the two tasks of the first pass within the hour (ACQ-1837, ACQ-1838). This note holds the whole audit: its work, the worker's, and one correction to the worker's.

## What was reconciled against the source itself

| Figure | Source read on 26 Dec | Result |
|---|---|---|
| Visits | The host's totals, hour by hour, browser loads of the stylesheet, 25 Dec 18:00Z to 26 Dec 18:00Z | 30 loads. Hour by hour the same as the worker's own read of 16:52Z (26), plus 4 in the hour since. Loads of nav.js in the same day: 28. The estimate counts what it says it counts |
| Search | Search Console's own report, the domain property, read in Chrome at 17:45Z | 25 Nov to 22 Dec: 39 clicks, 5.97K showings, place 30.6: the scoreboard's figures. 133 pages whose clicks add to 39. 700 named searches |
| Sends | The record of actions against both mailboxes, for one day (23 Dec) | 68 sends and replies of ours on record; 67 threads with a sent message that day (a thread can hold two) |
| Tags | The 34 daily notes, every tag read in its own sentence; the per-tag block traced through the branch history | 41 tags with a landing; the per-tag block read 4 for fb-lkf-1129 on 3 Dec and 0 from 5 Dec |

Not reconciled, and why: the host's logs older than 24 hours are gone for good; the mailboxes were counted for one day only; who made a visit is never read (the privacy rule, rightly).

## What the records say

| Figure | What a report said | What the record says | Verdict |
|---|---|---|---|
| Searches of a family choosing a place near Evanston | 14 searches, 271 showings, no click, place 76.5 | 34 searches, 376 showings, no click, place 75.0 (27 Nov to 24 Dec: 421 showings). The list on file was the first 40 searches of another period; the source holds 700 | Understated. The conclusion is stronger: more families searching, none arriving |
| Search clicks by page | "33 of 39 on statewide guides" (the audit, 25 Dec) | 39 clicks on 27 pages: 29 on statewide and national guides, 2 on the guides index, 2 on pages about Evanston, 6 on the homepage. /assisted-living-evanston/: 347 showings, place 73, no click | The 33 was 29. Readers, not choosers: stands |
| Search clicks by week | 16 against 9 (16 to 22 Dec against 9 to 15 Dec) | Adds up, day by day. Newer: 15 (18 to 24 Dec) against 12 (11 to 17 Dec); showings 2.11K against 1.19K; place 22.3 against 33.9 | Stands. The one series counted the same way throughout |
| Visits, 28 days | "92", "109", "about three visitors a day" | Counted three ways: distinct visitors to 15 Dec; visits from totals from 16 Dec, with 5 of 8 days never read; browser loads of the stylesheet from 24 Dec. Since 16 Dec the count includes our own browser checks and the owner's visits: 13 of the 30 loads in the last day fell in the three hours when a package went live and was checked (the worker's assumption 24, confirmed hour by hour) | Not one series. No average and no trend. "Three a day" was the audit's own sentence and is withdrawn |
| Assessment starts, 28 days | 5 | 3 on 8 Dec; 1 on 16 Dec that repeats the pattern of an automated client left out by hand on 15 Dec; 1 on 28 Nov, now outside the window | 3 certain, up to 4 |
| Tour-form views, 28 days | 6 | 3 on 8 Dec; 2 on 16 Dec, same doubt; 1 on 28 Nov ("possibly the owner checking the release"), now outside the window | 3 certain, up to 5 |
| Inquiries | 0 | Tour requests read on every day: 0. Family questions by email: an empty list that was read | Stands |
| Emails sent | 592 and 593; ACQ-1837 settled on 593 | 592. The 593rd, P-G4, is a step whose own note says "no drafts, nothing sent" and has no send time | 592. P-G4 is now skipped; the count is completed emails that carry a send time |
| Answers | 56, 61, 53, "52 relationships" | 61 messages from people, on 58 different emails of ours, from 52 offices as the funnel report matches them, 42 mail domains, 37 not closed, 26 that keep something for families, 2 that list the guide | Each true of something different. org_replies now follows the record (ACQ-1837) |
| Visits by organisation | 0 for every one (24 Dec) | Landings on the tags of 5 organisations | Was wrong; fixed |
| A tag's visits "by tag" | metrics.per_tag | What the last pass wrote. Posts of 22 to 26 Nov never had a figure there; from 5 Dec every earlier figure read 0 | Not a record. See the tag record |

## Three kinds, kept apart

| Kind | What it is | What it proves | Today |
|---|---|---|---|
| Link activity | A landing on the tag of an email | Someone opened our link. It may be the office that got the email | 5 organisations; 1 in two weeks |
| Confirmed distribution | Our link read on their own page or record, or their written word that they hand a sheet out | The organisation placed it | 2 (a State representative's page, the 2-1-1 record). 14 more organisations have a family link (fd-) in an offer prepared for them: an offer, not a placement |
| Family visits | A landing on the tag of a listed link, a sheet, a desk card or a family link | A reader of that thing followed it | CORRECTED the same day, 19:00Z: none on record. The 2-1-1 record's two landings (8 and 9 Dec, one of them on to the tour questions) came before the record was public on 11 Dec: the directory building it, or our own review of it. First written here as "1 tag". The who-to-call sheet's tag is in doubt: on 15 Dec its address was fetched by an automated client, and from 16 Dec a machine cannot be told from a reader |

Apart from all three: 17 posts of ours in public groups have a landing on record. That is reach we made ourselves, not distribution by someone else.

The first milestone, five active distributors, counts confirmed distribution whose family-facing link brought visits in two or more weeks. Today: 0.

## Decisions re-read

| Decision or belief | Rested on | Verdict |
|---|---|---|
| Assumption 12 (12 Dec): the checklist posts brought no visitors | metrics.per_tag reading 0 | REVERSED (ACQ-1838). fb-rp-1122 brought 7 on 23 Nov, fb-lkf-1129 4 on 29 Nov. One of the latter opened the tour checklist: the only tour-path step a post's tag has on record |
| "The assessment question is the best-measured hook" (F606, F679, two post items) | per_tag, which missed November | NOT ESTABLISHED. 7 (two possibly the poster's own check) against 7 and 4 |
| Ranking hooks by visitors, 22 Nov to about 17 Dec | Beacon counts | CANNOT BE DONE on those weeks: a reader of a guide page fired no beacon and was "not counted", so posts that linked to guides read 0 beside posts that linked to the home page |
| Rogers Park kept off the plan (12 Dec) | The same 0 | REVERSED in its evidence; already undone in practice (template A post of 23 Dec, pending the admins) |
| Numbered against prose posts | per_tag at +48 h and +7 days | UNPROVEN (ACQ-1838): the days were never read |
| A post's or an email's result "by tag" | per_tag | 26 planned items now name the tag record. The rule of 17 Dec stands: count Facebook-referred visits to the posted page as well, because phone apps drop the tag (on 26 Dec, 2 of the 4 arrivals seen from that day's post came without it) |
| Experiment stop rules that include "no tagged visitor" (X08 and others) | per_tag | X08 STANDS, not stopped: em-1129a has a landing on 18 Dec. No stop was found that rested on a false zero (the register of experiments and the ledger were read) |
| "None of 26 potential distributors has a tagged visit" | The broken report | REVERSED on 26 Dec: 5 have link activity. None has a confirmed family visit |
| The constraint (25 Dec): choosing families do not reach the site | Search Console | STANDS, stronger: 376 showings, no click, place 75 |
| Verification-led outreach (24 Dec) | Answers per 100 emails, from the record of actions | STANDS: it never rested on visits |
| Reviews at 25, 50 and 100 genuine tour-form views | The tour-form count | The count is 3 certain, not 6. Say "up to" until our own checks are marked |

## What now stops a missing figure from printing as zero

- `ops/operator/tagrecord.py`: the one definition of a tag, of a landing and of "28 days", imported by every report. A tag's kind comes from the record that gave it out, so a new kind of tag cannot be invisible. `--fold` copies landings into `ops/tag_ledger.json`, which keeps every day after the scoreboard's 35 rows roll off. A day's value is a count or null; null is a landing whose count is not on record, never 0.
- `ops/operator/metrics_check.py`, with a self-test: missing fields, unread days, totals that contradict each other inside a row or between a counter and the record, one sum over several ways of counting, search lists of another period than their total, sends without a send time, tags no record gave out, a ledger that is behind, family links the record cannot see. ERROR: do not decide on the figure. WARN: put right now. NOTE: a limit that stays.
- It runs with every scorecard. `scorecard.py` and `verify_funnel.py` print "unread" where a source was not read and say how many days a sum covers.

## Left, and whose

Task `measurement-left-after-audit-20261226`: our own checks carry `?s=test-do-not-count`, the marker the site already knows; the monitor writes `own_checks` and `tags_active` into each daily row and folds the ledger at day close; the post tagged tue-gvnb-1222 is recorded; the next Search Console read enters total and lists from one sitting.
