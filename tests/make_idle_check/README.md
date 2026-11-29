# Make's idle check (29 Nov 2026)

Owner, 29 Nov 2026 10:08 Chicago: "you didn't fix make.com to make you do the work 24/7 or every 15min".

## What was wrong

Make's timer has looked every 15 minutes since 27 Nov. It started a session only when the wait the worker
itself had reported was over. A session that stopped for lack of work told Make how long to wait, and Make
obeyed. On 29 Nov those waits were 30, 30, 145, 266 and 48 minutes (session records in
`ops/esc-tour-loop.json` on branch `ops/operator-state`, field `wake_minutes`).

## What changed in Make (all in org 9701715, team 3489855)

REVISED 29 Nov 17:48:36 UTC (see RISKS.md, "Changed during this research"): only a finished task (done above 0)
earns the quick restart; the 5-minute rule below was removed; the waits after empty starts are 25, 55, 115,
235 and 475 minutes. The first live cycle is in RISKS.md.

1. Scenario 7147057 "ESCG Loop Controller v3", last edited 2026-11-29T16:31:09Z. Route "Chain finished" has a
   second module, id 10, filter "Idle check on" (`max_idle_minutes` > 0), with an Ignore error handler (id 11).
   Module 7 still writes the worker's own wake time first. Module 10 then replaces it when the outcome holds
   `no-worthwhile-work`, `stopped: time` or `nothing due` (case ignored):
   - the session finished a task (`done` > 0) or ran 5 minutes or longer: wait = `max_idle_minutes`,
     `idle_streak` = 0;
   - otherwise `idle_streak` + 1 and the wait is 30, 60, 120, 240, then 480 minutes;
   - never longer than the worker's own wake time.
   Any other outcome (usage reserve, usage limit) keeps the worker's own wake time.
   Module 5 ("Started") sets `idle_streak` to 0.
2. Data structure 590220: new fields `max_idle_minutes`, `idle_streak`.
3. Data store 207528, record V3: `max_idle_minutes` 1, `idle_streak` 0. With 1, the timer's next 15-minute
   check starts the session. 0 switches the idle check off.
4. Scenario 7147062 "ESCG Loop Timer v3": not changed (last edited 2026-11-27T18:56:24Z).

Rules removed: none. Rules added: the two above (short wait after an idle stop; back-off of empty starts).
Cost: a closing report with the idle check uses 3 Make credits, not 2.

## What changed for the worker

Rule 8 in `controller/addenda` (commit a856649a on `ops/operator-state`): a session that starts with nothing due
no longer ends with "Nothing due"; it takes the lock and plans and works the next item of the tour program
(rule 7, in force since 15:45 UTC). First evidence for rule 7: task ACQ-256, source "plan", added by the worker
itself at 16:18 UTC on 29 Nov (page evanston-respite-care, review pull request #109).

## Test runs (29 Nov 2026, 16:24 to 16:30 UTC)

A throwaway scenario (id 7232756) ran the mapper of module 10 against a separate record (key IDLETEST) of the
same data store. 20 runs. The scenario and the record were deleted afterwards, so the run history is no longer
in Make; the lines below are the log the scenario wrote into the test record, copied before deletion.
"wake" is the wait in minutes that would be written, "ran" the session length.

First version of the rule (short wait twice, then the worker's own wake time), `max_idle_minutes` 15:

    a: wake 15 streak 0 ran 1min     idle stop, done 3, own wake 266
    b: wake 15 streak 1 ran 1min     idle stop, done 0, own wake 266
    c: wake 266 streak 2 ran 1min    idle stop, done 0, own wake 266
    d: wake 15 streak 0 ran 30min    idle stop, done 0, ran 30 minutes
    e: wake 300 streak 0 ran 30min   "stopped: usage-reserve", own wake 300
    f: wake 15 streak 1 ran 1min     "Nothing due", own wake 90
    g: wake 720 streak 2 ran 1min    no inputs at all
    h: wake 15 streak 0 ran 1min     idle stop, done 1
    i: nothing written               `max_idle_minutes` 0 (switch off)
    j: execution SUCCESS, next module not reached   invalid JSON in a module with an Ignore handler
    k: next module reached                          valid JSON in the same module

Final rule (the one in production), `max_idle_minutes` 1:

    1: wake 1 streak 0      idle stop, done 2, own wake 266
    2: wake 30 streak 1     idle stop, done 0, own wake 266
    3: wake 60 streak 2     "Nothing due", done 0, own wake 266
    4: wake 45 streak 3     idle stop, done 0, own wake 45 (shorter than the 120 of the back-off)
    5: wake 480 streak 8    idle stop, done 0, streak set to 7 before, own wake 900
    6: wake 300 streak 0    "stopped: usage-reserve", ran 33 minutes, own wake 300
    t1: wake 1 streak 0     "stopped: time", done 3, own wake 200
    t2: wake 300 streak 0   "Usage reserve reached (...)", own wake 300
    t3: wake 1 streak 0     "Nothing due; resume: ...", ran 35 minutes

Runs 1 to 6 had the Ignore handler attached; a formula error there would have shown as a missing log line.
None is missing. Runs t1 to t3 ran without the handler and ended with status SUCCESS.

## Not shown yet

- No worker session had closed between the change (16:31 UTC) and this record: the live path (module 7, then
  module 10, then the timer's next check starting a session) has not run in production.
- The rule reads the worker's outcome text. If the worker words a stop differently, the idle check does not
  apply and the worker's own wake time stands.
- Make cannot create work. What stops the worker now is its usage reserve (8 worker hours in 24 hours, 40 in
  7 days) and the Claude plan behind it.
