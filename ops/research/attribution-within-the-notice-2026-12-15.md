# Attribution with what the privacy notice already allows (ACQ-1076, 15 Dec 2026)

ESCG worker, session cse_014eaiSasr1BtKVPWKKTXPjP. Owner, 14 Dec 2026: "Resolve attribution limitations where possible so we can understand which acquisition channels generate meaningful engagement and qualified tour inquiries." Nothing here changes what the site collects or what privacy.html says.

## 1. Inventory: which tour-path steps carry the one-word arrival note (?s=) today

Read from app.js and paying-nav.js on main and privacy.html "How visits are counted" (built page), 15 Dec 2026. The channel token is the ref or utm_source tag, else the first label of the referring host, else "direct" (app.js channel()); a tagged visitor's tag is carried onto same-site /? links.

| Step | Beacon | Note today | In metrics / scoreboard / daily report by channel? |
|---|---|---|---|
| Home landing | landed | yes | channel per day: yes (scoreboard.daily by_source); per tag: yes (metrics.per_tag genuine_visitors) |
| Start the six questions | assessment-started | yes | totals per day only; per tag in per_tag when the monitor reads it |
| Finish the questions | assessment-completed | yes | per tag only |
| Open the tour questions | viewed-tour-questions | yes | per tag only (tour_questions_views) |
| Tour checklist link (home) | checklist-click | yes | totals per day; per tag |
| Tour-form view | plan-visit-form-view, direct-inquiry-form-view | **no** | totals only: line C (ACQ-1009) |
| Form submitted / saved | plan-visit-submitted, plan-visit-saved | yes | tour_requests per day (Gmail) and per tag |
| Westminster Place click-through | westminster-website-click | yes | not shown |
| Payment navigator start / finish | pay-nav-started, pay-nav-completed | **no** | not shown: line C (#307) |
| Guide choices, results, q2/q4, costs, card view, audience | guide-choice-*, result-*, q2, q4, viewed-costs, westminster-card-view, audience-* | no, by the notice's design | not by channel; a guide visitor's tag rides on to the start and form steps |
| Printables (PDF opens) | none (a file fetch) | the ?ref on the link | metrics.pdf_opens by file; tag read by hand (pdf_tag_read) |

What the daily report and scoreboard show by channel today: visitors only. Steps are totals per day; per tag they live in metrics.per_tag, which the report does not print.

## 2. The read: ops/research/attribution_read.py (read-only, counts only)

`python3 -I ops/research/attribution_read.py --days 28 [--beacons FILE ...]` prints visitors by channel, tour-path steps, steps per tag, beacons by arrival note (from a Netlify topk file), placements and the unattributed share. Run 15 Dec 2026 for the 28 Chicago days 17 Nov to 14 Dec (rows exist from 22 Nov; 17 to 21 Nov have none; 12 Dec unread), with the 24-hour beacon file ops/research/data/beacons-2026-12-15.json:

| Measure | 28 days |
|---|---|
| Qualified visitors | 60 |
| by channel: facebook / referral / search / other | 31 / 5 / 6 / 18 |
| Unattributed ("other") share | 30% (18 of 60), plus 1 day and 6 channel cells not read |
| Checklist opens / assessment starts / tour-form views / tour requests | 2 / 4 / 4 / 0 (totals; 3 early days not read) |
| Steps by channel | not stored (proposal below) |
| Tags with any genuine step (all time, 22 tracked) | fb-wnk-1120: 1 visitor; ls-1205a (2-1-1 listing): 1 visitor, 1 tour-questions view; hol-lf-1213: 1 visitor |
| Placements live | 2 (a State representative's resources page, untagged link to /guides/; 2-1-1 Metro Chicago, tag ls-1205a) |

Last 24 hours of beacons: landed 13 direct, 1 google, 1 without a note; every other step appeared once without a note, the pattern of the site's own harness sweep (it requests the files directly), so none is counted as a family.

"Other" is made of: genuine visitors with no tag and no referring host (a typed address or bookmark, an app that strips the referrer, an untagged link such as the tour lines on the printables), plus the unread cells.

## 3. Our own links that reach families without a tag

- The tour line on every printable ("Want a tour of Westminster Place, where the author works? Ask online.") links /?tour=form#plan-visit untagged, on purpose since ACQ-007 (22 Nov), and tests pin the untagged address (test_checklist_pdf.py, test_holiday_visit_pdf.py, test_who_to_call_pdf.py, test_planner_pdf.py, test_move_in_profile_pdf.py; also on the open sheets #326 and #327). A family who requests a tour from a printed sheet is counted as direct. Not changed here: these are assertions about the tour link, which are not the worker's to re-pin; it is item 2 of the proposal below for the supervising session.
- The tour checklist PDF's home-page link: untagged by the same choice ("No tracking tag is added to it"; tools/link_checklist_pdf.py), pinned the same way.
- Texts for the operator in ops/growth.json: every link in a sendable text carries a tag; the 11 untagged addresses are in go-condition fields (pages the worker checks before a send), not in text a family sees.
- Placements: the State representative's page links /guides/ untagged; it is their page, nothing of ours to change.
No review pull request was opened: no untagged link of ours can be tagged without touching a pinned tour-link assertion.

## 4. Proposal: ops/improve/proposals/2026-12-15-steps-by-channel.md

## 5. What needs the notice

Nothing beyond line C. With C, every tour-path step carries the note; one sentence was added to line C saying so.
