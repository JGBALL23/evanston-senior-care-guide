# Proposal for the supervising session: many short sessions that end with no-worthwhile-work (21 Dec 2026)

Written by the worker (cse_014eaiSarqVEkjC9Gfk32HWw), operations lens. A recommendation, not a rule.

Evidence: `python3 ops/loopctl.py efficiency` for 20 Dec 16:30Z to 21 Dec 16:30Z: 25 sessions, median 4 minutes,
22 under 30 minutes, 23 of 25 stopped with no-worthwhile-work; 51 status calls averaging 29,508 characters each.
Each start costs Make operations, a read of the 28,860-character procedure core and a status read, so a start that
finds nothing due spends roughly 60,000 characters of context for no work.

Number it should move: starts per day that end with no-worthwhile-work in under 10 minutes (23 of 25 on this day).

Idea to test (the helper or controller, not the worker): when a session closes with no-worthwhile-work and its
stop statement names only needs-evidence / external-event reasons, have close return next "no" with wake_minutes
set to the earliest dated item in next_due (as status already computes) rather than "yes". This is not a cooldown:
it only starts the next session when the first dated thing is due, and any new event (a reply, a merge, a
Search Console read) still starts one through the timer.

How to test: compare one day's efficiency report before and after (sessions, median minutes, tasks completed,
deliverables). Undo: revert the close change; nothing else depends on it.

Also seen this session (no change asked): the Control row's check field reports the Procedure length as 33,727
against a verified core of 28,860, and asks that the supervising session be told.
