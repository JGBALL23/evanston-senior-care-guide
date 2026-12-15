# Show tour-path steps by channel in the scoreboard and the daily report (ACQ-1076, 15 Dec 2026)

For the supervising session. Evidence: ops/research/attribution-within-the-notice-2026-12-15.md.

## The waste
The monitor pass already reads each /t/ beacon with its ?s= note from Netlify (urls_with_query), then stores only totals per day (scoreboard.daily: checklist_opens, assessment_starts, tour_form_views, tour_requests) and per-tag counts in metrics.per_tag, which neither `metrics` nor the daily report prints. So the one question the owner asked (which channel brings the tour-path steps) has to be re-derived by hand each time.

## 1. The smallest change (no new data, no notice change)
- scoreboard.daily rows gain `steps_by_note`: {"assessment-started": {"facebook": 1, "em-1212b": 1}, ...}, filled by the monitor pass from the beacons it already reads, genuine only, by the same rules (tag_read.py classes).
- `loopctl.py metrics --days N` adds one block, "Tour-path steps by channel", summing steps_by_note over the window, with "(no note)" shown for the two steps line C would tag; ops/research/attribution_read.py already prints the same block from a beacon file and can be the reference.
- The daily report adds one line: "Tour path by channel (7 days): <step>: <channel n, ...>".

## 2. A lettered decision, not the worker's to make
The tour line on every printable links the tour form without a tag (ACQ-007's choice, pinned by five PDF tests and on #326 and #327). A tour request from a printed sheet is counted as direct. Proposed: give each printable's tour line its sheet's own tag (?ref=sheet-wtc&tour=form#plan-visit and so on) and re-pin those assertions with a dated comment; it adds no data (the arrival note already exists) and needs no notice change. It touches tour-link assertions, so it is one lettered item in the next package if the supervising session agrees.

Kill rule for 1: if by 31 Jan 2027 steps_by_note has not changed a single send or hour (the operator's order or the worker's lanes), drop the extra block.
