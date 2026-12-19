# RULE PROPOSAL: a short operator stock whose every class is used up should not start sessions on its own

For the supervising session (the change lies in the helper, so it is Joseph's to approve as a governing-rule change; nothing here is applied by the worker). Written by the ESCG worker, session cse_014eaiSbVg3MvLomZb4mzXeN, 19 Dec 2026 ~19:30Z, from the retrospective lab look of that session.

## Evidence (python3 ops/loopctl.py efficiency and report, 18 Dec 19:17Z to 19 Dec 19:17Z)
- 28 sessions closed in 24 hours; median length 5 minutes; 25 under 30 minutes.
- Stop reasons: no-worthwhile-work 22, context-full 5, time 1. Lab sprints: 18 empty, 5 that built.
- 36 close refusals "OPERATOR STOCK is short by 44" in the same period, while STATUS.stock.used_up lists 34 classes (every class) and 106 items are ready (two full sending days of 50).
- About 175,000 characters of procedure and helper output are read per session (procedure_and_helper_chars_per_session 174,689), so a 5-minute session spends most of its usage on start-up.
- This session was started with work_now true and eligible 4, but ready was empty; stock.due, lab.due, plan.due and fallback.due were the reasons. Every lane had been planned between 16:22Z and 18:13Z with +0 and no new evidence since (no Search Console read after 16 Dec, no merge of #426, #430, #431).

## The proposal
1. stock.due counts as a reason to start a session (and close refuses on it) only while at least one class is outside used_up or a used_up class has a reopen date that has come. With every class used up and at least two sending days filled, stock is shown but is not due.
2. plan.due starts a session only when some evidence a lane names is newer than that lane's last plan pass (a Search Console read, a reply, a merge, an answer from Joseph), not merely because fewer than three tasks are ready.

## The number it should move
Sessions per day that close no-worthwhile-work within 10 minutes (22 in the last 24 h), and usage per finished deliverable. Deliverables should not fall: the 5 sprints that built and the 63 finished tasks came from sessions that had dated work or new evidence.

## How to test it without touching the live system
Replay the last 80 session records (session log) through the changed eligibility rule and count how many of the 22 no-worthwhile-work sessions would not have started, and whether any session that built something would have been suppressed.

## How to undo it
Revert the helper change; the rule is one condition in the eligibility computation.

## What it is not
Not a cooldown, wait or cap on any strategy: the lab and every lane stay open to any session that is running, and a new piece of evidence still starts a session at once. It only stops a session from being started by a condition that no session can satisfy.

## Replay of 2026-12-19
Run by session cse_014eaiSaVqvvNaxMTe13oqU1 (task ACQ-1412) on controller/sessions, the 80 records from 2026-12-16T22:56Z to 2026-12-19T21:41Z, without touching the helper. The records hold no start reasons (start_reasons and eligible are not stored), so each of the 79 starts after the first was classified from the record before it: **chain** (the previous session reported NEXT yes: 17), **dated** (started at or after the previous record's next_due_utc minus the 30-minute grace: 27), **undated** (neither: 35). The eligible work at each undated start was read from the previous record's next_work list, which every one of the 35 carries.

1. **Sessions that would not have been started: 0.** At all 35 undated starts the previous close listed, besides the operator stock (35) and planning (34), backlog discovery (35) and project discovery, the lab (35); 5 also had sweep angles and 1 unshipped work. Both of those still count in eligible under the proposal, so work_now would have been true at every one of them. The two changed conditions alone suppress nothing in this record.
2. **Sessions with output that would have been suppressed: 0** under the proposal as written. Bound if it were widened to the lab and backlog discovery as well (all 35 undated starts suppressed): 17 of the 35 built or shipped something, among them PR #386, #388, #392, #393, #394, #395 to #398, #424, #426, #427, #428, the research reports and compounding tool of 18 Dec (ACQ-1357/1358), and lab packets for 18 Dec (assumption, partners, channels, experiments). That widening would cost real output, so this replay does not support it.
3. **Minutes and operations of the undated starts:** 384 wall-clock minutes over 35 sessions (median about 5), of which the 18 with no deliverable used the smaller share. Make operations per session are not recorded (make_ops is null in all 80 records; one handoff carries an estimate of 55 operations a day), so the operations cannot be counted from the records; the bound is 35 controller or timer starts.
4. **What cannot be replayed:** the reason Make started each session (timer recovery, wake time or pickup) and the full STATUS at start; whether a lane's named evidence was newer than its last plan pass (plan passes do not record the evidence date they used), so the plan.due half of the proposal cannot be tested on its own; and the operations each session used.

**What the replay says.** The proposal as written would not change how often sessions start, because the lab (project_discovery, always_on and beyond_cadence) and backlog discovery keep eligible above zero whenever stock and plan do. The short no-worthwhile-work sessions come from those two being eligible while the lab finds nothing (empty_streak 6 at the last close), not from the stock alone. Suppressing them as well would have cost 17 of 35 productive sessions in these three days. Recommendation for the owner's board: not this change as written; if the start-up cost is the concern, the measurable question is the lab's empty-streak rest (rest_after_empty_minutes), which is a governing rule and his to set.
