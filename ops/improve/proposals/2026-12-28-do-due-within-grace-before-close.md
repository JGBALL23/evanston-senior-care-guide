# Do the work that falls due within the grace window before closing for lack of work (worker, lab lens operations, 28 Dec 2026, session cse_014eaiSaf8nSnPJ5pMeFe3Er)

## Evidence
Session records in controller/sessions, 28 Dec 2026 (operating window):

| close (no-worthwhile-work) | next_due_utc at close | next start | that session's productive minutes |
|---|---|---|---|
| 15:47Z | 16:07Z | 16:12Z (timer) | 4 |
| 16:40Z | 17:28Z | 16:57Z (timer) | 5 |
| 17:06Z | 18:27Z | 17:27Z (timer) | 23 |
| 18:20Z | 18:28Z | 18:41Z (timer, this session) | about 5 (one sweep, demand-questions, +0) |

The session that closed at 18:20Z did so eight minutes before its own next_due_utc. The item that fell due was the demand-questions sweep (next_check 18:56Z, inside the 30-minute grace). This session started from scratch for it: the Control row, the core (about 37,000 characters), the keep annex, two status reads (about 29,000 characters each), and a plan.due that offered all eight lanes again although every one had been planned +0 between 18:11Z and 18:16Z with no new input since.
`python3 ops/loopctl.py efficiency`, 27 Dec 18:44Z to 28 Dec 18:44Z: 17 sessions, 9 closed no-worthwhile-work, 8 under 30 minutes, about 246,000 characters of procedure and helper output read per session.

## The change (in the helper; not built by the worker)
At `close --stop-reason no-worthwhile-work`, if any item in next_due is eligible within grace_minutes of now (a sweep angle, a monitor, a project step), answer exit 6 naming it: "<item> falls due at <utc>, inside the grace: do it in this session". The session does it and closes after. This adds no wait, cap or cooldown: it moves work earlier, into a session that is already running, and removes a launch.

## Number it should move
Sessions per window day that start within 30 minutes of a no-worthwhile-work close and themselves produce under 10 productive minutes (28 Dec: 3 of 4 such starts). Helper and procedure characters per productive minute.

## Test without touching the live system
Replay the four closes above against a copy of the loop file: each should get exit 6 for the item named in its next_due_utc column. A close with nothing due inside 30 minutes must close as today.

## Undo
Remove the check from close; nothing else depends on it.
