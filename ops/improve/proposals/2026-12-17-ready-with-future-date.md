# A "ready" task with a future date counts as work now (17 Dec 2026)

Session cse_014eaiScf2dgJYu4HCzUs43K, lab lens operations. For the supervising session; nothing in the helper was changed.

## Evidence

- ACQ-1303 (Wilmette who-to-call page) was added at 19:23Z with status ready and not_before_utc 2026-12-18T12:00Z, because today's three new pages were used (#381, drafts eaf412e, #387; the owner's page limit, ops/GOVERNANCE.md).
- `status` builds its ready list from `status == ready` alone (loopctl.py, the loop over the queue at about line 1370); task_date() is read only for waiting_on_data. So ACQ-1303 was listed under ready, counted in pipeline and in eligible, and work_now stayed true.
- Effect: this session was started at 20:11Z with ACQ-1303 as its only ready task, and spent its first minutes establishing that the task could not be worked. The 19:41Z session closed after 3 minutes the same way.
- Last 24 hours (`loopctl.py efficiency`, 20:13Z): 27 sessions, median 6 minutes, 23 under 30 minutes, 22 closed no-worthwhile-work. Each start reads about 148,000 characters of procedure and helper output. Every short start that a future-dated task causes costs that reading.

## Proposed change (helper)

In the status loop, treat a READY task whose task_date() is later than `soon` like a waiting task: put it in `future` (so the wake time points at it) and not in `ready`. Nothing else changes: it is not a wait or a cap, only the date the task already carries being read.

Until then the worker's own fix: such a task is stored as waiting_on_data with the same not_before_utc (done for ACQ-1303 at 20:13Z; the recheck makes it ready at 12:00Z 18 Dec).

## Number it should move

Sessions that open with a ready list they cannot work. Test: a copy of the loop file with one READY task dated tomorrow; `status` should show ready [] and next_due at that date.

## Undo

Remove the date check; the loop is as before.

## A second observation, for evidence only (no change proposed here)

At 20:13Z the operator stock showed ready 146 of target 150, short by 7 for Tue 22 Dec, while the status's own list marks every stock class as having given nothing when last looked at (26 classes, 13 to 17 Dec), and the stock text says "50 a weekday is the operator's ceiling, not a number to fill". In the last 24 hours the close refused "OPERATOR STOCK is short by 7" five times. A shortfall of under ten items with three sending days filled to 43-50 keeps eligible > 0 and starts sessions that then find no class to write to. Whether the stock target should count as session-starting work at that size is the owner's rule to set (it is listed in ops/GOVERNANCE.md as his 50 a weekday); this file only records the evidence.
