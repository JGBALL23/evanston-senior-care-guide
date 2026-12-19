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
