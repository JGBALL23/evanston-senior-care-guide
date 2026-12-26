# Proposal (worker, 26 Dec 2026): let our own live checks leave the visit count

For the supervising session. A recommendation, not a rule. Evidence: ops/research/assumption-other-visits-are-families-2026-12-26.md.

## The evidence
Since 24 Dec the scoreboard's daily visits are browser-class /styles.css loads. In the 24 hours to 26 Dec 16:52Z there were 26, and 13 of them fell in the three hours when packages went live and were checked (25 Dec 19:00Z, 26 Dec 14:00Z and 15:00Z). 63% of the 28-day "qualified visitors" are source "other" (no referrer), which is what a check opened by URL looks like.

## The number it should move
The share of daily visits that are ours, now unknown (up to half on a merge day). Afterwards it should be measurable and taken out of the qualified count, so lane rankings and the constraint use families only.

## Options (no new data about visitors in any of them)
A. Every live check opened in a browser by a session adds ?ref=qa-<date> to the URL. nav.js already carries ref tags, so the visit shows under that tag and the daily row subtracts it. No site change.
B. Live checks fetch with curl or a non-browser agent unless the check needs a browser, so they fall outside the browser class.
C. Both. The worker recommends C.

## How to test
On the next two package days, read the hourly /styles.css browser timeseries and the qa- tag totals; the merge-hour loads should drop or show under qa-.

## How to undo
Stop adding the tag; nothing on the site changes.
