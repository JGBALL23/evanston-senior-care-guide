#!/usr/bin/env python3
"""loopctl: small helper for the ESCG loop state files.

It exists so that a worker session never has to print or hand-edit the large
state files: it prints compact JSON and makes the routine edits itself.
Standard library only. It never touches the network and never runs git.

Read commands
  status   [--monitor-hours N] [--run RUN]
                                    what is due now and when the next thing is due; with --run, ready tasks
                                    that this session may not work (not_run) are listed under ready_next_session
  show ID                           one queue task, completed task, map item or scout
  dupes                             one line per known task and map item, for duplicate checks
  validate                          parse and sanity-check the state files
  plan                              planner view: pipeline, lanes (owner WIP, cooldown), whether planning is due
  outcomes [--days N] [--record]    qualified visitors, inquiries, referrals and tours from cloud.json's
                                    scoreboard, by week; --record stores the newest full week in planner/outcomes
  part NAME                         (v5.3) one standing text when its step is reached: lab, stock, strategy, constraint,
                                    methods, lessons, fallback, rules
  stop-template                     (v5.3) the shape of the stop file and the kinds of open work it answers for; says
                                    whether a statement made today on the same records can be referred to instead

Write commands (edit the working copy only; committing and pushing is the caller's job)
  lock RUN                          take the session lock (exit 3 if a live session holds it);
                                    the holder runs it again before each task as a heartbeat
  plan-done LANE --added N --result TEXT [--cooldown-hours H]
  start WHAT                        mark what the session works on now (a task id, angle:ID or plan:LANE);
                                    also a heartbeat. finish / sweep-done add its minutes to productive time
  sweep-done ANGLE --added N --result TEXT [--recheck-hours H]
                                    record one sweep angle checked (N tasks added; 0 is a complete result)
  metrics [--days N]                productive time, deliverables, stop reasons and outcomes for N days
                                    record a planning pass; N = 0 puts the lane on cooldown (no filler)
  add --from FILE                   add a queue task from a JSON file; assigns the next ACQ id
  update ID --from FILE             merge fields from a JSON file into a queue task
  finish ID --from FILE [--status done|dropped]   move a queue task to completed
  set PATH JSON [--file F]          set one value, e.g. opportunity_map/items[id=D13]/status '"watch"'
  append PATH JSON [--file F] [--front] [--keep N]   add to a list
  monitor-done                      record that the monitoring pass ran now
  explore KEY --avenue needs|search|channels|quality|frontier --added N --result TEXT [--candidates N]
              [--lane L] [--new-evidence TEXT] [--verdict act|watch|drop]
                                    record one avenue of independent backlog discovery (procedure step 7).
                                    Exit 5 if the same KEY was explored inside its recheck window (14 days)
                                    and nothing new is named: pick a different question, source or segment.
                                    --avenue frontier answers one open question of planner/frontier/questions
                                    (KEY frontier:<id>, --verdict required) and marks it explored
  frontier-add --from FILE          add a genuinely new opportunity question (question, lever, evidence,
                                    output, why); exit 5 for a repeat or a rewording of an existing one
  project-add --from FILE           start a growth project (name, goal, metric, why = the dated evidence, plan,
                                    next_step, kill_when); exit 5 when a project already covers it
  project-step ID --run RUN --result-file FILE --new-evidence NEXT [--resume-when UTC] [--lane STAGE]
               [--verdict waiting|won|failed|parked]
                                    record one step of a project and its next step (start project:ID before
                                    the work, so that its minutes count as productive time)
  stock-batch CLASS [--result TEXT]   (v4.9: after a batch for the operator is entered in ops/growth.json; it
                                    counts what the file shows and adds the batch's minutes to the session)
  project-discover LENS --result-file FILE [--from FILE] [--built pr:N,packet:PATH,task:ID,step:PJnn]
                                    (v4.9: --built says what the sprint built; without it and without --from
                                    the sprint is recorded as empty. With planner/project_discovery/always_on
                                    one session takes sprint after sprint.)
                                    record the session's one project-discovery assignment (status shows it
                                    under project_discovery when no project step is due and no frontier
                                    question is open): with --from it starts the project found, without it
                                    it records why this evidence holds none. After a result of no project
                                    the same session may take the next due lens. Exit 5 once the session has
                                    found a project (it develops that one; the next session takes the next
                                    lens) or for a lens examined inside its cadence
  Any command that takes --result TEXT also takes --result-file FILE (the text is read from the file). Use
  the file for anything longer than a line or holding a dollar sign: inside --result "..." the shell rewrites
  "$0", "$1,200" and backticks before the helper sees them (28 Nov 2026: "$0" was recorded as "/bin/bash").
  A --result that shows such a rewrite is refused with exit 5 and nothing is recorded.
  close RUN --done N --changed M --outcome TEXT [--launch TEXT] [--tasks TEXT] [--monitor-hours N]
            [--stop-reason R --considered TEXT --resume-when TEXT] [--fallback-skipped TEXT]
            [--package-skipped TEXT]
                                    write the session record, release the lock, print next/wake.
                                    Exit 6 (nothing written) while status shows package.due (the daily approval
                                    package has not been cut inside its window): cut it, or say with
                                    --package-skipped why not.
                                    Exit 6 likewise while status shows package.recut_due (work that belongs in
                                    the package was finished after its cut and the window is still open): cut
                                    once more, or say with --package-skipped why not.
                                    Exit 6 (nothing written) when the stop reason is no-worthwhile-work while
                                    backlog discovery is due and this session recorded fewer than three avenue
                                    classes with explore; explore more, or say with --fallback-skipped why not.
                                    Exit 6 likewise while status shows frontier.due (an open frontier question
                                    and none answered in this session): an empty queue, a cooldown or a pending
                                    approval does not end the search for genuinely new opportunities
                                    Exit 6 likewise while status shows project_discovery.due (every project
                                    waits, no frontier question is open and this session has not done its
                                    discovery assignment).
                                    Exit 6 likewise while status shows stock.due (v4.9: the operator's stock of
                                    prepared items is under planner/stock/target_ready).
                                    A rest of backlog discovery follows only a conclusion that found nothing:
                                    a session whose explorations added tasks leaves it due (28 Nov 2026).

Due times have a grace (30 minutes): what falls due within it counts as due now, so that one session takes
what comes due close together. The wake time is the first moment at which a session would really find work
(Make's timer looks every 15 minutes since 27 Nov 2026).

Common options: --loop PATH (default ops/esc-tour-loop.json), --now ISO (tests only).
"""
import argparse
import datetime as dt
import hashlib
import json
import math
import os
import re
import sys
import tempfile

LOCK_STALE_MIN = 90
PLAN_LOW_WATER, PLAN_MIN_SCORE, PLAN_COOLDOWN_H = 3, 2.0, 24
WORKSTREAM_LANE = {"build": "build", "assets": "build", "content": "build", "publish": "publish",
                   "search_acquisition": "search", "local_seo": "search", "conversion": "conversion",
                   "referral_distribution": "partnerships", "referral_partnerships": "partnerships",
                   "qualified_audience": "distribution", "distribution": "distribution",
                   "demand": "demand", "technical": "technical", "measurement": "measurement",
                   "discovery": "discovery", "system_test": "system"}
# NO CLOCK OF OUR OWN, v5.0 (17 Dec 2026). The owner, 17 Dec 2026, 11:09 Chicago: "You may recommend changes to governing
# rules, but you cannot independently introduce, modify, or remove them without my approval. This includes introducing
# cooldowns, waiting periods, research limitations, strategy restrictions, or other operational restrictions that I did
# not authorize." "An empty task queue, completed assignment, or unsuccessful strategy does not mean there is no more
# productive work to do." "I do not want artificial productivity targets, unnecessary website changes, meaningless
# commits, or busywork." "Do not replace removed restrictions with equivalent restrictions under different names."
# REMOVED HERE (none of it was his): a lane's planning cooldown; the rests of backlog discovery, of the lab and of the
# operator stock; a lens held to its cadence; the cap on frontier answers a day; the refusal to explore a key again
# inside a window; the retry that doubled while sessions moved nothing; the close that demanded sprint after sprint
# until a session's time was up. The fields that held those clocks (cooldown_until_utc, exhausted_until_utc,
# rest_until_utc, always_on, per_day) are no longer read as gates: no setting brings one back.
# KEPT: the operating window (his); the usage reserve (not applied inside it) and Make's limits: numbers of the
# supervising session, listed with their dates in ops/GOVERNANCE.md, his to change; the evidence gate for
# tasks; readers, annexes and the daily package. (Until 22 Dec 2026 this line named "the page limits he agreed to":
# they were the supervising session's, never the owner's, and he removed them that day.) And one thing at the
# close: a session that says nothing is worth doing has looked first: one real lab look (v5.0.1: quick explore
# records alone do not count; the first v5.0 session made seven +0 records in six minutes and was about to close).
# AFTER SUCH A CLOSE the next start is NEXT_CHECK_MIN minutes after the report: a number of the supervising session
# (17 Dec 2026), not the owner's. Make looks on a fixed 15-minute grid (his, 27 Nov 2026), so the start comes at the
# second look, about 30 minutes after the start before it. Nothing chains a session that has just said there is
# nothing to do, and nothing rests it either. Every wait and its source: ops/GOVERNANCE.md.
WAKE_MIN, WAKE_MAX, WAKE_DEFAULT, WAKE_RETRY = 30, 2880, 720, 120
NEXT_CHECK_MIN = 15
# 31 Dec 2026 (private row recXSWTIkwqit66kC): a session that ended with NOTHING (no task,
# no deliverable, nothing stocked or added) is followed by the next look in an hour, not at the next check. One that
# produced something keeps NEXT_CHECK_MIN; work that is left still chains at once. It never waits past a dated task, the
# monitoring pass or the package window, and `bell` starts the worker at once for work queued by someone else.
# UNDO: python3 ops/loopctl.py set controller/idle_after_nothing_min 15.
IDLE_AFTER_NOTHING_MIN = 60
NO_REST_PATHS = ("planner/stock/rest_until_utc", "planner/fallback/exhausted_until_utc",
                 "planner/project_discovery/lab/rest_until_utc")
# IDLE_WAKE_FLOOR (supervising session, 5 Dec 2026): after a session that ends with next "no", the next start is
# at least this many minutes away, unless the daily package window or the monitoring pass is due sooner. Why:
# on 4 and 5 Dec small items coming due one at a time (a lane's cooldown, one sweep angle, one recheck) each
# started a session of a minute or less, 43 sessions in a day with more than half under eight minutes. Every
# session reads the Procedure from Airtable, and on 5 Dec that workspace went to Airtable's Free plan: 1,000
# API calls a month, about 32 sessions a day. Small items now ride along with the next session that has a
# reason to start. Chained sessions (next "yes") are not touched: real work still continues at once.
IDLE_WAKE_FLOOR = 120
# SIXTEEN HOURS, v4.9 (owner, 11 Dec 2026, 16:36 Chicago: "Our intended target was approximately 16 hours of
# meaningful autonomous work per day, not six hours." "Do not impose arbitrary cooldowns or internal usage
# restrictions that prevent meaningful work." "Fix the underlying controller and discovery eligibility logic,
# not just the written instructions." "I want maximum productive utilization, not artificial activity.").
# THE AUDIT of that day: in the 24 hours before, the worker held sessions for 3.9 hours and recorded 1.9 of
# them as productive; 17 starts, 9 under three minutes, every close "no-worthwhile-work", while 22 projects
# were live and the operator's stock of prepared emails covered one day of five. The daily limit (6 hours,
# set by the supervising session on 10 Dec) was never reached: nothing was DUE. Every lens had a cadence of
# 12 hours or more, every project a read date, a session took one lens, and each stop was followed by a wait
# of two hours or more (the floor above). So:
#   - planner/idle_wake_floor_minutes and planner/retry_minutes replace the fixed waits (0 and 30);
#   - OPERATOR STOCK (stock_view): too few prepared items for the operator's coming days is eligible work;
#   - the lab is ALWAYS ON (planner/project_discovery/always_on): when no lens is due by cadence the one
#     examined longest ago is offered, sprint after sprint in one session; a sprint says what it BUILT, and
#     only a run of sprints that built nothing rests the lab;
#   - the limit of a day is planner/budget_hours_per_day (16) and nothing else. The subscription's own limit
#     is watched by Make (scenario ESCG Usage Limit Watch), which writes to the owner at once.
# THE STOP STANDARD AND THE WIDER FIELD, v5.1 (18 Dec 2026). The owner, 18 Dec 2026, in a fresh conversation in which he
# had the whole system audited (his words are in owner_decisions under that date and in ops/GOVERNANCE.md):
# "An empty queue, completed assignment, unsuccessful strategy, exhausted outreach category or single unsuccessful research
# attempt is insufficient by itself to conclude that no worthwhile work exists." "When existing work is exhausted,
# independently reconsider the business's current constraints and alternative approaches." "Continue when worthwhile
# authorized opportunities remain. Stop when further work genuinely offers insufficient expected business value, requires
# unavailable evidence, depends on external events, reaches a real resource limitation or requires owner approval."
# "Never manufacture activity, redundant research, unnecessary website changes or low-value deliverables to occupy time."
# "Allow promising new hypotheses to proceed through inexpensive, measurable experiments even when historical performance
# data does not yet exist." "Do not independently introduce permanent restrictions, arbitrary cooldowns, quotas, research
# caps, eligibility barriers or mandatory activity requirements that I have not authorized."
# THE AUDIT of that day (ops/research/audit-2026-12-18.md): in the 24 hours to 17:00Z, 28 sessions held 6 h 14 min; 27
# closed with no-worthwhile-work, 18 of them after recording deliverables; every close since v5.0 left four or five kinds
# of work eligible; the next session, a median 25 minutes later, built something in two cases of three. Twelve verified
# pull requests had been unmergeable for a day and appeared in no list of work. Each start read about 160,000 characters
# before working. WHAT CHANGED HERE:
#   - close: a close for lack of work, while work is open, carries a STOP STATEMENT (--stop-file): what was reconsidered
#     and, for each kind of open work, which of his five reasons holds today. A statement of judgment: no count, no
#     minutes, no forced sprint. The session record keeps it, and every session gets a class (report).
#   - project-discover: the ten-minute floor for an empty look is gone (an unlisted wait of 12 Dec): a look is recorded
#     with its minutes as they were.
#   - add: an EXPERIMENT (hypothesis, test, metric, read_when, stop_rule) needs no history and is not held to the score
#     floor; a lane with much unshipped work no longer refuses tasks (the limit of 27 Nov was the supervising
#     session's and stood in no list): status shows the unshipped work instead, and shipping it is eligible work.
#   - unshipped / unshipped-queue: verified pull requests the package left out for a conflict with main are work
#     (RE-CUT ON MAIN), not a footnote.
#   - ledger / ledger-set: ops/strategy/LEDGER.json, one entry per approach: what was tried, what came of it, whether
#     the execution failed, the hypothesis failed or the market is used up, what is unknown, what would reopen it.
#   - report: the owner's measures, each on its own line (execution in 24 hours and in the working day, productive,
#     research, idle, deliverables, strategies, experiments, visits, inquiries, tour requests, placements, revenue).
#   - PD_LENSES: two sentences that the list of 17 Dec named as removed were still in the built-in lenses; gone.
# UNDO: git revert of the commit that carries this text; the state keeps every earlier text beside the new one.
# v5.2 (21 Dec 2026), on the owner's words of that day (owner_decisions 2026-12-21T21:11Z: the constraint, volume,
# his list of thirteen areas). Nothing here adds a wait, a cap, a quota or minutes; session starts and wake times are
# computed exactly as in 5.1.
#   - constraint / constraint-set --from FILE: strategy/constraint, the business's biggest constraint with evidence,
#     measure, scale and invalidation tests and what the owner holds. The first status opens with it (compact);
#     `constraint` prints every text. A change needs three dated facts and the evidence that moved it; history is kept.
#   - ledger-set accepts "volume" on an entry (a play): attempt, now, result, ceiling {what, held_by}, ten_times,
#     next_step + who or blocked_by, scale_when, stop_when, risks. STATUS lists the plays and what the worker can execute.
#   - investigate [AREA] [--from FILE]: planner/investigation, his list. An area is open until one real look is
#     recorded since his message; while any is open, a close for lack of work takes one first (exit 6). Afterwards
#     nothing asks for another.
#   - close --stop-file: while a constraint is set the file also carries constraint = {ten_times, next_best,
#     worthwhile_when}; open work now includes kind "investigation" and kind "play".
#   - an experiment also names its evidence and its scale_rule.
# UNDO: remove strategy/constraint and planner/investigation from the loop file (the helper then behaves as 5.1), or
# git revert of the commit that carries this text.
# v5.3 (29 Dec 2026): THE LEAN START. Why, and on whose word: private table row reciQvNiM3SbE1Wdr. Measured on 29 Dec: the first
# status of a session printed about 60,000 characters, 51,000 of them six standing texts that had not changed since the
# session before; five sessions in a row (16:42Z to 18:47Z) recorded no task and 725,711 characters of helper output,
# and nothing but their own bookkeeping had changed between them. WHAT CHANGED HERE (only while controller/lean/enabled
# is true; without it this helper prints, offers and refuses exactly as 5.2):
#   - status: a session's FIRST status leaves out two standing texts until their step is reached, and names the
#     command that prints each: `part stock` (before a stock batch; stock-batch asks for it) and, when tasks are
#     ready or the package is due, `part lab` (before a sprint; project-discover asks for it). Nothing else is
#     shortened: tasks, dues, the constraint with its plays and every held line, the plan in short, the standing
#     rules and the methods are printed as before. `part NAME` prints any one standing text again (instead of
#     `status --full`). The first status also says which records moved since the last session wrote, or that none
#     did and what the stop statement of the day concluded.
#   - planner/evidence: one code for everything on record apart from a session's own bookkeeping (every file beside
#     the loop file by content; the loop file without lock, session records, wake notes and the times and results of
#     a session's own looks). While the code stands, a planning lane that was planned the same Chicago day with
#     nothing added is not offered again; it is offered again the moment any record moves, and on the next day. No
#     timer is involved and nothing is closed: `start plan:LANE` works as before for a session that sees a reason.
#   - close: the first close for lack of work on a set of records carries the full stop statement as before. A later
#     one on the same records and the same Chicago day may refer to it (no --stop-file; --considered says what this
#     session looked at). Every other gate of the close stands: the session's own lab look, the list of 21 Dec, the
#     frontier, the package.
#   - stop-template: prints the shape of the stop file and the kinds it answers for, so that no refused close is
#     needed to learn it. A refused close no longer repeats a standing text; it names the part that prints it.
#   - session record: lean = {first_status, first_status_chars, parts, records_moved, stop_by_reference}.
# NOT CHANGED: what is eligible apart from the planning lanes named above, when a session starts, wake times, the lab
# (always open), sweeps, the monitoring pass, the package, the public-repository screen, annexes.
# UNDO: set controller/lean/enabled to false (one value), or git revert of the commit that carries this text.
# v5.3.1 (29 Dec 2026, same row): ONE REFUSAL, NOT A SERIES. Read in the first two sessions on 5.3: a close for lack
# of work was still refused three times in a row (the stock twice, then the look) before its statement was accepted;
# the session had been told it could refer to the day's statement and had then moved a record itself. While the
# switch is on, such a close is now checked against every condition at once: one refusal lists everything the close
# still needs (the session's own look, the statement with its shape and why no reference holds, a due project step,
# an area of the list of 21 Dec, the frontier), each condition exactly as its own gate states it. Those gates stay
# behind the list, unchanged. stop-template prints the same list before the close. The first status says that the
# reference to the day's statement ends when the session itself changes a record.
# v5.3.2 (29 Dec 2026, same row): THE METER BY COMMAND. The first session that closed by reference (22:12Z) still
# printed 105,328 characters, 54,000 of them after its first status, and the record could not say in which commands.
# While the switch is on, the session's meter also counts calls and characters per command, and the session record
# carries the ten largest under lean/by_cmd. Nothing else changes.
# v5.3.3 (29 Dec 2026): A DEFECT. Six queued tasks carried their priority as text ("1") beside tasks that carry a
# number. The list of ready tasks was sorted by the raw value, so the first number-priority task that became ready
# beside a text-priority one would have stopped every command that computes the status (seen in a rehearsal, not in
# a session). The sort now reads a priority as a number whatever its type (text that is no number counts as 99, as a
# missing priority did); the same for sweep angles. Order is unchanged wherever priorities are numbers.
HELPER_VERSION = "5.3.4 (31 Dec 2026)"
# v4.12.4: STATUS CHARACTERS ARE COUNTED WHERE THEY ARE READ (worker's proposal of 16 Dec 2026, lens operations). The digest
# script (ops/tools/status_digest.py) runs status with ESCG_STATUS_TO_FILE=1, keeps the full JSON in a file and prints about
# 1,200 characters. Such a call now adds STATUS_DIGEST_CHARS to status_chars and to chars, and its full length to
# status_file_chars (status_file_calls counts them). A printed status counts as before. UNDO: remove the branch in side_count().
STATUS_DIGEST_CHARS = 1200
# v4.11.1: THE RESERVE HAS ROOM. On 12 Dec 23:57Z the first session after the day's pause did the monitoring pass
# and closed with usage-reserve while the helper showed 100 minutes of room (55 above the margin): it judged the
# first ready task longer than the room and, reading the window rule before the window was in force, left the
# stock and the lab for the opening twelve hours later. Now (a) a close with usage-reserve is refused while
# budget.over is false, work is eligible and RESERVE_CLOSE_MIN minutes or more are open; (b) STATUS.budget.rule
# says in one line what holds; (c) STATUS.window.until_then says what holds before the window is in force.
# v4.11: MEASURE AND SPARE (owner, 12 Dec 2026: "High quantity", "High speed", "High quality"; "Do not assume all
# unrecorded time is wasted. Establish an accurate baseline first."). The cycle of 11-12 Dec showed 14.8 hours of
# sessions and 5.9 "productive": productive_min counted only work between start and its end, so the stock (37% of
# the time), the lab, monitoring and the package were invisible. Now (a) every record a session makes takes the
# minutes since its previous record, by kind of work, and says whether it found anything (time_by_kind); (b) the
# helper meters what it prints and prints a long text once per session (status --full prints all); (c) a class of
# organisations that gave nothing is remembered (stock-batch CLASS --empty), and so is every organisation screened
# (pool-check, pool-add), so no session reads them again; (d) efficiency shows a day against the baseline; (e)
# method lines (method-add) carry what a session learned to the next; (f) a lens may be cadence_only.
# v4.10: THE OPERATING WINDOW (owner, 12 Dec 2026: "a fixed daily operating window of 6 AM to 10 PM Chicago time,
# seven days a week", "approximately 16 hours of meaningful autonomous work daily", "Allow essential email
# monitoring and urgent alerts outside that window"). planner/operating_window replaces the rolling 24 hours from
# its effective_from_utc on. Inside the window everything works as before and the day's hours count from the
# window's opening. Outside it nothing is eligible but the monitoring pass, due every night_monitor_hours (a night
# watch: step 5 MONITOR, whose tour-request alerts are unchanged), and every wake time aims at the next night
# watch or the next opening. A close fewer than chain_stop_minutes before the window closes does not chain.
# Make's own watches (usage limit, operator stall) are outside the helper and run around the clock.
# v4.9.3: THE LAST MINUTES OF THE DAY'S HOURS. On 12 Dec the worker reached 15.5 of its 16 hours at 14:21Z.
# From there until 15:09Z seven sessions started, each found too little room for a batch or a sprint, did
# one small thing and closed with usage-reserve; five of them were chained at once, because the hours were
# not yet "over" and something had moved. So: the day's hours count as used when fewer than
# planner/budget_margin_minutes (45) are left, work resumes when planner/budget_resume_minutes (90) have
# opened in the rolling 24 hours, and a close with usage-reserve never chains.
BUDGET_MARGIN_MIN, BUDGET_RESUME_MIN = 45, 90
# v4.9.2: THE STOCK BY SENDING DAY. At 04:35Z on 12 Dec 133 items were ready, but dated so that Monday had 49,
# Tuesday 14, Wednesday 19, Thursday 17 and Friday 13: a total near its target and four sending days of five
# two thirds empty. The operator sends what is ready and due on each weekday from about 15:10 UTC, and an item goes
# out on or after its not_before day. So the stock is counted the way it will be sent: each of the next
# planner/stock/days_ahead sending days takes up to per_weekday of the items dated on or before it, what is
# left over rolls to the next day, and the stock is short while any of those days is not full. status shows
# by_day and fill_first, the nearest day that is short: new items are dated for it.
# 22 Dec 2026 (the owner: "Replace the arbitrary 50-email ceiling with evidence-based scaling."): per_weekday is a
# planning figure the operator sets from the sending evidence (ops/operator/volume_evidence.py); it limits no send.
STOCK_DAYS_AHEAD, STOCK_PER_DAY, STOCK_SEND_MIN = 3, 50, 15 * 60 + 10
# v4.9.1, AFTER THE FIRST LIVE HOURS (11 Dec 23:27Z to 12 Dec 02:40Z: four sessions back to back, 35 emails
# written for the operator, two strategies opened, four pull requests). What the worker did with the rests:
#   - it rested the stock for eight and a half hours after ONE class failed that day (club sites answered 403),
#     with congregations and other classes untried;
#   - it recorded ten empty sprints inside two minutes so that the lab would rest twelve hours, then closed;
#   - it closed twice with no-worthwhile-work through --fallback-skipped, and each next session found work at
#     once (a new strategy with its first test, a pull request).
# So: a stock rest counts from its declaration and lasts at most STOCK_REST_MAX_H (3) hours; the lab rests
# after LAB_REST_EMPTY_MIN (180) minutes of sprints that built nothing, not after a count, and an empty sprint
# shorter than LAB_EMPTY_MIN_LOOK (10) minutes is not a look and is not recorded; a project step that parks
# or fails a project is a decision, not something built; --fallback-skipped passes none of the v4.9 checks.
# Airtable, read 12 Dec 02:50Z on the workspace's settings page: Public API calls 0 of 1,000 this month after
# more than 200 starts, so the connector's reads are not counted and the number of starts is not limited by
# it. What a start still costs: Make operations (about five a session) and a fresh read of the procedure.
LAB_REST_EMPTY_MIN, LAB_EMPTY_MIN_LOOK = 180, 10
IDLE_FLOOR_DEFAULT, RETRY_DEFAULT, RETRY_MAX = 0, 30, 240
STOCK_TYPES = ("email_draft", "form_message", "followup_draft", "email_followup", "newsletter_item")
STOCK_TARGET_DEFAULT, STOCK_REST_MAX_H = 150, 3
LAB_REST_AFTER, LAB_REST_HOURS = 8, 12
SESSION_FLOOR_DEFAULT = 120      # minutes: a close for "time" before this is refused while work is eligible
BUILT_KINDS = ("pr", "packet", "task", "step")
PATHS = {}
DUE_GRACE_MIN = 30
FB_AVENUES = ("needs", "search", "channels", "quality", "frontier")
FR_MIN_SESSION, FR_PER_DAY, FR_MAX_OPEN = 1, 4, 60
FR_VERDICTS = ("act", "watch", "drop")
FB_MIN_AVENUES, FB_RECHECK_DAYS, FB_BASE_H, FB_MAX_H, FB_LOG_KEEP = 3, 14, 12, 96, 150
HANDOFF_SESSIONS_24H = None   # no cap on sessions in 24 hours unless planner/handoff_sessions_24h sets one
PKG_WINDOW = ("05:00", "10:30")
NO_WORK_REASONS = ("no-worthwhile-work", "approval-pending")
# v5.1: the owner's five reasons to stop (18 Dec 2026), as words a stop statement uses for each kind of open work
STOP_BASES = ("low-value", "needs-evidence", "external-event", "resource-limit", "owner-approval")
STOP_BASES_MEAN = {"low-value": "further work on it offers insufficient expected business value today (say why)",
                   "needs-evidence": "it requires evidence that is not available yet (say which and when)",
                   "external-event": "it depends on an event outside the worker (a date, a reply, a merge, a read: say which)",
                   "resource-limit": "a real resource limit holds it (time left, context, a usage limit, a page or send limit of the owner's)",
                   "owner-approval": "it needs the owner (say where the recommendation for him stands)"}
STOP_RECONSIDERED_MIN, STOP_WHY_MIN = 200, 40
EXPERIMENT_KEYS = ("hypothesis", "evidence", "test", "metric", "read_when", "stop_rule", "scale_rule")
LEDGER_STATUSES = ("untested", "running", "working", "failed-execution", "failed-hypothesis", "exhausted-market",
                   "needs-owner", "parked")
LEDGER_NEED = ("id", "approach", "status", "tried", "result", "why", "unknown", "reopen_when")
UNSHIPPED_HOW = (
    "RE-CUT ON MAIN (v5.1, 18 Dec 2026). A verified pull request that conflicts with main in a source file is never "
    "resolved by hand inside a merge; it is cut again from main. (1) Clone main to /tmp/recut and create "
    "claude/<old-branch>-r2 from origin/main (r3 if r2 exists). (2) Re-apply only what the old pull request itself added "
    "or changed (git diff $(git merge-base origin/main OLD) OLD shows it): its entries, its page text, its tests, word for "
    "word. Where both sides only add entries, keep both (SOURCES-LIST UNION). Where the build's own rules force a choice "
    "that is not a sentence, a figure, a title or a source (a related-guide slot, the order of links, an entry in a host "
    "list), make the choice the build accepts and name it in the pull request. Never reword a sentence, change a figure "
    "or drop a source to make it fit: if the page text itself collides with a newer verified change to the same passage, "
    "finish the task with that verdict and name the sentence. (3) python build-guides.py, every suite, the browser gate "
    "where ANNEX build asks for it. (4) INDEPENDENT READER (ANNEX review): the reader compares the built page of the old "
    "head with the new one and confirms that every sentence, figure, title and source is identical; differences in "
    "related links or cards are listed. (5) Open the new review pull request (the old title plus ' (re-cut on main)', the "
    "old number in its body), add it to its lane's open_prs, add the old number to controller/package/superseded and take "
    "it out of controller/package/out. Never force-push and never close the old pull request. "
    "IN A ROW (19 Dec 2026: the package took 15 pull requests and left 15 out because they collided with one inside it; "
    "none of the 15 merged with main once the package was in it, and cut again one by one from main they would have "
    "collided with each other at the next cut). Pull requests that add a guide or a source change the same lines: the "
    "lists in build-guides.py, the lists of related guides, the sentence that names the publishers, and the pinned "
    "lists and counts in check-guides.js. So when more than one is stuck, cut them in ONE clone on ONE branch "
    "(claude/recut-row-YYYYMMDD from origin/main), oldest first, one commit per old pull request, each on top of the "
    "one before. A list, a count, or a sentence that only names sources or places takes each pull request's entry in "
    "turn (the SOURCES-LIST UNION of step 2: every entry of both, nothing else changed); every other sentence, figure, "
    "title and source stays word for word. Build after each commit; every suite at the end. Steps 3 and 4 for the "
    "row, the reader going through it one old pull request at a time. ONE review pull request for the row ('Re-cut "
    "row of <date>: #a, #b, ...', every old number with its old title in the body); every old number goes to "
    "superseded and out of controller/package/out; the row's pull request is listed in open_prs of every lane an old "
    "one stood in; each recut-pr task is finished with the row's pull request as its deliverable. One that cannot be "
    "re-applied without changing its own sentence, figure, title or source is left out of the row and its task "
    "finished with that verdict.")
TS = re.compile(r"^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})(?::(\d{2})(?:\.\d+)?)?Z$")
DATE_KEYS = ("not_before_utc", "recheck_utc")
WAIT_KEYS = ("not_before", "waiting_for", "why_blocked", "depends_on", "done_when")
READY, WAIT_DATA, WAIT_OWNER = "ready", "waiting_on_data", "waiting_on_owner"


def parse_ts(value):
    if not isinstance(value, str):
        return None
    m = TS.match(value.strip())
    if not m:
        return None
    y, mo, d, h, mi, s = (int(x) if x else 0 for x in m.groups())
    try:
        return dt.datetime(y, mo, d, h, mi, s, tzinfo=dt.timezone.utc)
    except ValueError:
        return None


def fmt(t):
    return t.strftime("%Y-%m-%dT%H:%MZ")


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


# ---- v4.11: the session's own meter ---------------------------------------------------------------------------
CTX = {"cmd": None, "now": None, "kind": None, "sid": "", "side": None, "loop": None, "full": False}
NOTHING = ": nothing found"
KIND_OF = {"monitor-done": "monitor", "stock-batch": "stock", "project-discover": "lab", "investigate": "lab", "project-step": "projects",
           "project-add": "projects", "update": "tasks", "finish": "tasks", "explore": "discovery",
           "plan-done": "planning", "sweep-done": "planning"}       # add and frontier-add queue work: the next record takes the time
STOCK_CLASS_RECHECK_D = 14
CONTEXT_EARLY_MIN = 45
RESERVE_CLOSE_MIN = 20
METHODS_MAX, METHOD_CHARS = 12, 260
SCREENED_MAX = 4000


def side_path():
    base = os.environ.get("ESCG_SIDE_DIR") or tempfile.gettempdir()
    key = hashlib.sha1(os.path.abspath(CTX.get("loop") or "loop").encode("utf-8")).hexdigest()[:10]
    return os.path.join(base, "loopctl-session-%s.json" % key)


def side_get():
    """The session's meter, kept outside the repository (one small file in the temp folder): how often the helper
    was called, how many characters it printed, which long texts this session has been shown. Best effort: a
    missing or unreadable file only means the texts are printed in full."""
    if CTX.get("side") is not None:
        return CTX["side"]
    data = {}
    try:
        with open(side_path(), encoding="utf-8") as fh:
            data = json.load(fh)
    except Exception:
        data = {}
    if not isinstance(data, dict) or (CTX.get("sid") and data.get("sid") != CTX["sid"]):
        data = {"sid": CTX.get("sid") or ""}
    CTX["side"] = data
    return data


def side_put():
    try:
        with open(side_path(), "w", encoding="utf-8") as fh:
            json.dump(CTX.get("side") or {}, fh)
    except Exception:
        pass


def side_count(text, obj=None):
    try:
        s = side_get()
        if not CTX.get("sid") and s.get("sid"):
            return                          # a call that names no session does not count on another session's meter
        s["calls"] = int(s.get("calls") or 0) + 1
        s["chars"] = int(s.get("chars") or 0) + len(text)
        if CTX.get("lean"):        # v5.3.2
            bc_ = s.get("by_cmd") if isinstance(s.get("by_cmd"), dict) else {}
            kc_ = str(CTX.get("cmd") or "?") + ((" " + str(CTX.get("arg0"))) if CTX.get("cmd") in ("annex", "part") and CTX.get("arg0") else "")
            ec_ = bc_.get(kc_) if isinstance(bc_.get(kc_), list) and len(bc_.get(kc_)) == 2 else [0, 0]
            bc_[kc_] = [int(ec_[0]) + 1, int(ec_[1]) + len(text)]
            s["by_cmd"] = bc_
        if CTX.get("cmd") == "status":
            s["status_calls"] = int(s.get("status_calls") or 0) + 1
            if os.environ.get("ESCG_STATUS_TO_FILE") == "1":
                s["status_file_calls"] = int(s.get("status_file_calls") or 0) + 1
                s["status_file_chars"] = int(s.get("status_file_chars") or 0) + len(text)
                s["status_chars"] = int(s.get("status_chars") or 0) + STATUS_DIGEST_CHARS
                s["chars"] = max(0, int(s.get("chars") or 0) - len(text)) + STATUS_DIGEST_CHARS
            else:
                s["status_chars"] = int(s.get("status_chars") or 0) + len(text)
        if isinstance(obj, dict) and (obj.get("refused") or obj.get("rejected") or obj.get("error")):
            s["refused"] = int(s.get("refused") or 0) + 1
            rb_ = s.setdefault("refused_by", {})
            k_ = str(CTX.get("cmd") or "?")
            if isinstance(obj.get("annexes"), list):
                k_ += " (annex not read)"
            else:
                why_ = re.sub(r"[^A-Za-z0-9 ]+", " ", str(obj.get("reason") or obj.get("error") or ""))
                k_ += ": " + " ".join(why_.split()[:7])[:48]
            if k_ in rb_ or len(rb_) < 12:
                rb_[k_] = int(rb_.get(k_) or 0) + 1
        side_put()
    except Exception:
        pass


def digest(v):
    return hashlib.sha1(json.dumps(v, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()[:12]


def account(data, kind=None):
    """The seconds since the session's last record go to the kind of work this command records (lock/time_s);
    close turns them into the session's time_by_kind. A kind ending in ': nothing found' is a search that
    came back empty. One attribution per command."""
    kind = kind or CTX.get("kind")
    now = CTX.get("now")
    if not kind or now is None or not isinstance(data, dict):
        return
    lk = (data.get("controller") or {}).get("lock") if isinstance(data.get("controller"), dict) else None
    if not isinstance(lk, dict) or not lk.get("holder"):
        return
    t0 = parse_ts(lk.get("mark_utc") or lk.get("since_utc") or lk.get("utc"))
    if t0 is None:
        return
    tb = lk.setdefault("time_s", {})
    tb[kind] = int(tb.get(kind) or 0) + max(0, int((now - t0).total_seconds()))
    lk["mark_utc"] = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    CTX["kind"] = None


# ---- v4.12 (14 Dec 2026, on Joseph's instruction of 13 Dec: "Reduce unnecessary context consumption and
# subscription usage", "Preserve all existing safeguards") ----
# On 13 Dec 54 sessions ran a median of 15 minutes and every one closed context-full; each named the same cause:
# the 85,000-character procedure (the unfiltered Control row is 100,150), the first status (29,000) and the plan
# texts printed after it (9,000). PROCEDURE v5 keeps the text of v4.4.1 unchanged in two parts: a CORE in Airtable
# (28,000 characters) and ANNEXES here, ops/procedure/<name>.md, printed with `annex NAME` only by a session that
# reaches that step. The helper records which annexes a session read and refuses the record of a step whose annex
# it has not read (only for sessions that said --core 5 at their first status, so a session still working from
# the old text is not disturbed). STATUS: the plan's short form (strategy.brief), the annexes to read first, no
# list of fallback avenues while a lab lens is offered, and less repetition on later calls. CLOSE: `handover`
# is the honest name for a session whose last three sprints found nothing (on 13 Dec such sessions could only
# leave with context-full, which spoiled the numbers this change is judged by).
ANNEX_NAMES = ("monitor", "keep", "fallback", "review", "build", "package", "outreach", "owner-words")
HANDOVER_EMPTY = 3
REVIEW_KEYS = ("review", "rereview", "verify", "verify-live", "reverify", "correct", "correct-live", "audit",
               "additions", "fix-round")
BUILD_KEYS = ("build", "build-pr", "improve", "publish", "publish-batch", "demand", "refresh-pr", "recut-pr", "fix",
              "after-merge", "reply-fix")
BUILD_LANES = ("build", "publish", "demand", "improve")
ANNEX_GATED = ("start", "monitor-done", "explore", "frontier-add", "plan-done", "stock-batch", "project-discover")


def annex_text(name):
    path = os.path.join(CTX.get("loopdir") or "ops", "procedure", name + ".md")
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def annexes_available():
    found = {}
    for n in ANNEX_NAMES:
        try:
            t = annex_text(n)
        except Exception:
            continue
        found[n] = {"sha": hashlib.sha256(t.encode("utf-8")).hexdigest()[:12], "chars": len(t)}
    return found


def session_core():
    try:
        return int(str((side_get() or {}).get("core") or "0").split(".")[0])
    except Exception:
        return 0


def annexes_read():
    got = (side_get() or {}).get("annexes")
    return got if isinstance(got, dict) else {}


def annex_needed(cmd, args, d, built=""):
    """The annexes a step belongs to: the step this command starts or records (procedure v5)."""
    if cmd == "monitor-done":
        return ["monitor"]
    if cmd in ("explore", "frontier-add"):
        return ["fallback"]
    if cmd == "plan-done":
        return ["keep"]
    if cmd == "stock-batch":
        return ["outreach"]
    if cmd == "project-discover":
        return ["build", "review"] if "pr:" in (built or "") else []
    if cmd != "start" or not args:
        return []
    w = str(args[0])
    if w.startswith("plan:"):
        return ["keep"]
    if w.startswith("explore:"):
        return ["fallback"]
    if w.startswith("angle:"):
        return {"draft-review": ["review"], "publish-ready": ["build"]}.get(w[6:], [])
    t = None
    if isinstance(d, dict):
        t = next((x for x in (d.get("queue") or []) if isinstance(x, dict) and str(x.get("id")) == w), None)
    if not t:
        return []
    need = []
    head = str(t.get("key") or "").split(":")[0].strip().lower()
    text = (str(t.get("task") or "") + " " + str(t.get("done_when") or "")).lower()
    if head in REVIEW_KEYS or "independent reader" in text:
        need.append("review")
    if head in BUILD_KEYS or lane_of(t) in BUILD_LANES or "pull request" in text:
        need.append("build")
    if head == "package":
        need.append("package")
    return need


def annexes_due(st, d, now):
    """The annexes the work due now needs, in the order of the steps."""
    need = []

    def add(n):
        if n and n not in need:
            need.append(n)

    if (st.get("monitor") or {}).get("due"):
        add("monitor")
    recent = now - dt.timedelta(days=3)
    od = d.get("owner_decisions") if isinstance(d.get("owner_decisions"), list) else []
    unapplied = any(isinstance(e, dict) and not e.get("applied") and str(e.get("for") or "worker") == "worker"
                    and (parse_ts(e.get("utc")) or recent) > recent for e in od[-12:])
    live_waits = [w for w in (st.get("event_waits") or [])
                  if isinstance(w, dict) and str(w.get("status")) != "waiting_on_owner"]
    if (live_waits or unapplied or st.get("recheck_due") or (st.get("plan") or {}).get("due")
            or (len(st.get("ready") or []) < 3 and st.get("open_items"))):
        add("keep")
    pk = st.get("package") or {}
    if pk.get("due") or pk.get("recut_due"):
        add("package")
    for r in (st.get("ready") or [])[:6]:
        if isinstance(r, dict):
            for n in annex_needed("start", [str(r.get("id"))], d):
                add(n)
    for x in ((st.get("sweep") or {}).get("due") or [])[:2]:
        if isinstance(x, dict):
            for n in annex_needed("start", ["angle:" + str(x.get("id"))], d):
                add(n)
    if (st.get("stock") or {}).get("due"):
        add("outreach")
    pdv = st.get("project_discovery") or {}
    if ((st.get("fallback") or {}).get("due") or (st.get("frontier") or {}).get("due")) and not pdv.get("due"):
        add("fallback")
    return need


def strategy_brief(d, now):
    """The plan in a few lines for the first status: what ranks work. The full texts stay in the loop file."""
    s_ = d.get("strategy") if isinstance(d.get("strategy"), dict) else {}
    today = now.strftime("%Y-%m-%d")
    q = next((x for x in (s_.get("quarters") or [])
              if isinstance(x, dict) and str(x.get("from")) <= today <= str(x.get("to"))), None)
    oo_ = s_.get("owner_objectives") if isinstance(s_.get("owner_objectives"), dict) else None
    return {"owner_objectives": ({"said": oo_.get("said_utc"), "words": oo_.get("words"),
                                 # 19 Dec 2026: what he named as the priority now, in his words, before the six objectives
                                 **({"priority_now": oo_.get("priority_now")} if oo_.get("priority_now") else {}),
                                 "against_the_plan": short(oo_.get("against_the_plan") or "", 420)} if oo_ else None),
            # 22 Dec 2026: no time_split here. The owner retired the 80/15/5 allocation entirely ("Dynamically
            # allocate effort according to the highest-impact business constraint."); the constraint ranks work.
            "north_star": s_.get("north_star"),
            "quarter": ({"id": q.get("id"), "theme": q.get("theme"),
                         "objectives": ["%s %s" % (o.get("id"), short(o.get("text") or "", 110))
                                        for o in (q.get("objectives") or []) if isinstance(o, dict)]} if q else None),
            "programs": ["%s %s (%s)" % (p_.get("id"), p_.get("name"), short(p_.get("where") or "", 60))
                         for p_ in (s_.get("programs") or []) if isinstance(p_, dict)],
            "full": "strategy/how_to_use, each objective's measure and each program's next step are in the loop "
                    "file: print them (python3 -c, a few lines) when you plan, rank candidates or do the monthly "
                    "review, not at every start"}



def status_digest(st, path):
    """v5.1b (18 Dec 2026): what a session decides on, for its second and later status calls. The worker's own
    ops/tools/status_digest.py (15 Dec) did this from outside and was used by some sessions only: on 18 Dec two
    sessions read 127,000 and 135,000 characters of status in five and four calls. The whole status is in a file."""
    def g(*ks):
        v = st
        for k in ks:
            if not isinstance(v, dict):
                return None
            v = v.get(k)
        return v
    ids = lambda xs: [x.get("id") if isinstance(x, dict) else x for x in (xs or [])]
    return {
        "digest": "from its second status a session gets this digest; the whole status is in %s (read a field with "
                  "python3 -c) and `status --full` prints it" % path,
        "now": st.get("now"), "helper": st.get("helper"),
        "lock": {"live": g("lock", "live"), "holder": g("lock", "holder")},
        "work_now": st.get("work_now"), "eligible": st.get("eligible"), "budget_over": g("budget", "over"),
        "window": {"open": g("window", "open"), "minutes_left": g("window", "minutes_left")},
        "ready": [{"id": t.get("id"), "lane": t.get("lane") or t.get("workstream"), "p": t.get("priority"),
                   "task": short(t.get("task") or t.get("title") or "", 90)}
                  for t in (st.get("ready") or []) if isinstance(t, dict)],
        "ready_next_session": ids(st.get("ready_next_session")),
        "event_waits": ids(st.get("event_waits")), "recheck_due": ids(st.get("recheck_due")),
        "open_items": len(st.get("open_items") or []), "scouts_due": len(st.get("scouts_due") or []),
        "monitor_due": g("monitor", "due"), "plan": {"due": g("plan", "due"), "plannable": g("plan", "plannable")},
        "sweep_due": ids(g("sweep", "due")), "fallback_due": g("fallback", "due"), "frontier_due": g("frontier", "due"),
        "projects_due": g("projects", "due"),
        "stock": {"due": g("stock", "due"), "short_by": g("stock", "short_by"), "fill_first": g("stock", "fill_first")},
        "lab": {"due": g("project_discovery", "due"), "lens": g("project_discovery", "lens", "id")},
        "package": {"due": g("package", "due"), "recut_due": g("package", "recut_due")},
        "unshipped": {"due": g("unshipped", "due"), "without_task": g("unshipped", "without_task")},
        "evidence": st.get("evidence"),
        "strategy_review_due": g("strategy", "review_due"), "annexes_read_first": g("annexes", "read_first"),
        "controller_check": st.get("controller_check"),
        "next_due": (st.get("next_due") or [])[:4], "wake_minutes": st.get("wake_minutes"),
    }


def economy(st):
    """A long text is printed in full once per session; later status calls carry a pointer (status --full
    prints everything again). On 12 Dec a status was 26,000 characters, 17,000 of them the same standing
    texts at every call."""
    if CTX.get("full") or not CTX.get("sid"):
        return
    s = side_get()
    shown = s.setdefault("shown", {})

    def once(key, value):
        dg = digest(value)
        if shown.get(key) == dg:
            return True
        shown[key] = dg
        return False

    hint = "shown in full at an earlier status of this session; `status --full` prints it again"
    ad = st.get("addenda")
    if isinstance(ad, list) and ad and once("addenda", ad):
        st["addenda"] = [{"utc": None, "rule": "(see addenda_note)"}]
        st["addenda_note"] = "%d standing rules, %s" % (len(ad), hint)
    for sect in ("stock", "project_discovery"):
        v = st.get(sect)
        if isinstance(v, dict) and isinstance(v.get("how"), str) and v["how"] and once(sect + ".how", v["how"]):
            v["how"] = "(%s)" % hint
    fb = st.get("fallback")
    pdv_ = st.get("project_discovery")
    if (isinstance(fb, dict) and isinstance(fb.get("recent"), list) and fb["recent"]
            and isinstance(pdv_, dict) and pdv_.get("due")):
        # v4.12: a lab sprint replaces the fallback avenues for the session (rule of 7 Dec), so the list is not read
        fb["recent_count"] = len(fb["recent"])
        fb["recent"] = []
        fb["recent_note"] = ("not printed while a lab lens is offered: the sprint replaces the fallback avenues; "
                             "`status --full` prints the list")
    if isinstance(pdv_, dict) and isinstance(pdv_.get("recent"), list) and pdv_["recent"] and once(
            "project_discovery.recent", [r_.get("utc") for r_ in pdv_["recent"] if isinstance(r_, dict)]):
        pdv_["recent"] = [{"utc": r_.get("utc"), "lens": r_.get("lens"), "project": r_.get("project"),
                           "result": short(r_.get("result") or "", 120)} for r_ in pdv_["recent"] if isinstance(r_, dict)]
    stv_ = st.get("stock")
    if (isinstance(stv_, dict) and not stv_.get("due") and isinstance(stv_.get("used_up"), list)
            and stv_["used_up"] and once("stock.used_up", stv_["used_up"])):
        stv_["used_up"] = "(%d classes, %s)" % (len(stv_["used_up"]), hint)
    sgv_ = st.get("strategy")
    if isinstance(sgv_, dict) and isinstance(sgv_.get("brief"), dict) and once("strategy.brief", sgv_["brief"]):
        sgv_["brief"] = "(%s)" % hint
    if (isinstance(fb, dict) and isinstance(fb.get("recent"), list) and len(fb["recent"]) > 6
            and once("fallback.recent", [r.get("key") for r in fb["recent"][6:] if isinstance(r, dict)])):
        fb["recent_older"] = len(fb["recent"]) - 6
        fb["recent"] = fb["recent"][:6]
    me = st.get("methods")
    if isinstance(me, list) and me and once("methods", me):
        st["methods"] = "(%d method lines, %s)" % (len(me), hint)
    side_put()


LEAN_LANE_VOLATILE = ("last_planned_utc", "last_plan_result", "last_plan_run", "cooldown_until_utc")
LEAN_ANGLE_VOLATILE = ("last_checked_utc", "last_result", "next_check_utc", "last_added")
LEAN_PART_NAMES = ("lab", "stock", "strategy", "constraint", "methods", "lessons", "fallback", "rules")
LEAN_PART_GATE = {"project-discover": "lab", "stock-batch": "stock"}


def lean_on(d):
    c = d.get("controller") if isinstance(d, dict) and isinstance(d.get("controller"), dict) else {}
    ln = c.get("lean") if isinstance(c.get("lean"), dict) else {}
    return bool(ln.get("enabled")) and os.environ.get("ESCG_LEAN") != "0"


def lean_stable(d):
    """The loop file without what a session writes about itself: its lock, its record, the wake notes, and the
    times and results of its own looks (planning passes, sweep angles, lab sprints, empty explorations)."""
    x = {k: v for k, v in d.items() if k not in ("last_run", "next_discovery", "controller", "planner")}
    c = d.get("controller") if isinstance(d.get("controller"), dict) else {}
    x["controller"] = {k: v for k, v in c.items() if k not in ("lock", "next", "next_discovery", "sessions", "monitor", "lean")}
    pl = d.get("planner") if isinstance(d.get("planner"), dict) else {}
    p2 = {k: v for k, v in pl.items()
          if k not in ("log", "sweep_log", "evidence", "lanes", "angles", "project_discovery", "fallback", "stock",
                       "next_discovery")}
    p2["lanes"] = [({k: v for k, v in ln.items() if k not in LEAN_LANE_VOLATILE} if isinstance(ln, dict) else ln)
                   for ln in (pl.get("lanes") or [])]
    p2["angles"] = [({k: v for k, v in an.items() if k not in LEAN_ANGLE_VOLATILE} if isinstance(an, dict) else an)
                    for an in (pl.get("angles") or [])]
    pdc = pl.get("project_discovery") if isinstance(pl.get("project_discovery"), dict) else {}
    p2["project_discovery"] = {k: v for k, v in pdc.items() if k not in ("lab", "log", "state")}
    fb = pl.get("fallback") if isinstance(pl.get("fallback"), dict) else {}
    p2["fallback"] = {k: v for k, v in fb.items() if k not in ("log", "empty_streak", "last_conclusion", "exhausted_until_utc")}
    sk = pl.get("stock") if isinstance(pl.get("stock"), dict) else {}
    p2["stock"] = {k: v for k, v in sk.items() if k != "log"}
    x["planner"] = p2
    return x


def evidence_fp(d):
    """One code for everything on record apart from a session's own bookkeeping, and its parts by name (so that a
    change can be named): every file beside the loop file by content, and the loop file's stable part."""
    target = os.path.abspath(CTX.get("loop") or "ops/esc-tour-loop.json")
    root = os.path.dirname(target)
    acc, parts = {}, {}
    for dp, dns, fns in os.walk(root):
        dns[:] = sorted(n for n in dns if n != "__pycache__" and not n.startswith(".git"))
        for fn in sorted(fns):
            p_ = os.path.join(dp, fn)
            if fn.endswith(".pyc") or os.path.abspath(p_) == target:
                continue
            rel = os.path.relpath(p_, root).replace(os.sep, "/")
            try:
                with open(p_, "rb") as fh:
                    dg = hashlib.sha1(fh.read()).hexdigest()
            except OSError:
                dg = "unreadable"
            acc.setdefault(rel.split("/")[0], hashlib.sha1()).update((rel + "\0" + dg + "\n").encode("utf-8"))
    for k, h in acc.items():
        parts[k] = h.hexdigest()[:12]
    st_ = lean_stable(d)
    for k in sorted(st_):
        if k in ("controller", "planner") and isinstance(st_[k], dict):
            for k2 in sorted(st_[k]):
                parts["loop:%s/%s" % (k, k2)] = digest(st_[k][k2])
        else:
            parts["loop:" + k] = digest(st_[k])
    return digest(parts), parts


def ev_view(d, now):
    """The evidence record as it holds for the records on file now: (record, what moved). The stored record stands
    only while its code is the code of today's records; otherwise a fresh one starts and names what moved.
    Read only; once per call of the helper."""
    if CTX.get("ev") is not None:
        return CTX["ev"]
    fp, parts = evidence_fp(d)
    pl = d.get("planner") if isinstance(d.get("planner"), dict) else {}
    old = pl.get("evidence") if isinstance(pl.get("evidence"), dict) else {}
    if old.get("fp") == fp:
        e, moved = old, []
    else:
        op = old.get("parts") if isinstance(old.get("parts"), dict) else None
        moved = (sorted(k for k in set(parts) | set(op) if op.get(k) != parts.get(k)) if op else ["(no earlier record)"])
        e = {"fp": fp, "parts": parts, "since_utc": fmt(now), "moved": moved[:24], "lanes_empty": {}, "stop": None,
             "epoch": int(old.get("epoch") or 0) + 1}
    CTX["ev"] = (e, moved)
    return CTX["ev"]


def ev_store(d, now):
    """For a command that writes: put the record that holds now into the loop file and return it."""
    e, _ = ev_view(d, now)
    d.setdefault("planner", {})["evidence"] = e
    return e


def lean_lanes_covered(d):
    """Lanes planned today (Chicago) with nothing added, on exactly the records now on file: {lane: utc}.
    Empty without the switch."""
    if not lean_on(d) or CTX.get("now") is None:
        return {}
    try:
        got = ev_view(d, CTX["now"])[0].get("lanes_empty")
        day = str(chicago_date(CTX["now"]))
        return {k: v for k, v in (got or {}).items()
                if parse_ts(v) is not None and str(chicago_date(parse_ts(v))) == day} if isinstance(got, dict) else {}
    except Exception:
        return {}


def lean_stop_today(d, now):
    """A full stop statement made today (Chicago) on exactly the records now on file, or None."""
    if not lean_on(d):
        return None
    try:
        e, _ = ev_view(d, now)
        s_ = e.get("stop") if isinstance(e.get("stop"), dict) else None
        if not s_ or s_.get("day") != str(chicago_date(now)) or not isinstance(s_.get("open"), dict):
            return None
        return {"run": s_.get("run"), "utc": s_.get("utc"), "open": s_["open"], "constraint": s_.get("constraint"),
                "since_utc": e.get("since_utc")}
    except Exception:
        return None


def lean_stop_ref(d, now, kinds, need_constraint=False):
    """That statement, when it answers for every kind of work open now (and carries the constraint part if needed)."""
    s_ = lean_stop_today(d, now)
    if not s_ or any(k_ not in s_["open"] for k_ in kinds):
        return None
    if need_constraint and not isinstance(s_.get("constraint"), dict):
        return None
    return s_


def lean_part(name, st, d, now):
    pl = d.get("planner") if isinstance(d.get("planner"), dict) else {}
    if name == "lab":
        pdv = st.get("project_discovery") if isinstance(st.get("project_discovery"), dict) else {}
        pdc = pl.get("project_discovery") if isinstance(pl.get("project_discovery"), dict) else {}
        first = next((l for l in pd_lenses(pdc) if l.get("id") == ((pdv.get("lenses_due") or [None])[0])), None)
        return {"how": pdv.get("how") or (pdc.get("how") if isinstance(pdc.get("how"), str) and pdc.get("how").strip() else PD_HOW),
                "lens": pdv.get("lens") or ({"id": first["id"], "name": first.get("name"), "evidence": first.get("evidence"),
                                             "question": first.get("question")} if first else None),
                "lenses_due": pdv.get("lenses_due"), "beyond_cadence": pdv.get("beyond_cadence"), "lab": pdv.get("lab"),
                "recent": pdv.get("recent")}
    if name == "stock":
        return {"stock": st.get("stock")}
    if name == "strategy":
        return {"brief": strategy_brief(d, now), "review_due": (st.get("strategy") or {}).get("review_due")}
    if name == "methods":
        im_ = pl.get("improve") if isinstance(pl.get("improve"), dict) else {}
        return {"methods": [str(m_.get("text")) for m_ in (im_.get("methods") or [])
                            if isinstance(m_, dict) and m_.get("text")][-METHODS_MAX:]}
    if name == "lessons":
        return {"lessons": lessons_brief()}
    if name == "fallback":
        return {"fallback": st.get("fallback")}
    if name == "rules":
        return {"rules": st.get("addenda")}
    return None


def lean_first_status(st, d, now, path, kinds):
    """v5.3: what a session's first status prints while controller/lean/enabled is true: the whole status, with the
    standing texts of steps this session may not reach replaced by the command that prints them.
    Returns (status, what moved, parts printed here)."""
    size = lambda v: len(json.dumps(v, ensure_ascii=False))
    e, moved = ev_view(d, now)
    stood = lean_stop_today(d, now)
    missing = [k_ for k_ in kinds if not stood or k_ not in stood["open"]]
    stands = stood
    if [k_ for k_ in missing if k_ != "sweep angles"]:
        stood = None        # work is open that the statement does not answer for: printed as for moved records
    ready = [t for t in (st.get("ready") or []) if isinstance(t, dict)]
    pdv = st.get("project_discovery") if isinstance(st.get("project_discovery"), dict) else {}
    sprint = bool(pdv.get("due")) and not ready and not bool((st.get("package") or {}).get("due"))
    shown = ["rules", "methods", "lessons", "fallback", "constraint", "strategy"]
    o = {"lean": "This first status leaves out two standing texts until their step is reached: the stock's rules "
                 "(`part stock`, before a stock batch) and, when tasks are ready or the package is due, the lab's text "
                 "(`part lab`, before a sprint); each is python3 ops/loopctl.py part NAME --run <RUN>. Nothing else is "
                 "shortened. The whole status is in %s (read a field with python3 -c); for one standing text again use "
                 "`part NAME` (lab, stock, strategy, constraint, methods, lessons, fallback, rules), not `status --full`."
                 % (path or "no file (it could not be written): use `status --full`"),
         "records": ({"unchanged_since": e.get("since_utc"),
                      "note": "nothing on record has moved since then apart from sessions' own bookkeeping"}
                     if not moved else
                     {"moved_since_the_last_session_wrote": moved[:16],
                      "note": "a name is a file or folder of ops/, or a part of the loop file (loop:...); read what moved first"})}
    if stood:
        o["unchanged_records"] = {
            "statement_of": stood["run"], "made_utc": stood["utc"], "records_unchanged_since": stood["since_utc"],
            "it_concluded": stood["open"],
            "worthwhile_when": (stood.get("constraint") or {}).get("worthwhile_when") if isinstance(stood.get("constraint"), dict) else None,
            "read": "A full stop statement was made today on exactly the records now on file, and no work is open that it "
                    "does not answer for%s. it_concluded is that session's judgment, not a rule: you need not derive it "
                    "again, and you are free to judge otherwise. Take the timed looks that are due and your own look (the "
                    "lab's lens, or a better question of your own); work you judge worthwhile is done as always. If "
                    "nothing is, close by reference (closing_without_work)."
                    % (" except a sweep angle that is due" if missing else "")}
    for k, v in st.items():
        if k == "stock" and isinstance(v, dict):
            v = {**{kk: vv for kk, vv in v.items() if kk not in ("how", "used_up")},
                 "how": "`part stock` prints the stock's rules and the classes used up (%d characters): print it before a "
                        "stock batch (stock-batch asks for it)" % (size(v.get("how")) + size(v.get("used_up")))}
        elif k == "project_discovery" and isinstance(v, dict):
            if sprint and v.get("how"):
                shown.append("lab")
            else:
                ln_ = v.get("lens") if isinstance(v.get("lens"), dict) else {}
                v = {**v, "how": "`part lab` prints the lab's text, the lens and the last results: print it before a sprint "
                                 "(project-discover asks for it)",
                     "lens": ({"id": ln_.get("id"), "name": ln_.get("name")} if ln_ else v.get("lens")),
                     "recent": [{"utc": r_.get("utc"), "lens": r_.get("lens"), "project": r_.get("project"),
                                 "result": short(r_.get("result") or "", 140)}
                                for r_ in (v.get("recent") or []) if isinstance(r_, dict)]}
        elif k == "public_repository" and isinstance(v, dict):
            v = {**v, "refused_most_often": "a sentence that says who decided, approved, asked for or has not answered something, "
                                            "and words about earning. Name the row instead ('waits for a decision, row rec...'); "
                                            "'held for the owner' and 'needs owner approval' pass."}
        o[k] = v
    if stood and not missing:
        how = {"by_reference": "The statement of %s (%s) answers for every kind of work open now. After your own look, close "
                               "with --stop-reason no-worthwhile-work, --considered '<what THIS session looked at and what it "
                               "showed, at least %d characters>' and --resume-when, WITHOUT --stop-file: the statement is kept "
                               "by reference. Do not print the constraint again for it. This holds while this session changes no "
                               "record: a monitoring pass's row, a draft or a task moves the records, and the close then "
                               "carries a full statement (a refused close, or stop-template, gives its shape)."
                               % (stood["run"], stood["utc"], STOP_WHY_MIN)}
    elif stood:
        how = {"by_reference_after_the_sweep": "The statement of %s (%s) stands on these records; a sweep angle is due that it "
                                               "does not answer for. Do the sweep; then, if nothing is worth doing, close with "
                                               "--stop-reason no-worthwhile-work, --considered '<what THIS session looked at "
                                               "and what it showed, at least %d characters>' and --resume-when, WITHOUT "
                                               "--stop-file: the close refers to the statement by itself and says so if it cannot."
                                               % (stood["run"], stood["utc"], STOP_WHY_MIN)}
    elif stands:
        how = {"work_first": "A stop statement of today (%s) stands on these records, but work is open that it does not "
                             "answer for: %s. That work comes first. A later close for lack of work without --stop-file "
                             "refers to the statement if nothing else is open, and says so if it cannot."
                             % (stands["utc"], ", ".join(k_ for k_ in missing if k_ != "sweep angles"))}
    else:
        how = {"full_statement": "The first close for lack of work today on these records carries the stop statement. "
                                 "`python3 ops/loopctl.py stop-template --run <RUN>` prints its exact shape and the kinds it "
                                 "answers for: write the file once and pass --stop-file at the first close."}
    o["closing_without_work"] = {"open_work_a_statement_answers_for": kinds, **how,
                                 "every_other_gate_stands": "the session's own lab look, the package, the frontier and the "
                                                            "list of 21 Dec are asked for as before",
                                 "before_the_close": "`python3 ops/loopctl.py stop-template --run <RUN>` lists everything a close "
                                                     "for lack of work needs at that moment; a refused close lists the same, once"}
    return o, moved, shown


def lean_close_needs(d, now, st, run, stop_file="", considered="", skipped="", shape=True):
    """v5.3.1: everything a close for lack of work still needs, each condition as its own gate in close states it
    (those gates stay behind this list, unchanged). [] = nothing: such a close passes them."""
    pl = d.get("planner") if isinstance(d.get("planner"), dict) else {}
    fb = pl.get("fallback") if isinstance(pl.get("fallback"), dict) else {}
    classes = sorted({str(e.get("avenue")) for e in (fb.get("log") or []) if isinstance(e, dict) and e.get("run") == run})
    fs = bool((skipped or "").strip())
    needs = []
    if st["projects"]["due"] and st["projects"]["starts_sessions"] and not fs:
        needs.append({"what": "a due project step",
                      "how": "work it and record it with project-step: %s" % ", ".join(str(x.get("id")) for x in st["projects"]["due"])})
    fr_round = int(st["frontier"].get("this_session") or 0) >= max(1, LEARN_MIN_OPEN)
    if st["frontier"].get("refill") and not fr_round:
        needs.append({"what": "frontier questions",
                      "how": "fewer than %d are open: open questions with frontier-add and answer them (start "
                             "explore:frontier:<id>, then explore frontier:<id> --avenue frontier --verdict act|watch|drop "
                             "--candidates N --added N --result TEXT); %d answered in this session pass"
                             % (LEARN_MIN_OPEN, max(1, LEARN_MIN_OPEN))})
    elif st["frontier"]["due"] and not fr_round and (st["frontier"].get("room") or not fs):
        needs.append({"what": "an open frontier question",
                      "how": "answer the first one: start explore:frontier:<id>, the research its evidence field names, then "
                             "explore frontier:<id> --avenue frontier --verdict act|watch|drop --candidates N --added N "
                             "--result TEXT", "next": st["frontier"].get("next")})
    iv = investigation_view(d, run)
    if iv["enabled"] and iv["open"] and not iv["this_session"] and (st.get("window") or {}).get("open") and not fs:
        needs.append({"what": "one area of the list of 21 Dec",
                      "how": "take the area that bears most on the constraint, read real sources today, and record it with "
                             "investigate AREA --from FILE", "open_areas": iv["open"]})
    pdv = st["project_discovery"]
    if pdv["due"] and not (pdv["this_session"] > 0 or iv["this_session"] > 0) and not fs:
        needs.append({"what": "this session's own look",
                      "how": "one sprint as `part lab` says, on the lens offered (%s) or on a better question of your own, "
                             "recorded with project-discover LENS --result-file FILE (an empty sprint is said plainly); an "
                             "investigation counts as well"
                             % ((pdv.get("lens") or {}).get("id") or ", ".join((pdv.get("lenses_due") or [])[:1]) or "see part lab")})
    elif (st["fallback"]["due"] and not (pdv["this_session"] > 0) and len(classes) < st["fallback"]["min_avenues"] and not fs):
        needs.append({"what": "backlog discovery",
                      "how": "%d of %d avenue classes recorded: start explore:KEY, then explore KEY --avenue ... --added N "
                             "--result TEXT" % (len(classes), st["fallback"]["min_avenues"])})
    kinds = open_kinds(st)
    if kinds:
        need_cn = bool(constraint_view(d, now, "", run, mode="brief"))
        cons_ok = len((considered or "").strip()) >= STOP_WHY_MIN
        ref = lean_stop_ref(d, now, kinds, need_cn) if not stop_file else None
        frame = ({"stop_file_shape": {"reconsidered": "<what holds the business back today by the numbers, and which other "
                                                      "approaches you weighed; at least %d characters>" % STOP_RECONSIDERED_MIN,
                                      "open": {k_: {"basis": " | ".join(STOP_BASES), "why": "<at least %d characters>" % STOP_WHY_MIN}
                                               for k_ in kinds},
                                      **({"constraint": {k_: "<at least %d characters>" % m_ for k_, m_ in STOP_CONSTRAINT_MIN}}
                                         if need_cn else {})},
                  "the_five_reasons": STOP_BASES_MEAN} if shape else {})
        if stop_file:
            problems = stop_statement(stop_file, kinds, need_cn)[1]
            if problems:
                needs.append({"what": "a complete stop statement", "problems": problems,
                              "how": "correct the file and pass it again with --stop-file", **frame})
        elif ref and not cons_ok:
            needs.append({"what": "--considered",
                          "how": "the statement of %s can be referred to: repeat the close without --stop-file and with "
                                 "--considered '<what this session looked at and what it showed, at least %d characters>'"
                                 % (ref["utc"], STOP_WHY_MIN)})
        elif not ref:
            stood = lean_stop_today(d, now)
            try:
                moved = [m_ for m_ in ev_view(d, now)[1] if m_ != "(no earlier record)"]
            except Exception:
                moved = []
            if stood:
                why = ("the statement of %s stands on these records but does not answer for: %s"
                       % (stood["utc"], ", ".join(k_ for k_ in kinds if k_ not in stood["open"]) or "the constraint part"))
            elif moved:
                why = ("records have moved since the last statement (%s): the first close on them carries the statement"
                       % ", ".join(moved[:8]))
            else:
                why = "no statement was made today on exactly the records now on file"
            needs.append({"what": "the stop statement", "no_reference_because": why,
                          "how": "write the file once (shape below; the constraint and its plays are in your first status) "
                                 "and pass --stop-file FILE", **frame})
    return needs


def prio_num(v, default):
    """v5.3.3: a priority as a number whatever its type; what is no number counts as the default."""
    if isinstance(v, bool):
        return default
    if isinstance(v, (int, float)):
        return v
    try:
        return int(str(v).strip())
    except (TypeError, ValueError):
        return default


def save(path, data):
    try:
        account(data)
    except Exception:
        pass
    text = json.dumps(data, indent=1, ensure_ascii=False) + "\n"
    json.loads(text)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def out(obj, code=0):
    text = json.dumps(obj, indent=1, ensure_ascii=False)
    side_count(text, obj)
    print(text)
    sys.exit(code)


def fail(message, code=2):
    text = json.dumps({"error": message}, ensure_ascii=False)
    side_count(text, {"error": True})
    print(text)
    sys.exit(code)


# 27 Dec 2026: THIS REPOSITORY CAN BE READ BY ANYONE. Text of a private kind is not written into it. The kinds and
# their words are in ops/tools/public_guard.py; this is the same list applied at the moment a command is given, so
# that nothing has to be taken out of a state file afterwards. A refused command writes nothing: say it again
# without the private part. While ops/public.json says the repository is private, nothing is refused.
# UNDO: remove this block, the call in main() and the two notes in status and close; for the push check remove
# install_push_check and its call in lock (the hook is the file .git/hooks/pre-push of a session's clone).
PUBLIC_READ_ONLY = ("status", "show", "dupes", "validate", "plan", "outcomes", "research", "annex", "efficiency",
                    "lessons", "ledger", "constraint", "report", "metrics", "unshipped", "pool-check")
PUBLIC_REFUSAL = ("This repository can be read by anyone, and the text you gave carries something that is not written "
                  "here (findings). Nothing was written. Say what was done or found without it and run the command "
                  "again. A decision is named by its row in the private table 'Strategy (private)' (rec...), not by who "
                  "made it or what was said. The community is 'Westminster Place', with nothing about anyone's job. "
                  "How the guide earns, plans and research notes go into the private table as a row; here only its id.")
PUBLIC_NOTE = {"readable_by": "anyone",
               "written_here": "what was done and found: ids, times, counts, links, statuses, texts that go out, "
                               "technical changes",
               "never_here": "what the owner says or decides (quoted or retold); anything about him as a person or "
                             "his job (the community is 'Westminster Place'); how the guide earns; plans and "
                             "research notes",
               "instead": "a row in the private table 'Strategy (private)'; here its id (rec...)",
               "enforced": "the helper refuses such text (exit 6, nothing written); before every push: python3 "
                           "ops/tools/public_guard.py; before a pull request or comment is posted: the same with "
                           "--text FILE"}


def public_guard_module():
    try:
        tools_ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools")
        if tools_ not in sys.path:
            sys.path.insert(0, tools_)
        import public_guard
        return public_guard
    except Exception:
        return None


def weekly_targets_module():
    try:
        tools_ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools")
        if tools_ not in sys.path:
            sys.path.insert(0, tools_)
        import weekly_targets
        return weekly_targets
    except Exception:
        return None


def weekly_targets_read(loop_path, cloud_path):
    """(module, targets, daily rows), or None when the levels file or the module is not there."""
    wt_ = weekly_targets_module()
    tp_ = os.path.join(os.path.dirname(os.path.abspath(loop_path)) or ".", "operator", "targets.json")
    if wt_ is None or not os.path.exists(tp_) or not cloud_path:
        return None
    with open(tp_, encoding="utf-8") as fh:
        targets_ = json.load(fh)
    with open(cloud_path, encoding="utf-8") as fh:
        daily_ = (json.load(fh).get("scoreboard") or {}).get("daily") or []
    return wt_, targets_, daily_


def weekly_targets_line(loop_path, cloud_path, now):
    """One line: last week's and this week's counts against their levels. None when it cannot be read."""
    try:
        r_ = weekly_targets_read(loop_path, cloud_path)
        return r_[0].line(r_[1], r_[2], r_[0].chicago_today(now)) if r_ else None
    except Exception:
        return None


def weekly_targets_open(d, now, loop_path, cloud_path):
    """28 Dec 2026 (private table, row recXxQMpOxxrjavnN). A finished week that missed one of its levels, or whose
    count went unread on four days, opens its own task: once (the key names the week and the count), when the next
    session takes the lock, ready at once and first in the order. Nothing is opened for a count that was read and
    met. A failure here never keeps a session from starting. UNDO: remove the call in `lock`."""
    try:
        r_ = weekly_targets_read(loop_path, cloud_path)
        if not r_:
            return []
        opened_ = []
        for t_ in r_[0].due_tasks(r_[1], r_[2], r_[0].chicago_today(now), d):
            row_ = {"id": next_id(d)}
            row_.update(t_)
            row_.setdefault("status", READY)
            row_.setdefault("found_utc", fmt(now))
            d.setdefault("queue", []).append(row_)
            opened_.append(row_["id"])
        return opened_
    except Exception:
        return []


def public_strings(text):
    """The texts inside a JSON value, one per line; any other text as it is."""
    try:
        v = json.loads(text)
    except (ValueError, TypeError):
        return text
    found = []

    def walk(x):
        if isinstance(x, str):
            found.append(x)
        elif isinstance(x, dict):
            for y in x.values():
                walk(y)
        elif isinstance(x, list):
            for y in x:
                walk(y)
    walk(v)
    return "\n".join(found)


def public_screen(cmd, args, a):
    """Findings in the texts this command was given ([] = go on). Reads no network and no git."""
    if cmd in PUBLIC_READ_ONLY:
        return []
    g = public_guard_module()
    if g is None:
        return []
    texts = [("--" + k.replace("_", "-"), getattr(a, k, "") or "") for k in
             ("outcome", "result", "considered", "resume_when", "new_evidence", "stop_reason", "fallback_skipped",
              "package_skipped", "tasks", "launch", "built", "verdict")]
    if cmd in ("set", "append") and len(args) > 1:
        texts.append(("the value given", public_strings(" ".join(args[1:]))))
    for label, path in (("--from", a.src), ("--stop-file", a.stop_file)):
        if path:
            try:
                with open(path, encoding="utf-8") as fh:
                    texts.append(("%s %s" % (label, path), public_strings(fh.read())))
            except (OSError, UnicodeDecodeError):
                pass
    try:
        return g.screen(texts)
    except Exception:
        return []


def public_is_open():
    g = public_guard_module()
    try:
        return g is None or g.repo_state(probe=False)[0] != "private"
    except Exception:
        return True


# 27 Dec 2026: a session pushed a review file and ran the check 42 seconds later; the line was reworded in the next
# commit, and its first wording stays in the history. The check has to come before the push, so the clone itself asks
# for it. Exit 3 of the check stops the push; every other result lets it through, a fault of the check included, so
# that the check can never hold the work up by failing.
PRE_PUSH_HOOK = """#!/bin/sh
# Put here by ops/loopctl.py (lock) while the repository can be read by anyone.
# Stops a push that carries something of a private kind: ops/tools/public_guard.py --push, exit 3.
# Any other result lets the push through, a fault of the check included.
root=$(git rev-parse --show-toplevel 2>/dev/null) || exit 0
[ -f "$root/ops/tools/public_guard.py" ] || exit 0
out=$(cd "$root" && ESCG_GUARD_NO_PROBE=1 timeout 90 python3 -I -B ops/tools/public_guard.py --push 2>/dev/null)
[ "$?" = "3" ] || exit 0
echo "PUSH STOPPED: what would be pushed carries something that is not written in this repository while anyone can read it." >&2
printf '%s\\n' "$out" | head -c 4000 >&2
echo "" >&2
echo "Do what each finding says, amend the commits that are not pushed yet, then push again." >&2
echo "A later commit that corrects the line is not enough while an earlier unpushed commit still adds it:" >&2
echo "git reset --soft @{u}, commit once more, push. Commits that are already on GitHub are never rewritten." >&2
exit 1
"""


def install_push_check(a):
    """Puts the pre-push hook into the clone that holds the loop file, while the repository is public. Returns a
    short note for the lock's answer, or None where there is nothing to say (private repository, no clone)."""
    try:
        if not public_is_open():
            return None
        root_ = os.path.dirname(os.path.dirname(os.path.abspath(a.loop)))
        hooks_ = os.path.join(root_, ".git", "hooks")
        if not os.path.isdir(os.path.join(root_, ".git")) or not os.path.isfile(os.path.join(root_, "ops", "tools", "public_guard.py")):
            return None
        hook_ = os.path.join(hooks_, "pre-push")
        if os.path.isfile(hook_):
            with open(hook_, encoding="utf-8", errors="replace") as fh:
                have_ = fh.read()
            if have_ == PRE_PUSH_HOOK:
                return "in place"
            if "public_guard.py" not in have_:
                return "another pre-push hook is in this clone and was left as it is: run python3 ops/tools/public_guard.py --push before every push"
        os.makedirs(hooks_, exist_ok=True)
        with open(hook_, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(PRE_PUSH_HOOK)
        os.chmod(hook_, 0o755)
        return ("this clone now runs the check at every push and stops a push that carries something of a private kind; "
                "it prints what to change")
    except Exception as e_:
        return "the push check could not be put in place (%s): run python3 ops/tools/public_guard.py --push before every push" % short(str(e_), 80)


# What "$0", "$1,200" or "$5.50" leave behind inside a double-quoted shell argument.
RESULT_SHELL_MARKS = re.compile(r"(?:^|[\s(])(?:-?/(?:usr/)?bin/(?:ba|da|z)?sh\b|,\d{3}\b|\.\d{2}\b)")
PD_RESULT_KEEP = 4000


def short(value, n=110):
    s = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
    s = " ".join(s.split())
    return s if len(s) <= n else s[: n - 1] + "…"


def operator_mark(a, seen=None):
    """The time of the operator's last pass as ops/state.json gives it, added to the outcome that goes to Make
    (27 Dec 2026). Make's operator watch takes it from the worker's reports (V3 last_outcome) and no longer
    fetches the state file by address. 'age N' is the minutes from that pass to the moment this copy of the
    state file was current: the session's start for a close (the clone is as old as the session), now for a
    status. The watch compares the age with its limit, so a pass the operator made while a long session was
    running is not counted against it. The words 'last_run_utc', the time and 'age N' are what the watch's
    filters look for: change none of them without changing the scenario ESCG Operator Watch."""
    try:
        p_ = getattr(a, "state", None) or os.path.join(os.path.dirname(a.loop) or ".", "state.json")
        with open(p_, encoding="utf-8") as fh:
            m_ = re.search(r"last_run_utc[^0-9A-Za-z]+([0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}Z)", fh.read())
        if not m_:
            return " | operator last_run_utc: not found"
        t_ = parse_ts(m_.group(1))
        s_ = seen or CTX.get("now") or dt.datetime.now(dt.timezone.utc)
        if not t_:
            return " | operator last_run_utc: %s" % m_.group(1)
        return " | operator last_run_utc: %s age %d" % (m_.group(1), max(0, int((s_ - t_).total_seconds() // 60)))
    except Exception:
        return " | operator last_run_utc: unreadable"


OUTCOME_RULE = ("Send outcome exactly as it is printed here, not your own OUTCOME text: the helper put ' | operator "
                "last_run_utc: <time> age <minutes>' at its end and cut the text before it where the whole would pass 250 characters. "
                "Make's operator watch takes the operator's last pass from that ending; on 27 Dec 2026 a session sent "
                "its own text and the ending was lost. Where this and step 9 of the procedure differ, the helper decides.")


def outcome_for_make(text, a, seen=None):
    """The outcome as it goes to Make: the session's text and, at its end, the time of the operator's last pass
    (operator_mark; seen = when this copy of the state file was current). The whole stays within the 250
    characters the procedure allows for an outcome, so that nobody shortens it afterwards and cuts the ending
    off; the full text is in the session record."""
    m_ = operator_mark(a, seen)
    room_ = 250 - len(m_)
    t_ = " ".join(str(text or "").split())
    if len(t_) <= room_:
        return t_ + m_
    # Too long: the first clause is shortened and "; stopped: <reason>; resume: <condition>" is kept whole where it
    # fits, because Make's usage-limit watch looks for the stop reason in this text.
    ends_ = [m2_.start() for m2_ in re.finditer(r"[;.]\s*stopped:", t_, re.I)]      # "; stopped:" and ". Stopped:" alike
    i_ = ends_[-1] if ends_ else -1
    if i_ > 0 and len(t_) - i_ <= room_ - 20:
        return short(t_[:i_], room_ - (len(t_) - i_)) + t_[i_:] + m_
    return short(t_, room_) + m_


def title_of(task):
    for k in ("task", "hypothesis", "opportunity", "title"):
        if task.get(k):
            return short(task[k])
    return ""


def controller(d):
    c = d.setdefault("controller", {})
    c.setdefault("lock", {"holder": "", "utc": ""})
    c.setdefault("monitor", {"last_utc": ""})
    c.setdefault("sessions", [])
    return c


def task_date(task):
    for k in DATE_KEYS:
        t = parse_ts(task.get(k))
        if t:
            return t
    return None


def lane_of(task):
    if task.get("lane"):
        return task["lane"]
    return WORKSTREAM_LANE.get(task.get("workstream") or "", "other")


def package_inside(d):
    """Pull requests that reach Joseph inside the open daily package: together they are ONE decision (one
    merge), so they count once against a lane's owner limit (planner/package/counts_as_one). Joseph, 24 Nov
    2026: "a pending approval blocks only the affected action, not independent business work"; 26 Nov 2026:
    a pending approval "should not prevent you from exploring genuinely new opportunities". Read only."""
    pk = (d.get("controller") or {}).get("package")
    cfg = (d.get("planner") or {}).get("package")
    if not isinstance(pk, dict) or not isinstance(cfg, dict) or not cfg.get("counts_as_one") or not pk.get("pr"):
        return set()
    nums = [pk.get("pr"), pk.get("batch"), pk.get("accuracy")] + list(pk.get("contains") or [])
    return {n for n in nums if isinstance(n, int) and not isinstance(n, bool)}


def as_one(n, packed):
    return n if packed <= 0 or n <= 0 else max(1, n - packed + 1)


def plan_view(d, now, pipeline):
    """Planner state. Read only: never changes d."""
    pl = d.get("planner") or {}
    low = int(pl.get("low_water", PLAN_LOW_WATER))
    queue = d.get("queue") or []
    inside = package_inside(d)
    holder_ = ((d.get("controller") or {}).get("lock") or {}).get("holder")
    pk20_ = (d.get("controller") or {}).get("package")
    pk20_ = pk20_ if isinstance(pk20_, dict) else {}
    ints_ = lambda xs: {n for n in (xs or []) if isinstance(n, int) and not isinstance(n, bool)}
    m20_, c20_ = parse_ts(pk20_.get("merged_utc")), parse_ts(pk20_.get("cut_utc"))
    merged_in_ = (ints_(pk20_.get("contains")) | ints_([pk20_.get("pr"), pk20_.get("batch"), pk20_.get("accuracy")])) if (m20_ and c20_ and m20_ >= c20_) else set()
    superseded_, held_ = ints_(pk20_.get("superseded")), ints_(pk20_.get("excluded"))
    lanes = []
    lean_cov_ = lean_lanes_covered(d)        # v5.3: {lane: utc}; empty without the switch
    for ln in sorted(pl.get("lanes") or [], key=lambda x: (x.get("order", 99), str(x.get("id")))):
        lid = ln.get("id")
        waiting = sum(1 for t in queue if t.get("status") == WAIT_OWNER and lane_of(t) == lid)
        packed = len({p for p in (ln.get("open_prs") or []) if isinstance(p, int) and not isinstance(p, bool) and p in inside})
        wip = max(as_one(waiting, packed), as_one(int(ln.get("owner_open") or 0), packed))
        # 19 Dec 2026 (owner: "whether the worker is using the latest available evidence"). owner_open and open_prs are
        # kept by hand and were not brought down after the package of 19 Dec merged: that evening the build lane showed
        # 31 "unshipped" where three pull requests were open, and four stop statements gave the 31 as the reason not to
        # build. The count is now made from open_prs less what the package record says is merged, superseded or held
        # for an answer of his; the hand-kept number stays visible as owner_wip.
        opn_ = [p for p in (ln.get("open_prs") or []) if isinstance(p, int) and not isinstance(p, bool)]
        waits_ = [p for p in opn_ if p not in merged_in_ and p not in superseded_ and p not in held_]
        held_here_ = [p for p in opn_ if p in held_]
        if ln.get("open_prs") is not None:
            wip_shown = len(waits_)
        else:
            wip_shown = wip
        limit = int(ln.get("owner_wip_limit", 3))
        cool, cooling = None, False        # v5.0: no planning cooldown (owner, 17 Dec 2026)
        mine_ = bool(holder_) and ln.get("last_plan_run") == holder_
        cov_ = lean_cov_.get(lid)        # v5.3
        live = sum(1 for t in queue if t.get("status") in (READY, WAIT_DATA) and lane_of(t) == lid)
        # v5.1 (owner, 18 Dec 2026: no eligibility barrier he did not authorize): the limit of items waiting on a merge
        # was the supervising session's (27 Nov) and stood in no list of 17 Dec. It closes nothing any more:
        # "saturated" stays false for every reader of this view, and the count is shown as unshipped work.
        lanes.append({"id": lid, "order": ln.get("order"), "enabled": bool(ln.get("enabled", True)),
                      "owner_wip": wip, "in_package": packed,     # 19 Dec 2026: "wip_limit" is no longer shown: it closes nothing since 18 Dec, yet sessions still gave "29 of a 30 limit" as a reason not to plan
                      "saturated": False, "unshipped": wip_shown, "cooling_until": fmt(cool) if cooling else None,
                      **({"unshipped_prs": waits_} if waits_ else {}), **({"held_for_owner_prs": held_here_} if held_here_ else {}),
                      "live_tasks": live, "last_planned_utc": ln.get("last_planned_utc") or None,
                      "plannable": bool(ln.get("enabled", True)) and not mine_ and not cov_,
                      **({"planned_with_nothing_added_on_these_records": cov_} if cov_ else {}),
                      "planned_this_session": mine_,
                      "_cool": cool if cooling else None})
    plannable = [x["id"] for x in lanes if x["plannable"]]
    due = bool(pl.get("enabled", True)) and pipeline < low and bool(plannable)
    wake = None
    if pl.get("enabled", True) and pipeline < low and not plannable:
        ends = [x["_cool"] for x in lanes if x["_cool"] and not x["saturated"]]
        wake = min(ends) if ends else None
    for x in lanes:
        x.pop("_cool", None)
    return {"enabled": bool(pl.get("enabled", True)), "low_water": low, "pipeline": pipeline, "due": due,
            "plannable": plannable, "saturated": [x["id"] for x in lanes if x["saturated"]],
            "who_merges": "An open pull request waits for the next daily cut (14:00Z; merged by the supervising session at "
                          "about 15:10Z under the owner's standing yes), not for the owner. Only a lettered line on his board, "
                          "and a pull request held for one (held_for_owner_prs), waits for him.",
            "lanes": lanes, "_wake": wake}


def sweep_view(d, now, lanes_info):
    """Sweep angles: specific evidence sources the session checks before it may stop (continue by default).
    An angle is due when its recheck time has passed and its lane is not waiting on Joseph. Read only."""
    pl = d.get("planner") or {}
    sat = {x["id"] for x in lanes_info if x.get("saturated")}
    due, waiting, later = [], [], []
    for ang in sorted(pl.get("angles") or [], key=lambda x: (prio_num(x.get("priority"), 9), str(x.get("id")))):
        if not isinstance(ang, dict) or not ang.get("enabled", True):
            continue
        if ang.get("lane") in sat:
            waiting.append(ang.get("id"))
            continue
        nxt = parse_ts(ang.get("next_check_utc"))
        if nxt is None or nxt <= now:
            due.append({"id": ang.get("id"), "lane": ang.get("lane"), "priority": ang.get("priority"),
                        "question": short(ang.get("question") or "", 150)})
        else:
            later.append((nxt, "sweep angle " + str(ang.get("id"))))
    return {"due": due, "waiting_on_owner": waiting, "_later": later}


def grace(d):
    v = (d.get("planner") or {}).get("due_grace_minutes", DUE_GRACE_MIN)
    ok = isinstance(v, (int, float)) and not isinstance(v, bool) and 0 <= v <= 120
    return dt.timedelta(minutes=v if ok else DUE_GRACE_MIN)


def fallback_view(d, now, soon, pipeline, plan, room=True):
    """Independent backlog discovery (procedure step 7). It is due while the pipeline is below the low-water
    mark, some enabled lane can still take work, and no session has just concluded that the avenues are
    exhausted (planner/fallback/exhausted_until_utc). Read only.
    SINCE 28 NOV 2026 a rest follows only a conclusion that found NOTHING. Until then close set the base
    rest (12 hours) after every conclusion: the session that ended at 08:39 UTC that day had found two tasks
    and was rested until 20:39 UTC all the same. A rest left by such a productive conclusion is ignored here.
    Because nothing else would now end a productive chain before it used the hours kept for monitoring and
    the daily package, backlog discovery counts as due only while the usage reserve has room, like the
    frontier and the projects (discovery_room)."""
    pl = d.get("planner") or {}
    fb = pl.get("fallback") or {}
    enabled = bool(fb.get("enabled")) and bool(pl.get("enabled", True))
    open_lanes = [x["id"] for x in plan["lanes"] if x.get("enabled", True) and not x["saturated"]]
    until = parse_ts(fb.get("exhausted_until_utc"))
    lc = fb.get("last_conclusion") if isinstance(fb.get("last_conclusion"), dict) else {}
    lc_added = lc.get("tasks_added")
    productive_last = isinstance(lc_added, int) and not isinstance(lc_added, bool) and lc_added > 0
    resting = False        # v5.0: backlog discovery is never rested (owner, 17 Dec 2026)
    wanted = enabled and pipeline < plan["low_water"] and bool(open_lanes)
    days = fb.get("explore_recheck_days", FB_RECHECK_DAYS)
    days = days if isinstance(days, (int, float)) and not isinstance(days, bool) and days > 0 else FB_RECHECK_DAYS
    since = now - dt.timedelta(days=days)
    recent = [e for e in (fb.get("log") or []) if isinstance(e, dict) and (parse_ts(e.get("utc")) or since) > since]
    need = fb.get("min_avenues", FB_MIN_AVENUES)
    need = need if isinstance(need, int) and not isinstance(need, bool) and 1 <= need <= len(FB_AVENUES) else FB_MIN_AVENUES
    return {"enabled": enabled, "due": wanted and not resting and bool(room), "wanted": wanted, "room": bool(room),
            "resting_until": fmt(until) if resting else None, "open_lanes": open_lanes,
            "min_avenues": need, "recheck_days": days,
            "recent": [{"key": e.get("key"), "avenue": e.get("avenue"), "utc": e.get("utc"), "added": e.get("added")}
                       for e in recent[:40]],
            "_until": until if (wanted and resting) else None}


FR_ROOM_SHARE = 0.75
# 16 HOURS (Joseph, 3 Dec 2026: "why can't it be set to 16 hours? like it should be once the regular stuff is
# done, you do some planning, studying from other big companies or big entreprenuers like alex hormozi. After
# studying, use that informaiton and try applying on to our company"). planner/learn_hours_per_day, when set and
# not above budget_hours_per_day, is how much worker time in a rolling 24 hours the learning loop (L, S and I
# questions, discovery) may fill; without it FR_ROOM_SHARE of the day's limit applies. While that room lasts,
# LEARN_MIN_OPEN questions are kept open (frontier refill), and the refill itself is work that starts sessions.
# REFILL OFF (supervising session, 5 Dec 2026): two days of the forced refill gave about 190 LEARN answers a day,
# most opened and answered within three or four minutes, and almost no task that ships; from 4 Dec the worker
# closed sessions with its own reason 'study-saturated' rather than open more. Joseph's rule of 24 and 26 Nov
# still stands ("Do not manufacture meaningless work to consume usage"), and his words of 3 Dec ask for study
# that is applied, not for a count. So nothing forces questions open any more (0): study is a rule in
# controller/addenda and ops/strategy/LEARN.md (two deep blocks a day, each ending in a change that ships), and
# the spare hours go to work that ships. A close for no-worthwhile-work still needs one answer this session
# while a frontier question is open and due.
LEARN_MIN_OPEN = 0


def learn_hours(pl):
    """planner/learn_hours_per_day when it is a positive number not above budget_hours_per_day, else None."""
    lh, lim = pl.get("learn_hours_per_day"), pl.get("budget_hours_per_day")
    ok = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0
    return lh if ok(lh) and ok(lim) and lh <= lim else None


def discovery_room(bud):
    """True while the worker's usage reserve has room for discovery: below learn_hours_per_day (or FR_ROOM_SHARE
    of the limit) for 24 hours, and below FR_ROOM_SHARE of the limit for 7 days. The rest stays for what must
    not wait: monitoring, the daily package, ready tasks."""
    if bud.get("over"):
        return False        # v4.9.3: the day's hours count as used (the margin included): no room for discovery or stock
    for used_key, min_key, lim_key in (("used_hours_24h", "used_minutes_24h", "limit_hours_per_day"),
                                       ("used_hours_7d", "used_minutes_7d", "limit_hours_per_week")):
        lim = bud.get(lim_key)
        if not lim:
            continue
        share = FR_ROOM_SHARE * lim
        if lim_key == "limit_hours_per_day" and bud.get("learn_hours_per_day"):
            share = bud["learn_hours_per_day"]
        used = bud[min_key] / 60.0 if isinstance(bud.get(min_key), (int, float)) else (bud.get(used_key) or 0)
        if used >= share:
            return False
    return True


def session_spans(d, now, extra_start=None, extra_end=None):
    """(start, end) of every recorded worker session, plus the session that is closing now if given."""
    spans = []
    for s in (d.get("controller") or {}).get("sessions") or []:
        a, b = parse_ts(s.get("start_utc")), parse_ts(s.get("end_utc"))
        if a and b and b >= a:
            spans.append((a, b))
    if extra_start and extra_start < now:
        spans.append((extra_start, min(extra_end or now, now)))
    return spans


def room_free_at(d, now, extra_start=None, extra_end=None):
    """The moment at which the usage reserve has room for discovery again (below FR_ROOM_SHARE of both limits),
    if no further session runs; None when it has room now. It lets a session wake for discovery, project steps
    and frontier questions as soon as capacity allows (Joseph, 26 Nov 2026: "Automatically resume meaningful
    work whenever resources permit")."""
    pl = d.get("planner") or {}
    spans_all = session_spans(d, now, extra_start, extra_end)
    when = None
    for key, days in (("budget_hours_per_day", 1), ("budget_hours_per_week", 7)):
        limit = pl.get(key)
        if not (isinstance(limit, (int, float)) and not isinstance(limit, bool) and limit > 0):
            continue
        since = now - dt.timedelta(days=days)
        spans = sorted((max(a, since), b) for a, b in spans_all if b > since)
        share = learn_hours(pl) if (days == 1 and learn_hours(pl)) else FR_ROOM_SHARE * limit
        need = sum((b - a).total_seconds() for a, b in spans) - share * 3600
        if need < 0:
            continue
        free = None
        for a, b in spans:
            dur = (b - a).total_seconds()
            if dur > need:
                free = a + dt.timedelta(days=days, seconds=need + 120)
                break
            need -= dur
        if free is None:
            free = (spans[-1][1] if spans else now) + dt.timedelta(days=days, seconds=120)
        when = free if when is None else max(when, free)
    return when


def frontier_view(d, now, run=None, room=True):
    """Standing list of genuinely new opportunity questions (planner/frontier/questions). Joseph, 26 Nov 2026:
    "an empty queue, discovery cooldown, or pending approval should not prevent you from exploring genuinely
    new opportunities." And 27 Nov 2026, after Make went to its Core plan and he refreshed the Claude
    allowance: "Make productive use of the refreshed capacity. Prioritize customer acquisition, SEO, business
    development, conversion improvements and discovering new growth opportunities."
    more: an open question exists and the last 24 hours hold fewer than per_day answers.
    SINCE 27 NOV 2026 open questions are eligible work (starts_sessions) while the usage reserve has room
    (discovery_room): they wake a session and keep the chain going, and they are due for a running session as
    long as that holds. When the reserve is in its last quarter, the older rule applies: due only until this
    session has answered min_per_session, and not counted in eligible. Read only."""
    pl = d.get("planner") or {}
    fr = pl.get("frontier") if isinstance(pl.get("frontier"), dict) else {}
    enabled = bool(fr.get("enabled")) and bool(pl.get("enabled", True))

    def num(v, default):
        return v if isinstance(v, int) and not isinstance(v, bool) and v >= 0 else default

    qs = [q for q in (fr.get("questions") or []) if isinstance(q, dict)]
    open_q = [q for q in qs if q.get("status") == "open"
              and (parse_ts(q.get("not_before_utc")) is None or parse_ts(q.get("not_before_utc")) <= now)]
    open_q.sort(key=lambda q: (num(q.get("priority"), 9), str(q.get("id"))))
    log = [e for e in ((pl.get("fallback") or {}).get("log") or []) if isinstance(e, dict) and e.get("avenue") == "frontier"]
    day = [e for e in log if (parse_ts(e.get("utc")) or now) > now - dt.timedelta(hours=24)]
    mine = [e for e in log if run and e.get("run") == run]
    need, cap = num(fr.get("min_per_session"), FR_MIN_SESSION), num(fr.get("per_day"), FR_PER_DAY)
    more = enabled and bool(open_q)        # v5.0: no cap on answers a day
    # refill (3 Dec 2026): fewer than LEARN_MIN_OPEN open while the learning room lasts is work in itself:
    # it starts a session, whose first job is to open questions until six are open (LEARN.md)
    refill = enabled and bool(room) and len(open_q) < LEARN_MIN_OPEN
    times = sorted(t_ for t_ in (parse_ts(e.get("utc")) for e in day) if t_)
    slot = None
    return {"enabled": enabled, "due": more and (len(mine) < need or bool(room)),
            "more": more, "room": bool(room), "starts_sessions": (more or refill) and bool(room), "_slot": slot,
            "refill": refill, "min_open": LEARN_MIN_OPEN,
            "open": len(open_q), "explored": sum(1 for q in qs if q.get("status") == "explored"),
            "this_session": len(mine), "last_24h": len(day), "min_per_session": need, "per_day": cap,
            "next": [{"id": q.get("id"), "lever": q.get("lever"), "question": short(q.get("question") or "", 220)}
                     for q in open_q[:3]]}


def stock_view(d, now, room=True):
    """OPERATOR STOCK (v4.9). The operator, the supervising session, sends the prepared emails that are ready and
    due each weekday and nothing else reaches people (planner/stock/per_weekday is the planning figure for a day,
    set from the sending evidence since 22 Dec 2026; it limits no send). While fewer than planner/stock/target_ready
    items are ready in ops/growth.json, preparing the next batch is eligible work: it starts sessions and keeps
    the chain going while the usage reserve has room. The worker may rest it with a reason when a batch cannot
    be written honestly (planner/stock/rest_until_utc and rest_reason, at most STOCK_REST_MAX_H hours ahead):
    the stock is never padded. An unreadable file is neither a reason to start nor to stop. Read only."""
    pl = d.get("planner") or {}
    sk = pl.get("stock") if isinstance(pl.get("stock"), dict) else {}
    enabled = bool(sk.get("enabled")) and bool(pl.get("enabled", True))
    per_day = sk.get("per_weekday")
    per_day = per_day if isinstance(per_day, int) and not isinstance(per_day, bool) and per_day > 0 else STOCK_PER_DAY
    ahead = sk.get("days_ahead")
    ahead = ahead if isinstance(ahead, int) and not isinstance(ahead, bool) and 1 <= ahead <= 10 else STOCK_DAYS_AHEAD
    target = per_day * ahead
    ready, by_class, unreadable, dates = None, {}, None, []
    if enabled and PATHS.get("_stock") is not None:
        ready, by_class, unreadable, dates = PATHS["_stock"]      # read once per call of the helper
    elif enabled:
        try:
            with open(PATHS.get("growth") or "ops/growth.json", encoding="utf-8") as fh:
                rows = json.load(fh).get("ready") or []
            items = [i for i in rows if isinstance(i, dict) and i.get("status") == "ready" and i.get("type") in STOCK_TYPES]
            ready = len(items)
            for i in items:
                k = short(str(i.get("class") or i.get("type") or "other"), 40)
                by_class[k] = by_class.get(k, 0) + 1
                dates.append(str(i.get("not_before_utc") or "")[:10])
        except Exception as e:
            unreadable = short(str(e), 120)
        PATHS["_stock"] = (ready, by_class, unreadable, dates)
    # the sending days ahead: weekdays, today included until the operator's block (about 15:10 UTC), without the
    # days in planner/stock/no_send_days
    skip = sk.get("no_send_days") if isinstance(sk.get("no_send_days"), list) else []
    day, days = now.date(), []
    if now.hour * 60 + now.minute >= STOCK_SEND_MIN:
        day += dt.timedelta(days=1)
    while len(days) < ahead:
        if day.weekday() < 5 and day.isoformat() not in skip:
            days.append(day.isoformat())
        day += dt.timedelta(days=1)
    by_day, carried, idx, ordered = {}, 0, 0, sorted(dates)      # an undated item counts for the first day
    for dd in days:
        while idx < len(ordered) and ordered[idx] <= dd:
            idx, carried = idx + 1, carried + 1
        by_day[dd] = min(carried, per_day)
        carried -= by_day[dd]
    shortfall = sum(per_day - v for v in by_day.values())
    fill_first = next((dd for dd in days if by_day[dd] < per_day), None)
    rest = parse_ts(sk.get("rest_until_utc"))
    rest_set = parse_ts(sk.get("rest_set_utc"))
    max_h = sk.get("rest_max_hours")
    max_h = max_h if isinstance(max_h, (int, float)) and not isinstance(max_h, bool) and max_h > 0 else STOCK_REST_MAX_H
    if rest is not None:
        # a rest counts from the moment it was declared (the set command records it) and never lasts longer
        # than max_h hours; one without its moment of declaration is not honoured
        rest = min(rest, rest_set + dt.timedelta(hours=max_h)) if rest_set is not None else None
    resting = False        # v5.0: the stock is never rested (owner, 17 Dec 2026)
    wanted = enabled and ready is not None and shortfall > 0
    # v4.11: a class recorded as giving nothing (stock-batch CLASS --empty) is not screened again before its date
    rd = sk.get("class_recheck_days")
    rd = rd if isinstance(rd, (int, float)) and not isinstance(rd, bool) and rd > 0 else STOCK_CLASS_RECHECK_D
    used_up = []
    for k_, v_ in sorted((sk.get("classes") or {}).items() if isinstance(sk.get("classes"), dict) else []):
        t_ = parse_ts(v_.get("used_up_utc")) if isinstance(v_, dict) else None
        if t_ is not None and t_ + dt.timedelta(days=rd) > now:
            used_up.append("%s (gave nothing on %s)" % (v_.get("class") or k_, fmt(t_)[:10]))
    due = wanted and bool(room) and not resting
    return {"enabled": enabled, "due": due, "starts_sessions": due, "wanted": wanted and not resting,
            "ready": ready, "target": target, "short_by": shortfall if wanted else 0,
            "per_weekday": per_day, "by_day": by_day if ready is not None else None,
            "fill_first": fill_first if (ready is not None and wanted) else None,
            "later_than_these_days": (len(ordered) - idx) if ready is not None else None,
            "by_class": dict(sorted(by_class.items(), key=lambda kv: -kv[1])[:8]),
            "used_up": used_up if wanted else [],
            "resting_until": fmt(rest) if (wanted and resting) else None,
            "rest_reason": short(sk.get("rest_reason") or "", 200) if (wanted and resting) else None,
            "unreadable": unreadable,
            "how": (sk.get("how") if (isinstance(sk.get("how"), str) and due) else None),
            "_rest": rest if (wanted and resting) else None}


def idle_run(c, skip_run=None):
    """How many sessions in a row, newest first, ended without anything done, changed, delivered or timed as
    productive. A session that finds eligible work and moves nothing is a failure, not a lack of work: its retry
    waits longer each time (RETRY_DEFAULT, doubled, up to RETRY_MAX) so that a fault cannot spend starts."""
    n = 0
    for s_ in c.get("sessions") or []:
        if not isinstance(s_, dict) or s_.get("run") == skip_run:
            continue
        if s_.get("done") or s_.get("changed") or s_.get("deliverables") or s_.get("productive_min"):
            break
        n += 1
    return n


PJ_STATUSES = ("active", "waiting", "won", "failed", "parked")


def projects_view(d, now, run=None, room=True):
    """Growth projects (planner/projects). Joseph, 27 Nov 2026: "Treat growth opportunities as projects worth
    developing, not checkboxes to complete." "Investigate promising opportunities thoroughly, develop actionable
    strategies, build useful assets, and pursue authorized execution. When an opportunity genuinely fails,
    document why and discover another." "Stop optimizing for finishing the queue and start optimizing for
    growing the business."
    A project is active until it is won or failed. Its next step is due when its not_before_utc has passed; a
    waiting project names the event it waits for and is due again when that time passes. Due projects are
    eligible work while the usage reserve has room, before frontier questions. Read only."""
    pl = d.get("planner") or {}
    pj = [p for p in (pl.get("projects") or []) if isinstance(p, dict)]
    live = [p for p in pj if p.get("status") in ("active", "waiting")]
    due = []
    for p in live:
        nb = parse_ts(p.get("not_before_utc"))
        if nb is None or nb <= now:
            due.append(p)
    due.sort(key=lambda p: (p.get("priority") if isinstance(p.get("priority"), int) else 9, str(p.get("id"))))
    nxt = [parse_ts(p.get("not_before_utc")) for p in live if parse_ts(p.get("not_before_utc")) and parse_ts(p.get("not_before_utc")) > now]
    steps = [s for p in pj for s in (p.get("log") or []) if isinstance(s, dict) and run and s.get("run") == run]
    return {"enabled": bool(pl.get("projects_enabled", True)), "active": len(live), "due": [
                {"id": p.get("id"), "name": p.get("name"), "stage": p.get("stage"), "next_step": short(p.get("next_step") or "", 300)}
                for p in due[:4]],
            "starts_sessions": bool(pl.get("projects_enabled", True)) and bool(due) and bool(room),
            "this_session": len(steps), "_next": min(nxt) if nxt else None,
            "won": sum(1 for p in pj if p.get("status") == "won"), "failed": sum(1 for p in pj if p.get("status") == "failed")}


# PROJECT DISCOVERY (28 Nov 2026). Joseph: "When all frontier questions are exhausted and existing projects are
# waiting, there is no guaranteed independent project-discovery assignment. Implement a bounded, evidence-based
# discovery assignment that remains eligible independently of existing project and lane cooldowns, within our
# usage reserve." A lens is one kind of evidence in which the next growth project is looked for. Its cadence is
# how often that evidence changes: reading the same evidence again sooner would repeat exhausted research.
# A lens with a marker is also due as soon as its evidence HAS changed: the search lens when ops/cloud.json holds
# a newer Search Console read than the one it examined (EVIDENCE is filled once in main).
PD_RESULT_MIN, PD_LOG_KEEP, PD_CADENCE_H = 300, 60, 168
EVIDENCE = {}
PD_HOW = (
    "PROJECT DISCOVERY: one lens at a time, worked deeply. Its result is a growth project, or a documented "
    "reason why this evidence holds none today. (1) python3 ops/loopctl.py start discover:<lens id>. (2) Read the "
    "lens's evidence yourself, today. First read planner/projects (live, won and failed, with their logs), "
    "project_discovery.recent and the frontier answers on the same subject, and build on them: never repeat what "
    "they established. (3) Develop two or three candidate opportunities. For each: whom it reaches (Evanston and "
    "North Shore families at or near a senior-living decision) and roughly how many; the dated evidence; what can "
    "be executed inside ROLE AND LIMITS; which results wait for Joseph's merge and which do not; the effort; how "
    "success would be measured. (4) Choose at most one: the strongest evidence of qualified local reach and, "
    "between equals, the one whose first results do not wait for his merge. (5) If one qualifies, write the project "
    "file (name, goal, metric, why = the dated evidence, plan with its stages, next_step, kill_when) and record it: "
    "project-discover <lens id> --from FILE --result-file RESULT.txt (the sources you read, each with its date; "
    "the candidates; why this one). "
    "Then develop it in this same session: start project:<id> before each step, project-step after it; a new "
    "project waits only for a named event outside your control. If none qualifies: project-discover <lens id> "
    "--result-file RESULT.txt (the sources you read, each with its date; each candidate and why it failed). That "
    "is a complete result: never stretch a weak finding into a project. Write the result to a file (up to 4,000 "
    "characters are kept): name only sources you opened in this session, give dates and no clock times (the "
    "helper stamps the time), and write figures exactly as the source shows them. After a result of no project, "
    "take the next due lens (lenses_due_left) in this same session while time remains: a new session for every "
    "empty lens spends starts on minutes of work. After you find a project, develop it and leave the remaining "
    "lenses to the next session. Legitimate waits stay as they are: a measurement that needs time, a decision "
    "that is Joseph's, a source you cannot read.")
PD_LENSES = (
    {"id": "objectives", "cadence_hours": 168, "name": "Objectives of the quarter without a project",
     "evidence": "strategy (north_star, baseline, the current quarter's objectives and the programs) against "
                 "planner/projects and the measured scoreboard in ops/cloud.json (daily rows, totals, search_console).",
     "question": "Which objective of the current quarter has no live project behind it and no measured movement? "
                 "What is the strongest project that would move it within this quarter?"},
    {"id": "intermediaries", "cadence_hours": 168, "name": "Who already meets these families",
     "evidence": "opportunity_map (items with their verdicts, channel_yield), ops/growth.json (prepared, shipped, "
                 "answered), ops/state.json (the operator's results, read only), the frontier answers on hospitals, "
                 "professionals, employers and congregations, and the public pages of every institution you consider.",
     "question": "Which class of intermediary that meets Evanston and North Shore families at the decision point "
                 "shows evidence of reach and has a published route that has not been developed into a project? Has "
                 "the event that reopens a watch verdict happened? For a class that gave "
                 "nothing, the ledger says whether the execution failed, the hypothesis failed or the pool is used up, "
                 "and what would reopen it (python3 ops/loopctl.py ledger)."},
    {"id": "search-demand", "cadence_hours": 168, "marker": "search_console_read",
     "name": "Search demand the site already touches",
     "evidence": "The newest Search Console read in ops/cloud.json (scoreboard.search_console_queries and "
                 "search_console_pages; Make reads weekly) and, for the two or three clusters you consider, today's "
                 "first results page, read by you.",
     "question": "Which cluster of queries or which page that no live project covers has real impressions and a "
                 "reachable gain (a page ranking 8 to 40, or a page inside the top 10 without clicks)? A cluster "
                 "that names Evanston or a North Shore town outweighs a national one of the same size."},
    {"id": "local-intent", "cadence_hours": 336, "name": "What families near Evanston search and find",
     "evidence": "For Evanston, Skokie, Wilmette, Winnetka, Glenview and Northbrook: today's first results page and "
                 "its related questions for the decisions the guide covers (cost, how to choose, paying, Medicaid and "
                 "supportive living, memory care, respite, moving a parent), read by you; the public pages of the "
                 "city, township and county agencies those results send families to.",
     "question": "Which local question has no independent, sourced answer in those results that this guide could "
                 "give inside its rules (never ranking or recommending communities, no Westminster Place prices)? "
                 "Which one would bring the most families who could actually tour?"},
    {"id": "visitors", "cadence_hours": 168, "name": "Who actually came",
     "evidence": "ops/cloud.json scoreboard.daily and metrics (sources, ref tags, landing pages, checklist opens, "
                 "assessment starts, tour-form views) since this lens was last examined, and the Netlify "
                 "observability tool for the last 24 hours.",
     "question": "Which source or page already brings genuine local visitors and deserves a project that multiplies "
                 "it? Which page receives visitors and offers them no next step toward the tour path? The tour "
                 "form and the assessment are the owner's until his reviews at 25, 50 and 100 genuine tour-form views."},
    {"id": "calendar", "cadence_hours": 336, "name": "Dated moments in the next 75 days",
     "evidence": "strategy/calendar and the official pages that set dates in the next 75 days (enrollment periods, "
                 "benefit and rule changes on 1 January, tax season, winter and holiday patterns), read by you today.",
     "question": "Which dated moment will send local families looking for help, has no asset or outreach plan of "
                 "ours yet, and leaves enough time to build, review and hand it to the operator or the package?"},
    {"id": "assets", "cadence_hours": 336, "name": "What is already built",
     "evidence": "The live guides and those waiting in the package (build-guides.py on main and on the package "
                 "branch), the checklist PDF and the research reports on drafts (research/), each with its measured "
                 "search and visitor numbers.",
     "question": "Which existing asset could reach families through a new format or route without new research (a "
                 "printable, a one-page summary an intermediary can hand out, a bundle of guides for one decision), "
                 "and who would distribute it? Which pages inside Google's top 10 get no clicks because of their "
                 "title or description?"},
    {"id": "benchmarks", "cadence_hours": 672, "name": "What works for those who win these searches and referrals",
     "evidence": "Five sites that win the local searches or referrals this guide wants (national directories, local "
                 "agencies, hospital and city resource pages), read by you today: what they offer a family at the "
                 "decision point, how they are found and who links to them.",
     "question": "What do they do that works and that this guide can do inside its rules and without paid placement? "
                 "Name the one practice with the best evidence and the first test of it."},
)


def pd_lenses(pdc):
    custom = [dict(l) for l in (pdc.get("lenses") or []) if isinstance(l, dict) and l.get("id")] if isinstance(pdc, dict) else []
    return custom or [dict(l) for l in PD_LENSES]


def project_discovery_view(d, now, run=None, room=True, projects_due=False, frontier_waits=False):
    """The guaranteed discovery assignment. It is eligible (starts_sessions) while some lens is due, no project
    step is due (development comes before discovery), no frontier question is open and the usage reserve has
    room. It does not look at lanes, lane cooldowns, owner limits or the waits of existing projects.
    BOUNDS: one lens per cadence (the evidence has to have had time to change). due is false for the run
    that has recorded a discovery, so nothing forces it on. A run whose discoveries found no project may take
    the next due lens (may_continue); a run that found a project develops it and the next session takes the
    next lens. A failed project reopens the lens examined longest ago for its replacement. Read only."""
    pl = d.get("planner") or {}
    pdc = pl.get("project_discovery") if isinstance(pl.get("project_discovery"), dict) else {}
    enabled = bool(pl.get("enabled", True)) and bool(pl.get("projects_enabled", True)) and bool(pdc.get("enabled", True))
    state = pdc.get("state") if isinstance(pdc.get("state"), dict) else {}
    log = [e for e in (pdc.get("log") or []) if isinstance(e, dict)]
    due_l, later, seen = [], [], []
    for l in pd_lenses(pdc):
        s = state.get(l["id"]) if isinstance(state.get(l["id"]), dict) else {}
        last = parse_ts(s.get("last_utc"))
        cad = l.get("cadence_hours")
        cad = cad if isinstance(cad, (int, float)) and not isinstance(cad, bool) and cad > 0 else PD_CADENCE_H
        mark = EVIDENCE.get(l.get("marker")) if l.get("marker") else None
        if last is None or last + dt.timedelta(hours=cad) <= now or (mark and s.get("marker") and mark != s.get("marker")):
            due_l.append(l)
        else:
            later.append((last + dt.timedelta(hours=cad), l["id"]))
            seen.append((last, l))
    # LEAST RECENTLY EXAMINED FIRST (11 Dec 2026). The lenses are now standing lines of strategy work with short
    # cadences (owner, 10 Dec 2026: "When one strategy is awaiting results, actively pursue other opportunities
    # rather than remaining idle"), so several are due at once. In list order the first ones would be taken
    # again and again and the last ones never: the one examined longest ago goes first, never-examined ones
    # before all others in list order (the sort is stable).
    def _last_run(l):
        s_ = state.get(l["id"]) if isinstance(state.get(l["id"]), dict) else {}
        return str(s_.get("last_utc") or "")
    due_l.sort(key=_last_run)
    rf = pdc.get("replace_failed") if isinstance(pdc.get("replace_failed"), dict) else None
    seen_b = [x for x in seen if not x[1].get("cadence_only")]
    if rf and not due_l and seen_b:
        oldest = min(seen_b, key=lambda x: x[0])[1]
        due_l.append(oldest)
        later = [x for x in later if x[1] != oldest["id"]]
    # ALWAYS ON (v4.9; owner, 11 Dec 2026). A cadence says how often a lens's evidence changes; it no longer
    # closes the lab. When no lens is due by cadence, the one examined longest ago is offered again, and a
    # sprint there has to BUILD (project-discover --built). Only LAB_REST_AFTER sprints in a row that built
    # nothing rest the lab, until a lens comes due by cadence or the rest ends: after that many empty sprints
    # further ones would be the filler the owner ruled out, and the hours go to the stock and the projects.
    always_on = True        # v5.0: the lab is always open; no setting closes it (owner, 17 Dec 2026)
    lab = pdc.get("lab") if isinstance(pdc.get("lab"), dict) else {}
    streak = lab.get("empty_streak")
    streak = streak if isinstance(streak, int) and not isinstance(streak, bool) and streak >= 0 else 0
    # v4.9.1: the lab rests after rest_after_empty_minutes of sprints that built nothing since the last one
    # that built (minutes the helper measured between start discover:<lens> and project-discover), not after
    # a count of records: ten records in two minutes are not ten looks.
    empty_min = lab.get("empty_minutes")
    empty_min = empty_min if isinstance(empty_min, int) and not isinstance(empty_min, bool) and empty_min >= 0 else 0
    rest_after = pdc.get("rest_after_empty_minutes")
    rest_after = rest_after if isinstance(rest_after, int) and not isinstance(rest_after, bool) and rest_after >= 1 else LAB_REST_EMPTY_MIN
    rest_until = parse_ts(lab.get("rest_until_utc"))
    resting = False        # v5.0: the lab is never rested
    beyond = False
    if always_on and enabled and not due_l and seen_b and not resting:
        oldest = min(seen_b, key=lambda x: x[0])[1]
        due_l.append(oldest)
        later = [x for x in later if x[1] != oldest["id"]]
        beyond = True
    if resting:
        later.append((rest_until, "the lab's rest ends"))
    mine = [e for e in log if run and e.get("run") == run]
    wanted = enabled and bool(due_l)
    why_not = None
    if wanted:
        if projects_due:
            why_not = "a project step is due: develop what exists before looking for more"
        elif frontier_waits:
            why_not = "open frontier questions come first"
        elif not room:
            why_not = "the usage reserve is in its last quarter (kept for monitoring, the daily package and ready tasks)"
    starts = wanted and why_not is None
    first = due_l[0] if due_l else None
    found_here = next((e.get("project") for e in mine if e.get("project")), None)
    if always_on:
        # one session works sprint after sprint until its time is up: the hours come from long sessions, not
        # from a start per lens (every start reads the whole procedure again and costs Make operations)
        for_me = starts
        may_go_on = bool(starts and mine)
    else:
        for_me = starts and not mine
        may_go_on = bool(starts and mine and not found_here)
    show = for_me or may_go_on
    return {"enabled": enabled, "due": for_me, "starts_sessions": starts, "waiting_for": why_not,
            "this_session": len(mine), "found_here": found_here, "may_continue": may_go_on,
            "always_on": always_on, "beyond_cadence": beyond,
            "lab": {"empty_streak": streak, "empty_minutes": empty_min, "rest_after_empty_minutes": rest_after,
                    "resting_until": fmt(rest_until) if resting else None,
                    "built_this_session": [b for e in mine for b in (e.get("built") or [])]},
            "lens": ({"id": first["id"], "name": first.get("name"), "evidence": first.get("evidence"),
                      "question": first.get("question")} if (show and first) else None),
            # planner/project_discovery/how, when it is a text, replaces the built-in instruction (11 Dec 2026):
            # the supervising session changes how a sprint is worked without a new helper.
            "how": ((pdc.get("how") if isinstance(pdc.get("how"), str) and pdc.get("how").strip() else PD_HOW) if show else None),
            "lenses_due": [l["id"] for l in due_l],
            "replaces_failed": (rf or {}).get("project") if rf else None,
            "recent": [{"utc": e.get("utc"), "lens": e.get("lens"), "project": e.get("project"),
                        "result": short(e.get("result") or "", 240 if not show else 700)} for e in log[:3]],
            "_later": later}


def unshipped_view(d):
    """v5.1: verified work that cannot reach the site as it stands. The package cut names under controller/package/out
    the pull requests it left out; those left out for a conflict with main stay unmergeable until someone cuts them
    again from main (on 18 Dec 2026 twelve had waited a day and stood in no list of work). due while one of them has
    no live task keyed recut-pr:<n>. Read only."""
    pk = (d.get("controller") or {}).get("package")
    pk = pk if isinstance(pk, dict) else {}
    gone = {n for k_ in ("superseded", "excluded") for n in (pk.get(k_) or []) if isinstance(n, int) and not isinstance(n, bool)}
    live = {norm_key(str(t.get("key") or "")) for t in (d.get("queue") or [])
            if isinstance(t, dict) and t.get("status") in (READY, WAIT_DATA, WAIT_OWNER)}
    done = {norm_key(str(t.get("key") or "")) for t in (d.get("completed") or [])[-400:] if isinstance(t, dict)}
    recent_prs_ = [t for t in (d.get("completed") or [])[-150:] if isinstance(t, dict)
                   and isinstance(t.get("deliverable"), dict) and t["deliverable"].get("type") in ("pr", "publish_pr")
                   and not str(t.get("key") or "").startswith("recut-pr:")]
    stuck = []
    # 19 Dec 2026: a pull request left out because it collides with one INSIDE the package does not wait for "the next
    # cut": it conflicts with main as soon as that package is merged (15 were left out of #424 this way and none of
    # them merged with main afterwards). Until the merge there is nothing to cut it on; from the merge on it is stuck
    # like the others. UNDO: remove after_merge_ from the condition below.
    merged_, cut_ = parse_ts(pk.get("merged_utc")), parse_ts(pk.get("cut_utc"))
    after_merge_ = bool(merged_ and cut_ and merged_ >= cut_)
    for o in (pk.get("out") or []):
        if not isinstance(o, dict):
            continue
        n = o.get("n")
        why = str(o.get("why") or "")
        if not isinstance(n, int) or isinstance(n, bool) or n in gone:
            continue
        if ("conflict" not in why.lower() and "refresh on main" not in why.lower()
                and not (after_merge_ and "collide" in why.lower())):
            continue        # left out for this cut only, and the package it collides with is not merged yet
        key = norm_key("recut-pr:%d" % n)
        row_ = {"pr": n, "why": short(why, 120), "task": "queued" if key in live else ("worked" if key in done else None)}
        # 19 Dec 2026, on the worker's proposal ops/improve/proposals/2026-12-19-unshipped-knows-recut-prs.md: on that day
        # a session cut #423 again although a finished task had already done it (PR #427); only the package record was
        # behind. A finished task of the last 150 whose deliverable is a pull request and whose task or result names
        # "#n" beside "cut again" or "re-cut" is shown here, to be LOOKED AT FIRST. It decides nothing: a result can
        # also say "#n NOT re-cut", so the session reads it. UNDO: remove see_first.
        pat_ = re.compile(r"#%d(?!\d)" % n)
        for t_ in reversed(recent_prs_):
            txt_ = "%s %s" % (t_.get("task") or "", t_.get("result") or "")
            if pat_.search(txt_) and re.search(r"cut again|re-cut|recut", txt_, re.I):
                row_["see_first"] = {"task": t_.get("id"), "pull_request": (t_.get("deliverable") or {}).get("ref"),
                                     "why": "this finished task names #%d beside a re-cut: if it replaced #%d, do step 5 "
                                            "(superseded, out) and cut nothing; if it says #%d was NOT cut again, carry on" % (n, n, n)}
                break
        stuck.append(row_)
    todo = [s_["pr"] for s_ in stuck if not s_["task"]]
    cfg = (d.get("planner") or {}).get("unshipped")
    how = cfg.get("how") if isinstance(cfg, dict) and isinstance(cfg.get("how"), str) and cfg.get("how").strip() else UNSHIPPED_HOW
    return {"stuck": stuck, "without_task": todo, "due": bool(todo),
            "next": (("python3 ops/loopctl.py unshipped-queue adds one ready task per pull request (key recut-pr:<n>)"
                      + ("; %d are stuck at once: cut them IN A ROW (how, last part), not one by one from main" % len(todo)
                         if len(todo) > 1 else "")) if todo else None),
            "how": how if todo else None}


def session_class(stop_reason, nxt, tb, deliverables, done, changed):
    """v5.1 (owner, 18 Dec 2026: "A session that produced meaningful work and subsequently exhausted its available
    opportunities must be distinguishable from a genuinely unproductive session."). One word per session."""
    tb = tb if isinstance(tb, dict) else {}
    kinds_ = [k for k in tb if k != "close"]
    if kinds_ and all(k == "monitor" for k in kinds_) and not deliverables and not done:
        return "monitor-only"
    if nxt == "yes":
        return "continuing"
    if stop_reason in NO_WORK_REASONS:
        return "productive-then-exhausted" if (deliverables or done > 0) else "searched-nothing"
    if stop_reason == "time":
        return "worked-to-time"
    if stop_reason in ("context-full", "usage-limit", "usage-reserve", "store-error", "permission-refused", "permission", "handover"):
        return "cut-short" if (deliverables or done > 0 or changed > 0) else "cut-short-nothing-built"
    return "other"


def open_kinds(st):
    """The kinds of open work a stop statement answers for: eligible_work without the monitoring pass."""
    kinds = []
    for w_ in eligible_work(st):
        k_ = w_.split(":")[0].strip().lower()
        if k_ != "monitoring pass" and k_ not in kinds:
            kinds.append(k_)
    return kinds


def stop_statement(path, kinds, need_constraint=False):
    """v5.1 THE STOP STANDARD: read and check the stop file. Returns (record, problems). It checks that the
    statement is there and complete; whether it is true is read afterwards in the record (report, stop_quality).
    v5.2: while a constraint is set, it also carries constraint = {ten_times, next_best, worthwhile_when}."""
    if not path:
        return None, ["no --stop-file was given"]
    try:
        with open(path, encoding="utf-8") as fh:
            sf = json.load(fh)
    except (OSError, ValueError, UnicodeDecodeError) as e:
        return None, ["the stop file could not be read as JSON: %s" % e]
    if not isinstance(sf, dict):
        return None, ["the stop file must hold one JSON object"]
    problems = []
    rec = str(sf.get("reconsidered") or "").strip()
    if len(rec) < STOP_RECONSIDERED_MIN:
        problems.append("reconsidered: say what holds the business back today by the numbers and which other approaches "
                        "you weighed (at least %d characters; it has %d)" % (STOP_RECONSIDERED_MIN, len(rec)))
    given = sf.get("open") if isinstance(sf.get("open"), dict) else {}
    given = {str(k).strip().lower(): v for k, v in given.items()}
    kept = {}
    for k_ in kinds:
        e_ = given.get(k_)
        if not isinstance(e_, dict):
            problems.append("open[%r] is missing" % k_)
            continue
        basis, why = str(e_.get("basis") or "").strip().lower(), str(e_.get("why") or "").strip()
        if basis not in STOP_BASES:
            problems.append("open[%r].basis must be one of %s" % (k_, " | ".join(STOP_BASES)))
        if len(why) < STOP_WHY_MIN:
            problems.append("open[%r].why: the reason for this kind of work today (at least %d characters)" % (k_, STOP_WHY_MIN))
        kept[k_] = {"basis": basis, "why": short(why, 220)}
    rec_ = {"reconsidered": short(rec, 700), "open": kept}
    if need_constraint:
        cn_ = sf.get("constraint") if isinstance(sf.get("constraint"), dict) else {}
        for k_, min_ in STOP_CONSTRAINT_MIN:
            if len(str(cn_.get(k_) or "").strip()) < min_:
                problems.append("constraint.%s is missing or too short (at least %d characters): %s" % (k_, min_, {
                    "ten_times": "which play has brought the most per attempt, what ten times as many attempts would "
                                 "take, and who holds that ceiling today",
                    "next_best": "the best authorized action you did not take, and why its expected value is too low today",
                    "worthwhile_when": "the events you can observe that would make further work worthwhile"}[k_]))
        rec_["constraint"] = {k_: short(str(cn_.get(k_) or ""), 320) for k_, _ in STOP_CONSTRAINT_MIN}
    return rec_, problems


def ledger_path():
    return os.path.join(CTX.get("loopdir") or "ops", "strategy", "LEDGER.json")


def ledger_load():
    try:
        with open(ledger_path(), encoding="utf-8") as fh:
            led = json.load(fh)
    except (OSError, ValueError):
        return {"about": "", "entries": []}
    if not isinstance(led, dict) or not isinstance(led.get("entries"), list):
        return {"about": "", "entries": []}
    return led


def ledger_brief(led):
    """A few characters per approach: what the status and a session at the end of its list need."""
    from collections import Counter
    es = [e for e in led.get("entries") or [] if isinstance(e, dict)]
    return {"entries": len(es), "by_status": dict(Counter(str(e.get("status")) for e in es)),
            "untested": [e.get("id") for e in es if e.get("status") == "untested"][:20],
            "needs_owner": [e.get("id") for e in es if e.get("status") == "needs-owner"][:20],
            "read": "python3 ops/loopctl.py ledger (one line each) | ledger ID (one in full) | ledger-set --from FILE"}


def lessons_path():
    return os.path.join(os.path.dirname(ledger_path()), "lessons", "INDEX.md")


def lessons_rows():
    try:
        with open(lessons_path(), encoding="utf-8") as fh:
            return [ln.strip() for ln in fh if ln.startswith("| 20")]
    except OSError:
        return []


def lessons_brief():
    """The lessons index in a few lines (24 Dec 2026; the owner: "Future sessions should retrieve relevant lessons
    automatically and apply them to new situations."). A lesson is evidence for judgment, never a rule."""
    rows = lessons_rows()
    if not rows:
        return None
    cells = [[c.strip() for c in r.strip("|").split("|")] for r in rows]
    return {"lessons": len(rows), "newest": ["%s: %s" % (c[0], c[1][:150]) for c in cells[:5] if len(c) > 1],
            "read": "ops/strategy/lessons/INDEX.md (one line each) | python3 ops/loopctl.py lessons WORD [WORD ...]",
            "use": "before a look, a stop statement or a new kind of attempt, search the word that names it; a lesson "
                   "is evidence for judgment: it holds back no prepared step and it is not a rule"}


# ---------------------------------------------------------------- v5.2 (21 Dec 2026): THE CONSTRAINT
# Owner, 21 Dec 2026: "Identify the largest constraint preventing business growth, concentrate resources on
# overcoming it, measure the results, and repeat whenever the constraint changes." "High volume directed toward the
# wrong constraint is wasted effort." "Every autonomous session should understand: What is our current biggest
# business constraint? What evidence supports that conclusion? What action has the highest expected business impact?
# What can we execute immediately? How will we measure whether it worked? What would justify increasing its volume?
# What would invalidate our current strategy?" This block SHOWS and RECORDS; it adds no wait, cap, quota or minutes.
# UNDO: remove strategy/constraint and planner/investigation from the loop file: every function here then returns
# nothing and the helper behaves as 5.1 did.
CONSTRAINT_KINDS = ("demand", "conversion", "model", "supply", "decisions")
CONSTRAINT_NEED = ("statement", "kind", "evidence", "measure", "scale_when", "invalidated_if")
VOLUME_NEED = ("attempt", "now", "result", "ten_times", "scale_when", "stop_when")
VOLUME_HELD_BY = ("owner", "operator", "worker", "market", "platform", "evidence")
VOLUME_WHO = ("worker", "operator", "owner")
PLAY_STATUSES = ("untested", "running", "working", "failed-execution", "needs-owner", "exhausted-market")
STOP_CONSTRAINT_MIN = (("ten_times", 120), ("next_best", 80), ("worthwhile_when", 60))
INVESTIGATION_AREAS = (          # his own list of 21 Dec 2026, his wording
    ("unexplored-channels", "Unexplored customer acquisition channels"),
    ("underused-channels", "Underutilized successful channels"),
    ("partnerships", "Potential partnerships"),
    ("competitor-advantages", "Competitor advantages"),
    ("high-intent-searches", "High-intent customer searches"),
    ("new-distribution", "New distribution opportunities"),
    ("objections-friction", "Customer objections and friction"),
    ("industry-growth", "Industry-specific growth opportunities"),
    ("multiply-results", "Opportunities to multiply existing results by 2x, 5x, 10x or more"),
    ("limiting-assumptions", "Assumptions that may be unnecessarily limiting growth"),
    ("alternative-approaches", "Alternative approaches to previously unsuccessful strategies"),
    ("independent-revenue", "Revenue opportunities independent of existing dependencies"),
    ("experiments-while-waiting", "Valuable experiments that can be prepared while awaiting external results"),
)
INVESTIGATE_OUTCOMES = ("play", "decision", "nothing")
INVESTIGATE_FOUND_MIN, INVESTIGATE_OPENED_MIN = 400, 3
MONEY_WORDS = re.compile(r"\b(referral fee|commission rate|per lead|per move-in|pricing|price point|revenue share|"
                         r"sponsor(?:ship)? fee|monetis|monetiz)")
MONEY_AMOUNT = re.compile(r"\$\s?\d")          # the constraint only: his objective's figures and budgets stay private


def volume_problems(v):
    """A play's volume object (ledger entry). His words, 21 Dec: 'For every promising strategy determine: current
    volume, current results, cost per attempt, expected marginal return, practical scaling potential, quality and
    reputation risks, criteria for expanding, modifying or discontinuing it.'"""
    if not isinstance(v, dict):
        return ["volume must be an object"]
    miss = [k for k in VOLUME_NEED if not str(v.get(k) or "").strip()]
    p = ["volume is missing: " + ", ".join(miss) + " (attempt: what one attempt is and what it costs; now: how many "
         "attempts a week today; result: what an attempt has brought, with dates and counts; ten_times: what it would "
         "take to do ten times as many; scale_when: the result that justifies more; stop_when: the result that ends or "
         "changes it; optional: risks)"] if miss else []
    ce = v.get("ceiling") if isinstance(v.get("ceiling"), dict) else {}
    if not str(ce.get("what") or "").strip() or ce.get("held_by") not in VOLUME_HELD_BY:
        p.append("volume.ceiling needs what (what stops more attempts today) and held_by, one of: " + ", ".join(VOLUME_HELD_BY))
    nx, bl = str(v.get("next_step") or "").strip(), str(v.get("blocked_by") or "").strip()
    if not nx and not bl:
        p.append("volume needs next_step (what can be executed now) with who (%s), or blocked_by (what holds the play "
                 "and who can lift it)" % " | ".join(VOLUME_WHO))
    if nx and v.get("who") not in VOLUME_WHO:
        p.append("volume.who says who executes next_step: " + " | ".join(VOLUME_WHO))
    return p


def plays_view(led):
    """The plays: ledger entries that carry a volume object. One short line each."""
    rows = []
    for e in led.get("entries") or []:
        v = e.get("volume") if isinstance(e, dict) else None
        if not isinstance(v, dict) or e.get("status") not in PLAY_STATUSES:
            continue
        ce = v.get("ceiling") if isinstance(v.get("ceiling"), dict) else {}
        nx = str(v.get("next_step") or "").strip()
        rows.append({"id": e.get("id"), "status": e.get("status"), "now": short(v.get("now") or "", 80),
                     "result": short(v.get("result") or "", 110),
                     "ceiling": "%s (held by: %s)" % (short(ce.get("what") or "", 90), ce.get("held_by")),
                     "next_step": short(nx, 170) or None, "who": v.get("who") if nx else None,
                     "blocked_by": short(v.get("blocked_by") or "", 120) or None})
    return rows


def worker_plays(led):
    """Plays whose next step is the worker's to execute now and is not blocked."""
    return [r for r in plays_view(led)
            if r.get("who") == "worker" and r.get("next_step") and not r.get("blocked_by") and r.get("status") != "needs-owner"]


def investigation_view(d, run=None):
    """His list of 21 Dec 2026 ('Before reaching that conclusion, genuinely investigate: ...'). An area is open until
    it has one real look recorded since his message; after that nothing asks for it again: a session reopens an area
    when something has changed for it and says what."""
    pl = d.get("planner") if isinstance(d.get("planner"), dict) else {}
    iv = pl.get("investigation") if isinstance(pl.get("investigation"), dict) else None
    if not iv or not iv.get("since_utc"):
        return {"enabled": False, "open": [], "done": [], "this_session": 0}
    since = str(iv.get("since_utc"))
    cov = iv.get("coverage") if isinstance(iv.get("coverage"), dict) else {}
    open_, done_ = [], []
    for id_, ask_ in INVESTIGATION_AREAS:
        c_ = cov.get(id_) if isinstance(cov.get(id_), dict) else None
        if c_ and str(c_.get("utc") or "") >= since:
            done_.append({"id": id_, "utc": c_.get("utc"), "outcome": c_.get("outcome"), "found": short(c_.get("found") or "", 150)})
        else:
            open_.append({"id": id_, "ask": ask_})
    mine = [e for e in (iv.get("log") or []) if isinstance(e, dict) and run and e.get("run") == run]
    return {"enabled": True, "since_utc": since, "open": open_, "done": done_, "this_session": len(mine),
            "how": "start investigate:AREA before the look (the heartbeat), then python3 ops/loopctl.py investigate AREA --from FILE (JSON: opened = at least %d sources read today, "
                   "each named; found = what they show for this business, at least %d characters, facts apart from "
                   "guesses; outcome = play | decision | nothing; play: ledger = the ids you added or changed with "
                   "ledger-set, each with a volume object; decision: where = the card written for the owner; nothing: "
                   "reopen_when = what would make a new look worthwhile). One area, looked at properly, is worth more "
                   "than three skimmed." % (INVESTIGATE_OPENED_MIN, INVESTIGATE_FOUND_MIN)}


def no_work_streak(d):
    """How many sessions in a row, newest first, closed for lack of work with nothing built."""
    n = 0
    for s_ in ((d.get("controller") or {}).get("sessions") or []):
        if not isinstance(s_, dict) or not s_.get("end_utc"):
            continue
        if s_.get("stop_reason") in NO_WORK_REASONS and not s_.get("deliverables") and not int(s_.get("done") or 0):
            n += 1
        else:
            break
    return n


def constraint_view(d, now, cloud_path, run=None, mode="status"):
    """The constraint as every session sees it first. mode: status (compact, in the first status), brief (digest and
    internal checks), detail (the `constraint` command: every text in full). None while strategy/constraint is not set."""
    s_ = d.get("strategy") if isinstance(d.get("strategy"), dict) else {}
    cn = s_.get("constraint") if isinstance(s_.get("constraint"), dict) else None
    if not cn or not cn.get("statement"):
        return None
    nums = None
    if cloud_path:
        try:
            with open(cloud_path, encoding="utf-8") as fh:
                ov_ = outcomes_view(json.load(fh), now, 28)
            w_ = ov_["window"]
            nums = {"to": w_["to"], "qualified_visitors": w_["qualified_visitors"], "by_source": w_["by_source"],
                    "tour_form_views": w_["tour_form_views"], "assessment_starts": w_["assessment_starts"],
                    "inquiries": w_["inquiries"], "placements_live": ov_["referrals"]["placements_live"]}
        except Exception:
            pass
    held = []
    for h_ in cn.get("held") or []:
        if not isinstance(h_, dict) or h_.get("answered_utc"):
            continue
        days = None
        try:
            days = (now.date() - dt.date.fromisoformat(str(h_.get("since"))[:10])).days
        except ValueError:
            pass
        held.append({"what": h_.get("what") or "", "holder": h_.get("holder"), "since": h_.get("since"),
                     "days": days, "unlocks": h_.get("unlocks") or []})
    held.sort(key=lambda h_: -(h_.get("days") or 0))
    led = ledger_load()
    plays = plays_view(led)
    mine = worker_plays(led)
    iv = investigation_view(d, run)
    streak = no_work_streak(d)
    weekly_ = weekly_targets_line(PATHS.get("loop") or "ops/esc-tour-loop.json", cloud_path, now) if cloud_path else None
    if mode == "brief":
        return {"statement": short(cn.get("statement"), 260), "kind": cn.get("kind"), "numbers_28_days": nums,
                "weekly_targets": weekly_,
                "held_by_owner": len([h_ for h_ in held if h_.get("holder") == "owner"]),
                "worker_can_execute_now": [{"id": r["id"], "next_step": r["next_step"]} for r in mine],
                "investigation_open": [o_["id"] for o_ in iv["open"]],
                "closed_in_a_row_without_work": streak, "full": "python3 ops/loopctl.py constraint"}
    without = [e_.get("id") for e_ in led.get("entries") or []
               if isinstance(e_, dict) and e_.get("status") in PLAY_STATUSES and not isinstance(e_.get("volume"), dict)]
    owner_ = ("21 Dec 2026: 'Identify the largest constraint preventing business growth, concentrate resources on "
              "overcoming it, measure the results, and repeat whenever the constraint changes.' 'High volume directed "
              "toward the wrong constraint is wasted effort.'")
    use_ = ("Rank against this (core: THE CONSTRAINT). A ceiling the owner holds goes to him with the evidence and a "
            "recommendation, never raised here. A play's blocked_by, scale_when and stop_when are the judgment of whoever "
            "wrote them, never a rule or a hold: rewrite them when the facts or your judgment differ (only what the "
            "owner holds is his). When the numbers move the constraint: constraint-set --from FILE.")
    if mode == "detail":
        return {"owner": owner_, "statement": cn.get("statement"), "kind": cn.get("kind"),
                "evidence": cn.get("evidence") or [], "numbers_28_days": nums, "weekly_targets": weekly_,
                "before_volume": cn.get("before_volume"),
                "held": held, "what_is_his": cn.get("what_is_his"), "plays": plays, "plays_without_volume": without,
                "worker_can_execute_now": [{"id": r["id"], "next_step": r["next_step"]} for r in mine],
                "measure": cn.get("measure"), "scale_when": cn.get("scale_when"), "invalidated_if": cn.get("invalidated_if"),
                "investigation": ({"open": iv["open"], "done": iv["done"], "how": iv.get("how")} if iv["enabled"] else None),
                "closed_in_a_row_without_work": streak, "set": {"utc": cn.get("set_utc"), "by": cn.get("set_by")}, "use": use_}
    return {
        "owner": owner_, "statement": cn.get("statement"), "kind": cn.get("kind"),
        "evidence": [short(x, 190) for x in (cn.get("evidence") or [])][:8],
        "numbers_28_days": nums,
        "weekly_targets": weekly_,
        "before_volume": [short(x, 150) for x in (cn.get("before_volume") or [])],
        "held": ["%s days, %s: %s%s" % (h_["days"], h_["holder"], short(h_["what"], 105),
                                        (" [unlocks " + ", ".join(h_["unlocks"]) + "]") if h_["unlocks"] else "") for h_ in held],
        "what_is_his": short(cn.get("what_is_his") or "", 760) or None,      # 22 Dec 2026: his own list of what is reserved to him
        "plays": [("%s (%s): " % (r["id"], r["status"]))
                  + (("NEXT, %s: %s" % (r["who"], short(r["next_step"], 150))) if r["next_step"] and not r["blocked_by"]
                     else ("BLOCKED: " + short(r["blocked_by"] or "", 110))) for r in plays],
        "plays_without_volume": without,
        "worker_can_execute_now": [r["id"] for r in mine],
        "measure": short(cn.get("measure") or "", 330), "scale_when": short(cn.get("scale_when") or "", 260),
        "invalidated_if": short(cn.get("invalidated_if") or "", 300),
        "investigation": ({"open": ["%s: %s" % (o_["id"], o_["ask"]) for o_ in iv["open"]], "done": len(iv["done"]),
                           "how": "investigate AREA prints how a look is recorded"} if iv["enabled"] else None),
        "closed_in_a_row_without_work": streak,
        "use": use_, "more": "`constraint` prints every text in full (each play's volume, ceiling, result)",
    }


def wake_checks(sessions, now, hours=24, running=None):
    """v5.1c (19 Dec 2026): did the controller start the next session when the helper's wake value said it would?
    On 18 Dec a session sent Make 216 minutes where the helper had printed 15, and Make waited. The helper cannot
    read Make, but it sees the result: a close with next 'no' and a short wake, followed by a start much later than
    one timer period after that wake. Evidence only; nothing is gated by it."""
    ss = sorted([s_ for s_ in (sessions or []) if isinstance(s_, dict) and parse_ts(s_.get("start_utc"))],
                key=lambda s_: s_.get("start_utc"))
    late, checked = [], 0
    for i_, a_ in enumerate(ss):
        e_ = parse_ts(a_.get("end_utc"))
        w_ = a_.get("wake_minutes")
        if a_.get("next") != "no" or not e_ or not isinstance(w_, int) or isinstance(w_, bool) or w_ > 60:
            continue
        if now - e_ > dt.timedelta(hours=hours):
            continue
        nx_ = ss[i_ + 1] if i_ + 1 < len(ss) else None
        run_ = running if (not nx_ and running and running > e_) else None    # a session that holds the lock now
        t_ = parse_ts(nx_.get("start_utc")) if nx_ else (run_ or now)
        gap_ = int((t_ - e_).total_seconds() // 60)
        started_ = bool(nx_ or run_)
        if started_:
            checked += 1
        if gap_ > w_ + 21:
            late.append({"closed_utc": a_.get("end_utc"), "run": a_.get("run"), "helper_wake_minutes": w_,
                         "next_start_utc": (nx_.get("start_utc") if nx_ else fmt(run_)) if started_ else None,
                         "minutes_until_next_start": gap_ if started_ else None,
                         "minutes_without_a_start_so_far": None if started_ else gap_})
    return {"closes_checked": checked, "next_start_later_than_wake_plus_21_minutes": len(late), "late": late[-6:],
            "note": "a late start after a short wake means the controller did not get, or did not use, the helper's "
                    "value: compare wake_at in Make's record V3 with the close's report_to_make. Evidence, never a gate."}


def report_view(d, now, cloud):
    """v5.1 (owner, 18 Dec 2026, PERFORMANCE MEASUREMENT): each of his measures on its own line. Read only.
    Execution is session time; productive, research and overhead split it by the kind each record carries;
    idle is the time of the working day with no session. Results come from the scoreboard and are never estimated."""
    from collections import Counter
    c = d.get("controller") or {}
    pl = d.get("planner") or {}
    ss = []
    for s_ in c.get("sessions") or []:
        a0, b0 = parse_ts(s_.get("start_utc")), parse_ts(s_.get("end_utc"))
        if a0 and b0:
            ss.append((a0, b0, s_))
    lk = c.get("lock") or {}
    live0 = parse_ts(lk.get("since_utc") or lk.get("utc")) if lk.get("holder") else None

    def span(lo, hi):
        """Sessions overlapping [lo, hi): minutes inside it, and the records that ended inside it."""
        mins, rows = 0.0, []
        for a0, b0, s_ in ss:
            ov = (min(b0, hi) - max(a0, lo)).total_seconds() / 60
            if ov > 0 or (a0 == b0 and lo <= a0 < hi):
                mins += max(0.0, ov)
                if lo <= b0 <= hi:
                    rows.append(s_)
        if live0 is not None and live0 < hi:
            mins += max(0.0, (min(now, hi) - max(live0, lo)).total_seconds() / 60)
        return mins, rows

    day = now - dt.timedelta(hours=24)
    m24, r24 = span(day, now)
    kinds = Counter()
    for s_ in r24:
        for k_, v_ in (s_.get("time_by_kind") or {}).items():
            kinds[k_] += int(v_ or 0)
    productive = sum(v for k, v in kinds.items() if k in ("tasks", "stock", "projects", "monitor", "package"))
    research = sum(v for k, v in kinds.items() if k.split(":")[0] in ("lab", "discovery", "planning") or k == "stock" + NOTHING)
    nothing = sum(v for k, v in kinds.items() if k.endswith(NOTHING))
    recorded = sum(kinds.values())
    overhead = max(0, int(round(m24)) - recorded) + kinds.get("close", 0)
    classes = Counter()
    for s_ in r24:
        classes[s_.get("class") or session_class(s_.get("stop_reason"), s_.get("next"), s_.get("time_by_kind"),
                                                 s_.get("deliverables") or [], int(s_.get("done") or 0),
                                                 int(s_.get("changed") or 0))] += 1
    deliv = Counter()
    for s_ in r24:
        for x in s_.get("deliverables") or []:
            deliv[str(x).split(":")[0]] += 1
    done24 = [t for t in d.get("completed") or [] if (parse_ts(t.get("done_utc")) or day) > day]
    # the working day
    wd = None
    cfg = window_cfg(d)
    if cfg is not None:
        is_open, o, cl, nxt = window_times(cfg, now)
        end = min(now, cl)
        wm, wr = span(o, end)
        elapsed = max(0.0, (end - o).total_seconds() / 60)
        wd = {"opened_utc": fmt(o), "closes_utc": fmt(cl), "open_now": bool(is_open),
              "elapsed_minutes": int(round(elapsed)), "execution_minutes": int(round(wm)),
              "idle_minutes": int(round(max(0.0, elapsed - wm))),
              "share_of_elapsed_in_sessions": round(wm / elapsed, 2) if elapsed else None, "sessions_closed": len(wr)}
    # the stop statements of the day and what followed them
    closes = [s_ for s_ in r24 if s_.get("stop_reason") in NO_WORK_REASONS and s_.get("class") != "monitor-only"]
    stated = [s_ for s_ in closes if isinstance(s_.get("stop"), dict)]
    bases = Counter(e_.get("basis") for s_ in stated for e_ in (s_["stop"].get("open") or {}).values() if isinstance(e_, dict))
    order = sorted(ss, key=lambda x: x[0])
    followed = 0
    for a0, b0, s_ in order:
        if s_ not in closes:
            continue
        nx = next((x for x in order if x[0] >= b0 and x[2] is not s_), None)
        if nx and (nx[0] - b0) <= dt.timedelta(minutes=60) and (nx[2].get("deliverables") or []):
            followed += 1
    # strategies and experiments
    led = ledger_load()
    es = [e for e in led.get("entries") or [] if isinstance(e, dict)]
    new_s = [e.get("id") for e in es if (parse_ts(e.get("first_utc")) or day) > day and e.get("first_utc")]
    started = [e.get("id") for e in es if (parse_ts(e.get("running_since_utc")) or day) > day and e.get("running_since_utc")]
    exp_tasks = [t.get("id") for pool in ("queue", "completed") for t in (d.get(pool) or [])
                 if isinstance(t, dict) and isinstance(t.get("experiment"), dict) and (parse_ts(t.get("found_utc")) or day) > day]
    pj_new = [p_.get("id") for p_ in (pl.get("projects") or []) if isinstance(p_, dict)
              and (parse_ts(p_.get("added_utc") or p_.get("started_utc")) or day) > day and (p_.get("added_utc") or p_.get("started_utc"))]
    # results
    try:
        oc1, oc7 = outcomes_view(cloud, now, 1), outcomes_view(cloud, now, 7)
        res = {"yesterday_and_today": oc1["window"], "last_7_days": oc7["window"], "the_7_days_before": oc7["previous"],
               "pages_of_others_that_list_the_guide": (oc7.get("referrals") or {}).get("placements_live"),
               "replies_from_organisations": (oc7.get("referrals") or {}).get("org_replies"),
               "tours_confirmed": oc7.get("tours_confirmed"),
               "families_placed_confirmed": "not recorded: no file holds a confirmed move-in; only the owner or a community can confirm one",
               "two_meanings_of_placement": "The files' word 'placement' (placements_live) means a page of another "
                                            "organisation that lists the guide. A family placed in a community is a "
                                            "different thing and is not measured anywhere yet. Never report the first as the second.",
               "labels": {"tour_requests": "verified: a notification email or a POST answered 200",
                          "visits_until_2026-12-15": "estimate: each visit was classified by a reader",
                          "visits_from_2026-12-16": "incomplete: host totals for browser-class requests, automated and own checks included",
                          "completed_tours_move_ins_revenue": "not recorded: verified only when the owner or a community confirms; kept outside this repository",
                          "sessions_hours_deliverables": "automated activity: what the worker recorded about its own work"},
               "note": "qualified visits = genuine_visitors of the scoreboard; tour requests = its tour_requests (a "
                       "notification email or a POST answered 200); family inquiries are the same count until another "
                       "way to ask exists; a date without a row is unmeasured, not zero",
               "comparability": "From 16 Dec 2026 (the owner's privacy rule of that day) visits are read from the host's "
                                "totals for browser-class requests. Single visits are no longer classified, so the "
                                "source 'other' holds automated and own checks that cannot be taken out one by one. A "
                                "rise across that day is not growth: compare search, facebook and referral and the "
                                "tour-path steps, never the total."}
    except Exception as e:
        res = {"error": "scoreboard not readable: %s" % e}
    rv = pl.get("revenue") if isinstance(pl.get("revenue"), dict) else {}
    return {
        "as_of_utc": fmt(now), "helper": HELPER_VERSION,
        "execution": {"rolling_24h_minutes": int(round(m24)), "rolling_24h_hours": round(m24 / 60, 2),
                      "rolling_24h_sessions_closed": len(r24), "working_day": wd,
                      "note": "the session log keeps the newest 80 sessions; rolling 24 hours include the night watch"},
        "time_24h_minutes": {"productive_work": productive, "research_and_learning": research,
                             "of_research_that_found_nothing": nothing, "overhead_reading_and_closing": overhead,
                             "by_kind": dict(kinds.most_common())},
        "sessions_24h_by_class": dict(classes),
        "deliverables_24h": {"recorded": sum(deliv.values()), "by_type": dict(deliv.most_common()), "tasks_completed": len(done24)},
        "strategy_24h": {"new_strategies_recorded": new_s, "experiments_started": sorted(set(started + exp_tasks + pj_new)),
                         "ledger_by_status": dict(Counter(str(e.get("status")) for e in es))},
        "results": res,
        "revenue": {"actual_recorded": rv.get("actual", 0), "opportunities_open": rv.get("opportunities_open"),
                    "note": rv.get("note") or "no revenue is recorded and the guide has no way of earning yet; revenue ideas and "
                                              "their figures are kept outside this public repository (planner/revenue/where)"},
        "controller_24h": wake_checks(c.get("sessions"), now, running=(
            parse_ts((c.get("lock") or {}).get("since_utc")) if (c.get("lock") or {}).get("holder") else None)),
        "stops_24h": {"closes_for_lack_of_work": len(closes), "with_a_stop_statement": len(stated),
                      "reasons_given": dict(bases),
                      "followed_within_60_minutes_by_a_session_that_built": followed,
                      "note": "the last number is evidence for judging the stops, never a target and never a gate"}}


def eligible_work(st):
    """What a new session would find to do, in the order it is taken: for the session record and the report."""
    w = []
    if st["package"]["due"]:
        w.append("daily package cut")
    if st.get("ready"):
        w.append("ready tasks: " + ", ".join(str(t.get("id")) for t in st["ready"][:6]))
    if (st.get("evidence") or {}).get("search_console_on_file_not_on_scoreboard"):
        e_ = st["evidence"]["search_console_on_file_not_on_scoreboard"]
        w.append("newer evidence: the Search Console read of %s is on file (%s) and not on the scoreboard (newest row %s): "
                 "enter its totals row first, then plan from it" % (e_.get("read_day"), e_.get("file"), e_.get("scoreboard_newest")))
    if (st.get("unshipped") or {}).get("due"):
        w.append("unshipped work: %d verified pull requests cannot merge until they are cut again from main (%s)"
                 % (len(st["unshipped"]["without_task"]), ", ".join("#%s" % n for n in st["unshipped"]["without_task"][:8])))
    if (st.get("stock") or {}).get("starts_sessions"):
        w.append("operator stock: short by %s (first day to fill: %s)" % (st["stock"]["short_by"], st["stock"].get("fill_first")))
    if st.get("recheck_due"):
        w.append("rechecks: " + ", ".join(str(t.get("id")) for t in st["recheck_due"][:6]))
    if st.get("open_items"):
        w.append("open map items: %d" % len(st["open_items"]))
    if st.get("scouts_due"):
        w.append("scouts: " + ", ".join(str(s.get("id")) for s in st["scouts_due"][:4]))
    if st["projects"]["starts_sessions"]:
        w.append("project steps: " + ", ".join(str(p.get("id")) for p in st["projects"]["due"]))
    if st["frontier"].get("starts_sessions") and st["frontier"].get("more"):
        w.append("frontier questions: %s" % st["frontier"]["open"])
    elif st["frontier"].get("starts_sessions"):
        w.append("learn: open questions until %s are open (%s now), then study and apply" % (LEARN_MIN_OPEN, st["frontier"]["open"]))
    if st["project_discovery"]["starts_sessions"]:
        w.append("project discovery: lens " + ", ".join(st["project_discovery"]["lenses_due"][:8]))
    if st["plan"]["due"]:
        w.append("planning: " + ", ".join(str(x) for x in (st["plan"].get("plannable") or [])[:4]))
    if st["sweep"]["due"]:
        w.append("sweep angles: " + ", ".join(str(x.get("id")) for x in st["sweep"]["due"][:6]))
    if st["fallback"]["due"]:
        w.append("backlog discovery")
    if st["monitor"]["due"]:
        w.append("monitoring pass")
    cx_ = st.get("_constraint_open") if isinstance(st.get("_constraint_open"), dict) else {}
    if cx_.get("investigation"):
        w.insert(0, "investigation: %d areas of the owner's list of 21 Dec 2026 have had no look yet (%s)"
                 % (len(cx_["investigation"]), ", ".join(cx_["investigation"][:13])))
    for p_ in reversed(cx_.get("plays") or []):
        w.insert(0, "play: %s, next step: %s" % (p_.get("id"), p_.get("next_step")))
    return w


def strategy_view(d, now):
    """The 12-month plan (strategy). Its monthly review is due from reviews/first_due_utc on, in every month
    that has no task keyed strategy-review:YYYYMM in the queue or among the completed tasks. Read only."""
    s = d.get("strategy") if isinstance(d.get("strategy"), dict) else {}
    enabled = bool(s.get("enabled"))
    key = "strategy-review:" + now.strftime("%Y%m")
    want = norm_key(key)

    def has(pool):
        return any(isinstance(t, dict) and norm_key(t.get("key") or "") == want for t in (d.get(pool) or []))

    first = parse_ts((s.get("reviews") or {}).get("first_due_utc")) if isinstance(s.get("reviews"), dict) else None
    queued = has("queue")
    return {"enabled": enabled, "review_due": enabled and (first is None or now >= first) and not queued and not has("completed"),
            "review_key": key, "review_queued": queued}


def package_view(d, now):
    """The daily approval package (procedure step 7, DAILY PACKAGE). One cut per UTC date, inside a window that
    ends before Joseph's morning report, recorded as a task keyed package:YYYYMMDD. Due while the window is
    open and no such task is finished. Outside the window nothing is cut: the package stays as the report
    showed it. Read only. (25 Nov 2026: the first unattended session after the rule was written closed
    without cutting, because nothing in the status asked for it.)"""
    pl = d.get("planner") or {}
    pk = pl.get("package") if isinstance(pl.get("package"), dict) else {}
    enabled = bool(pk.get("enabled")) and bool(pl.get("enabled", True))

    def hm(v, default):
        try:
            h, m = str(v).split(":")
            h, m = int(h), int(m)
            if 0 <= h < 24 and 0 <= m < 60:
                return h, m
        except (ValueError, AttributeError):
            pass
        return default

    win = pk.get("window_utc")
    win = win if isinstance(win, list) and len(win) == 2 else list(PKG_WINDOW)
    h0, m0 = hm(win[0], (5, 0))
    h1, m1 = hm(win[1], (10, 30))
    day = now.replace(hour=0, minute=0, second=0, microsecond=0)
    start = day + dt.timedelta(hours=h0, minutes=m0)
    end = day + dt.timedelta(hours=h1, minutes=m1)
    if end <= start:
        start, end = day + dt.timedelta(hours=5), day + dt.timedelta(hours=10, minutes=30)
    key = "package:" + now.strftime("%Y%m%d")
    want = norm_key(key)
    settled = [t for t in (d.get("completed") or []) if isinstance(t, dict) and norm_key(t.get("key") or "") == want]
    queued = [t for t in (d.get("queue") or []) if isinstance(t, dict) and norm_key(t.get("key") or "") == want]
    in_window = start <= now <= end
    due = enabled and in_window and not settled
    stale = [t.get("id") for t in (d.get("queue") or []) if isinstance(t, dict)
             and re.match(r"^package-\d{8}$", norm_key(t.get("key") or ""))
             and (norm_key(t.get("key") or "") != want or now > end)]
    if not enabled:
        nxt = None
    elif now < start and not settled:
        nxt = start
    else:
        nxt = start + dt.timedelta(days=1)
    # A SECOND CUT (27 Nov 2026: the session that cut at 06:29Z then finished a holiday guide, a verified
    # Medicare section for a 7 Dec deadline and a verified correction, and left all three for the next day's
    # package although the window was open). Work that belongs in the package and was finished after the
    # recorded cut makes a second cut due until controller/package/cut_utc is newer than that work.
    recut_for = []
    cpk = (d.get("controller") or {}).get("package")
    cut = parse_ts(cpk.get("cut_utc")) if isinstance(cpk, dict) else None
    if enabled and in_window and settled and cut is not None:
        for t in (d.get("completed") or []):
            if not isinstance(t, dict):
                continue
            done = parse_ts(t.get("done_utc"))
            if done is None or done <= cut:
                continue
            k = norm_key(t.get("key") or "")
            dl = t.get("deliverable") if isinstance(t.get("deliverable"), dict) else {}
            if k.startswith("package-") or t.get("status") == "dropped":
                continue
            if dl.get("type") in ("publish_pr", "pr") or k.startswith("verify-live-"):
                recut_for.append(t.get("id"))
    return {"enabled": enabled, "due": due, "key": key, "task": queued[0].get("id") if queued else None,
            "done_today": bool(settled), "ahead_today": bool(enabled and not settled and now < start),
            "recut_due": bool(recut_for), "recut_for": recut_for[:12],
            "window_utc": ["%02d:%02d" % (h0, m0), "%02d:%02d" % (h1, m1)],
            "stale_tasks": stale, "next_due_utc": fmt(nxt) if nxt else None, "_next": nxt}


ADDENDA_MAX, ADDENDA_CHARS = 10, 900


def addenda_view(d, now):
    """Dated rules of the supervising session (controller/addenda): each {"utc", "by": "supervisor", "rule"} and
    optionally "until_utc" or "retired": true. The procedure tells the worker to follow them like its own
    sentences; they can add to or tighten it and never widen ROLE AND LIMITS. Read only."""
    rows = (d.get("controller") or {}).get("addenda")
    out_rows = []
    for e in (rows if isinstance(rows, list) else []):
        if not isinstance(e, dict) or e.get("retired") or not e.get("rule"):
            continue
        until = parse_ts(e.get("until_utc"))
        if until is not None and until <= now:
            continue
        out_rows.append({"utc": e.get("utc"), "rule": str(e.get("rule"))[:ADDENDA_CHARS]})
    return out_rows[-ADDENDA_MAX:]


def end_current(c, what, now, deliverable=None):
    """Close the item marked by start: add its minutes to the session's productive time."""
    lk = c.get("lock") or {}
    cur = lk.get("current") or {}
    minutes = None
    if cur.get("what") == what:
        t0 = parse_ts(cur.get("since_utc"))
        if t0 is not None:
            minutes = max(0, int(round((now - t0).total_seconds() / 60)))
        lk["productive_min"] = int(lk.get("productive_min") or 0) + (minutes or 0)
        lk.pop("current", None)
    if deliverable:
        lk.setdefault("deliverables", []).append(short(str(deliverable), 120))
    return minutes


def compute(d, now, monitor_hours, run=None, _probe=False, closing=None):
    c = d.get("controller") or {}
    lock = c.get("lock") or {}
    lock_t = parse_ts(lock.get("utc"))
    lock_age = None if not lock_t else int((now - lock_t).total_seconds() // 60)
    lock_live = bool(lock.get("holder")) and lock_age is not None and lock_age < LOCK_STALE_MIN

    g = grace(d)
    soon = now + g
    queue = d.get("queue") or []
    ready, recheck, events, future = [], [], [], []
    for t in queue:
        st = t.get("status")
        if st == READY:
            ready.append(t)
        elif st == WAIT_DATA:
            when = task_date(t)
            if when is None:
                events.append(t)
            elif when <= soon:
                recheck.append(t)
            else:
                future.append((when, t.get("id")))
        elif st == WAIT_OWNER:
            events.append(t)
    ready.sort(key=lambda t: (prio_num(t.get("priority"), 99), str(t.get("id"))))

    live = [t for t in queue if t.get("status") in (READY, WAIT_DATA)]
    queued_items = {t.get("map_item") for t in live if t.get("map_item")}
    queued_scouts = {t.get("scout") for t in live if t.get("scout")}

    om = d.get("opportunity_map") or {}
    lanes = om.get("lane_order") or []
    open_items = [i for i in (om.get("items") or []) if i.get("status") == "open" and i.get("id") not in queued_items]
    open_items.sort(key=lambda i: (lanes.index(i["lane"]) if i.get("lane") in lanes else 99, str(i.get("id"))))

    scouts_due = []
    for s in ((om.get("discovery") or {}).get("scouts") or []):
        when = parse_ts(s.get("next_due_utc"))
        if when is None:
            continue
        if when <= soon:
            if s.get("id") not in queued_scouts:
                scouts_due.append(s)
        else:
            future.append((when, s.get("id")))
    scouts_due.sort(key=lambda s: s.get("next_due_utc") or "")

    mon_t = parse_ts((c.get("monitor") or {}).get("last_utc"))
    mon_age = None if not mon_t else round((now - mon_t).total_seconds() / 3600, 1)
    mon_due = mon_t is None or (soon - mon_t) >= dt.timedelta(hours=monitor_hours)
    if mon_t is not None and not mon_due:
        future.append((mon_t + dt.timedelta(hours=monitor_hours), "monitor"))
    # v4.10 OPERATING WINDOW: outside it only the night watch (the monitoring pass) is due.
    wst = window_state(d, now)
    # A fresh start (no live lock) in the window's last chain_stop_minutes is treated as outside it: a session that
    # would get a few minutes of work only reads the procedure again. A running session keeps the window to its end.
    w_closed = bool(wst.get("active")) and (not wst.get("open") or (
        not lock_live and wst.get("minutes_left", 0) < window_cfg(d)["chain_stop_minutes"]))
    if w_closed:
        nh = window_cfg(d)["night_monitor_hours"]
        mon_due = bool(nh) and (mon_t is None or (soon - mon_t) >= dt.timedelta(hours=nh))
    future.extend(window_future(d, now, mon_t))

    # Tasks that the asking session may not work (not_run names it: the review of a page it built, the check
    # of a correction it applied) are work for the NEXT session. They keep the chain going (eligible) but do
    # not fill this session's pipeline: with only those left, this session still plans and looks for new work
    # instead of closing early. (25 Nov 2026: a session closed after 26 minutes with four hand-offs waiting.)
    handoff = [t for t in ready if run and run in (t.get("not_run") or [])]
    pipeline = len(ready) - len(handoff) + len(recheck) + len(open_items) + len(scouts_due)
    plan = plan_view(d, soon, pipeline)
    if plan["_wake"] is not None:
        future.append((plan["_wake"], "planner cooldown ends"))
    plan.pop("_wake", None)
    sweep = sweep_view(d, soon, plan["lanes"])
    future.extend(sweep.pop("_later"))
    # closing = (start, end) of the session that is closing now: its time counts against the reserve at once,
    # so that a chain is not continued into a reserve that this very session has used up.
    bud_now = budget_view(d, now, *(closing or ()))
    room = discovery_room(bud_now) and not w_closed
    fbv = fallback_view(d, now, soon, pipeline, plan, room)
    frv = frontier_view(d, now, run, room)
    pjv = projects_view(d, now, run, room)
    pdv = project_discovery_view(d, now, run, room, bool(pjv["due"]), bool(frv["more"] and frv["room"]))
    for when_, lens_id in pdv.pop("_later"):
        future.append((when_, "project discovery: lens " + lens_id))
    skv = stock_view(d, now, room)
    if skv["_rest"] is not None:
        future.append((skv["_rest"], "operator stock: its rest ends"))
    skv.pop("_rest", None)
    if not room and not wst.get("active") and (fbv["wanted"] or frv["more"] or frv["enabled"] or pjv["due"] or pdv["lenses_due"] or skv["wanted"]):
        free = room_free_at(d, now, *(closing or ()))
        if free is not None and free > now:
            future.append((free, "usage reserve has room for discovery again"))
    if pjv["_next"] is not None:
        future.append((pjv["_next"], "project step"))
    pjv.pop("_next", None)
    if frv["_slot"] is not None:
        future.append((frv["_slot"], "frontier: next question"))
    frv.pop("_slot", None)
    if fbv["_until"] is not None:
        future.append((fbv["_until"], "backlog discovery"))
    fbv.pop("_until", None)
    pkv = package_view(d, now)
    if pkv["_next"] is not None:
        future.append((pkv["_next"], "daily package cut"))
    pkv.pop("_next", None)
    usv = unshipped_view(d)

    if w_closed:
        def _off(v):
            return [] if isinstance(v, list) else (False if isinstance(v, bool) or v is None else v)
        ready, recheck, open_items, scouts_due, handoff, pipeline = [], [], [], [], [], 0
        plan["due"] = False
        usv["due"] = False
        sweep["due"] = []
        fbv["due"] = False
        pkv["due"], pkv["recut_due"] = False, False
        for v_, keys_ in ((frv, ("due", "starts_sessions", "refill")), (pjv, ("due", "starts_sessions")),
                          (pdv, ("due", "starts_sessions", "lenses_due")), (skv, ("due", "starts_sessions"))):
            for k_ in keys_:
                if k_ in v_:
                    v_[k_] = _off(v_[k_])
    future.sort(key=lambda x: x[0])
    next_due = future[0][0] if future else None
    eligible = (pipeline + len(handoff) + (1 if plan["due"] else 0) + len(sweep["due"]) + (1 if fbv["due"] else 0)
                + (1 if pkv["due"] else 0) + (1 if frv["starts_sessions"] else 0) + len(pjv["due"] if pjv["starts_sessions"] else [])
                + (1 if pdv["starts_sessions"] else 0) + (1 if skv["starts_sessions"] else 0)
                + (1 if usv["due"] else 0))
    # The wake time is the first moment at which a session would really find work. Since 27 Nov 2026 Make's
    # timer looks every 15 minutes (Core plan), so a wake set one grace before something that has no grace
    # (the package window) would start a session that finds nothing due. Candidates: every due time and
    # every due time minus the grace; the first at which work_now holds wins.
    wake_m = wake_minutes(fmt(next_due - g) if next_due else None, now)
    wake_t = (next_due - g) if next_due else None
    if not _probe and future:
        for w in sorted({x - g for x, _ in future} | {x for x, _ in future}):
            if w <= now:
                continue
            if compute(d, w, monitor_hours, run, _probe=True, closing=closing)["work_now"]:
                wake_m, wake_t = wake_minutes(fmt(w), now), w
                break

    def ready_row(t):
        row = {"id": t.get("id"), "priority": t.get("priority"), "workstream": t.get("workstream"),
               "map_item": t.get("map_item"), "scout": t.get("scout"), "title": title_of(t)}
        if t.get("not_run"):
            row["not_run"] = t.get("not_run")
        return row

    return {
        "now": fmt(now),
        "lock": {"holder": lock.get("holder", ""), "utc": lock.get("utc", ""), "age_min": lock_age, "live": lock_live},
        "ready": [ready_row(t) for t in ready],
        "recheck_due": [{"id": t.get("id"), "not_before_utc": fmt(task_date(t)), "title": title_of(t)} for t in recheck],
        "open_items": [{"id": i.get("id"), "lane": i.get("lane"), "class": short(i.get("class", ""), 80)} for i in open_items],
        "scouts_due": [{"id": s.get("id"), "name": s.get("name"), "next_due_utc": s.get("next_due_utc")} for s in scouts_due],
        "event_waits": [{"id": t.get("id"), "status": t.get("status"),
                         "waiting_for": short(next((t[k] for k in WAIT_KEYS if t.get(k)), ""), 150)} for t in events],
        "monitor": {"last_utc": (c.get("monitor") or {}).get("last_utc", ""), "age_hours": mon_age, "due": mon_due},
        "plan": {k: plan[k] for k in ("due", "pipeline", "low_water", "plannable", "saturated")},
        "handoff_waiting": len(handoff),
        "sweep": sweep,
        "fallback": fbv,
        "projects": pjv,
        "stock": skv,
        "project_discovery": pdv,
        "frontier": frv,
        "strategy": strategy_view(d, now),
        "package": pkv,
        "unshipped": usv,
        "evidence": {"search_console_newest": EVIDENCE.get("search_console_read"),
                     **({"search_console_on_file_not_on_scoreboard": EVIDENCE["search_console_file_ahead"],
                         "how": "A read newer than the scoreboard's newest row is on file. Enter it before any plan or stop "
                                "statement cites Search Console: one row at the FRONT of scoreboard.search_console in "
                                "ops/cloud.json {read_utc, period, impressions, clicks, average_position, source, note} "
                                "with the file's own totals, and its page and query rows in search_console_pages and "
                                "search_console_queries (ANNEX monitor, step e)."}
                        if EVIDENCE.get("search_console_file_ahead") else {})},
        "addenda": addenda_view(d, now),
        "budget": bud_now,
        "window": wst,
        "helper": HELPER_VERSION,
        "eligible": eligible,
        "_constraint_open": ({"investigation": [o_["id"] for o_ in investigation_view(d, run)["open"]],
                              "plays": [{"id": r_["id"], "next_step": r_["next_step"]} for r_ in worker_plays(ledger_load())]}
                             if (not _probe and wst.get("open") and constraint_view(d, now, "", run, mode="brief")) else {}),
        "work_now": eligible > 0 or mon_due,
        "grace_minutes": int(g.total_seconds() // 60),
        "next_due_utc": fmt(next_due) if next_due else None,
        "wake_minutes": wake_m,
        "wake_utc": fmt(wake_t) if wake_t else None,
        "next_due": [{"utc": fmt(w), "what": i} for w, i in future[:6]],
        "counts": {"queue": len(queue), "completed": len(d.get("completed") or []),
                   "map_items": len(om.get("items") or []), "owner_review_needed": len(d.get("owner_review_needed") or [])},
    }


def chicago_date(t):
    try:
        from zoneinfo import ZoneInfo
        return t.astimezone(ZoneInfo("America/Chicago")).date()
    except Exception:
        return (t - dt.timedelta(hours=6)).date()


def num(v):
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def outcomes_view(cloud, now, days):
    """Outcome counts from cloud.json's scoreboard: the last DAYS Chicago dates and the DAYS before them."""
    sb = cloud.get("scoreboard") or {}
    rows = {r.get("date_chicago"): r for r in (sb.get("daily") or []) if isinstance(r, dict)}
    today = chicago_date(now)
    fields = ("genuine_visitors", "tour_form_views", "checklist_opens", "assessment_starts", "tour_requests")

    def window(end_offset):
        dates = [(today - dt.timedelta(days=end_offset + i)).isoformat() for i in range(days)]
        tot = {f: 0 for f in fields}
        src = {}
        unknown = {f: 0 for f in fields}
        have = 0
        partial = {}
        for day in dates:
            r = rows.get(day)
            if not r:
                continue
            have += 1
            for f in fields:
                v = num(r.get(f))
                if v is None:
                    unknown[f] += 1
                else:
                    tot[f] += v
            # 19 Dec 2026: a day whose visitors are not separated yet (genuine_visitors null) used to add its by_source
            # counts all the same: on 19 Dec the total stayed 112 while search rose from 13 to 31, and stop statements
            # of the same evening gave both. Such a day's counts are shown apart and added to nothing.
            if num(r.get("genuine_visitors")) is None and any(num(v) is not None and v for v in (r.get("by_source") or {}).values()):
                partial[day] = {k: v for k, v in (r.get("by_source") or {}).items() if num(v) is not None and v}
                continue
            for k, v in (r.get("by_source") or {}).items():
                if num(v) is not None:
                    src[k] = src.get(k, 0) + v
        return {"from": dates[-1], "to": dates[0], "days_with_rows": have, "qualified_visitors": tot["genuine_visitors"],
                "by_source": src, "tour_form_views": tot["tour_form_views"], "checklist_opens": tot["checklist_opens"],
                "assessment_starts": tot["assessment_starts"], "inquiries": tot["tour_requests"],
                "unreadable_days": {f: n for f, n in unknown.items() if n},
                **({"days_not_separated_yet": partial,
                    "days_not_separated_note": "page requests by referrer on a day whose visitors are not separated yet: "
                                               "not visitors, and in none of the sums above"} if partial else {})}

    cur, prev = window(0), window(days)
    totals = sb.get("totals") or {}
    sc = sb.get("search_console") or []
    src = cur["by_source"]
    return {"window": cur, "previous": prev,
            "referrals": {"org_replies": totals.get("org_replies"), "placements_live": totals.get("placements_live"),
                          "referral_emails_sent": totals.get("referral_emails_sent")},
            "tours_confirmed": totals.get("tours_confirmed"),
            # 19 Dec 2026: the newest read by its own time, not the first row of the list; and a read that is on file
            # but not yet on the scoreboard is named beside it
            "search_console_latest": (max((r for r in sc if isinstance(r, dict)), key=lambda r: str(r.get("read_utc") or ""))
                                      if any(isinstance(r, dict) for r in sc) else None),
            "search_console_on_file_not_on_scoreboard": EVIDENCE.get("search_console_file_ahead"),
            "lane_visitors": {"distribution": src.get("facebook", 0), "partnerships": src.get("referral", 0),
                              "search": src.get("search", 0), "other": src.get("other", 0)},
            "note": "Counts come only from the monitor's scoreboard rows; a date without a row is unmeasured, not zero."}


def chicago_offset(t):
    """UTC offset of America/Chicago at the UTC instant t (US rule since 2007: daylight time from the second
    Sunday of March, 08:00 UTC, to the first Sunday of November, 07:00 UTC)."""
    y = t.year
    a = dt.datetime(y, 3, 8, 8, 0, tzinfo=dt.timezone.utc)
    a += dt.timedelta(days=(6 - a.weekday()) % 7)
    b = dt.datetime(y, 11, 1, 7, 0, tzinfo=dt.timezone.utc)
    b += dt.timedelta(days=(6 - b.weekday()) % 7)
    return dt.timedelta(hours=-5) if a <= t < b else dt.timedelta(hours=-6)


def window_cfg(d):
    """planner/operating_window when enabled, with defaults; None otherwise."""
    w = (d.get("planner") or {}).get("operating_window")
    if not isinstance(w, dict) or not w.get("enabled"):
        return None

    def hm(v, default):
        try:
            h, m = (int(x) for x in str(v).split(":"))
            if 0 <= h < 24 and 0 <= m < 60:
                return h, m
        except (ValueError, AttributeError):
            pass
        return default

    def pos(v, default):
        return v if isinstance(v, (int, float)) and not isinstance(v, bool) and v >= 0 else default

    s, e = hm(w.get("start"), (6, 0)), hm(w.get("end"), (22, 0))
    if e <= s:
        s, e = (6, 0), (22, 0)
    return {"start": s, "end": e, "from": parse_ts(w.get("effective_from_utc")),
            "night_monitor_hours": pos(w.get("night_monitor_hours"), 4),
            "chain_stop_minutes": pos(w.get("chain_stop_minutes"), 20)}


def window_times(cfg, now):
    """(open_now, last_open, close_of_that_window, next_open) as UTC datetimes, for the window in Chicago time."""
    def to_utc(local):
        u = local + dt.timedelta(hours=6)
        u = local - chicago_offset(u)
        return local - chicago_offset(u)
    loc = now + chicago_offset(now)
    day = loc.replace(hour=0, minute=0, second=0, microsecond=0)
    def at(dd, hm_):
        return to_utc(dd + dt.timedelta(hours=hm_[0], minutes=hm_[1]))
    o, c = at(day, cfg["start"]), at(day, cfg["end"])
    if now < o:
        prev = day - dt.timedelta(days=1)
        return False, at(prev, cfg["start"]), at(prev, cfg["end"]), o
    nxt = at(day + dt.timedelta(days=1), cfg["start"])
    return (now < c), o, c, nxt


def window_state(d, now):
    """STATUS.window: {active: false} before effective_from_utc or when planner/operating_window is off."""
    cfg = window_cfg(d)
    if cfg is None or (cfg["from"] is not None and now < cfg["from"]):
        res = {"active": False}
        if cfg is not None:
            res["starts_utc"] = fmt(cfg["from"])
            res["until_then"] = ("the rolling 24 hours hold (STATUS.budget): work as inside the window, at any hour, "
                                 "whenever budget.over is false")
        return res
    is_open, o, c, nxt = window_times(cfg, now)
    return {"active": True, "open": is_open,
            "hours_chicago": "%02d:%02d-%02d:%02d" % (cfg["start"] + cfg["end"]),
            "opened_utc": fmt(o), "closes_utc": fmt(c), "next_opens_utc": fmt(nxt),
            "minutes_left": int((c - now).total_seconds() // 60) if is_open else 0,
            "night_monitor_hours": cfg["night_monitor_hours"],
            "outside": ("only the monitoring pass (night watch) runs; nothing else is eligible until %s" % fmt(nxt))}


def window_future(d, now, mon_t):
    """Due times the window adds: its next opening, and the next night watch before that opening."""
    cfg = window_cfg(d)
    if cfg is None or (cfg["from"] is not None and now < cfg["from"]):
        if cfg is not None and cfg["from"] is not None and cfg["from"] > now:
            return [(cfg["from"], "operating window starts")]
        return []
    is_open, o, c, nxt = window_times(cfg, now)
    out_ = [(nxt, "operating window opens")]
    nh = cfg["night_monitor_hours"]
    if nh:
        nw = (mon_t + dt.timedelta(hours=nh)) if mon_t else now
        if is_open:
            nw = max(nw, c)
        if now < nw < nxt:
            out_.append((nw, "night watch: monitoring pass"))
    return out_


def window_next_work(d, now, mon_t):
    """After the window closes: the next night watch, else the next opening."""
    cands = [w for w, _ in window_future(d, now, mon_t)]
    return min(cands) if cands else None


def budget_view(d, now, extra_start=None, extra_end=None):
    """Worker session time against the usage reserve in planner: budget_hours_per_day (rolling 24 hours)
    and budget_hours_per_week (rolling 7 days); a missing or zero value means no limit for that window.
    extra_start: start time of the session that is closing now, counted up to extra_end (default: now)."""
    pl = d.get("planner") or {}
    spans_all = session_spans(d, now, extra_start, extra_end)
    wst = window_state(d, now)
    if wst.get("active"):
        # v4.10: the day's hours count from the opening of the current (or last) window; outside the window
        # nothing is "over": the window itself keeps work out (compute) and lets the night watch in.
        cfg = window_cfg(d)
        is_open, o, c, nxt = window_times(cfg, now)
        limit = pl.get("budget_hours_per_day")
        limit = limit if isinstance(limit, (int, float)) and not isinstance(limit, bool) and limit > 0 else None
        used = sum((min(b, c) - max(a, o)).total_seconds() for a, b in spans_all if b > o and a < c) / 3600
        since7 = now - dt.timedelta(days=7)
        used7 = sum((b - max(a, since7)).total_seconds() for a, b in spans_all if b > since7) / 3600
        m_ = pl.get("budget_margin_minutes")
        m_ = m_ if isinstance(m_, (int, float)) and not isinstance(m_, bool) and m_ >= 0 else BUDGET_MARGIN_MIN
        res = {"over": False, "resume_utc": None, "wake_minutes": None, "mode": "operating window",
               "counted_from_utc": fmt(o), "limit_hours_per_day": limit, "used_hours_24h": round(used, 1),
               "used_minutes_24h": round(used * 60, 1), "limit_hours_per_week": None,
               "used_hours_7d": round(used7, 1), "used_minutes_7d": round(used7 * 60, 1),
               "margin_minutes": int(m_), "learn_hours_per_day": learn_hours(pl), "window": wst}
        if limit is not None:
            res["room_minutes_24h"] = max(0, int(round((limit - used) * 60)))
        # The window is the day's limit (16 hours of window for 16 hours of work): no margin, no "over" inside it.
        if wst.get("open"):
            res["rule"] = ("inside the window there is no reserve: work until the window closes. A close with "
                           "usage-reserve is refused while work is eligible")
        return res
    res = {"over": False, "resume_utc": None, "wake_minutes": None}
    resume = None
    for key, days in (("budget_hours_per_day", 1), ("budget_hours_per_week", 7)):
        limit = pl.get(key)
        limit = limit if isinstance(limit, (int, float)) and not isinstance(limit, bool) and limit > 0 else None
        since = now - dt.timedelta(days=days)
        spans = [(max(a, since), b) for a, b in spans_all if b > since]
        used = sum((b - a).total_seconds() for a, b in spans) / 3600
        tag = "day" if days == 1 else "week"
        res["limit_hours_per_" + tag] = limit
        res["used_hours_" + ("24h" if days == 1 else "7d")] = round(used, 1)
        res["used_minutes_" + ("24h" if days == 1 else "7d")] = round(used * 60, 1)
        margin = room_back = 0.0
        if days == 1 and limit is not None:
            m_ = pl.get("budget_margin_minutes")
            m_ = m_ if isinstance(m_, (int, float)) and not isinstance(m_, bool) and m_ >= 0 else BUDGET_MARGIN_MIN
            r_ = pl.get("budget_resume_minutes")
            r_ = r_ if isinstance(r_, (int, float)) and not isinstance(r_, bool) and r_ >= 0 else BUDGET_RESUME_MIN
            margin, room_back = m_ / 60.0, max(r_, m_) / 60.0
            res["room_minutes_24h"] = max(0, int(round((limit - used) * 60)))
            res["margin_minutes"] = int(m_)
        if limit is not None and used >= limit - margin:
            res["over"] = True
            need = max(0.0, used - (limit - room_back)) * 3600
            wake = None
            for a, b in sorted(spans):
                dur = (b - a).total_seconds()
                if dur >= need:
                    wake = a + dt.timedelta(days=days, seconds=need + 60)
                    break
                need -= dur
            wake = max(wake or now + dt.timedelta(hours=12), now + dt.timedelta(minutes=60))
            resume = wake if resume is None else max(resume, wake)
    res["learn_hours_per_day"] = learn_hours(pl)
    if resume:
        res["resume_utc"] = fmt(resume)
        res["wake_minutes"] = wake_minutes(fmt(resume), now)
    if not res["over"] and res.get("room_minutes_24h") is not None:
        res["rule"] = ("not over: work. A task longer than the room is started all the same: commit as you go, record "
                       "where you are, and the next session continues it. A close with usage-reserve is for over = "
                       "true only")
    return res


def norm_key(s):
    return re.sub(r"[^a-z0-9]+", "-", str(s).lower()).strip("-")


def efficiency_view(d, now, days, a, target):
    """One working day (the last DAYS x 24 hours) in numbers: where the session time went (built, nothing found,
    closing), what came out, how the sessions ran, what the helper cost in context, rework, results, and the
    baseline and the changes to compare with. --record keeps the row under planner/improve/days."""
    from collections import Counter
    pl = d.get("planner") or {}
    im = pl.get("improve") if isinstance(pl.get("improve"), dict) else {}
    since = now - dt.timedelta(days=days)
    ss = []
    for s_ in (d.get("controller") or {}).get("sessions") or []:
        a0, b0 = parse_ts(s_.get("start_utc")), parse_ts(s_.get("end_utc"))
        if a0 and b0 and b0 > since:
            ss.append((a0, b0, s_))
    mins = [max(0.0, (b0 - max(a0, since)).total_seconds() / 60) for a0, b0, _ in ss]
    kinds, measured, deliv, stops = Counter(), 0, Counter(), Counter()
    hp = Counter()
    for _, _, s_ in ss:
        stops[s_.get("stop_reason") or "not recorded"] += 1
        for x in s_.get("deliverables") or []:
            deliv[str(x).split(":")[0]] += 1
        if isinstance(s_.get("time_by_kind"), dict):
            measured += 1
            for k_, v_ in s_["time_by_kind"].items():
                kinds[k_] += int(v_ or 0)
        for k_, v_ in (s_.get("helper") or {}).items() if isinstance(s_.get("helper"), dict) else []:
            hp[k_] += int(v_ or 0)
    real = sorted(m for m, (_, _, s_) in zip(mins, ss) if s_.get("stop_reason") not in ("usage-reserve",) and m >= 1)
    built = sum(v for k, v in kinds.items() if k != "close" and not k.endswith(NOTHING))
    empty = sum(v for k, v in kinds.items() if k.endswith(NOTHING))
    slog = [e for e in ((pl.get("stock") or {}).get("log") or []) if isinstance(e, dict) and (parse_ts(e.get("utc")) or since) > since]
    pdl = [e for e in ((pl.get("project_discovery") or {}).get("log") or []) if isinstance(e, dict) and (parse_ts(e.get("utc")) or since) > since]
    done = [t_ for t_ in d.get("completed") or [] if (parse_ts(t_.get("done_utc")) or since) > since]
    holds = 0
    try:
        with open(PATHS.get("growth") or "ops/growth.json", encoding="utf-8") as fh:
            for i_ in (json.load(fh).get("ready") or []):
                if isinstance(i_, dict) and i_.get("status") == "hold" and (parse_ts(str(i_.get("supervisor_note") or "")[:17]) or since) > since:
                    holds += 1
    except Exception:
        holds = None
    runtime = sum(mins)
    stock_added = sum(int(e.get("added") or 0) for e in slog)
    view = {
        "period": {"from_utc": fmt(since), "to_utc": fmt(now)},
        "sessions": {"count": len(ss), "runtime_hours": round(runtime / 60, 2),
                     "median_minutes": int(real[len(real) // 2]) if real else None,
                     "under_30_minutes": sum(1 for m in real if m < 30), "stop_reasons": dict(stops)},
        "time_hours": {"built": round(built / 60.0, 2), "nothing_found": round(empty / 60.0, 2),
                       "closing": round(kinds.get("close", 0) / 60.0, 2),
                       "by_kind": {k: round(v / 60.0, 2) for k, v in kinds.most_common()},
                       "sessions_measured": "%d of %d" % (measured, len(ss))},
        "output": {"stock_items_added": stock_added, "stock_batches": sum(1 for e in slog if not e.get("empty")),
                   "stock_classes_found_empty": sum(1 for e in slog if e.get("empty")),
                   "tasks_completed": len(done), "deliverables": dict(deliv),
                   "sprints_that_built": sum(1 for e in pdl if e.get("built") or e.get("project")),
                   "sprints_empty": sum(1 for e in pdl if not (e.get("built") or e.get("project"))),
                   "strategies_opened": sum(1 for e in pdl if e.get("project"))},
        "per_hour": {"deliverables_per_session_hour": round(sum(deliv.values()) / (runtime / 60.0), 2) if runtime else None,
                     "stock_items_per_stock_hour": (round(stock_added / (kinds.get("stock", 0) / 60.0), 1)
                                                    if kinds.get("stock") else None)},
        "context": {"helper_calls": hp.get("calls"), "helper_chars": hp.get("chars"), "status_calls": hp.get("status_calls"),
                    "status_chars": hp.get("status_chars"),
                    "status_chars_per_call": int(hp["status_chars"] / hp["status_calls"]) if hp.get("status_calls") else None,
                    "status_calls_by_digest": hp.get("status_file_calls") or 0,
                    "status_chars_kept_in_files": hp.get("status_file_chars") or 0,
                    "read_it": "status_chars is what sessions READ since helper 4.12.4 (17 Dec 2026): a digest call counts "
                               "1,200; before that day every call counted its full output"},
        "rework": {"helper_refusals_and_errors": hp.get("refused"), "items_put_on_hold_by_the_supervisor": holds},
    }
    procs, ann, ann_chars, text_chars = Counter(), Counter(), 0, 0
    core_chars = im.get("core_chars") if isinstance(im.get("core_chars"), dict) else {}
    for _, _, s_ in ss:
        pr_ = s_.get("procedure") if isinstance(s_.get("procedure"), dict) else {}
        cv_ = str(pr_.get("core") or "4")
        procs[cv_] += 1
        for n_ in pr_.get("annexes") or []:
            ann[str(n_)] += 1
        ann_chars += int(pr_.get("annex_chars") or 0)
        text_chars += int(core_chars.get(cv_) or 0) + int(pr_.get("annex_chars") or 0)
    view["procedure"] = {
        "sessions_by_core": dict(procs), "annex_reads": dict(ann), "annex_chars": ann_chars,
        "procedure_chars_read": text_chars,
        "procedure_and_helper_chars_per_session": (int((text_chars + int(hp.get("chars") or 0)) / len(ss)) if ss else None),
        "handovers": stops.get("handover", 0),
        "refusals_by_command": dict(sum((Counter({str(k_): int(v_) for k_, v_ in (s_.get("refused_by") or {}).items()})
                                         for _, _, s_ in ss if isinstance(s_.get("refused_by"), dict)), Counter())),
        "read_it": "procedure_chars_read counts the Control row as each session's core delivers it (planner/improve/"
                   "core_chars: core 4 is the unfiltered row of v4.4.1) plus the annexes it printed. Fewer characters "
                   "read is only a gain if output per session hour and the share of sessions that reach 30 minutes "
                   "do not fall."}
    try:
        ov = outcomes_view(load(a.cloud), now, 7)
        view["results"] = {"last_7_days": ov.get("window"), "the_7_days_before": ov.get("previous")}
    except Exception:
        view["results"] = "ops/cloud.json not readable"
    view["baseline"] = im.get("baseline")
    view["changes"] = [e for e in (im.get("log") or []) if isinstance(e, dict)][-5:]
    view["read_it"] = ("built against nothing_found and closing is the share of session time that ended in work; "
                       "output per hour and the results decide whether a change stays. Activity is not the measure: "
                       "tour requests, tour-form views, assessment starts and visitors are.")
    if a.record:
        row = {"day_to_utc": fmt(now), "sessions": len(ss), "runtime_hours": view["sessions"]["runtime_hours"],
               "median_minutes": view["sessions"]["median_minutes"], "under_30": view["sessions"]["under_30_minutes"],
               "built_hours": view["time_hours"]["built"], "nothing_found_hours": view["time_hours"]["nothing_found"],
               "closing_hours": view["time_hours"]["closing"], "stock_added": stock_added, "tasks_completed": len(done),
               "deliverables": sum(deliv.values()), "status_chars": hp.get("status_chars"), "status_calls": hp.get("status_calls"),
               "refusals": hp.get("refused"), "holds": holds,
               "stop_reasons": dict(stops), "sessions_by_core": dict(procs), "annex_reads": dict(ann),
               "procedure_chars_read": text_chars,
               "per_session_chars": view["procedure"]["procedure_and_helper_chars_per_session"],
               "deliverables_per_session_hour": view["per_hour"]["deliverables_per_session_hour"]}
        imw = d.setdefault("planner", {}).setdefault("improve", {})
        rows_ = [r_ for r_ in (imw.get("days") or []) if isinstance(r_, dict) and str(r_.get("day_to_utc"))[:10] != fmt(now)[:10]]
        rows_.append(row)
        imw["days"] = rows_[-90:]
        save(target, d)
        view["recorded"] = True
    return view


def idle_wake(d, st, now):
    """Minutes to the next look after a session that produced nothing: an hour, sooner for something with a date."""
    v = (d.get("controller") or {}).get("idle_after_nothing_min")
    wait = v if isinstance(v, int) and not isinstance(v, bool) and v >= NEXT_CHECK_MIN else IDLE_AFTER_NOTHING_MIN
    for e in st.get("next_due") or []:
        t = parse_ts(e.get("utc")) if isinstance(e, dict) else None
        if t and t > now and not str(e.get("what", "")).startswith("sweep angle"):
            wait = min(wait, max(NEXT_CHECK_MIN, math.ceil((t - now).total_seconds() / 60)))
    return wait


def bell_view(d, st, now, a):
    """For whoever queued work from outside a worker session: start the worker now, or why there is no need."""
    lock, win = st.get("lock") or {}, st.get("window") or {}
    ready = [r.get("id") for r in (st.get("ready") or [])] + [r.get("id") for r in (st.get("recheck_due") or [])]
    if not ready:
        return {"ring": False, "why": "no task is ready: nothing for a session to take"}
    if win.get("active") and not win.get("open"):
        return {"ring": False, "why": "outside the working day; the first session of the day takes it at %s" % win.get("next_opens_utc")}
    if lock.get("holder") and lock.get("live"):
        return {"ring": False, "why": "session %s is running and takes ready work before it ends" % lock["holder"]}
    return {"ring": True, "ready": ready[:12],
            "report_to_make": {"tool": "the Make connector's scenario run, once, after the push", "scenarioId": 7147057,
                               "data": {"run_id": "queued-" + now.strftime("%Y%m%dT%H%MZ"), "next": "yes", "done": "0",
                                        "outcome": outcome_for_make("New work queued from outside a session: %s" % ", ".join(str(r) for r in ready[:6]), a)},
                               "rule": "Pass data exactly as printed. Only after the push, so that the session finds the task."}}


def wake_minutes(next_due_utc, now):
    t = parse_ts(next_due_utc)
    if t is None:
        return WAKE_DEFAULT
    return max(WAKE_MIN, min(WAKE_MAX, math.ceil((t - now).total_seconds() / 60)))


def all_ids(d):
    ids = []
    for key in ("queue", "completed", "blocked"):
        ids += [str(t.get("id")) for t in (d.get(key) or []) if isinstance(t, dict)]
    return ids


def next_id(d):
    nums = [int(m.group(1)) for i in all_ids(d) for m in [re.match(r"^ACQ-(\d+)$", i)] if m]
    return "ACQ-%03d" % ((max(nums) if nums else 0) + 1)


STEP = re.compile(r"^([^\[\]]+)?(?:\[([^\]=]+)(?:=([^\]]*))?\])?$")


def walk(root, path):
    """Return (parent, key) for PATH such as opportunity_map/items[id=D13]/status."""
    parent, key, node = None, None, root
    steps = [p for p in path.split("/") if p]
    for n, step in enumerate(steps):
        m = STEP.match(step)
        if not m:
            fail("bad path step: " + step)
        name, sel, val = m.groups()
        if name is not None:
            if not isinstance(node, dict):
                fail("not an object at: " + step)
            if name not in node and sel is None and n < len(steps) - 1:
                node[name] = {}
            parent, key = node, name
            node = node.get(name)
        if sel is not None:
            if not isinstance(node, list):
                fail("not a list at: " + step)
            if val is None:
                idx = int(sel)
            else:
                hits = [n for n, e in enumerate(node) if isinstance(e, dict) and str(e.get(sel)) == val]
                if len(hits) != 1:
                    fail("%d matches for %s" % (len(hits), step))
                idx = hits[0]
            parent, key = node, idx
            node = node[idx]
    if parent is None:
        fail("empty path")
    return parent, key


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("cmd")
    p.add_argument("args", nargs="*")
    p.add_argument("--loop", default="ops/esc-tour-loop.json")
    p.add_argument("--file")
    p.add_argument("--from", dest="src")
    p.add_argument("--now")
    p.add_argument("--monitor-hours", type=float, default=12)
    p.add_argument("--status", default="done")
    p.add_argument("--done", type=int, default=0)
    p.add_argument("--changed", type=int, default=0)
    p.add_argument("--outcome", default="")
    p.add_argument("--launch", default="")
    p.add_argument("--tasks", default="")
    p.add_argument("--front", action="store_true")
    p.add_argument("--keep", type=int)
    p.add_argument("--added", type=int, default=0)
    p.add_argument("--result", default="")
    p.add_argument("--result-file", dest="result_file")
    p.add_argument("--cooldown-hours", type=float)
    p.add_argument("--days", type=int, default=7)
    p.add_argument("--record", action="store_true")
    p.add_argument("--cloud", default="ops/cloud.json")
    p.add_argument("--allow-repeat", action="store_true")
    p.add_argument("--recheck-hours", type=float)
    p.add_argument("--stop-reason", default="")
    p.add_argument("--considered", default="")
    p.add_argument("--resume-when", default="")
    p.add_argument("--run", default="")
    p.add_argument("--avenue", default="")
    p.add_argument("--lane", default="")
    p.add_argument("--candidates", type=int, default=0)
    p.add_argument("--new-evidence", default="")
    p.add_argument("--verdict", default="")
    p.add_argument("--fallback-skipped", default="")
    p.add_argument("--package-skipped", default="")
    p.add_argument("--built", default="")
    p.add_argument("--growth")
    p.add_argument("--full", action="store_true")
    p.add_argument("--empty", action="store_true")
    p.add_argument("--class", dest="klass", default="")
    p.add_argument("--state")
    p.add_argument("--core", default="")
    p.add_argument("--stop-file", dest="stop_file", default="")
    a = p.parse_args()

    if a.result_file:
        try:
            with open(a.result_file, encoding="utf-8") as fh:
                a.result = fh.read()
        except (OSError, UnicodeDecodeError) as e:
            fail("cannot read --result-file %s: %s" % (a.result_file, e))
    elif RESULT_SHELL_MARKS.search(a.result or ""):
        fail("the shell changed your --result text before the helper saw it (a dollar sign was expanded: an amount "
             "lost its leading figure or became the shell's own name). Nothing was recorded. Write the text to a "
             "file and pass --result-file FILE.", 5)

    now = parse_ts(a.now) if a.now else dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    if now is None:
        fail("bad --now")
    target = a.file or a.loop
    d = load(target)
    PATHS["growth"] = a.growth or os.path.join(os.path.dirname(a.loop) or ".", "growth.json")
    PATHS["loop"] = target
    try:
        with open(a.cloud, encoding="utf-8") as fh:
            rows_ = ((json.load(fh).get("scoreboard") or {}).get("search_console") or [])
        reads_ = sorted(str(r.get("read_utc")) for r in rows_ if isinstance(r, dict) and r.get("read_utc"))
        EVIDENCE["search_console_read"] = reads_[-1] if reads_ else None
    except Exception:
        pass
    # 19 Dec 2026 (owner: "whether the worker is using the latest available evidence"). That day a Search Console read
    # lay in ops/research/gsc-2026-12-19-chrome.md from 15:39Z (30 clicks) while the scoreboard's newest row was the
    # read of 16 Dec (22 clicks): for seven hours every plan and stop statement used the old read and named "no new
    # read" as its reason. A read file newer than the newest scoreboard row is now shown in status, counts as work a
    # session can do (enter its totals row: ANNEX monitor, step e) and moves the lens marker. UNDO: remove this block.
    try:
        rdir_ = os.path.join(os.path.dirname(a.loop) or ".", "research")
        newest_ = None
        for f_ in sorted(os.listdir(rdir_), reverse=True):
            if re.match(r"gsc-\d{4}-\d{2}-\d{2}.*\.md$", f_):
                with open(os.path.join(rdir_, f_), encoding="utf-8") as fh:
                    if re.match(r"# Search Console (read|rows)", fh.readline()):
                        newest_ = f_
                        break
        on_board_ = str(EVIDENCE.get("search_console_read") or "")[:10]
        if newest_ and newest_[4:14] > on_board_:
            EVIDENCE["search_console_file_ahead"] = {"file": "ops/research/" + newest_, "read_day": newest_[4:14],
                                                     "scoreboard_newest": on_board_ or None}
            EVIDENCE["search_console_read"] = "%s (on file: %s)" % (newest_[4:14], newest_)
    except Exception:
        pass
    cmd, args = a.cmd, a.args
    # v4.11: who is calling (the run named, else the lock's holder) and what kind of work this command records
    holder_ = (((d.get("controller") or {}).get("lock") or {}).get("holder") or "") if isinstance(d, dict) else ""
    kind_ = KIND_OF.get(cmd)
    if cmd == "stock-batch" and a.empty:
        kind_ = "stock" + NOTHING
    elif cmd == "explore" and not a.added:
        kind_ = "discovery" + NOTHING
    elif cmd == "project-discover" and not a.built.strip() and not a.src:
        kind_ = "lab" + NOTHING
    CTX.update({"cmd": cmd, "now": now, "kind": kind_, "loop": target, "full": bool(a.full),
                "lean": lean_on(d), "arg0": (args[0] if args else ""),
                "loopdir": os.path.dirname(a.loop) or ".",
                "sid": (args[0] if (cmd in ("lock", "close") and args) else (a.run or holder_)) or ""})
    refused_ = public_screen(cmd, args, a)
    if refused_:
        out({"refused": True, "wrote": "nothing", "reason": PUBLIC_REFUSAL, "findings": refused_[:6]}, 6)

    if cmd == "research":
        # v4.12: what earlier sessions already wrote on a question, so that it is read and not researched again
        words_ = [w_.lower() for w_ in args if w_.strip()]
        if not words_:
            fail("usage: research WORD [WORD ...] (lists the files of ops/research, ops/strategy, ops/proposals, "
                 "ops/reviews and ops/improve/proposals that carry every word in their name or first 4,000 characters)")
        root_ = CTX.get("loopdir") or "ops"
        hits_ = []
        for sub_ in ("research", "strategy", "proposals", "reviews", os.path.join("improve", "proposals")):
            base_ = os.path.join(root_, sub_)
            if not os.path.isdir(base_):
                continue
            for fn_ in sorted(os.listdir(base_)):
                p_ = os.path.join(base_, fn_)
                if not os.path.isfile(p_) or not fn_.lower().endswith((".md", ".txt", ".csv")):
                    continue
                try:
                    with open(p_, encoding="utf-8", errors="replace") as fh:
                        head_ = fh.read(4000)
                    size_ = os.path.getsize(p_)
                except Exception:
                    continue
                name_l = fn_.lower()
                hay_ = name_l + " " + head_.lower()
                if not all(w_ in hay_ for w_ in words_):
                    continue
                dm_ = re.search(r"(20\d\d-\d\d-\d\d)", fn_)
                first_ = next((ln_.strip().lstrip("# ").strip() for ln_ in head_.splitlines() if ln_.strip()), "")
                hits_.append((sum(1 for w_ in words_ if w_ in name_l), dm_.group(1) if dm_ else "", {
                    "file": os.path.join(root_, sub_, fn_), "bytes": size_, "first_line": short(first_, 140)}))
        hits_.sort(key=lambda h_: (h_[0], h_[1]), reverse=True)
        out({"words": words_, "found": len(hits_), "files": [h_[2] for h_ in hits_[:15]],
             "note": "read the file before researching the question again; a dated file older than 30 days is "
                     "re-read at its source only where a figure, a date or a rule may have changed"})

    if cmd == "annex":
        av_ = annexes_available()
        if not args or args[0] in ("list", "index"):
            out({"annexes": av_, "read_this_session": sorted(annexes_read()),
                 "how": "python3 ops/loopctl.py annex NAME --run <RUN> prints one"})
        name_ = args[0].strip().lower()
        name_ = name_[:-3] if name_.endswith(".md") else name_
        if name_ not in av_:
            fail("no annex named %s; there are: %s" % (name_, ", ".join(sorted(av_)) or "none in ops/procedure"))
        text_ = annex_text(name_)
        sd0_ = side_get()
        again_ = name_ in (sd0_.get("annexes") or {})
        if not isinstance(sd0_.get("annexes"), dict):
            sd0_["annexes"] = {}
        sd0_["annexes"][name_] = {"sha": av_[name_]["sha"], "chars": len(text_)}
        side_put()
        page_ = "ANNEX %s | check code %s | %d characters%s\n" % (
            name_, av_[name_]["sha"], len(text_), " | already printed once in this session" if again_ else "") + text_
        side_count(page_)
        sys.stdout.write(page_)
        sys.exit(0)

    if cmd == "part":
        namep_ = (args[0] if args else "").strip().lower()
        if namep_ not in LEAN_PART_NAMES:
            out({"parts": list(LEAN_PART_NAMES), "how": "python3 ops/loopctl.py part NAME --run <RUN> prints one; "
                                                        "`constraint` prints every text of the constraint, `status --full` "
                                                        "the whole status"}, 0 if not namep_ else 2)
        runp_ = a.run or holder_ or None
        stp_ = compute(d, now, a.monitor_hours, runp_)
        objp_ = ({"constraint": constraint_view(d, now, a.cloud, runp_)} if namep_ == "constraint"
                 else lean_part(namep_, stp_, d, now))
        sdp_ = side_get()
        if not isinstance(sdp_.get("parts"), dict):
            sdp_["parts"] = {}
        sdp_["parts"][namep_] = fmt(now)
        side_put()
        out({"part": namep_, **(objp_ or {})})
    if cmd == "stop-template":
        runt_ = a.run or holder_ or None
        stt_ = compute(d, now, a.monitor_hours, runt_)
        kindst_ = open_kinds(stt_)
        needt_ = bool(constraint_view(d, now, "", runt_, mode="brief"))
        stoodt_ = lean_stop_today(d, now)
        reft_ = lean_stop_ref(d, now, kindst_, needt_)
        out({"open_work": eligible_work(stt_), "kinds_the_statement_answers_for": kindst_,
             "by_reference": ({"possible": True, "statement_of": reft_["run"], "made_utc": reft_["utc"],
                               "how": "close with --stop-reason no-worthwhile-work and --considered '<what this session "
                                      "looked at and what it showed, at least %d characters>', without --stop-file" % STOP_WHY_MIN}
                              if reft_ else
                              {"possible": False,
                               "why": ("the statement of %s stands on these records but does not answer for: %s"
                                       % (stoodt_["utc"], ", ".join(k_ for k_ in kindst_ if k_ not in stoodt_["open"]) or "the constraint part")
                                       if stoodt_ else "no full statement was made today on exactly the records now on file")}),
             "stop_file_shape": {"reconsidered": "<what holds the business back today by the numbers, and which other approaches "
                                                 "you weighed; at least %d characters>" % STOP_RECONSIDERED_MIN,
                                 "open": {k_: {"basis": " | ".join(STOP_BASES), "why": "<at least %d characters>" % STOP_WHY_MIN}
                                          for k_ in kindst_},
                                 **({"constraint": {k_: "<at least %d characters>" % m_ for k_, m_ in STOP_CONSTRAINT_MIN}}
                                    if needt_ else {})},
             "the_five_reasons": STOP_BASES_MEAN,
             "a_close_for_lack_of_work_needs_now": (lean_close_needs(d, now, stt_, runt_, "", "x" * STOP_WHY_MIN, "", shape=False)
                                                    if lean_on(d) else None),
             "note": "a statement of judgment: no count, no minutes; a short true one is better than a padded one. "
                     "Nothing of a private kind goes into it: name a private row by its id. The constraint, its plays and "
                     "the numbers are in your first status (`part constraint` prints them again); `constraint` prints every "
                     "text, about 27,000 characters: only where you need a play's full evidence."})
    if cmd in LEAN_PART_GATE and lean_on(d) and CTX.get("sid"):
        sdg_ = side_get()
        needp_ = LEAN_PART_GATE[cmd]
        if sdg_.get("lean_first") and needp_ not in (sdg_.get("parts") if isinstance(sdg_.get("parts"), dict) else {}):
            out({"refused": True, "wrote": "nothing",
                 "reason": "PRINT THE PART FIRST: this session's first status left out the text for this step. Print it "
                           "with python3 ops/loopctl.py part %s --run <RUN>, check what you have done or are about to do "
                           "against it, then repeat this command." % needp_,
                 "parts": [needp_]}, 7)
    if cmd in ANNEX_GATED and session_core() >= 5:
        miss_ = [n_ for n_ in annex_needed(cmd, args, d, a.built) if n_ not in annexes_read()]
        if miss_:
            out({"refused": True, "wrote": "nothing",
                 "reason": "READ THE ANNEX FIRST (procedure v5): the text for this step is ANNEX %s. Print %s with "
                           "python3 ops/loopctl.py annex <name> --run <RUN>, read it, check what you have done or are "
                           "about to do against it, then repeat this command."
                           % (" and ANNEX ".join(miss_), "it" if len(miss_) == 1 else "each"),
                 "annexes": miss_}, 7)

    if cmd == "status":
        st = compute(d, now, a.monitor_hours, a.run or None)
        sdc_ = side_get()
        pcl_ = (d.get("controller") or {}).get("procedure_core")
        if a.core.strip():
            sdc_["core"] = a.core.strip()
            side_put()
        elif (isinstance(pcl_, dict) and str(pcl_.get("core") or "4") != "4" and CTX.get("sid")
              and not sdc_.get("core") and not sdc_.get("status_calls")):
            # the Control row carries this core since controller/procedure_core/since_utc: a session whose FIRST status
            # comes after the switch read that text, whether or not it passed the flag
            sdc_["core"] = str(pcl_["core"])
            side_put()
        if a.run:
            st["ready_next_session"] = [r for r in st["ready"] if a.run in (r.get("not_run") or [])]
            st["ready"] = [r for r in st["ready"] if a.run not in (r.get("not_run") or [])]
        im_ = (d.get("planner") or {}).get("improve") if isinstance((d.get("planner") or {}).get("improve"), dict) else {}
        me_ = [str(m_.get("text")) for m_ in (im_.get("methods") or []) if isinstance(m_, dict) and m_.get("text")]
        if me_:
            st["methods"] = me_[-METHODS_MAX:]
        if session_core() >= 5:
            av_ = annexes_available()
            rd_ = annexes_read()
            due_ = annexes_due(st, d, now)
            if isinstance(pcl_, dict) and pcl_.get("read_all"):
                # the way back (supervisor's switch): every annex is read at the start, as the one text was
                due_ = [n_ for n_ in ANNEX_NAMES if n_ != "owner-words"]
            st["annexes"] = {"read_first": [n_ for n_ in due_ if n_ in av_ and n_ not in rd_],
                             "read": sorted(rd_),
                             "how": "python3 ops/loopctl.py annex NAME --run <RUN>; each before its step, once a "
                                    "session; none whose step you do not reach"}
            if isinstance(st.get("strategy"), dict):
                st["strategy"]["brief"] = strategy_brief(d, now)
        st["ledger"] = ledger_brief(ledger_load())
        lb_ = lessons_brief()
        if lb_:
            st["lessons"] = lb_
        cv_ = constraint_view(d, now, a.cloud, a.run or holder_ or None)
        if cv_:
            st = dict([("constraint", cv_)] + list(st.items()))
        st.pop("_constraint_open", None)
        cs_ = (d.get("controller") or {}).get("sessions") or []
        lk_ = (d.get("controller") or {}).get("lock") or {}
        wc_ = wake_checks(cs_, now, running=(parse_ts(lk_.get("since_utc")) if lk_.get("holder") else None))
        st["controller_check"] = ({"late_start_after_the_last_report": wc_["late"][-1], "note": wc_["note"],
                                   "say": "name this in your OUTCOME in a few words (the supervising session reads it)"}
                                  if wc_["late"] and wc_["late"][-1].get("closed_utc") == ((cs_ or [{}])[0] or {}).get("end_utc")
                                  else None)
        if CTX.get("sid") and not st.get("work_now"):
            st["report_to_make"] = {"tool": "the Make connector's scenarios_run, once", "scenarioId": 7147057, "responsive": True,
                                    "data": {"run_id": CTX.get("sid"), "next": "no", "done": "0",
                                             "outcome": outcome_for_make("Nothing due; resume: %s %s" % (
                                                 st.get("next_due_utc") or "", ((st.get("next_due") or [{}])[0] or {}).get("what") or ""), a),
                                             "wake_minutes": str(st.get("wake_minutes"))},
                                    "rule": "Nothing is due (procedure step 3): pass data exactly as printed, every value unchanged. "
                                            + OUTCOME_RULE}
        if public_is_open():
            st["public_repository"] = PUBLIC_NOTE
        economy(st)
        sdl_ = side_get()
        if (lean_on(d) and CTX.get("sid") and not CTX.get("full") and os.environ.get("ESCG_STATUS_TO_FILE") != "1"
                and int(sdl_.get("status_calls") or 0) == 0):
            # v5.3: the first status of a session, lean. The whole status goes to the status file.
            pathl_ = os.environ.get("ESCG_STATUS_FILE") or "/tmp/status.json"
            try:
                with open(pathl_, "w", encoding="utf-8") as fh_:
                    json.dump(st, fh_, ensure_ascii=False, indent=1)
            except OSError:
                pathl_ = None
            lv_, movedl_, shownl_ = lean_first_status(st, d, now, pathl_,
                                                      open_kinds(compute(d, now, a.monitor_hours, a.run or None)))
            sdl_["lean_first"] = True
            sdl_["lean_first_chars"] = len(json.dumps(lv_, indent=1, ensure_ascii=False))
            sdl_["lean_moved"] = movedl_[:12]
            if not isinstance(sdl_.get("parts"), dict):
                sdl_["parts"] = {}
            for p_ in shownl_:
                sdl_["parts"].setdefault(p_, fmt(now))
            side_put()
            out(lv_)
        sd2_ = side_get()
        if (CTX.get("sid") and not CTX.get("full") and int(sd2_.get("status_calls") or 0) >= 1
                and os.environ.get("ESCG_STATUS_TO_FILE") != "1"):
            path_ = os.environ.get("ESCG_STATUS_FILE") or "/tmp/status.json"
            try:
                with open(path_, "w", encoding="utf-8") as fh_:
                    json.dump(st, fh_, ensure_ascii=False, indent=1)
            except OSError:
                path_ = None
            if path_:
                dg_ = status_digest(st, path_)
                cb_ = constraint_view(d, now, a.cloud, a.run or holder_ or None, mode="brief")
                if cb_:
                    dg_ = dict([("constraint", cb_)] + list(dg_.items()))
                if lean_on(d):
                    dg_["one_text"] = ("python3 ops/loopctl.py part NAME prints one standing text (lab, stock, strategy, "
                                       "constraint, methods, lessons, fallback, rules): use it instead of status --full")
                if public_is_open():
                    dg_["public_repository"] = ("readable by anyone: nothing of a private kind is written here (the "
                                                "first status of the session has the list); before every push: "
                                                "python3 ops/tools/public_guard.py")
                out(dg_)
        out(st)

    if cmd == "method-add":
        # a way of working that saved time or context without weakening a check, for the sessions after this one
        text_ = " ".join(args).strip() or (a.result or "").strip()
        c = controller(d)
        if not c["lock"].get("holder"):
            fail("no session holds the lock")
        if not text_ or len(text_) > METHOD_CHARS:
            fail("usage: method-add TEXT (one or two sentences, at most %d characters: what to do, and the number it "
                 "saved or should save). A method never loosens a check, a reader, a disclosure or a gate." % METHOD_CHARS)
        im = d.setdefault("planner", {}).setdefault("improve", {})
        ms = im.setdefault("methods", [])
        ms.append({"utc": fmt(now), "run": c["lock"].get("holder"), "text": text_})
        del ms[:-METHODS_MAX]
        save(target, d)
        out({"ok": True, "methods": len(ms), "note": "shown to every session at its first status; the supervising "
             "session reads them daily and removes one that costs more than it saves"})

    if cmd in ("pool-check", "pool-add"):
        # ONE screen for organisations: contacted, in the stock, on hold, screened before, or new
        def dom_(s):
            s = re.sub(r"^[a-z]+://", "", str(s).strip().lower()).split("/")[0].split("@")[-1].split(":")[0]
            return s[4:] if s.startswith("www.") else s
        doms = [x for x in (dom_(v) for v in args) if x and "." in x]
        if not doms:
            fail("usage: pool-check DOMAIN [DOMAIN ...]   |   pool-add --class CLASS --verdict VERDICT DOMAIN [DOMAIN ...] "
                 "(verdict in a few words: no route, no fit, out of area, walled, wrong domain, phone or form only)")
        hh = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()[:16]
        sk = d.setdefault("planner", {}).setdefault("stock", {})
        reg = sk.get("screened") if isinstance(sk.get("screened"), dict) else {}
        if cmd == "pool-add":
            if not (a.verdict or "").strip():
                fail("--verdict is required (a few words: no route, no fit, out of area, walled, wrong domain)")
            for s_ in doms:
                reg[hh(s_)] = {"v": short(a.verdict, 50), "c": short(a.klass or "", 40), "utc": fmt(now)[:10]}
            if len(reg) > SCREENED_MAX:
                for k_ in sorted(reg, key=lambda k: str(reg[k].get("utc")))[: len(reg) - SCREENED_MAX]:
                    reg.pop(k_, None)
            sk["screened"] = reg
            save(target, d)
            out({"ok": True, "recorded": len(doms), "register": len(reg)})
        known = {}
        try:
            with open(PATHS.get("growth") or "ops/growth.json", encoding="utf-8") as fh:
                for i_ in (json.load(fh).get("ready") or []):
                    if isinstance(i_, dict) and i_.get("domain_sha256"):
                        known.setdefault(str(i_["domain_sha256"]), "in the stock file: %s (%s)" % (i_.get("status"), i_.get("tag")))
        except Exception:
            pass
        state_text = ""
        try:
            with open(a.state or os.path.join(os.path.dirname(a.loop) or ".", "state.json"), encoding="utf-8") as fh:
                state_text = fh.read()
        except Exception:
            pass
        res, new = [], []
        for s_ in doms:
            h_ = hh(s_)
            if h_ in known:
                res.append({"domain": s_, "state": known[h_]})
            elif h_ in state_text:
                res.append({"domain": s_, "state": "on record in ops/state.json (written to, answered, declined or bounced): not again"})
            elif h_ in reg:
                r_ = reg[h_]
                res.append({"domain": s_, "state": "screened %s: %s%s" % (r_.get("utc"), r_.get("v"), (" (" + r_["c"] + ")") if r_.get("c") else "")})
            else:
                res.append({"domain": s_, "state": "new", "domain_sha256": h_})
                new.append(s_)
        out({"results": res, "new": new, "note": "read only the new ones; record every one you reject with pool-add"})

    if cmd == "efficiency":
        out(efficiency_view(d, now, max(1, a.days) if "--days" in sys.argv else 1, a, target))

    if cmd == "plan":
        st = compute(d, now, a.monitor_hours)
        pv = plan_view(d, now + grace(d), st["plan"]["pipeline"])
        pv.pop("_wake", None)
        pl = d.get("planner") or {}
        pv["min_score"] = float(pl.get("min_score", PLAN_MIN_SCORE))
        pv["recent_plans"] = (pl.get("log") or [])[:6]
        out(pv)

    if cmd == "outcomes":
        try:
            cloud = load(a.cloud)
        except (OSError, ValueError) as e:
            fail("cannot read %s: %s" % (a.cloud, e))
        view = outcomes_view(cloud, now, max(1, a.days))
        if a.record:
            pl = d.setdefault("planner", {})
            rows = pl.setdefault("outcomes", [])
            w = view["window"]
            row = {"to": w["to"], "days": a.days, "days_with_rows": w["days_with_rows"],
                   "qualified_visitors": w["qualified_visitors"], "by_source": w["by_source"],
                   "inquiries": w["inquiries"], "tour_form_views": w["tour_form_views"],
                   "org_replies_total": view["referrals"]["org_replies"],
                   "placements_live_total": view["referrals"]["placements_live"],
                   "tours_confirmed": view["tours_confirmed"], "recorded_utc": fmt(now)}
            rows[:] = [r for r in rows if not (r.get("to") == w["to"] and r.get("days") == a.days)]
            rows.insert(0, row)
            del rows[26:]
            save(target, d)
            view["recorded"] = True
        out(view)

    if cmd == "plan-done":
        if not args:
            fail("usage: plan-done LANE --added N --result TEXT [--cooldown-hours H]")
        pl = d.get("planner")
        if not isinstance(pl, dict):
            fail("no planner block in " + target)
        hits = [ln for ln in pl.get("lanes") or [] if ln.get("id") == args[0]]
        if len(hits) != 1:
            fail("unknown lane: " + args[0])
        ln = hits[0]
        ln["last_planned_utc"] = fmt(now)
        ln["last_plan_result"] = short(a.result or "(no result given)", 300)
        ln["cooldown_until_utc"] = ""        # v5.0: a planning pass that adds nothing closes nothing
        ln["last_plan_run"] = (controller(d).get("lock") or {}).get("holder") or ""
        log = pl.setdefault("log", [])
        log.insert(0, "%s %s +%d: %s" % (fmt(now), args[0], max(0, a.added), short(a.result or "", 160)))
        del log[40:]
        lean_rec_ = False
        if lean_on(d):
            ev3_ = ev_store(d, now)        # v5.3: the record that holds for the records now on file
            if max(0, a.added) == 0:
                ev3_.setdefault("lanes_empty", {})[args[0]] = fmt(now)
                lean_rec_ = True
        save(target, d)
        out({"lane": args[0], "added": a.added, "cooldown_until_utc": ln["cooldown_until_utc"] or None,
             **({"not_offered_again_today_until_a_record_moves": True} if lean_rec_ else {})})

    if cmd == "show":
        want = args[0]
        om = d.get("opportunity_map") or {}
        pools = [("queue", d.get("queue")), ("completed", d.get("completed")), ("blocked", d.get("blocked")),
                 ("map_item", om.get("items")), ("scout", (om.get("discovery") or {}).get("scouts")),
                 ("channel_yield", om.get("channel_yield"))]
        found = [{"where": w, "value": e} for w, pool in pools for e in (pool or [])
                 if isinstance(e, dict) and str(e.get("id", e.get("class"))) == want]
        out(found if found else {"error": "not found: " + want}, 0 if found else 2)

    if cmd == "dupes":
        om = d.get("opportunity_map") or {}
        for key in ("queue", "completed", "blocked"):
            for t in d.get(key) or []:
                print("%s %s [%s] %s%s" % (key, t.get("id"), t.get("status"),
                                           ("(%s) " % (t.get("map_item") or t.get("scout"))) if (t.get("map_item") or t.get("scout")) else "",
                                           title_of(t)))
        for i in om.get("items") or []:
            print("map %s [%s] %s | %s" % (i.get("id"), i.get("status"), short(i.get("class", ""), 70), short(i.get("note", ""), 90)))
        sys.exit(0)

    if cmd == "validate":
        problems = []
        ids = all_ids(d)
        problems += ["duplicate task id " + i for i in sorted({i for i in ids if ids.count(i) > 1})]
        for key in ("queue", "completed", "owner_review_needed", "opportunity_map"):
            if key not in d:
                problems.append("missing " + key)
        om = d.get("opportunity_map") or {}
        item_ids = [i.get("id") for i in om.get("items") or []]
        problems += ["duplicate map item " + str(i) for i in sorted({i for i in item_ids if item_ids.count(i) > 1})]
        scouts = (om.get("discovery") or {}).get("scouts") or []
        for s in scouts:
            if parse_ts(s.get("next_due_utc")) is None:
                problems.append("scout %s has no readable next_due_utc" % s.get("id"))
        for t in d.get("queue") or []:
            if t.get("status") == "done":
                problems.append("task %s is done but still in the queue" % t.get("id"))
            if t.get("map_item") and t["map_item"] not in item_ids:
                problems.append("task %s names unknown map item %s" % (t.get("id"), t["map_item"]))
        pl = d.get("planner")
        if pl is not None:
            lane_ids = [ln.get("id") for ln in (pl.get("lanes") or [])]
            problems += ["duplicate lane " + str(i) for i in sorted({i for i in lane_ids if lane_ids.count(i) > 1})]
            for ln in pl.get("lanes") or []:
                if not isinstance(ln.get("owner_wip_limit", 3), int):
                    problems.append("lane %s owner_wip_limit is not a whole number" % ln.get("id"))
                if ln.get("cooldown_until_utc") and parse_ts(ln["cooldown_until_utc"]) is None:
                    problems.append("lane %s has an unreadable cooldown_until_utc" % ln.get("id"))
            for t in d.get("queue") or []:
                if t.get("source") == "plan" and t.get("lane") not in lane_ids:
                    problems.append("task %s names unknown lane %s" % (t.get("id"), t.get("lane")))
            angle_ids = [x.get("id") for x in pl.get("angles") or []]
            problems += ["duplicate sweep angle " + str(i) for i in sorted({i for i in angle_ids if angle_ids.count(i) > 1})]
            for x in pl.get("angles") or []:
                if x.get("lane") not in lane_ids:
                    problems.append("sweep angle %s names unknown lane %s" % (x.get("id"), x.get("lane")))
                if x.get("next_check_utc") and parse_ts(x["next_check_utc"]) is None:
                    problems.append("sweep angle %s has an unreadable next_check_utc" % x.get("id"))
        warnings = []
        if pl is not None:
            fbk = pl.get("fallback")
            if fbk is not None:
                if not isinstance(fbk, dict):
                    problems.append("planner/fallback is not an object")
                else:
                    if fbk.get("exhausted_until_utc") and parse_ts(fbk["exhausted_until_utc"]) is None:
                        problems.append("planner/fallback/exhausted_until_utc is unreadable")
                    for e in fbk.get("log") or []:
                        if not isinstance(e, dict) or e.get("avenue") not in FB_AVENUES or parse_ts(e.get("utc")) is None:
                            problems.append("planner/fallback/log has a malformed entry: " + short(e, 60))
                            break
            frk = pl.get("frontier")
            if frk is not None:
                if not isinstance(frk, dict) or not isinstance(frk.get("questions", []), list):
                    problems.append("planner/frontier is not an object with a questions list")
                else:
                    seen = set()
                    for q in frk.get("questions") or []:
                        if not (isinstance(q, dict) and q.get("id") and q.get("question")
                                and q.get("status") in ("open", "explored", "dropped")):
                            problems.append("planner/frontier/questions has a malformed entry: " + short(q, 60))
                            break
                        if norm_key(q["id"]) in seen:
                            problems.append("planner/frontier/questions repeats the id " + str(q["id"]))
                            break
                        seen.add(norm_key(q["id"]))
            pdk = pl.get("project_discovery")
            if pdk is not None:
                if not isinstance(pdk, dict) or not isinstance(pdk.get("state", {}), dict) or not isinstance(pdk.get("log", []), list):
                    problems.append("planner/project_discovery is not an object with a state object and a log list")
                else:
                    ids = [norm_key(l.get("id")) for l in pd_lenses(pdk)]
                    if len(ids) != len(set(ids)):
                        problems.append("planner/project_discovery/lenses repeats an id")
                    for k, s_ in pdk.get("state", {}).items():
                        if not isinstance(s_, dict) or (s_.get("last_utc") and parse_ts(s_["last_utc"]) is None):
                            problems.append("planner/project_discovery/state/%s is malformed" % k)
                            break
        if pl is not None:
            skk = pl.get("stock")
            if skk is not None:
                if not isinstance(skk, dict):
                    problems.append("planner/stock is not an object")
                elif skk.get("rest_until_utc") and parse_ts(skk["rest_until_utc"]) is None:
                    problems.append("planner/stock/rest_until_utc is unreadable")
            labk = (pl.get("project_discovery") or {}).get("lab") if isinstance(pl.get("project_discovery"), dict) else None
            if labk is not None and (not isinstance(labk, dict) or (labk.get("rest_until_utc") and parse_ts(labk["rest_until_utc"]) is None)):
                problems.append("planner/project_discovery/lab is malformed")
            for k_ in ("budget_hours_per_day", "learn_hours_per_day"):
                v_ = pl.get(k_)
                if v_ is not None and not (isinstance(v_, (int, float)) and not isinstance(v_, bool) and 0 <= v_ <= 24):
                    problems.append("planner/%s must be a number of hours between 0 and 24" % k_)
        for t in d.get("queue") or []:
            if t.get("not_run") is not None and not (isinstance(t["not_run"], list) and all(isinstance(x, str) for x in t["not_run"])):
                problems.append("task %s: not_run must be a list of run ids" % t.get("id"))
        n_owner = len(d.get("owner_review_needed") or [])
        if n_owner > 8:
            warnings.append("owner_review_needed has %d lines; keep at most 8, one line per decision, most valuable first" % n_owner)
        out({"ok": not problems, "problems": problems, "warnings": warnings,
             "counts": compute(d, now, a.monitor_hours)["counts"], "scouts": len(scouts)}, 0 if not problems else 4)

    if cmd == "lock":
        run = args[0]
        c = controller(d)
        st = compute(d, now, a.monitor_hours)["lock"]
        if st["live"] and st["holder"] != run:
            out({"locked": True, "holder": st["holder"], "age_min": st["age_min"]}, 3)
        prev = c.get("lock") or {}
        if not prev.get("holder") and any(isinstance(s_, dict) and s_.get("run") == run and s_.get("end_utc")
                                          for s_ in (c.get("sessions") or [])[:10]):
            # this run has already closed: a heartbeat before its end commit must not take the lock again,
            # or the next session Make starts would find a live lock and stop with "Lock held"
            out({"locked": False, "holder": "", "closed": True,
                 "note": "this run already closed; the lock stays free"})
        took_over = None
        opened_ = []
        if st["holder"] and st["holder"] != run:
            took_over = st["holder"]
            c["sessions"].insert(0, {"run": st["holder"], "start_utc": prev.get("since_utc") or st["utc"], "end_utc": None,
                                     "outcome": "abandoned: no close recorded; lock taken over by " + run})
        if prev.get("holder") == run:
            # heartbeat: refresh the time other sessions see; keep the start and the session's tallies
            prev["since_utc"] = prev.get("since_utc") or prev.get("utc") or fmt(now)
            prev["utc"] = fmt(now)
            c["lock"] = prev
        else:
            c["lock"] = {"holder": run, "utc": fmt(now), "since_utc": fmt(now),
                         "stock_ready_start": stock_view(d, now)["ready"]}
            opened_ = weekly_targets_open(d, now, target, a.cloud)
        save(target, d)
        out({"locked": False, "holder": run, "took_over": took_over, "push_check": install_push_check(a),
             **({"weekly_targets_opened": opened_,
                 "note": "a finished week missed a level or went unread: these tasks are ready now and come first"}
                if opened_ else {})})

    if cmd in ("add", "update", "finish"):
        if not a.src:
            fail("--from FILE is required")
        patch = load(a.src)
        if not isinstance(patch, dict):
            fail("the file must hold one JSON object")
        queue = d.setdefault("queue", [])
        if cmd == "add":
            # v5.1 EXPERIMENT (owner, 18 Dec 2026: "Allow promising new hypotheses to proceed through inexpensive,
            # measurable experiments even when historical performance data does not yet exist. Do not require an
            # entirely new strategy to have already demonstrated success before it can be tested."). A task that carries
            # "experiment": {hypothesis, test, metric, read_when, stop_rule} states what it expects instead of citing a
            # history it cannot have: its evidence may be the reasoning, and the score floor does not reject it.
            exp_ = patch.get("experiment")
            if exp_ is not None:
                if not isinstance(exp_, dict):
                    fail("experiment must be an object with: " + ", ".join(EXPERIMENT_KEYS))
                miss_e = [k for k in EXPERIMENT_KEYS if not str(exp_.get(k) or "").strip()]
                if miss_e:
                    fail("an experiment also needs: " + ", ".join(miss_e) + " (hypothesis: what you expect and why; "
                         "evidence: what supports it, or 'none yet' and the reasoning; test: the smallest real test and "
                         "what goes out; metric: the number it should move and its value today; read_when: the day or "
                         "event at which it is read; stop_rule: what ends it or changes it; scale_rule: the result that "
                         "would justify more of it, how much more, and what holds that volume today. Owner, 21 Dec "
                         "2026: 'Each experiment should have a hypothesis, supporting evidence, execution method, "
                         "measurable outcome, appropriate evaluation period and next decision.')")
                if not patch.get("evidence"):
                    patch["evidence"] = "HYPOTHESIS, no history yet: " + short(str(exp_["hypothesis"]), 300)
            need = ("task", "workstream", "evidence", "expected_tour_acquisition_value", "executor", "done_when")
            missing = [k for k in need if not patch.get(k)]
            if missing:
                fail("task is missing: " + ", ".join(missing))
            lane = patch.get("lane") or WORKSTREAM_LANE.get(patch.get("workstream") or "")
            if lane:
                patch["lane"] = lane
            if patch.get("source") == "plan":
                missing = [k for k in ("lane", "key", "impact", "confidence", "effort") if patch.get(k) in (None, "")]
                if missing:
                    fail("a planned task also needs: " + ", ".join(missing))
                try:
                    impact, conf, effort = (int(patch[k]) for k in ("impact", "confidence", "effort"))
                except (TypeError, ValueError):
                    fail("impact, confidence and effort must be whole numbers from 1 to 5")
                if not all(1 <= v <= 5 for v in (impact, conf, effort)):
                    fail("impact, confidence and effort must be whole numbers from 1 to 5")
                score = round(impact * conf / effort, 2)
                floor = float((d.get("planner") or {}).get("min_score", PLAN_MIN_SCORE))
                if score < floor and not isinstance(exp_, dict):
                    out({"rejected": True, "reason": "score %.2f is below %.2f: not worth a session (a new idea without a "
                         "history is added as an EXPERIMENT: \"experiment\": {hypothesis, test, metric, read_when, "
                         "stop_rule}; the floor does not reject it)" % (score, floor)}, 5)
                patch["score"] = score
                lanes = {x["id"]: x for x in plan_view(d, now, 0)["lanes"]}
                if lane not in lanes:
                    fail("unknown lane: %s (known: %s)" % (lane, ", ".join(sorted(lanes))))
            if patch.get("key") and not a.allow_repeat:
                k = norm_key(patch["key"])
                for pool in ("queue", "completed", "blocked"):
                    for t in d.get(pool) or []:
                        if isinstance(t, dict) and t.get("key") and norm_key(t["key"]) == k:
                            out({"rejected": True, "reason": "same key as %s (%s, %s)" % (t.get("id"), pool, t.get("status"))}, 5)
            patch.setdefault("status", READY)
            patch.setdefault("priority", 2)
            patch.setdefault("found_utc", fmt(now))
            ordered = {"id": patch.pop("id", None) or next_id(d)}
            if ordered["id"] in all_ids(d):
                fail("id already used: " + ordered["id"])
            ordered.update(patch)
            for key, field, pool in (("map_item", "map_item", "items"), ("scout", "scout", "scouts")):
                ref = ordered.get(field)
                if ref and any(t.get(field) == ref and t.get("status") in (READY, WAIT_DATA) for t in queue):
                    fail("a live task already exists for %s %s" % (key, ref))
            queue.append(ordered)
            save(target, d)
            out({"added": ordered["id"], **({"bell": "after the push: python3 ops/loopctl.py bell (starts the worker now if none is running)"}
                                       if ordered.get("status") == READY and not (controller(d).get("lock") or {}).get("holder") else {})})
        hits = [n for n, t in enumerate(queue) if str(t.get("id")) == args[0]]
        if len(hits) != 1:
            fail("%d queue tasks with id %s" % (len(hits), args[0]))
        task = queue[hits[0]]
        patch.pop("id", None)
        task.update(patch)
        if cmd == "update":
            save(target, d)
            wf_ = str(task.get("waiting_for") or "")
            note_ = None
            # 19 Dec 2026: six stop statements of that day said built pages waited "on the owner's merge". A task parked
            # as waiting_on_owner is also left out of the event checks (annexes_due), so a merge would not wake it.
            if (task.get("status") == WAIT_OWNER and re.search(r"\bmerge|\bpackage\b", wf_, re.I)
                    and not re.search(r"\bline [A-Z]\b|\bhis yes\b|\banswer|\bdecision|\bdecide", wf_, re.I)):
                note_ = ("this task waits for a merge, and merges are not the owner's: the supervising session merges the daily "
                         "package at about 15:10Z. Park it as waiting_on_data with not_before_utc after that merge, so the event "
                         "check wakes it; waiting_on_owner is for a lettered line on his board.")
            out({"updated": task["id"], "status": task.get("status"), **({"note": note_} if note_ else {}),
                 **({"bell": "after the push: python3 ops/loopctl.py bell (starts the worker now if none is running)"}
                                       if task.get("status") == READY and not (controller(d).get("lock") or {}).get("holder") else {})})
        task["status"] = a.status
        task["done_utc"] = fmt(now)
        deliv = task.get("deliverable")
        if isinstance(deliv, dict):
            deliv = "%s:%s" % (deliv.get("type") or "item", deliv.get("ref") or task["id"])
        mins = end_current(controller(d), str(task["id"]), now, deliv if deliv else None)
        if mins is not None:
            task["minutes"] = mins
        d.setdefault("completed", []).append(queue.pop(hits[0]))
        d["last_verified_action"] = "%s %s %s: %s" % (task["id"], a.status, fmt(now), short(task.get("result", title_of(task)), 160))
        save(target, d)
        out({"finished": task["id"], "status": a.status, "done_utc": task["done_utc"]})

    if cmd in ("set", "append"):
        if len(args) != 2:
            fail("usage: %s PATH JSON" % cmd)
        try:
            value = json.loads(args[1])
        except ValueError:
            fail("the value must be JSON (quote strings: '\"text\"')")
        if args[0].strip("/").startswith("controller/addenda") and os.environ.get("ESCG_SUPERVISOR") != "1":
            fail("controller/addenda is written by the supervising session only")
        parent, key = walk(d, args[0])
        if cmd == "set" and args[0].strip("/") in NO_REST_PATHS:
            fail("there are no rests (owner, 17 Dec 2026: no cooldown or waiting period that he did not authorize). Record "
                 "what gave nothing (stock-batch CLASS --empty, an empty sprint, explore --added 0) and take other work.")
        if cmd == "set" and args[0].strip("/") == "planner/stock/rest_until_utc":
            t_ = parse_ts(value) if isinstance(value, str) else None
            if t_ is None:
                fail("planner/stock/rest_until_utc takes a UTC time as a JSON string, for example '\"2026-12-12T06:00Z\"'")
            sk_ = d.setdefault("planner", {}).setdefault("stock", {})
            mh_ = sk_.get("rest_max_hours")
            mh_ = mh_ if isinstance(mh_, (int, float)) and not isinstance(mh_, bool) and mh_ > 0 else STOCK_REST_MAX_H
            t_ = min(t_, now + dt.timedelta(hours=mh_))
            sk_["rest_until_utc"], sk_["rest_set_utc"] = fmt(t_), fmt(now)
            save(target, d)
            out({"ok": True, "path": args[0], "rest_until_utc": fmt(t_),
                 "note": "A stock rest lasts at most %s hours from now. One class that fails today is no reason to rest: "
                         "take the next class (stock.how lists them). Then set planner/stock/rest_reason." % mh_})
        if cmd == "set":
            parent[key] = value
        else:
            lst = parent[key] if (isinstance(parent, list) or key in parent) else None
            if lst is None:
                lst = parent[key] = []
            if not isinstance(lst, list):
                fail("not a list: " + args[0])
            if a.front:
                lst.insert(0, value)
            else:
                lst.append(value)
            if a.keep and len(lst) > a.keep:
                if a.front:
                    del lst[a.keep:]
                else:
                    del lst[: len(lst) - a.keep]
        save(target, d)
        out({"ok": True, "path": args[0]})

    if cmd == "monitor-done":
        controller(d)["monitor"]["last_utc"] = fmt(now)
        save(target, d)
        out({"monitor_last_utc": fmt(now)})

    if cmd == "explore":
        if not args:
            fail("usage: explore KEY --avenue needs|search|channels|quality --added N --result TEXT "
                 "[--candidates N] [--lane L] [--new-evidence TEXT]")
        pl = d.get("planner")
        if not isinstance(pl, dict):
            fail("no planner block in " + target)
        c = controller(d)
        run = c["lock"].get("holder")
        if not run:
            fail("no session holds the lock")
        avenue = a.avenue.strip().lower()
        if avenue not in FB_AVENUES:
            fail("--avenue must be one of: " + ", ".join(FB_AVENUES))
        key = norm_key(args[0])
        if not key:
            fail("KEY names the question or segment explored, e.g. needs:paying-for-memory-care")
        if not a.result.strip():
            fail("--result is required: the sources read with their dates, what qualified, what did not and why")
        fq, verdict = None, ""
        if avenue == "frontier":
            fr = pl.get("frontier") if isinstance(pl.get("frontier"), dict) else {}
            for q in fr.get("questions") or []:
                if isinstance(q, dict) and norm_key("frontier:" + str(q.get("id"))) == key:
                    fq = q
                    break
            if fq is None or fq.get("status") != "open":
                out({"rejected": True, "reason": "a frontier exploration answers an open question of planner/frontier/"
                     "questions and its KEY is frontier:<id>"
                     + ("" if fq is None else " (%s is already %s)" % (fq.get("id"), fq.get("status"))),
                     "next": frontier_view(d, now, run)["next"]}, 5)
            verdict = a.verdict.strip().lower()
            if verdict not in FR_VERDICTS:
                fail("--verdict act|watch|drop is required for a frontier question: act (tasks, an asset, a handoff or a "
                     "lettered decision came out of it), watch (--result names the event or date that reopens it) or "
                     "drop (--result gives the reason)")
        fb = pl.setdefault("fallback", {})
        log = fb.setdefault("log", [])
        days = fb.get("explore_recheck_days", FB_RECHECK_DAYS)
        days = days if isinstance(days, (int, float)) and not isinstance(days, bool) and days > 0 else FB_RECHECK_DAYS
        repeat_of = None        # v5.0: said, not refused
        if not a.new_evidence.strip():
            for e in log:
                t = parse_ts(e.get("utc")) if isinstance(e, dict) else None
                if t is not None and e.get("key") == key and (now - t) < dt.timedelta(days=days):
                    repeat_of = "%s (%s)" % (e.get("utc"), short(e.get("result") or "", 110))
                    break
        entry = {"utc": fmt(now), "run": run, "key": key, "avenue": avenue, "lane": a.lane or None,
                 "candidates": max(0, a.candidates), "added": max(0, a.added), "result": short(a.result, 320)}
        if repeat_of:
            entry["repeat_of"] = repeat_of
        if a.new_evidence.strip():
            entry["new_evidence"] = short(a.new_evidence, 160)
        if fq is not None:
            entry["verdict"] = verdict
            fq.update({"status": "explored", "verdict": verdict, "explored_utc": fmt(now), "run": run,
                       "added": max(0, a.added), "result": short(a.result, 600)})
        log.insert(0, entry)
        del log[FB_LOG_KEEP:]
        if a.added > 0:
            fb["empty_streak"] = 0
            fb["exhausted_until_utc"] = ""
        mins = end_current(c, "explore:" + args[0], now)
        if mins is None:
            mins = end_current(c, "explore:" + key, now)
        save(target, d)
        mine = [e for e in log if isinstance(e, dict) and e.get("run") == run]
        classes = sorted({e.get("avenue") for e in mine})
        need = fb.get("min_avenues", FB_MIN_AVENUES)
        need = need if isinstance(need, int) and not isinstance(need, bool) else FB_MIN_AVENUES
        out({"explored": key, "avenue": avenue, "added": max(0, a.added), "minutes": mins, "explored_before": repeat_of,
             "this_session": {"explorations": len(mine), "avenue_classes": classes,
                              "tasks_added": sum(int(e.get("added") or 0) for e in mine)},
             "classes_still_needed_before_no_worthwhile_work": max(0, need - len(classes)),
             "frontier": ({k: v for k, v in frontier_view(d, now, run, discovery_room(budget_view(d, now))).items()
                           if k != "_slot"} if avenue == "frontier" else None)})

    def new_project(pj, new, added_by, lens=None):
        """Checks a project file and appends it. The cap of eight live projects (v4.7) is gone: it counted
        projects that legitimately wait for a measurement, so that waiting projects blocked new ones. What
        bounds new projects now: development comes first (discovery is due only when no project step is due),
        one discovery per session and per lens cadence, the dated evidence each project needs, and this
        duplicate check."""
        need = ("name", "goal", "metric", "why", "plan", "next_step", "kill_when")
        if not isinstance(new, dict) or not all(str(new.get(k) or "").strip() for k in need):
            fail("the project file needs " + ", ".join(need) + " (why = the dated evidence)")
        words = set(re.findall(r"[a-z]{4,}", (str(new["name"]) + " " + str(new["goal"])).lower()))
        for p in pj:
            w2 = set(re.findall(r"[a-z]{4,}", (str(p.get("name")) + " " + str(p.get("goal"))).lower()))
            if words and len(words & w2) / max(1, len(words)) >= 0.6:
                out({"rejected": True, "reason": "project %s already covers this (%s: %s). Develop that project "
                     "instead (project-step); if this was a discovery assignment, record the lens without --from "
                     "and name it in the result." % (p.get("id"), p.get("status"), short(p.get("name") or "", 80))}, 5)
        taken = {str(p.get("id")) for p in pj}
        n = len(pj) + 1
        while "PJ%02d" % n in taken:
            n += 1
        new.update({"id": "PJ%02d" % n, "status": "active", "stage": new.get("stage") or "investigate",
                    "added_utc": fmt(now), "added_by": added_by or "worker", "log": []})
        if lens:
            new["lens"] = lens
        pj.append(new)
        return new["id"]

    if cmd == "stock-batch":
        # OPERATOR STOCK (v4.9): one batch written, checked and entered in ops/growth.json. It records what the
        # file shows, not what the session says: a batch that added nothing is not recorded.
        pl = d.setdefault("planner", {})
        c = controller(d)
        run = c["lock"].get("holder")
        if not run:
            fail("no session holds the lock")
        if not args:
            fail("usage: stock-batch CLASS [--result TEXT] (after the batch's items are entered in ops/growth.json)")
        skv = stock_view(d, now)
        if skv["ready"] is None:
            fail("the stock cannot be counted: planner/stock is off or ops/growth.json is unreadable (%s)" % skv.get("unreadable"))
        lk = c["lock"]
        ckey_ = norm_key(args[0])
        sk0_ = pl.setdefault("stock", {})
        cls_ = sk0_.get("classes") if isinstance(sk0_.get("classes"), dict) else {}
        if a.empty:
            # v4.11: a class that gave nothing is remembered, so that no session screens it again before its date
            if not (a.result or "").strip():
                fail("stock-batch CLASS --empty needs --result TEXT (or --result-file): what was read today and why nothing "
                     "could be written (pool contacted, no address the rules allow, out of area, walled).")
            prev_ = cls_.get(ckey_) if isinstance(cls_.get(ckey_), dict) else {}
            cls_[ckey_] = {"class": short(args[0], 60), "used_up_utc": fmt(now), "tries": int(prev_.get("tries") or 0) + 1,
                           "note": short(a.result, 240)}
            sk0_["classes"] = cls_
            slog_ = sk0_.setdefault("log", [])
            slog_.append({"utc": fmt(now), "run": run, "class": short(args[0], 60), "added": 0, "empty": True,
                          "ready": skv["ready"], "note": short(a.result, 300)})
            del slog_[:-80]
            if str((lk.get("current") or {}).get("what") or "").startswith("stock:"):
                lk.pop("current", None)
            save(target, d)
            out({"ok": True, "class": args[0], "added": 0, "recorded": "nothing found",
                 "used_up": stock_view(d, now).get("used_up"),
                 "now": "take another class, or this one again when you have a reason it would give something now; "
                        "when three classes in a row gave nothing, go on with other work and say so at the close"})
        before = lk.get("stock_ready_last") if isinstance(lk.get("stock_ready_last"), int) else lk.get("stock_ready_start")
        grew = (skv["ready"] - before) if isinstance(before, int) else None
        if grew is not None and grew <= 0:
            out({"rejected": True, "reason": "ops/growth.json shows %d ready items and showed %d before this batch: nothing "
                 "was added. Enter each item of the batch under ready (status ready, a type the operator sends, class, "
                 "not_before_utc, the text file) and run this again. A batch that could not be written honestly is "
                 "not recorded: record the class with --empty and its reason, and go on."
                 % (skv["ready"], before)}, 5)
        lk["stock_ready_last"] = skv["ready"]
        sk = pl.setdefault("stock", {})
        slog = sk.setdefault("log", [])
        slog.append({"utc": fmt(now), "run": run, "class": short(args[0], 60), "added": grew, "ready": skv["ready"],
                     "note": short(a.result or "", 300)})
        del slog[:-80]
        if isinstance(grew, int) and grew >= 3 and ckey_ in cls_:
            cls_.pop(ckey_, None)           # the class gives again
            sk["classes"] = cls_
        cur_what = (lk.get("current") or {}).get("what") or ""
        mins = end_current(c, cur_what if cur_what.startswith("stock:") else "stock:" + args[0], now,
                           "stock:%s +%s (ready %d of %d)" % (short(args[0], 40), grew if grew is not None else "?",
                                                               skv["ready"], skv["target"]))
        save(target, d)
        out({"ok": True, "class": args[0], "added": grew, "ready": skv["ready"], "target": skv["target"], "minutes": mins,
             "by_day": skv.get("by_day"), "short_by": skv.get("short_by"), "fill_first": skv.get("fill_first"),
             "now": (("next batch, another class (start stock:<class>), dated for %s: that sending day is the nearest one "
                      "still short" % skv.get("fill_first")) if skv.get("wanted") else
                     "every sending day ahead is full: go on with project steps and the lab")})

    if cmd == "project-discover":
        pl = d.setdefault("planner", {})
        c = controller(d)
        run = c["lock"].get("holder")
        if not run:
            fail("no session holds the lock")
        pdc = pl.setdefault("project_discovery", {})
        lenses = pd_lenses(pdc)
        if not args:
            fail("usage: project-discover LENS --result-file FILE [--from FILE]; lenses: " + ", ".join(l["id"] for l in lenses))
        lens = next((l for l in lenses if norm_key(l["id"]) == norm_key(args[0])), None)
        if lens is None:
            fail("unknown lens %s; the lenses are: %s" % (args[0], ", ".join(l["id"] for l in lenses)))
        room = discovery_room(budget_view(d, now))
        pdv = project_discovery_view(d, now, run, room)
        if pdv.get("found_here") and not pdv.get("always_on"):
            out({"rejected": True, "reason": "this session found project %s through discovery: develop it (start "
                 "project:%s, then project-step). A project found is worked, not followed by a search for the "
                 "next one; the next session takes the next lens at once." % (pdv["found_here"], pdv["found_here"]),
                 "lenses_due": pdv["lenses_due"]}, 5)
        # ALWAYS ON (v4.9): the order of the lenses is advice, not a gate. A sprint that took an hour is recorded
        # even when another lens came due by cadence meanwhile; what bounds the lab is what the sprints build.
        if lens["id"] not in pdv["lenses_due"] and not pdv.get("always_on"):
            last = ((pdc.get("state") or {}).get(lens["id"]) or {}).get("last_utc")
            out({"rejected": True, "reason": "lens %s was examined at %s and its evidence has not had time to change "
                 "(cadence %s hours). Take a lens that is due." % (lens["id"], last, lens.get("cadence_hours") or PD_CADENCE_H),
                 "lenses_due": pdv["lenses_due"]}, 5)
        if len(a.result.strip()) < PD_RESULT_MIN:
            fail("--result needs the sources you read with their dates, the candidates you compared and why each was "
                 "chosen or rejected (at least %d characters): it is what the next discovery builds on" % PD_RESULT_MIN)
        # WHAT THE SPRINT BUILT (v4.9). A sprint ends in something that exists: a review pull request (pr:N), a
        # packet the operator can ship (packet:PATH of the file that holds it), a queue task that passed the gate
        # (task:ID), a step recorded on a live project in this session (step:PJnn), or a new project (--from).
        # What cannot be checked here (the pull request) is read by the supervising session at its daily check.
        built = []
        for raw in [x for x in re.split(r"[,\s]+", a.built.strip()) if x]:
            kind, _, ref = raw.partition(":")
            kind, ref = kind.strip().lower(), ref.strip()
            if kind not in BUILT_KINDS or not ref:
                fail("--built takes pr:N, packet:PATH, task:ID or step:PJnn, separated by commas (a new project is "
                     "given with --from FILE); got %s. Nothing was recorded." % raw)
            if kind == "pr" and not ref.isdigit():
                fail("--built pr:N needs the number of the review pull request; got %s. Nothing was recorded." % raw)
            if kind == "task" and ref not in all_ids(d):
                fail("--built task:%s: no task with that id is in the queue or among the completed. Nothing was recorded." % ref)
            if kind == "step":
                pj_ = next((x for x in (pl.get("projects") or []) if str(x.get("id")).lower() == ref.lower()), None)
                if pj_ is None or not any(isinstance(e, dict) and e.get("run") == run for e in (pj_.get("log") or [])):
                    fail("--built step:%s: this session has recorded no project-step on that project. Record the step "
                         "first (start project:%s, the work, project-step), then the sprint. Nothing was recorded." % (ref, ref))
                if pj_.get("status") in ("parked", "failed"):
                    fail("--built step:%s: that step parked or failed the project. A decision is not something built: "
                         "leave it out of --built (the sprint may still record what else it built). Nothing was recorded." % ref)
                ref = pj_["id"]
            if kind == "packet" and not os.path.exists(ref):
                fail("--built packet:%s: no such file in the working copy (give the path from the repository root, "
                     "for example ops/proposals/<file>.md or ops/operator/NEXT.md). Nothing was recorded." % ref)
            built.append("%s:%s" % (kind, ref))
        cur_ = c["lock"].get("current") if isinstance(c["lock"].get("current"), dict) else {}
        since_ = parse_ts(cur_.get("since_utc")) if str(cur_.get("what") or "").startswith("discover:") else None
        sprint_min = max(0, int((now - since_).total_seconds() // 60)) if since_ else 0
        look_min = pdc.get("empty_min_look")
        look_min = look_min if isinstance(look_min, int) and not isinstance(look_min, bool) and look_min >= 0 else LAB_EMPTY_MIN_LOOK
        # v5.1: no floor of minutes (owner, 18 Dec 2026: no mandatory activity requirement that he did not authorize; the
        # ten minutes were the supervising session's of 12 Dec and stood in no list). A look is recorded with the minutes
        # it took; "quick" marks a short empty one for whoever reads the record. What makes a look real is in its result
        # (the sources opened today, the candidates weighed, the verdict), which --result still has to carry.
        quick_ = bool(not built and not a.src and sprint_min < look_min)
        new_id = new_project(pl.setdefault("projects", []), load(a.src), run, lens["id"]) if a.src else None
        if new_id:
            built.insert(0, "project:" + new_id)
        lab = pdc.setdefault("lab", {})
        streak0 = pdv["lab"]["empty_streak"]
        if built:
            lab["empty_streak"] = 0
            lab["empty_minutes"] = 0
            lab.pop("rest_until_utc", None)
        else:
            lab["empty_streak"] = streak0 + 1
            lab["empty_minutes"] = pdv["lab"]["empty_minutes"] + sprint_min
            lab.pop("rest_until_utc", None)        # v5.0: empty sprints are counted, never rested
        lab["last_utc"] = fmt(now)
        entry = {"utc": fmt(now), "run": run, "lens": lens["id"], "added": 1 if new_id else 0, "project": new_id,
                 "built": built, "beyond_cadence": bool(pdv.get("beyond_cadence")), "minutes": sprint_min,
                 "quick": quick_, "result": short(a.result, PD_RESULT_KEEP)}
        pdc.setdefault("state", {})[lens["id"]] = {"last_utc": fmt(now), "run": run, "project": new_id,
                                                   "result": short(a.result, 600),
                                                   "marker": EVIDENCE.get(lens.get("marker")) if lens.get("marker") else None}
        log = pdc.setdefault("log", [])
        log.insert(0, entry)
        del log[PD_LOG_KEEP:]
        pdc.pop("replace_failed", None)
        deliverable = (("project:%s found (lens %s)" % (new_id, lens["id"])) if new_id else
                       ("lab:%s built %s" % (lens["id"], ", ".join(built))) if built else None)
        mins = end_current(c, "discover:" + args[0], now, deliverable)
        if mins is None:
            mins = end_current(c, "discover:" + lens["id"], now)
        save(target, d)
        after = project_discovery_view(d, now, run, room)
        left = after["lenses_due"]
        if True:        # v5.0: the lab is always open
            out({"ok": True, "lens": lens["id"], "project": new_id, "built": built, "minutes": mins,
                 "empty_sprint": not built, "lab": after["lab"], "lenses_due_left": left,
                 "now": ("develop %s in this session: start project:%s, do its first step, project-step %s --run %s "
                         "--result-file FILE --new-evidence \"<next step>\"; then the next sprint"
                         % (new_id, new_id, new_id, run)) if new_id else
                        ("recorded%s. The lab stays open: the lens examined longest ago is %s (start discover:%s); any other "
                         "lens or a question of your own may be taken instead when it promises more. Go on while something "
                         "is worth doing; when nothing is, say so at the close."
                         % ("" if built else " as an EMPTY sprint (%d minutes of looking without a build)"
                            % after["lab"]["empty_minutes"], left[0], left[0])) if left else
                        ("recorded%s. No lens is offered now%s: take what else is due (stock, project steps), "
                         "then close." % ("" if built else " as an empty sprint",
                                          (": the lab rests until %s after %d minutes of sprints that built nothing"
                                           % (after["lab"]["resting_until"], after["lab"]["empty_minutes"]))
                                          if after["lab"]["resting_until"] else ""))})
        out({"ok": True, "lens": lens["id"], "project": new_id, "minutes": mins, "lenses_due_left": left,
             "now": ("develop %s in this session: start project:%s, do its first step, project-step %s --run %s --result-file FILE "
                     "--new-evidence \"<next step>\"" % (new_id, new_id, new_id, run)) if new_id else
                    ("recorded: this evidence holds no project today. Lens %s is due: take it now in this session "
                     "if time remains (start discover:%s, then project-discover %s --result-file FILE); otherwise "
                     "close and the next session takes it." % (left[0], left[0], left[0])) if left else
                    "recorded: this evidence holds no project today. No lens is due any more: close when nothing "
                    "else is due for you."})

    if cmd in ("project-step", "project-add"):
        pl = d.setdefault("planner", {})
        pj = pl.setdefault("projects", [])
        if cmd == "project-add":
            new_id = new_project(pj, load(a.src) if a.src else None, a.run or (controller(d)["lock"].get("holder") or "worker"))
            save(a.loop, d)
            out({"ok": True, "added": new_id})
        pid = args[0] if args else ""
        p = next((x for x in pj if x.get("id") == pid), None)
        if p is None:
            fail("no project %s" % pid)
        if not a.result.strip():
            fail("project-step needs --result: what was done, with the sources read and their dates, and the artifact (commit, file, pull request, prepared handoff)")
        st_ = (a.verdict or p.get("status") or "active").strip()
        if st_ not in PJ_STATUSES:
            fail("--verdict must be one of " + ", ".join(PJ_STATUSES))
        if st_ in ("active", "waiting") and not a.new_evidence.strip():
            fail("a live project needs its next step: --new-evidence \"<the next concrete step>\" (and --resume-when \"<UTC time>\" when it waits)")
        nxt_txt = (a.new_evidence or "").lower()
        if st_ == "waiting" and re.search(r"\bmerge[sd]?\b|\bmerging\b|package (#?\d+ )?(is |gets )?(merged|live)", nxt_txt) and (a.lane or p.get("stage")) != "measure":
            fail("Joseph's merge is not a reason to wait (owner rule of 24 Nov 2026: a pending approval blocks only the "
                 "affected action). Build now on a branch cut from the open package branch (or from main), open the "
                 "review pull request, and let it enter the next package; keep the project active with that as its next step.", 5)
        if st_ == "failed" and len(a.result) < 200:
            fail("a failed project needs the evidence of why it failed (at least a few sentences with sources): document why, then discover another")
        p.setdefault("log", []).append({"utc": fmt(now), "run": a.run or (args[1] if len(args) > 1 else ""), "result": short(a.result, PD_RESULT_KEEP),
                                        "stage": a.lane or p.get("stage")})
        p["log"] = p["log"][-30:]
        p["status"] = st_
        if a.lane:
            p["stage"] = a.lane
        p["next_step"] = a.new_evidence.strip() or None
        p["not_before_utc"] = a.resume_when.strip() or None
        p["updated_utc"] = fmt(now)
        if st_ == "failed":
            # "When an opportunity genuinely fails, document why and discover another" (Joseph, 27 Nov 2026):
            # the replacement is looked for at once, in the evidence examined longest ago.
            pl.setdefault("project_discovery", {})["replace_failed"] = {"utc": fmt(now), "project": pid}
        c_ = controller(d)
        if c_["lock"].get("holder"):
            cur = str((c_["lock"].get("current") or {}).get("what") or "")
            end_current(c_, cur if pid.lower() in cur.lower() else "\0", now,
                        "project:%s %s" % (pid, a.lane or p.get("stage") or "step"))
        save(a.loop, d)
        out({"ok": True, "project": pid, "status": st_, "stage": p.get("stage"), "next_step": p.get("next_step"), "not_before_utc": p.get("not_before_utc")})

    if cmd == "frontier-add":
        pl = d.get("planner")
        if not a.src or not isinstance(pl, dict):
            fail("usage: frontier-add --from FILE (JSON object: question, lever, evidence, output, why "
                 "[, id, priority 1-5, not_before_utc])")
        new = load(a.src)
        if not isinstance(new, dict) or not all(str(new.get(k) or "").strip() for k in ("question", "lever", "evidence", "output", "why")):
            fail("the file needs question, lever, evidence, output and why (the evidence that suggested the question)")
        fr = pl.setdefault("frontier", {"enabled": True, "questions": []})
        qs = fr.setdefault("questions", [])

        def words(t):
            return set(re.findall(r"[a-z0-9]{4,}", str(t).lower()))

        nw = words(new["question"])
        for q in qs:
            if not isinstance(q, dict):
                continue
            ow = words(q.get("question") or "")
            if new.get("id") and norm_key(new["id"]) == norm_key(q.get("id") or ""):
                out({"rejected": True, "reason": "id %s exists" % q.get("id")}, 5)
            if nw and ow and len(nw & ow) / float(len(nw | ow)) >= 0.6:
                out({"rejected": True, "reason": "too close to %s (%s): a frontier question is a genuinely new one, never "
                     "a rewording" % (q.get("id"), q.get("status")), "existing": short(q.get("question") or "", 200)}, 5)
        if sum(1 for q in qs if isinstance(q, dict) and q.get("status") == "open") >= FR_MAX_OPEN:
            out({"rejected": True, "reason": "%d questions are open already: explore those first" % FR_MAX_OPEN}, 5)
        nums = [int(m.group(1)) for m in (re.match(r"^F(\d+)$", str(q.get("id") or "")) for q in qs if isinstance(q, dict)) if m]
        qid = str(new.get("id") or "F%02d" % ((max(nums) if nums else 0) + 1))
        pr = new.get("priority")
        row = {"id": qid, "priority": pr if isinstance(pr, int) and not isinstance(pr, bool) and 1 <= pr <= 5 else 3,
               "lever": short(new["lever"], 40), "question": short(new["question"], 700),
               "evidence": short(new["evidence"], 500), "output": short(new["output"], 400), "why": short(new["why"], 300),
               "status": "open", "added_utc": fmt(now), "added_by": (controller(d)["lock"].get("holder") or "supervisor")}
        if new.get("not_before_utc"):
            if parse_ts(new["not_before_utc"]) is None:
                fail("not_before_utc is unreadable")
            row["not_before_utc"] = new["not_before_utc"]
        qs.append(row)
        save(target, d)
        out({"added": qid, "open": sum(1 for q in qs if isinstance(q, dict) and q.get("status") == "open")})

    if cmd == "start":
        if not args:
            fail("usage: start WHAT (a task id, angle:ID, plan:LANE or explore:KEY)")
        c = controller(d)
        if not c["lock"].get("holder"):
            fail("no session holds the lock")
        c["lock"]["utc"] = fmt(now)
        c["lock"]["current"] = {"what": args[0], "since_utc": fmt(now)}
        save(target, d)
        out({"started": args[0], "utc": fmt(now)})

    if cmd == "sweep-done":
        if not args:
            fail("usage: sweep-done ANGLE --added N --result TEXT [--recheck-hours H]")
        pl = d.get("planner")
        if not isinstance(pl, dict):
            fail("no planner block in " + target)
        hits = [x for x in pl.get("angles") or [] if x.get("id") == args[0]]
        if len(hits) != 1:
            fail("unknown sweep angle: " + args[0])
        ang = hits[0]
        hours = a.recheck_hours if a.recheck_hours is not None else float(ang.get("recheck_hours", 24))
        ang["last_checked_utc"] = fmt(now)
        ang["next_check_utc"] = fmt(now + dt.timedelta(hours=max(1.0, hours)))
        ang["last_added"] = max(0, a.added)
        ang["last_result"] = short(a.result or "(no result given)", 300)
        log = pl.setdefault("sweep_log", [])
        log.insert(0, "%s %s +%d: %s" % (fmt(now), args[0], max(0, a.added), short(a.result or "", 160)))
        del log[60:]
        c = controller(d)
        mins = end_current(c, "angle:" + args[0], now) if c["lock"].get("holder") else None
        save(target, d)
        out({"angle": args[0], "added": a.added, "next_check_utc": ang["next_check_utc"], "minutes": mins})

    if cmd == "unshipped":
        v_ = unshipped_view(d)
        v_["how"] = v_["how"] or UNSHIPPED_HOW
        out(v_)

    if cmd == "unshipped-queue":
        usv_ = unshipped_view(d)
        cut_ = str(((d.get("controller") or {}).get("package") or {}).get("cut_utc") or "")
        added_ = []
        many_ = sum(1 for s_ in usv_["stuck"] if not s_["task"]) > 1
        for s_ in usv_["stuck"]:
            if s_["task"]:
                continue
            t_ = {"id": next_id(d), "priority": 1, "status": READY, "workstream": "technical", "lane": "technical",
                  "source": "followup", "key": "recut-pr:%d" % s_["pr"],
                  "task": "Cut pull request #%d again from main so that its verified work can ship (RE-CUT ON MAIN: "
                          "python3 ops/loopctl.py unshipped prints the method)%s" % (
                              s_["pr"], "; several are stuck at once: IN A ROW (the method's last part), one branch and "
                                        "one review pull request for all of them" if many_ else ""),
                  "evidence": "controller/package/out of the cut of %s: %s" % (cut_ or "the last package", s_["why"]),
                  "expected_tour_acquisition_value": "a finished, verified page or correction reaches families instead of "
                                                     "waiting unmerged; nothing new is researched or written",
                  "executor": "worker (research and preparation only)",
                  "done_when": "a new review pull request cut from current main carries the same verified text (independent "
                               "reader: every sentence, figure, title and source identical), every suite passes and the old "
                               "number is in controller/package/superseded; or the verdict that a newer verified change "
                               "replaced it, naming the sentence",
                  "found_utc": fmt(now)}
            d.setdefault("queue", []).append(t_)
            added_.append(t_["id"])
        if added_:
            save(target, d)
        out({"added": added_, "for_pull_requests": [s_["pr"] for s_ in usv_["stuck"] if not s_["task"]],
             "already_had_a_task": [s_["pr"] for s_ in usv_["stuck"] if s_["task"]],
             "how": "python3 ops/loopctl.py unshipped prints RE-CUT ON MAIN; read ANNEX build and ANNEX review first"
                    + ("; %d at once: IN A ROW (its last part)" % len(added_) if len(added_) > 1 else "")})

    if cmd == "lessons":
        words_ = [w.lower() for w in args]
        rows_ = [r for r in lessons_rows() if all(w in r.lower() for w in words_)]
        led_l_ = [e for e in ledger_load()["entries"] if isinstance(e, dict)]
        hits_ = [{"id": e.get("id"), "status": e.get("status"), "result": short(e.get("result") or "", 200)}
                 for e in led_l_ if words_ and all(w in json.dumps(e, ensure_ascii=False).lower() for w in words_)]
        out({"words": words_, "lessons": [[c.strip() for c in r.strip("|").split("|")][:4] for r in rows_],
             "ledger": hits_[:12],
             "how": "ops/strategy/lessons/INDEX.md, one line each; add a line when something is learned, correct and date a "
                    "line when the evidence changes. A lesson is evidence for judgment, not a rule."})

    if cmd == "ledger":
        led_ = ledger_load()
        es_ = [e for e in led_["entries"] if isinstance(e, dict)]
        if args:
            e_ = next((e for e in es_ if norm_key(str(e.get("id"))) == norm_key(args[0])), None)
            if e_ is None:
                fail("no ledger entry %s; there are: %s" % (args[0], ", ".join(str(e.get("id")) for e in es_) or "none"))
            out(e_)
        from collections import Counter as Counter_
        out({"about": short(led_.get("about") or "", 700),
             "by_status": dict(Counter_(str(e.get("status")) for e in es_)),
             "entries": [{"id": e.get("id"), "approach": short(e.get("approach") or "", 80), "status": e.get("status"),
                          "result": short(e.get("result") or "", 130), "reopen_when": short(e.get("reopen_when") or "", 130),
                          **({"next_step": short((e.get("volume") or {}).get("next_step") or "", 120) or None,
                              "who": (e.get("volume") or {}).get("who"),
                              "blocked_by": short((e.get("volume") or {}).get("blocked_by") or "", 100) or None}
                             if isinstance(e.get("volume"), dict) else {})}
                         for e in es_],
             "statuses": {"untested": "an idea nobody has tried", "running": "a test is out, with its read date",
                          "working": "it has moved one of the numbers", "failed-execution": "the idea was not tested: the "
                          "try itself went wrong (say how) and a clean try is open", "failed-hypothesis": "a clean try "
                          "showed the idea wrong as stated (the underlying opportunity may live in another form)",
                          "exhausted-market": "it worked or could work, but the pool it draws on is used up for now",
                          "needs-owner": "it waits for something only the owner can give; the recommendation is written",
                          "parked": "set aside for a reason that names what would bring it back"},
             "how": "ledger ID prints one entry in full; ledger-set --from FILE adds or updates one (id, approach, status, "
                    "tried, result, why, unknown, reopen_when; optional hypothesis, unexplored, sources). Read it before a "
                    "look and before a stop statement; write to it when a strategy starts, is read or stops. A PLAY also "
                    "carries volume: {attempt, now, result, ceiling: {what, held_by}, ten_times, next_step + who, or "
                    "blocked_by, scale_when, stop_when, risks}; after you execute a next step, write the new one. Send only the "
                    "volume keys you change (the others stay; an empty string clears one): the worker and the supervising "
                    "session both write here."})

    if cmd == "ledger-set":
        if not a.src:
            fail("--from FILE is required: one JSON object with " + ", ".join(LEDGER_NEED))
        e_ = load(a.src)
        if not isinstance(e_, dict):
            fail("the file must hold one JSON object")
        led_ = ledger_load()
        es_ = led_["entries"]
        old_ = next((e for e in es_ if isinstance(e, dict) and norm_key(str(e.get("id"))) == norm_key(str(e_.get("id")))), None)
        merged_ = dict(old_ or {})
        merged_.update(e_)
        miss_ = [k for k in LEDGER_NEED if not str(merged_.get(k) or "").strip()]
        if miss_:
            fail("the entry is missing: " + ", ".join(miss_) + " (tried: what was done, how much and when; result: the "
                 "numbers; why: why it went that way; unknown: what the tries could not show; reopen_when: what would "
                 "justify taking it up again)")
        if merged_["status"] not in LEDGER_STATUSES:
            fail("status must be one of: " + ", ".join(LEDGER_STATUSES))
        if "volume" in e_:
            ov_ = old_.get("volume") if (old_ and isinstance(old_.get("volume"), dict)) else None
            if isinstance(e_.get("volume"), dict) and ov_ is not None:
                # 21 Dec 2026, 22:39Z: two writers (the worker and the supervising session) wrote the same play within
                # minutes and the later whole object wiped the earlier one's additions. The keys given now replace the
                # keys held; every other key stays. An empty string clears a key.
                mv_ = dict(ov_)
                mv_.update(e_["volume"])
                merged_["volume"] = mv_
            vp_ = volume_problems(merged_.get("volume"))
            if vp_:
                fail("the volume object is incomplete: " + "; ".join(vp_))
            keys_ = sorted(k_ for k_ in e_["volume"] if k_ not in ("updated_utc", "changes") and (ov_ or {}).get(k_) != e_["volume"][k_])
            merged_["volume"]["updated_utc"] = fmt(now)
            ch_ = [c_ for c_ in (merged_["volume"].get("changes") or []) if isinstance(c_, dict)]
            ch_.append({"utc": fmt(now), "by": a.run or holder_ or "supervising session", "keys": keys_})
            merged_["volume"]["changes"] = ch_[-8:]
            c_ = controller(d)                                  # a play's step that was marked with start play:ID is productive time
            if ((c_.get("lock") or {}).get("current") or {}).get("what") == "play:" + str(merged_.get("id")):
                end_current(c_, "play:" + str(merged_.get("id")), now)
                save(target, d)
        money_ = re.search(r"\b(referral fee|commission rate|per lead|per move-in|pricing|price point|revenue share|"
                           r"sponsor(?:ship)? fee|monetis|monetiz)", json.dumps(merged_).lower())
        if money_ and not merged_.get("public_safe"):
            fail("this entry reads like a money or business-plan note (%s): the repository is public. Keep how the guide "
                 "could earn, prices, fees and terms out of it: they go in the private table (core: AIRTABLE). Put here only the "
                 "approach by name. If the words are harmless here, add \"public_safe\": "
                 "true." % money_.group(1))
        merged_["updated_utc"] = fmt(now)
        merged_["updated_by"] = a.run or holder_ or "supervising session"
        merged_.setdefault("first_utc", fmt(now))
        if merged_["status"] == "running" and not merged_.get("running_since_utc"):
            merged_["running_since_utc"] = fmt(now)
        if old_ is not None and old_.get("status") != merged_["status"]:
            merged_.setdefault("history", []).append({"utc": fmt(now), "from": old_.get("status"), "to": merged_["status"]})
        if old_ is None:
            es_.append(merged_)
        else:
            es_[es_.index(old_)] = merged_
        os.makedirs(os.path.dirname(ledger_path()), exist_ok=True)
        with open(ledger_path(), "w", encoding="utf-8") as fh_:
            fh_.write(json.dumps(led_, indent=1, ensure_ascii=False) + "\n")
        out({"ok": True, "id": merged_["id"], "status": merged_["status"], "new": old_ is None, "entries": len(es_)})

    if cmd == "constraint":
        cv_ = constraint_view(d, now, a.cloud, a.run or holder_ or None, mode="detail")
        if not cv_:
            out({"constraint": None, "note": "strategy/constraint is not set"})
        cn_ = (d.get("strategy") or {}).get("constraint") or {}
        cv_["history"] = [{"utc": h_.get("until_utc"), "statement": short(h_.get("statement") or "", 160),
                           "why_changed": short(h_.get("why_changed") or "", 200)} for h_ in (cn_.get("history") or [])][-6:]
        cv_["set_how"] = ("constraint-set --from FILE: " + ", ".join(CONSTRAINT_NEED) + ", why_changed (the evidence that "
                          "moved it); kind is one of " + " | ".join(CONSTRAINT_KINDS) + "; held and before_volume are kept "
                          "unless the file gives them")
        out(cv_)

    if cmd == "constraint-set":
        if not a.src:
            fail("--from FILE is required: one JSON object with " + ", ".join(CONSTRAINT_NEED) + ", why_changed")
        n_ = load(a.src)
        if not isinstance(n_, dict):
            fail("the file must hold one JSON object")
        s2_ = d.setdefault("strategy", {})
        old_ = s2_.get("constraint") if isinstance(s2_.get("constraint"), dict) else {}
        new_ = {k_: v_ for k_, v_ in old_.items() if k_ != "history"}
        new_.update({k_: v_ for k_, v_ in n_.items() if k_ not in ("history", "set_utc", "set_by")})
        miss_ = [k_ for k_ in CONSTRAINT_NEED if not new_.get(k_)]
        if miss_:
            fail("the constraint is missing: " + ", ".join(miss_))
        if new_["kind"] not in CONSTRAINT_KINDS:
            fail("kind must be one of: " + ", ".join(CONSTRAINT_KINDS))
        if len(str(new_["statement"])) < 120:
            fail("statement: say in full sentences what holds the business back (at least 120 characters)")
        if not isinstance(new_["evidence"], list) or len([x for x in new_["evidence"] if str(x).strip()]) < 3:
            fail("evidence must be a list of at least three dated facts (numbers with their dates and where they were "
                 "read); a guess is marked as a guess. Owner, 21 Dec 2026: 'Never manufacture certainty from "
                 "insufficient data.'")
        if old_.get("statement") and len(str(n_.get("why_changed") or "").strip()) < 120:
            fail("why_changed: which evidence moved the constraint, with its numbers and dates (at least 120 "
                 "characters). A constraint changes when the numbers change, not when a session tires of it.")
        m_ = MONEY_WORDS.search(json.dumps(new_).lower()) or MONEY_AMOUNT.search(json.dumps(new_))
        if m_:
            fail("this reads like a money note (%s): the repository is public. Amounts, fees, prices and terms go in "
                 "the private table (core: AIRTABLE); here name the model by its ledger id only." % m_.group(0))
        if old_.get("statement"):
            hist_ = list(old_.get("history") or [])
            hist_.append({"until_utc": fmt(now), "statement": old_.get("statement"), "kind": old_.get("kind"),
                          "set_utc": old_.get("set_utc"), "set_by": old_.get("set_by"),
                          "why_changed": str(n_.get("why_changed"))})
            new_["history"] = hist_[-12:]
        new_["set_utc"], new_["set_by"] = fmt(now), (a.run or holder_ or "supervising session")
        s2_["constraint"] = new_
        save(target, d)
        out({"ok": True, "constraint": short(new_["statement"], 200), "kind": new_["kind"],
             "history": len(new_.get("history") or [])})

    if cmd == "investigate":
        pl_ = d.setdefault("planner", {})
        iv_ = pl_.get("investigation") if isinstance(pl_.get("investigation"), dict) else None
        if not iv_ or not iv_.get("since_utc"):
            fail("planner/investigation is not set")
        ids_ = [i_ for i_, _ in INVESTIGATION_AREAS]
        if not args or norm_key(args[0]) not in [norm_key(i_) for i_ in ids_]:
            out({"areas": [{"id": i_, "ask": q_} for i_, q_ in INVESTIGATION_AREAS], "view": investigation_view(d, a.run or holder_ or None)})
        area_ = next(i_ for i_ in ids_ if norm_key(i_) == norm_key(args[0]))
        if not a.src:
            out({"area": area_, "ask": dict(INVESTIGATION_AREAS)[area_], "last": (iv_.get("coverage") or {}).get(area_),
                 "how": investigation_view(d)["how"]})
        if not holder_:
            fail("no session holds the lock")
        f_ = load(a.src)
        if not isinstance(f_, dict):
            fail("the file must hold one JSON object")
        opened_ = [str(x).strip() for x in (f_.get("opened") or []) if str(x).strip()] if isinstance(f_.get("opened"), list) else []
        found_ = str(f_.get("found") or "").strip()
        outcome_ = str(f_.get("outcome") or "").strip().lower()
        prob_ = []
        if len(opened_) < INVESTIGATE_OPENED_MIN:
            prob_.append("opened: name at least %d sources you read today for this area (a page, a file of this "
                         "repository with what you took from it, a count you ran); %d given" % (INVESTIGATE_OPENED_MIN, len(opened_)))
        if len(found_) < INVESTIGATE_FOUND_MIN:
            prob_.append("found: what the sources show for this business, facts apart from guesses (at least %d "
                         "characters; it has %d)" % (INVESTIGATE_FOUND_MIN, len(found_)))
        if outcome_ not in INVESTIGATE_OUTCOMES:
            prob_.append("outcome must be one of: " + " | ".join(INVESTIGATE_OUTCOMES))
        led_ = ledger_load()
        lids_ = [str(x) for x in (f_.get("ledger") or [])] if isinstance(f_.get("ledger"), list) else []
        if outcome_ == "play":
            ents_ = {norm_key(str(e.get("id"))): e for e in led_["entries"] if isinstance(e, dict)}
            bad_ = [x for x in lids_ if not isinstance((ents_.get(norm_key(x)) or {}).get("volume"), dict)]
            if not lids_ or bad_:
                prob_.append("outcome play: ledger = the ids of the entries you added or changed with ledger-set, each "
                             "with a volume object (%s)" % ("none given" if not lids_ else "without one: " + ", ".join(bad_)))
        if outcome_ == "decision" and len(str(f_.get("where") or "").strip()) < 20:
            prob_.append("outcome decision: where = the place the card for the owner was written (the private table's "
                         "row, or the file), with what it asks of him in one line")
        if outcome_ == "nothing" and len(str(f_.get("reopen_when") or "").strip()) < 60:
            prob_.append("outcome nothing: reopen_when = what would make a new look at this area worthwhile (at least 60 characters)")
        m_ = MONEY_WORDS.search((found_ + " " + json.dumps(f_.get("where") or "")).lower())
        if m_:
            prob_.append("this reads like a money note (%s): amounts, fees and terms go in the private table; say here "
                         "only that the row exists" % m_.group(0))
        if prob_:
            out({"refused": True, "wrote": "nothing", "area": area_, "problems": prob_,
                 "why": "Owner, 21 Dec 2026: 'Before reaching that conclusion, genuinely investigate', and 'Do not "
                        "manufacture busywork simply to appear productive.' A look is recorded when it is real."}, 6)
        rec_ = {"utc": fmt(now), "run": holder_, "area": area_, "opened": [short(x, 160) for x in opened_][:12],
                "found": short(found_, 1500), "outcome": outcome_, "ledger": lids_[:8],
                "where": short(str(f_.get("where") or ""), 240) or None,
                "reopen_when": short(str(f_.get("reopen_when") or ""), 300) or None}
        rec_["minutes"] = end_current(controller(d), "investigate:" + area_, now,
                                      ("research:investigate-%s (%s)" % (area_, outcome_)) if outcome_ in ("play", "decision") else None)
        iv_.setdefault("coverage", {})[area_] = rec_
        log_ = iv_.setdefault("log", [])
        log_.insert(0, {"utc": rec_["utc"], "run": holder_, "area": area_, "outcome": outcome_, "ledger": lids_[:8]})
        del log_[60:]
        save(target, d)
        v2_ = investigation_view(d, holder_)
        out({"ok": True, "area": area_, "outcome": outcome_, "open_left": [o_["id"] for o_ in v2_["open"]],
             "note": ("every area of his list has had its look since %s: nothing asks for another; reopen one when "
                      "something has changed for it" % v2_["since_utc"]) if not v2_["open"] else None})

    if cmd == "report":
        try:
            cloud_ = load(a.cloud)
        except (OSError, ValueError):
            cloud_ = {}
        out(report_view(d, now, cloud_))

    if cmd == "metrics":
        days = max(1, a.days)
        since = now - dt.timedelta(days=days)
        rows, active, productive = [], 0.0, 0
        from collections import Counter
        launches, stops, deliverables = Counter(), Counter(), Counter()
        kinds_, measured_ = Counter(), 0
        for s_ in (d.get("controller") or {}).get("sessions") or []:
            b = parse_ts(s_.get("end_utc"))
            if b is None or b < since:
                continue
            a0 = parse_ts(s_.get("start_utc")) or b
            active += max(0.0, (b - max(a0, since)).total_seconds() / 60)
            tbk_ = s_.get("time_by_kind") if isinstance(s_.get("time_by_kind"), dict) else None
            if tbk_ is not None:
                for k_, v_ in tbk_.items():
                    kinds_[k_] += int(v_ or 0)
                productive += sum(int(v_ or 0) for k_, v_ in tbk_.items() if k_ != "close" and not k_.endswith(NOTHING))
                measured_ += 1
            else:
                productive += int(s_.get("productive_min") or 0)
            la = (s_.get("launch") or "").lower()
            launches["timer" if la.startswith("timer") else "controller chain" if la.startswith("completion") else "manual or other"] += 1
            stops[s_.get("stop_reason") or "not recorded"] += 1
            for x in s_.get("deliverables") or []:
                deliverables[str(x).split(":")[0]] += 1
            rows.append(s_.get("run"))
        done = [t for t in d.get("completed") or [] if (parse_ts(t.get("done_utc")) or since) > since]
        view = {"days": days, "sessions": len(rows), "launches": dict(launches), "active_hours": round(active / 60, 2),
                "productive_hours": round(productive / 60, 2), "tasks_completed": len(done),
                "deliverables": dict(deliverables), "stop_reasons": dict(stops)}
        if measured_:
            view["time_by_kind_hours"] = {k_: round(v_ / 60.0, 2) for k_, v_ in kinds_.most_common()}
            view["nothing_found_hours"] = round(sum(v_ for k_, v_ in kinds_.items() if k_.endswith(NOTHING)) / 60.0, 2)
            view["productive_hours_note"] = ("%d of %d sessions carry the complete accounting (helper v4.11, from 12 Dec 2026): "
                                             "productive time is every minute that ended in a record of work (stock, lab, "
                                             "tasks, monitoring), without searches that found nothing and without closing. "
                                             "Before, only work timed between start and its end was counted, so the stock "
                                             "and the lab were missing." % (measured_, len(rows)))
        fbl = [e for e in (((d.get("planner") or {}).get("fallback") or {}).get("log") or [])
               if isinstance(e, dict) and (parse_ts(e.get("utc")) or since) > since]
        view["backlog_discovery"] = {"explorations": len(fbl), "tasks_added": sum(int(e.get("added") or 0) for e in fbl),
                                     "by_avenue": dict(Counter(str(e.get("avenue")) for e in fbl))}
        view["chain_sessions"] = launches.get("controller chain", 0)
        try:
            view["outcomes"] = outcomes_view(load(a.cloud), now, days)
        except (OSError, ValueError):
            view["outcomes"] = "cloud.json not readable"
        out(view)

    if cmd == "close":
        run = args[0]
        c = controller(d)
        start0 = parse_ts((c["lock"].get("since_utc") or c["lock"].get("utc")) if c["lock"].get("holder") == run else None)
        closing = (start0, now) if start0 else None
        st = compute(d, now, a.monitor_hours, run, closing=closing)
        pl = d.get("planner") if isinstance(d.get("planner"), dict) else {}
        fb = pl.get("fallback") if isinstance(pl.get("fallback"), dict) else {}
        mine = [e for e in (fb.get("log") or []) if isinstance(e, dict) and e.get("run") == run]
        classes = sorted({str(e.get("avenue")) for e in mine})
        fb_note = None
        pkg_skipped = a.package_skipped.strip()
        pkg_due_at_close = bool(st["package"]["due"])
        if pkg_due_at_close and not pkg_skipped:
            out({"refused": True, "wrote": "nothing",
                 "reason": "the daily package cut is due (procedure step 7, DAILY PACKAGE): no task keyed %s is "
                           "finished. Add it if the queue does not hold it yet (add --from), do the cut, finish "
                           "the task, then close again. If the session is out of time, or a usage limit, a store "
                           "error or a refused permission prevents the cut, repeat close with --package-skipped "
                           "\"<the reason>\"." % st["package"]["key"],
                 "package": st["package"]}, 6)
        if st["package"].get("recut_due") and not pkg_skipped:
            out({"refused": True, "wrote": "nothing",
                 "reason": "work that belongs in today's package was finished after its cut (%s) and the cut window "
                           "is still open: cut once more before closing (procedure step 7, DAILY PACKAGE, A SECOND "
                           "CUT: the same steps on the same pull request, no new task; then RECORD again with the "
                           "new head, cut_utc and contains, and rewrite line 1 of owner_review_needed). What is "
                           "time-critical for families must not wait a day. If the session is out of time, or a "
                           "usage limit, a store error or a refused permission prevents it, repeat close with "
                           "--package-skipped \"<the reason>\"." % ", ".join(str(x) for x in st["package"]["recut_for"]),
                 "package": st["package"]}, 6)
        if lean_on(d) and a.stop_reason in NO_WORK_REASONS:
            needs5_ = lean_close_needs(d, now, st, run, a.stop_file, a.considered, a.fallback_skipped)        # v5.3.1
            if needs5_:
                out({"refused": True, "wrote": "nothing",
                     "reason": "THIS CLOSE STILL NEEDS WHAT IS LISTED UNDER needs: %s. That is everything a close for lack "
                               "of work needs now: do each, then repeat the close once. If something else ends the "
                               "session, name the stop reason that is true (time, context-full, usage-limit, store-error, "
                               "permission-refused). A look that time, a limit, a store error or a refused permission "
                               "prevents is passed with --fallback-skipped '<the reason>'. If you see open work with real "
                               "expected value while writing the statement, do that instead of closing."
                               % "; ".join(str(n_["what"]) for n_ in needs5_),
                     "needs": needs5_, "open_work": eligible_work(st)}, 6)
        if a.stop_reason in NO_WORK_REASONS and st["projects"]["due"] and st["projects"]["starts_sessions"] and not a.fallback_skipped.strip():
            out({"refused": True, "wrote": "nothing",
                 "reason": "growth projects have a due next step (%s): work it (THE PROJECTS rule in controller/addenda), record it with "
                           "project-step, then close; or close with --stop-reason time when out of time." % ", ".join(str(x["id"]) for x in st["projects"]["due"]),
                 "projects": st["projects"]}, 6)
        # TIME (v4.9). A session that closes for time before its time is up causes another start, and every start
        # reads the whole procedure again and spends Make operations: the hours are better spent in long sessions.
        # Other reasons (context-full, usage-limit, store-error, permission-refused) pass.
        floor_t = pl.get("session_floor_minutes")
        floor_t = floor_t if isinstance(floor_t, int) and not isinstance(floor_t, bool) and floor_t >= 0 else SESSION_FLOOR_DEFAULT
        elapsed = int((now - start0).total_seconds() // 60) if start0 else None
        if (a.stop_reason == "time" and elapsed is not None and elapsed < floor_t and st["eligible"] > 0
                and not st["budget"]["over"]):
            out({"refused": True, "wrote": "nothing",
                 "reason": "TIME IS NOT UP: this session has run %d minutes and a session works until ELAPSED reaches "
                           "SESSION_MINUTES minus 15. Work is eligible: %s. Go on with it (a stock batch or a sprint sized "
                           "to the time left), then close. If something else stops you, name it: --stop-reason "
                           "context-full (your working context is too large to go on well), usage-limit (put the words "
                           "usage limit in OUTCOME), store-error or permission-refused."
                           % (elapsed, "; ".join(eligible_work(st)[:4]) or "see status"),
                 "elapsed_minutes": elapsed, "floor_minutes": floor_t}, 6)
        # RESERVE (v4.11.1). usage-reserve is the helper's word for budget.over, not a session's estimate that a
        # task is longer than the room.
        if a.stop_reason == "usage-reserve" and st["eligible"] > 0 and not st["budget"]["over"]:
            b_ = st["budget"]
            if b_.get("mode") == "operating window":
                w_ = b_.get("window") or {}
                usable = int(w_.get("minutes_left") or 0) if w_.get("open") else 0
            elif b_.get("room_minutes_24h") is None:
                usable = None
            else:
                usable = int(b_["room_minutes_24h"]) - int(b_.get("margin_minutes") or 0)
            if usable is None or usable >= RESERVE_CLOSE_MIN:
                out({"refused": True, "wrote": "nothing",
                     "reason": "THE RESERVE HAS ROOM: budget.over is false%s. usage-reserve closes a session only when "
                               "status shows budget.over true. That a task is longer than the room is no reason to "
                               "stop: start it, commit as you go, record where you are with update, and the next "
                               "session continues it. Eligible now: %s. Go on with the first of them. If something "
                               "else ends this session, name it: --stop-reason time (ELAPSED has reached "
                               "SESSION_MINUTES minus 15), context-full, usage-limit (a real limit: put the words "
                               "usage limit in OUTCOME), store-error or permission-refused."
                               % ((" and about %d minutes are open" % usable) if usable is not None else "",
                                  "; ".join(eligible_work(st)[:4]) or "see status"),
                     "usable_minutes": usable}, 6)
        if a.stop_reason == "handover":
            pdc_h = pl.get("project_discovery") if isinstance(pl.get("project_discovery"), dict) else {}
            n_h = 0
            for e_h in (pdc_h.get("log") or []):
                if not isinstance(e_h, dict) or e_h.get("run") != run or e_h.get("built") or e_h.get("project"):
                    break
                n_h += 1
            if n_h < HANDOVER_EMPTY:
                out({"refused": True, "wrote": "nothing",
                     "reason": "HANDOVER is the close of a session whose last %d lab sprints in a row found nothing to "
                               "build (this session: %d). It is counted on its own and the next session starts at once "
                               "with fresh eyes. Go on with the lens offered, or name what really stops you: time, "
                               "context-full (say what filled the context), usage-limit, store-error or "
                               "permission-refused." % (HANDOVER_EMPTY, n_h),
                     "empty_sprints_in_a_row_this_session": n_h}, 6)
        if (a.stop_reason == "context-full" and elapsed is not None and elapsed < CONTEXT_EARLY_MIN
                and st["eligible"] > 0 and "filled by" not in (a.considered or "").lower()):
            out({"refused": True, "wrote": "nothing",
                 "reason": "CONTEXT-FULL AFTER %d MINUTES. Say in --considered what filled the working context, beginning "
                           "with the words 'filled by:' (for example: filled by: four web pages read raw, a sub-agent's "
                           "report of 20,000 characters, the whole of NEXT.md), and repeat the close as it is. Seven of "
                           "eighteen sessions on 12 Dec closed this way inside half an hour, and what cannot be named "
                           "cannot be fixed. Nothing else changes." % elapsed,
                 "elapsed_minutes": elapsed}, 6)
        # v5.1: a complete stop statement answers for the stock too (owner, 18 Dec 2026: no mandatory activity that he
        # did not authorize; a reason in writing takes the place of one more class screened).
        pre_stop_ok_ = False
        if a.stop_reason in NO_WORK_REASONS and a.stop_file:
            pre_stop_ok_ = not stop_statement(a.stop_file, open_kinds(st))[1]
        elif (a.stop_reason in NO_WORK_REASONS and len((a.considered or "").strip()) >= STOP_WHY_MIN
              and lean_stop_ref(d, now, open_kinds(st))):
            pre_stop_ok_ = True        # v5.3: the statement made today on these records answers for the stock as well
        tried_ = sum(1 for e_ in ((pl.get("stock") or {}).get("log") or [])
                     if isinstance(e_, dict) and e_.get("run") == run and e_.get("empty"))
        stock0_ = c["lock"].get("stock_ready_start") if c["lock"].get("holder") == run else None
        grew_ = isinstance(stock0_, int) and isinstance(st["stock"].get("ready"), int) and st["stock"]["ready"] > stock0_
        if (a.stop_reason in NO_WORK_REASONS and st["stock"]["due"] and not tried_ and not grew_
                and not a.fallback_skipped.strip() and not pre_stop_ok_):
            out({"refused": True, "wrote": "nothing", "open_work": open_kinds(st),
                 "reason": "OPERATOR STOCK is short by %s: the operator sends what is ready and due each weekday (planned: %s a day) and nothing else "
                           "reaches people. Ready by sending day: %s; date new items for %s first (planner/stock). "
                           "Before closing with %s, either write the next batch as stock.how says and commit it, or say why not: "
                           "whether one more class is worth screening is your judgment (the ledger says which pools are "
                           "used up). A class that gives nothing is recorded with stock-batch CLASS --empty --result TEXT "
                           "(so far this session: %d). If filling the stock has no real expected value today, give the "
                           "reason for 'operator stock' in a complete stop statement (close --stop-file; open_work lists "
                           "the kinds it must answer) or repeat close with --fallback-skipped \"<the reason>\". No "
                           "class has to be screened in order to close. "
                           "If the session is out of time, close "
                           "with --stop-reason time; if your working context is too large, --stop-reason context-full; "
                           "if a usage limit, a store error or a refused permission stops it, --stop-reason usage-limit, "
                           "store-error or permission-refused (a usage limit: put the words usage limit in OUTCOME). "
                           "Never pad the stock." % (st["stock"]["short_by"], st["stock"].get("per_weekday") or 50,
                                                    json.dumps(st["stock"].get("by_day")), st["stock"].get("fill_first"),
                                                    a.stop_reason, tried_),
                 "stock": {k: (st["stock"][k] if not (k == "how" and lean_on(d)) else "`python3 ops/loopctl.py part stock` prints it")
                           for k in ("ready", "target", "short_by", "by_day", "fill_first", "by_class", "how")}}, 6)
        # SIX OPEN (supervising session, 3 Dec 2026, on Joseph's standing yes of 2 Dec): sessions kept closing with
        # no-worthwhile-work and no open frontier question, so Make backed off for up to 4.4 hours while the usage
        # reserve had room (rolling 24 h 8.6 of 20 h on 3 Dec). ADD7 and LEARN.md ask for six open questions before
        # such a close; this makes it mechanical. 16 HOURS (Joseph, 3 Dec 2026, 11:32 Chicago): it holds while the
        # learning room lasts (planner/learn_hours_per_day) and --fallback-skipped no longer passes it (at 17:03Z a
        # session used it with "explored already"). A session that cannot go on closes with --stop-reason time,
        # or with another reason that names the blocker (usage-limit, store-error, permission-refused).
        # ROUND DONE (supervising session, 3 Dec 2026 23:50Z): cse_014eaiSfEfm9MzbAfED8dBmW stopped at 22:08Z without
        # a close (ops/research/worker-close-refused-2026-12-03.md) because these two guards left no honest close
        # before the session deadline: each answer left a question open and due, and the worker rightly would not
        # label an early stop "time". Once this session has answered LEARN_MIN_OPEN questions, a close for
        # no-worthwhile-work is accepted; while the learning room lasts the refill keeps eligible work, so that close
        # prints NEXT yes and Make starts a fresh session at once. The hours come from the chain of sessions, never
        # from one session filling its time with answers it judges shallow.
        fr_round = int(st["frontier"].get("this_session") or 0) >= max(1, LEARN_MIN_OPEN)
        if a.stop_reason in NO_WORK_REASONS and st["frontier"].get("refill") and not fr_round:
            out({"refused": True, "wrote": "nothing",
                 "reason": "fewer than %d questions are open (%s) while today's learning hours have room (%s of %s h used "
                           "in 24 h): the owner wants about 16 hours of work a day, and once the regular work is done the "
                           "rest is planning, studying big companies and entrepreneurs, and applying it to ESCG the same "
                           "session (ops/strategy/LEARN.md, STUDY BLOCKS). Before closing with %s, open questions with "
                           "frontier-add until %d are open (an S question for each study block: a teacher or a company "
                           "read in depth; I questions for inspections due; L questions from the three projects of 2 Dec) "
                           "and answer them, deep rather than many. A close for %s is accepted once this session has "
                           "answered %d (so far %s); it prints NEXT yes and the next session starts at once. If the "
                           "session is out of time, close with --stop-reason time; if your working context is too large "
                           "to go on well, close with --stop-reason context-full; if a usage limit, a store error or a "
                           "refused permission stops it, close with --stop-reason usage-limit, store-error or "
                           "permission-refused and say what happened in --considered. Never stop without a close."
                           % (LEARN_MIN_OPEN, st["frontier"].get("open"), st["budget"].get("used_hours_24h"),
                              st["budget"].get("learn_hours_per_day") or "the reserve's", a.stop_reason, LEARN_MIN_OPEN,
                              a.stop_reason, LEARN_MIN_OPEN, st["frontier"].get("this_session")),
                 "frontier": {k: st["frontier"].get(k) for k in ("open", "last_24h", "per_day", "min_open", "this_session")}}, 6)
        if (a.stop_reason in NO_WORK_REASONS and st["frontier"]["due"] and not fr_round
                and (st["frontier"].get("room") or not a.fallback_skipped.strip())):
            out({"refused": True, "wrote": "nothing",
                 "reason": "open frontier questions wait (planner/frontier): an empty queue, a cooldown or a pending "
                           "approval does not end the search for genuinely new opportunities (Joseph, 26 Nov 2026). "
                           "Before closing with %s, answer the first one: start explore:frontier:<id>, do the research "
                           "its evidence field names, add what passes the gate, then explore frontier:<id> --avenue "
                           "frontier --verdict act|watch|drop --candidates N --added N --result TEXT, and work what it "
                           "added. A close for no-worthwhile-work is accepted once this session has answered %d "
                           "(so far %s). If the session is out of time, close with --stop-reason time; if your working "
                           "context is too large to go on well, --stop-reason context-full; if a usage limit, a store "
                           "error or a refused permission stops it, --stop-reason usage-limit, store-error or "
                           "permission-refused, saying what happened in --considered (while today's learning hours have "
                           "room, --fallback-skipped does not pass this). Never stop without a close."
                           % (a.stop_reason, max(1, LEARN_MIN_OPEN), st["frontier"].get("this_session")),
                 "next": st["frontier"]["next"]}, 6)
        iv_close = investigation_view(d, run)
        looked_ = st["project_discovery"]["this_session"] > 0 or iv_close["this_session"] > 0   # v5.0.1: a real look; v5.2: an investigation counts
        if (a.stop_reason in NO_WORK_REASONS and iv_close["enabled"] and iv_close["open"] and not iv_close["this_session"]
                and (st.get("window") or {}).get("open") and not a.fallback_skipped.strip()):
            out({"refused": True, "wrote": "nothing",
                 "reason": "HIS LIST COMES BEFORE THAT CONCLUSION. The owner, 21 Dec 2026: 'I am particularly concerned "
                           "about repeated sessions concluding that no worthwhile work exists while the business has yet "
                           "to generate consistent customer inquiries. Before reaching that conclusion, genuinely "
                           "investigate' the areas below. 'If an experienced entrepreneur personally owned this business, "
                           "depended on its profitability, and had access to our resources, what would they investigate "
                           "or execute next?' 'Do not manufacture busywork simply to appear productive.' %d of his 13 "
                           "areas have had no look since his message, and this session has recorded none. Take ONE: the "
                           "area that bears most on the constraint (python3 ops/loopctl.py constraint). Read real "
                           "sources today, write what they show, and end in one of three outcomes: a play (a ledger "
                           "entry with its volume object and a next step somebody can execute), a decision card for "
                           "him, or nothing, with what would make a new look worthwhile. Record it with investigate "
                           "AREA --from FILE. Once every area has had its look nothing asks for another. If time, a "
                           "usage limit, a store error or a refused permission prevents the look, repeat close with "
                           "--fallback-skipped \"<the reason>\", or use the stop reason that is true."
                           % len(iv_close["open"]),
                 "open_areas": iv_close["open"], "how": iv_close["how"]}, 6)
        if (a.stop_reason in NO_WORK_REASONS and st["project_discovery"]["due"] and not looked_
                and not a.fallback_skipped.strip()):
            out({"refused": True, "wrote": "nothing",
                 "reason": "LOOK BEFORE YOU SAY THERE IS NOTHING. The owner, 17 Dec 2026: 'An empty task queue, completed "
                           "assignment, or unsuccessful strategy does not mean there is no more productive work to do. "
                           "Independently identify other opportunities, explore different approaches, and determine what "
                           "would provide the greatest value to the company.' This session has recorded no lab look of its own; "
                           "planning passes, explore records and screened stock classes are checks of what exists, not that look "
                           "(%s of %s hours used today). Do one sprint as project_discovery.how says, on the lens offered "
                           "or on a better question of your own, and record it with project-discover (--built pr:N, "
                           "packet:PATH, task:ID or step:PJnn; --from FILE for a new project; neither = an empty sprint, "
                           "said plainly). After that the close is yours to judge: nothing forces a further sprint and "
                           "nothing rests the lab. If time, a usage limit, a store error or a refused permission prevents "
                           "the look, repeat close with --fallback-skipped \"<the reason>\", or use the stop reason that "
                           "is true (time, context-full, usage-limit, store-error, permission-refused)."
                           % (st["budget"].get("used_hours_24h"), st["budget"].get("limit_hours_per_day")),
                 "lens": st["project_discovery"]["lens"],
                 "how": ("project_discovery.how was printed at this session's first status (`status --full` prints it again)"
                         if not lean_on(d) else "the lab's text: `python3 ops/loopctl.py part lab` (it was printed with the first "
                                                "status when a sprint was the likely work)"),
                 "lab": st["project_discovery"].get("lab")}, 6)
        if a.stop_reason in NO_WORK_REASONS and st["project_discovery"]["due"] and not looked_ and not a.fallback_skipped.strip():
            out({"refused": True, "wrote": "nothing",
                 "reason": "PROJECT DISCOVERY is due: every project waits, no frontier question is open and this "
                           "session has not looked for the next growth project (Joseph, 28 Nov 2026: a guaranteed, "
                           "bounded, evidence-based discovery assignment, independent of project and lane cooldowns). "
                           "Before closing with %s, do the assignment for the lens below as project_discovery.how "
                           "says and record it with project-discover. If time, a usage limit, a store error or a "
                           "refused permission prevents it, repeat close with --fallback-skipped \"<the reason>\"; "
                           "if the session is out of time, close with --stop-reason time instead." % a.stop_reason,
                 "lens": st["project_discovery"]["lens"],
                 "how": (st["project_discovery"]["how"] if not lean_on(d) else "`python3 ops/loopctl.py part lab` prints it"),
                 "recent": (st["project_discovery"]["recent"] if not lean_on(d) else None)}, 6)
        # THE STOP STANDARD (v5.1; owner, 18 Dec 2026). While work is open, a close for lack of work says what was
        # reconsidered and, for each kind of open work, which of his five reasons holds today. It asks for a judgment in
        # writing, never for a further sprint, a count or minutes; the record keeps it, and `report` shows afterwards how
        # often the next session built what a statement had set aside. At night (window closed) nothing is open and
        # nothing is asked.
        stop_rec = None
        kinds_open = open_kinds(st)
        if a.stop_reason in NO_WORK_REASONS and kinds_open:
            need_cn_ = bool(constraint_view(d, now, "", run, mode="brief"))
            stop_rec, problems_ = stop_statement(a.stop_file, kinds_open, need_cn_)
            ref7_ = lean_stop_ref(d, now, kinds_open, need_cn_) if (problems_ and not a.stop_file) else None
            st7_ = lean_stop_today(d, now) if (problems_ and not a.stop_file) else None
            if ref7_ and len((a.considered or "").strip()) >= STOP_WHY_MIN:
                # v5.3: no record has moved since a full statement of today; it stands, and this session adds its own look
                stop_rec = {"by_reference": ref7_["run"], "of_utc": ref7_["utc"], "records_unchanged_since": ref7_["since_utc"],
                            "reconsidered": short("No record has moved since the statement of %s (%s); it stands. This session: %s"
                                                  % (ref7_["run"], ref7_["utc"], (a.considered or "").strip()), 700),
                            "open": {k_: ref7_["open"][k_] for k_ in kinds_open},
                            **({"constraint": ref7_["constraint"]} if need_cn_ else {})}
                problems_ = []
            if problems_ and lean_on(d) and not a.stop_file:
                out({"refused": True, "wrote": "nothing",
                     "reason": "THE STOP STANDARD: a close for lack of work, while work is open, carries a stop statement, "
                               "and none made today on exactly the records now on file answers for every kind of work "
                               "open now. `python3 ops/loopctl.py stop-template --run <RUN>` prints its shape and the kinds; "
                               "write the file and repeat the close with --stop-file FILE. (If a statement of today stands "
                               "and this close only lacked --considered, give it: what this session looked at and what it "
                               "showed, at least %d characters.) If you see open work with real expected value while "
                               "writing it, do that instead of closing." % STOP_WHY_MIN,
                     "open_work": eligible_work(st), "problems": problems_,
                     "statement_of_today": ({"made_utc": st7_["utc"],
                                             "does_not_answer_for": [k_ for k_ in kinds_open if k_ not in st7_["open"]]}
                                            if st7_ else None)}, 6)
            if problems_:
                out({"refused": True, "wrote": "nothing",
                     "reason": "THE STOP STANDARD (owner, 18 Dec 2026): 'An empty queue, completed assignment, unsuccessful "
                               "strategy, exhausted outreach category or single unsuccessful research attempt is insufficient "
                               "by itself to conclude that no worthwhile work exists.' 'When existing work is exhausted, "
                               "independently reconsider the business's current constraints and alternative approaches.' "
                               "'Continue when worthwhile authorized opportunities remain. Stop when further work genuinely "
                               "offers insufficient expected business value, requires unavailable evidence, depends on "
                               "external events, reaches a real resource limitation or requires owner approval.' 'Never "
                               "manufacture activity.' WORK IS STILL OPEN (open_work). Before a close with %s, write a stop "
                               "file (JSON, shape below) and pass --stop-file FILE: reconsidered = what holds the business "
                               "back today by the numbers and which other approaches you weighed (python3 ops/loopctl.py "
                               "ledger shows what was tried, why each thing stopped and what would reopen it); open = for "
                               "EACH kind of open work, which of the five reasons holds today and why. This is a statement "
                               "of judgment, not a task: nothing here asks for a further sprint, a count or minutes, and a "
                               "padded statement is worse than a short true one. If, writing it, you see open work with "
                               "real expected value, do that instead of closing: a start costs a full read of the procedure "
                               "and the next session would only find the same thing half an hour later. What needs the "
                               "owner is no reason to stop the rest: write the recommendation for him (what it is, what it "
                               "is worth, what it costs him, the smallest step) and go on. Other reasons to end a session "
                               "stay as they are: time, context-full, usage-limit, store-error, permission-refused."
                               % a.stop_reason,
                     "open_work": eligible_work(st), "problems": problems_, "the_five_reasons": STOP_BASES_MEAN,
                     "untested_in_the_ledger": ["%s: %s" % (e_.get("id"), short(e_.get("approach") or "", 80))
                                                for e_ in ledger_load()["entries"]
                                                if isinstance(e_, dict) and e_.get("status") == "untested"],
                     "the_constraint": ("Owner, 21 Dec 2026: 'If no worthwhile authorized action genuinely exists after "
                                        "meaningful investigation, stopping is acceptable. Record the evidence, remaining "
                                        "constraints, and what would make additional work worthwhile.' The stop file also "
                                        "carries constraint = {ten_times, next_best, worthwhile_when}." if need_cn_ else None),
                     "stop_file_shape": {"reconsidered": "<text>",
                                         "open": {k_: {"basis": " | ".join(STOP_BASES), "why": "<text>"} for k_ in kinds_open},
                                         **({"constraint": {"ten_times": "<text>", "next_best": "<text>",
                                                            "worthwhile_when": "<text>"}} if need_cn_ else {})}}, 6)
        pd_done = st["project_discovery"]["this_session"] > 0
        if a.stop_reason in NO_WORK_REASONS and st["fallback"]["due"] and pd_done:
            # the session did the deeper form of discovery: three avenue classes are not asked of it as well,
            # and backlog discovery neither rests nor counts an empty conclusion
            fb_note = {"utc": fmt(now), "run": run, "covered_by": "project discovery", "rest_hours": 0}
        elif a.stop_reason in NO_WORK_REASONS and st["fallback"]["due"]:
            need = st["fallback"]["min_avenues"]
            skipped = a.fallback_skipped.strip()
            if len(classes) < need and not skipped:
                out({"refused": True, "wrote": "nothing",
                     "reason": "backlog discovery is due and this session recorded %d of %d avenue classes (%s). "
                               "Before closing with %s: explore more avenues (start explore:KEY, then explore KEY "
                               "--avenue ... --added N --result TEXT) and work what they add; or, if time, budget, "
                               "permissions or a real lack of applicable avenues prevents it, repeat close with "
                               "--fallback-skipped \"<the reason>\". If the session is out of time, close with "
                               "--stop-reason time instead."
                               % (len(classes), need, ", ".join(classes) or "none", a.stop_reason),
                     "open_lanes": st["fallback"]["open_lanes"],
                     "explored_recently": [r["key"] for r in st["fallback"]["recent"]][:20]}, 6)
            streak = fb.get("empty_streak", 0)
            streak = streak if isinstance(streak, int) and not isinstance(streak, bool) and streak >= 0 else 0
            added = sum(int(e.get("added") or 0) for e in mine)
            base = fb.get("exhausted_base_hours", FB_BASE_H)
            base = base if isinstance(base, (int, float)) and not isinstance(base, bool) and base >= 1 else FB_BASE_H
            top = fb.get("exhausted_max_hours", FB_MAX_H)
            top = top if isinstance(top, (int, float)) and not isinstance(top, bool) and top >= base else FB_MAX_H
            # 28 NOV 2026: the rest is the answer to a conclusion that found NOTHING (12 hours, doubling with each
            # further empty conclusion). Until v4.7.1 this line read "hours = base if added > 0 else ...": the
            # session that closed at 08:39 UTC on 28 Nov had found two tasks and was rested for 12 hours.
            hours = 0        # v5.0: no rest follows a conclusion, empty or not (owner, 17 Dec 2026)
            fb = pl.setdefault("fallback", fb)
            fb["exhausted_until_utc"] = fmt(now + dt.timedelta(hours=hours)) if hours else ""
            fb["empty_streak"] = 0 if added > 0 else streak + 1
            fb["last_conclusion"] = {"utc": fmt(now), "run": run, "explorations": len(mine), "avenue_classes": classes,
                                     "tasks_added": added, "skipped": short(skipped, 200) if skipped else None,
                                     "rest_hours": hours}
            fb_note = fb["last_conclusion"]
            st = compute(d, now, a.monitor_hours, run, closing=closing)
        # an answered frontier question or another recorded exploration is progress too (a watch or a drop adds
        # no task and no change, and must not break the chain or cause a retry wait)
        stock0 = c["lock"].get("stock_ready_start") if c["lock"].get("holder") == run else None
        stock1 = st["stock"]["ready"]
        stock_grew = isinstance(stock0, int) and isinstance(stock1, int) and stock1 > stock0
        progress = ((a.done + a.changed) > 0 or bool(mine) or st["projects"]["this_session"] > 0
                    or st["project_discovery"]["this_session"] > 0 or stock_grew)
        next_work = eligible_work(st)
        start = (c["lock"].get("since_utc") or c["lock"].get("utc")) if c["lock"].get("holder") == run else None
        bud = budget_view(d, now, parse_ts(start) if start else None)
        # Work that only a different session may do (not_run names this run). Joseph, 25 Nov 2026: "If those
        # tasks require an independent session, Make should coordinate that session automatically." So NEXT is
        # yes and Make starts that session at once, with two exceptions that keep Make inside its free
        # operations and keep the daily package: (1) before the package cut of the UTC day, the session that
        # cuts the package takes the work, so it waits for that session; (2) when today's sessions have used
        # the day's budget of Make operations (planner/make_ops_per_day; see below), it waits for the day's
        # last session or for the next day. Without make_ops_per_day the older limit applies (sessions in
        # 24 hours). Since 26 Nov 2026 the same budget also ends an ordinary chain (ops_wait).
        blocked_here = [t for t in (d.get("queue") or []) if t.get("status") == READY and run in (t.get("not_run") or [])]
        handoff_only = st["eligible"] > 0 and st["eligible"] == len(blocked_here)
        day_ago = now - dt.timedelta(hours=24)
        sessions_24h = 1 + sum(1 for s_ in c["sessions"] if isinstance(s_, dict) and s_.get("run") != run
                               and (parse_ts(s_.get("end_utc")) or parse_ts(s_.get("start_utc")) or day_ago) > day_ago)
        cap = pl.get("handoff_sessions_24h", HANDOFF_SESSIONS_24H)
        cap = cap if isinstance(cap, int) and not isinstance(cap, bool) and cap >= 1 else HANDOFF_SESSIONS_24H
        # SINCE 27 NOV 2026 (Make Core, 10,000 credits a month, timer every 15 minutes): session starts are no
        # longer scarce. planner/make_ops_per_day and planner/handoff_sessions_24h are absent, so nothing
        # below holds a chain or a handoff back for Make's sake: NEXT is yes whenever eligible work remains,
        # the session made progress and the usage reserve allows it, and the wake time is simply when the
        # next thing is due. The budget code stays for the case that either setting is given again (a free
        # plan). What still limits sessions: the usage reserve (budget_view), Make's hourly limit and its
        # monthly ceiling, the lock, and work actually being due.
        mops = pl.get("make_ops_per_day")
        mops = mops if isinstance(mops, int) and not isinstance(mops, bool) and mops >= 10 else None
        # Make's free operations are the scarce resource, so they are budgeted per day here (26 Nov 2026: a
        # night chain of four sessions left one operation for the session that cuts the daily package). The
        # budget day starts with the package window, so the first session of a day is the one that cuts.
        # Make counts 3 operations per session start and 2 per closing report that does not chain. With 13 a
        # day: the cutting session, one chained session, and a last session at the next monitoring pass.
        # planner/make_ops_per_day must stay below ops_per_day in Make's record V3 (the hard allowance), or
        # Make holds sessions back at times this helper does not expect.
        pkw = st["package"]
        try:
            h0, m0 = [int(x) for x in pkw["window_utc"][0].split(":")] if pkw.get("enabled") else (0, 0)
        except Exception:
            h0, m0 = 0, 0
        day0 = now.replace(hour=h0, minute=m0, second=0, microsecond=0)
        if now < day0:
            day0 -= dt.timedelta(days=1)
        day_end = day0 + dt.timedelta(days=1)
        earlier_today = [s_ for s_ in c["sessions"] if isinstance(s_, dict) and s_.get("run") != run
                         and (parse_ts(s_.get("start_utc")) or day_ago) >= day0]
        ops_today = (3 * (len(earlier_today) + (1 if (parse_ts(start) if start else now) >= day0 else 0))
                     + 2 * sum(1 for s_ in earlier_today if s_.get("next") != "yes"))
        hold_cut = bool(st["package"]["ahead_today"]) and mops is not None
        # A chained start (3) and its closing report (2) are allowed only while a further whole session (5)
        # still fits afterwards: that one carries the second monitoring pass of the day.
        chain_room = (ops_today + 5 + 5 <= mops) if mops is not None else True
        another_fits = (ops_today + 2 + 5 <= mops) if mops is not None else True
        one_after_next = (ops_today + 2 + 5 + 5 <= mops) if mops is not None else True
        hold_ops = (not chain_room) if mops is not None else (cap is not None and sessions_24h >= cap)
        handoff_wait = handoff_only and (hold_cut or hold_ops)
        ops_wait = bool(mops is not None and not chain_room and st["eligible"] > 0 and not handoff_wait)
        handoff_why = None
        if handoff_wait:
            handoff_why = ("the session that cuts the daily package takes it (window from %s UTC)" % st["package"]["window_utc"][0]
                           if hold_cut else
                           ("Make's operations for today are used by its sessions (about %d of %d)" % (ops_today, mops)
                            if mops is not None else "%d sessions in 24 hours (limit %s)" % (sessions_24h, cap)))
        reserve_stop = a.stop_reason == "usage-reserve"
        wcl = window_state(d, now)
        win_end = bool(wcl.get("active") and wcl.get("open")
                       and wcl.get("minutes_left", 0) < window_cfg(d)["chain_stop_minutes"])
        # v5.0: a session that has just said nothing is worth doing does not chain; Make looks again at its next check
        nothing_now = a.stop_reason in NO_WORK_REASONS
        nxt = "yes" if (st["eligible"] > 0 and progress and not bud["over"] and not reserve_stop
                        and not handoff_wait and not ops_wait and not win_end and not nothing_now) else "no"
        if nxt == "yes":
            wake = None
        elif win_end:
            # v4.10: the window closes within chain_stop_minutes: the next start is the night watch or the opening
            nw_ = window_next_work(d, now, parse_ts((c.get("monitor") or {}).get("last_utc")))
            wake = wake_minutes(fmt(nw_), now) if nw_ else st["wake_minutes"]
        elif bud["over"] and st["eligible"] > 0:
            wake = wake_minutes(bud["resume_utc"], now)
        elif reserve_stop and st["eligible"] > 0:
            # the session itself found too little room in the day's hours: no chain, look again in an hour
            wake = 60
        elif handoff_wait:
            wake = st["wake_minutes"]
        elif ops_wait:
            wake = WAKE_RETRY
        elif nothing_now and st["eligible"] > 0:
            # produced = what session_class counts (a task done or a deliverable) or stock added; `changed` alone is not:
            # sessions that found nothing report changed 1
            produced_ = a.done > 0 or stock_grew or bool(c["lock"].get("deliverables") if c["lock"].get("holder") == run else None)
            wake = NEXT_CHECK_MIN if produced_ else idle_wake(d, st, now)
        elif st["eligible"] > 0:
            # work is eligible and this session moved nothing: a fault, not a lack of work. Retry at the next check
            # but one; v5.0: the wait no longer doubles while sessions move nothing (owner, 17 Dec 2026).
            retry = pl.get("retry_minutes")
            retry = retry if isinstance(retry, int) and not isinstance(retry, bool) and retry >= 15 else RETRY_DEFAULT
            wake = retry
        else:
            wake = st["wake_minutes"]
        ops_why = None
        if nxt == "no" and mops is not None and not another_fits:
            # nothing more fits today: the next session is the one that opens the next budget day
            to_day_end = max(WAKE_MIN, min(WAKE_MAX, math.ceil((day_end - now).total_seconds() / 60) + 1))
            wake = to_day_end if pkw.get("enabled") else max(int(wake or 0), to_day_end)
            ops_why = ("Make's operations for this day are used (about %d of %d, counting this report); the next session "
                       "opens the next day at %s UTC" % (ops_today + 2, mops, fmt(day_end)))
        elif nxt == "no" and mops is not None and not one_after_next:
            # exactly one more session fits today. It is the day's last, so it waits for the next monitoring
            # pass and does the waiting work then (never later than the next package window): otherwise an
            # early sweep or a retry would use it up and the site would go a whole day without a check.
            mon_t = parse_ts((c.get("monitor") or {}).get("last_utc"))
            mon_due = mon_t + dt.timedelta(hours=a.monitor_hours) - grace(d) if mon_t else None
            # ...unless today's package cut is still open (skipped with a reason at this close): then the
            # last session comes as soon as it is due, because the cut has a window and the second check has not.
            mon_ahead = bool(mon_due and mon_due > now) and not st["package"]["due"]
            if mon_ahead:
                wake = max(int(wake or 0), wake_minutes(fmt(mon_due), now))
            if pkw.get("enabled") and pkw.get("next_due_utc"):
                wake = min(int(wake or WAKE_DEFAULT), wake_minutes(pkw["next_due_utc"], now))
            ops_why = ("Make's operations allow one more session today (about %d of %d used); %s%s"
                       % (ops_today + 2, mops,
                          "it is kept for the next monitoring pass" if mon_ahead else "it starts when the next thing is due",
                          " and does the waiting work then" if st["eligible"] > 0 else ""))
        if ops_why and bud["over"] and st["eligible"] > 0:
            # never earlier than the usage reserve allows: a start before that would only spend operations
            wake = max(int(wake or 0), wake_minutes(bud["resume_utc"], now))
        if nxt == "no" and isinstance(wake, int):
            # idle floor (see IDLE_WAKE_FLOOR): never later than the package window or the monitoring pass
            hard = []
            if pkw.get("enabled") and pkw.get("next_due_utc"):
                hard.append(wake_minutes(pkw["next_due_utc"], now))
            mon_last = parse_ts((c.get("monitor") or {}).get("last_utc"))
            if mon_last:
                hard.append(wake_minutes(fmt(mon_last + dt.timedelta(hours=a.monitor_hours) - grace(d)), now))
            floor = pl.get("idle_wake_floor_minutes")
            floor = floor if isinstance(floor, int) and not isinstance(floor, bool) and floor >= 0 else IDLE_FLOOR_DEFAULT
            wake = max(wake, min([floor] + hard))
        tb_ = dict(c["lock"].get("time_s") or {}) if c["lock"].get("holder") == run else {}
        m0_ = parse_ts(c["lock"].get("mark_utc") or c["lock"].get("since_utc") or start) if c["lock"].get("holder") == run else None
        if m0_ is not None:
            tb_["close"] = int(tb_.get("close") or 0) + max(0, int((now - m0_).total_seconds()))
        sd_ = side_get() if CTX.get("sid") == run else {}
        c["sessions"].insert(0, {"run": run, "start_utc": start, "end_utc": fmt(now), "launch": a.launch,
                                 "time_by_kind": {k_: int(round(v_ / 60.0)) for k_, v_ in tb_.items()},
                                 "helper": {"calls": int(sd_.get("calls") or 0), "chars": int(sd_.get("chars") or 0),
                                            "status_calls": int(sd_.get("status_calls") or 0),
                                            "status_chars": int(sd_.get("status_chars") or 0),
                                            "status_file_calls": int(sd_.get("status_file_calls") or 0),
                                            "status_file_chars": int(sd_.get("status_file_chars") or 0),
                                            "refused": int(sd_.get("refused") or 0)},
                                 "refused_by": dict(sd_.get("refused_by") or {}) if isinstance(sd_.get("refused_by"), dict) else {},
                                 "procedure": {"core": str(sd_.get("core") or "4"),
                                               "annexes": sorted((sd_.get("annexes") or {}).keys())
                                               if isinstance(sd_.get("annexes"), dict) else [],
                                               "annex_chars": sum(int((v_ or {}).get("chars") or 0) for v_ in
                                                                  (sd_.get("annexes") or {}).values())
                                               if isinstance(sd_.get("annexes"), dict) else 0},
                                 "outcome": a.outcome, "done": a.done, "changed": a.changed, "tasks": a.tasks,
                                 "next": nxt, "wake_minutes": wake, "next_due_utc": st["next_due_utc"],
                                 "plan_due": st["plan"]["due"], "saturated": st["plan"]["saturated"],
                                 "budget_used_hours_24h": bud["used_hours_24h"], "budget_used_hours_7d": bud["used_hours_7d"],
                                 "productive_min": int(c["lock"].get("productive_min") or 0) if c["lock"].get("holder") == run else 0,
                                 "deliverables": (c["lock"].get("deliverables") or [])[:25] if c["lock"].get("holder") == run else [],
                                 "stop_reason": a.stop_reason or ("continuing" if nxt == "yes" else "not recorded"),
                                 "class": session_class(a.stop_reason, nxt, tb_,
                                                        (c["lock"].get("deliverables") or []) if c["lock"].get("holder") == run else [],
                                                        a.done, a.changed),
                                 "stop": stop_rec,
                                 **({"lean": {"first_status": bool(sd_.get("lean_first")),
                                              "first_status_chars": int(sd_.get("lean_first_chars") or 0),
                                              "parts": sorted(sd_.get("parts").keys()) if isinstance(sd_.get("parts"), dict) else [],
                                              "records_moved": list(sd_.get("lean_moved") or [])[:12],
                                              "stop_by_reference": bool(isinstance(stop_rec, dict) and stop_rec.get("by_reference")),
                                              "by_cmd": dict(sorted(((k_, v_) for k_, v_ in (sd_.get("by_cmd") or {}).items()
                                                                     if isinstance(v_, list) and len(v_) == 2),
                                                                    key=lambda kv_: -int(kv_[1][1]))[:10])
                                              if isinstance(sd_.get("by_cmd"), dict) else {}}}
                                    if lean_on(d) else {}),
                                 "considered": short(a.considered, 700), "resume_when": short(a.resume_when, 240),
                                 "sweep_due_left": [x["id"] for x in st["sweep"]["due"]],
                                 "sessions_24h": sessions_24h,
                                 "handoff": {"tasks_for_next_session": [t.get("id") for t in blocked_here],
                                             "waits_for_next_due_session": handoff_wait, "why": handoff_why,
                                             "make_ops_today_estimate": ops_today} if blocked_here else None,
                                 "make_ops": {"day_from_utc": fmt(day0), "used_estimate": ops_today + (0 if nxt == "yes" else 2),
                                              "per_day": mops, "chain_held": ops_wait, "why": ops_why} if mops is not None else None,
                                 "package": {"due_at_close": pkg_due_at_close, "recut_due_at_close": bool(st["package"].get("recut_due")),
                                             "skipped": short(pkg_skipped, 200) or None,
                                             "done_today": st["package"]["done_today"]} if st["package"]["enabled"] else None,
                                 "backlog_discovery": {"explorations": len(mine), "avenue_classes": classes,
                                                       "tasks_added": sum(int(e.get("added") or 0) for e in mine),
                                                       "concluded": fb_note},
                                 "frontier": {"explored": [e.get("key") for e in mine if e.get("avenue") == "frontier"],
                                              "open_left": st["frontier"]["open"]} if st["frontier"]["enabled"] else None,
                                 "project_discovery": {"recorded": [{"lens": e.get("lens"), "project": e.get("project")}
                                                                    for e in ((pl.get("project_discovery") or {}).get("log") or [])
                                                                    if isinstance(e, dict) and e.get("run") == run],
                                                       "lenses_due_left": st["project_discovery"]["lenses_due"],
                                                       "waiting_for": st["project_discovery"]["waiting_for"]}
                                 if st["project_discovery"]["enabled"] else None,
                                 "projects_stepped": st["projects"]["this_session"],
                                 "stock": {"ready_start": stock0, "ready_end": stock1, "target": st["stock"]["target"],
                                           "due_at_close": st["stock"]["due"]} if st["stock"]["enabled"] else None,
                                 "lab": st["project_discovery"].get("lab"),
                                 "next_work": next_work,
                                 "discovery_room": bool(st["fallback"]["room"])})
        del c["sessions"][80:]
        if lean_on(d):
            ev12_ = ev_store(d, now)        # v5.3: the record that holds for the records now on file
            if (a.stop_reason in NO_WORK_REASONS and isinstance(stop_rec, dict) and not stop_rec.get("by_reference")
                    and isinstance(stop_rec.get("open"), dict)):
                ev12_["stop"] = {"run": run, "utc": fmt(now), "day": str(chicago_date(now)), "open": stop_rec["open"],
                                 "constraint": stop_rec.get("constraint")}
        if c["lock"].get("holder") in ("", run):
            c["lock"] = {"holder": "", "utc": ""}
        c["next"] = {"written_utc": fmt(now), "eligible_now": st["eligible"], "next_due": st["next_due"]}
        d["last_run"] = {"utc": fmt(now), "event": "Make controller: " + (a.launch or "start"),
                         "picked": a.tasks or "none", "why": a.outcome}
        save(target, d)
        rep_data_ = {"run_id": run, "next": nxt, "done": str(a.done),
                     "outcome": outcome_for_make(a.outcome, a, parse_ts(start) if start else None)}
        if nxt != "yes" and wake is not None:
            rep_data_["wake_minutes"] = str(wake)
        push_note_ = ({"run": "python3 ops/tools/public_guard.py",
                       "rule": "After the commit, before the push. Exit 3: what would be pushed carries something of a "
                               "private kind. Do what the finding says, amend the commit that is not pushed yet, run it "
                               "again. Push only on exit 0."} if public_is_open() else None)
        out({"before_you_push": push_note_,
             "report_to_make": {"tool": "the Make connector's scenarios_run, once", "scenarioId": 7147057, "responsive": True,
                                "data": rep_data_,
                                "rule": "Pass data exactly as printed, every value unchanged. " + OUTCOME_RULE + " wake_minutes is the helper's "
                                        "calculation and the controller obeys it to the minute. Never replace it with your "
                                        "own estimate of when work resumes, whatever your resume condition says: on 18 Dec "
                                        "2026 a session sent 216 where the helper printed 15, and Make waited 216 minutes "
                                        "inside the working day. Leave wake_minutes out only when it is not printed here."},
             "next": nxt, "wake_minutes": wake, "done": a.done, "eligible_left": st["eligible"],
             "next_work": next_work,
             "for_next_discovery_only_never_for_make": {"next_due_utc": st["next_due_utc"], "status_wake_utc": st.get("wake_utc")},
             "project_discovery": {k: st["project_discovery"][k] for k in ("lenses_due", "waiting_for", "this_session")},
             "stock": {k: st["stock"][k] for k in ("ready", "target", "due", "short_by", "by_day", "fill_first", "resting_until")},
             "discovery_room": bool(st["fallback"]["room"]),
             "budget": bud, "sessions_24h": sessions_24h,
             "handoff_tasks_for_next_session": [t.get("id") for t in blocked_here],
             "handoff_waits_for_next_due_session": handoff_wait, "handoff_why": handoff_why,
             "make_ops_today_estimate": ops_today, "make_ops_per_day": mops, "make_ops_why": ops_why,
             "backlog_discovery": fb_note,
             "warning": None if (nxt == "yes" or a.stop_reason) else "stopping without --stop-reason, --considered and --resume-when"})

    if cmd == "bell":
        out(bell_view(d, compute(d, now, a.monitor_hours, None), now, a))

    fail("unknown command: " + cmd)


if __name__ == "__main__":
    main()
