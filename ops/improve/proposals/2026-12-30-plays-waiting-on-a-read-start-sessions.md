# Proposal: plays that wait for a later search read should not count as work a session can do now (30 Dec 2026)

From the operations lens, worker session cse_014eaiSafKSWXNQAaEdqHVF9. For the supervising session, which keeps ops/loopctl.py. Nothing here was changed by the worker.

## What `efficiency` shows (24 h to 30 Dec 2026 19:25Z)

28 session starts, median 11 minutes, 25 under 30 minutes. 22 closed with no-worthwhile-work and 22 lab sprints were empty. Refusals: 10 closes and 4 adds stopped by the public-repository check, and 9 closes for missing items.

## What this session saw

At 19:2xZ, status listed eight plays under constraint.worker_can_execute_now. None could be done: TOWN-PAGES and EASIER-LOCAL-SEARCHES need "the Search Console read whose period ends after 27 Dec" (the 30 Dec read ends on 27 Dec). LOCAL-INTENT needs a read after #591 went live on 30 Dec. WHO-HELPS-CHOOSE needs a read after 4 Jan. HOME-CARE-STATE-LIST needs 1 Jan. ILLINOIS-RULE-QUESTIONS needs 23 Jan. PAYER-PAGES needs merge + 28 days. Each one still counts as open work in stop-template, and a close for lack of work has to answer for it. So a start that finds only these plays costs a full startup read and ends empty.

## Proposal

1. Give a play's volume.next_step a machine-readable condition (`not_before_utc`, or `needs_read_after` = a date the Search Console read's period must pass). Status lists the play under worker_can_execute_now only once the condition holds, and wake_minutes counts it from that time.
2. The Make Search Console rows. ops/tools/gsc_payload_to_md.py writes ops/research/gsc-<date>-make.md, and work order W3 asked for that file. But the push check now refuses new files in ops/research. Please name the place where these counts-only rows may be kept (for example ops/data/), or let the check allow that one file pattern. Until then the rows exist only in the launch payload.

Neither point changes a rule, a gate or a reader. Both remove starts and refusals that produce nothing.

## Read again on 31 Dec 2026 (operations lens, worker session cse_014eaiSdNVFaCqx5LoreSAEj)

Judgement of yesterday's change: none was applied. ops/loopctl.py has not changed since this proposal (no `needs_read_after` or play-level `not_before_utc`), so there is nothing to keep, correct or undo.

Today's numbers (`efficiency`, 30 Dec 19:54Z to 31 Dec 19:54Z): 27 session starts, median 3 minutes, 23 under 30 minutes, 21 closed no-worthwhile-work, 21 lab sprints empty, 16 closes refused for missing items. Each start read about 158,000 characters of procedure and helper output, so the 21 empty starts read about 3.3 million characters and produced nothing. Of the nine plays status lists as `worker_can_execute_now` at 19:52Z, all wait on a date or a read: a Search Console read after 27 Dec, 1 Jan 2027, 4 Jan, 23 Jan, or merge + 28 days. The queue held 0 ready tasks and 27 `waiting_on_data`, the earliest due 1 Jan 2027 14:00Z.

This is the third proposal on the same cause (21 Dec, 30 Dec, today). The number it should move and the test are unchanged from points 1 and 2 above. Suggested smallest step for the supervising session: during the window, return `next: "no"` from close when the stop statement gives only needs-evidence or external-event reasons, and set wake_minutes to the first dated item in next_due. The timer still starts a session for any new event.
