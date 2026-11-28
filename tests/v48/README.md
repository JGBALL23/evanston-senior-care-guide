# loopctl v4.8, v4.8.1 and v4.8.2: reproduction, tests and the live record of 28 Nov 2026

Everything here can be checked against the repository: the state lives on the branch `ops/operator-state`
(`ops/esc-tour-loop.json`, one commit per helper call), the helper is `ops/loopctl.py` on the same branch.

## 1. The two faults, on the actual state of 28 Nov 2026 08:39 UTC

| | commit on `ops/operator-state` |
|---|---|
| State before the close (session `cse_014eaiSatXS1q27vkUDbsXyD` still open, 08:39:37Z) | `72659f65` |
| State after the close (08:40:02Z) | `ba961bf4` |
| Helper at that time, v4.7.1 | md5 `edb2cadeb36d3519301b9f5a3f692269` |

Fault 1. The session explored three avenues and added two tasks (ACQ-213, ACQ-214). Its close still wrote
`rest_hours 12`, `exhausted_until_utc 2026-11-28T20:39Z` (`repro_real_record.txt`). Re-running the close on
`72659f65` with the session's own arguments and the helper of that time gives the same record (`repro1.txt`).
The line was `hours = base if added > 0 else min(top, base * (2 ** min(streak, 6)))` (line 1424 of v4.7.1).

Fault 2. On `ba961bf4`, `status` shows nothing eligible from 08:40Z until the 17:28Z monitor: 0 of 20
frontier questions open, PJ01 to PJ05 all waiting for a date, backlog discovery resting (`repro2.txt`).

## 2. What changed

v4.8 (`patch_v48.py`, md5 `780a7f4e0dc2b3b35ee8fc7beca7f8e5`, commit `28ad7326`, deployed 28 Nov 16:30Z)

1. Backlog discovery rests only after a conclusion that found nothing (12 hours, doubling to 96). A rest left
   by a productive conclusion is ignored.
2. Project discovery: when no project step is due and no frontier question is open, a session is assigned one
   of eight lenses (kinds of evidence, each with a cadence of 7, 14 or 28 days). It is eligible independently of
   project waits and lane cooldowns, while used time is below 75% of 6 hours a day and 28 hours a week. The
   result is a project or a documented reason why that evidence holds none.
3. Unchanged: project and task waits, measurement dates, the package and its gates, readers, duplicate checks,
   the switches `planner/enabled`, `planner/projects_enabled`, the Make record `V3.enabled`, the hourly start
   limit and the spending settings.
4. Also changed in v4.8, and missing from the report given to the owner on 28 Nov 19:33Z:
   - the limit of eight live projects in `project-add` is removed ("eight projects are live: finish, fail or
     park one before starting another"). It counted projects that only wait for a measurement date; seven
     are live now;
   - a session's own minutes count against the usage reserve from its close, not from the next session on;
   - `close` refuses a no-work stop (exit 6) while a discovery assignment is due;
   - a discovery result needs at least 300 characters;
   - backlog discovery is held to the same 75% reserve rule as project discovery.

v4.8.1 (`patch_v481.py`, md5 `b1eb8bbbff5b244850d27b8e7ae5d731`, commit `e1768046`, deployed 28 Nov 18:55Z).
Record keeping only, found in the live records below: results were cut at 1,500 characters (now 4,000);
`--result "..."` let the shell rewrite dollar signs (`$0` recorded as `/bin/bash`, `$5,930` as `,930`), so
`--result-file FILE` was added and a rewritten result is refused; the method text asks for dates and no
clock times.

v4.8.2 (`patch_v482.py`, md5 `28cfb89913de1bbc27f0d36e55b7410b`, commit `6bed9709`, deployed 28 Nov 19:03Z).
v4.8 allowed one discovery per session. The live record below did not bear that rule out: the six lenses that
held no project took one to four minutes each, and the rule cost six session starts in seventeen minutes and
all eight starts the controller allows in an hour. Since v4.8.2 a session may take the next due lens after a
result of no project. A session that finds a project still stops discovering and develops it. Nothing forces a
session on: one recorded discovery satisfies the close, as before.

## 3. Tests on that same state

```
git fetch origin ops/operator-state
sh prepare.sh .                      # snapshots of the commits above into /tmp/escg-v48
python3 run_tests.py                 # helper v4.8.2 (commit 6bed9709)
python3 run_tests.py PATH/loopctl.py # any other version
```

| helper | file | pass | fail |
|---|---|---|---|
| v4.8.2 | `results_v4_8_2.txt` | 53 | 0 |
| v4.8.1 | `results_v4_8_1.txt` | 45 | 1 (first check of section J; the rest of J is skipped) |
| v4.8 | `results_v4_8.txt` | 39 | 7 (six of section I, one of section J) |

The 36 checks of sections A to H pass on all three versions.

Test history of v4.8 before its deployment (files `early_run1_1626Z.txt`, `early_run2_1627Z.txt`):

| run | time (UTC) | pass | fail |
|---|---|---|---|
| 1 | 16:26:28 | 29 | 5 |
| 2 | 16:27:11 | 34 | 1 |
| final | 16:29:24 | 36 | 0 |

The helper was rebuilt at 16:29:16 and deployed at 16:30:31, 67 seconds after the first clean run. The
supervising session's notes put the six failures down to wrong expectations in the tests (the wake time is the
earliest due item, not the moment capacity returns; the usage figures set up for the capacity cases). No copy
of the helper as it stood at runs 1 and 2 was kept, so the files cannot show that its logic was unchanged
between them.

A. Fault 1 reproduced with the old helper, corrected with the new one (rest 0, next yes).
B. Fault 2: discovery is due; a no-work stop is refused; a discovery starts a project; a second one in the same
session is refused; a stop is refused while the project step is due; waiting for the merge is still refused.
C. The state after the close: work is eligible at once; everything else equals the old helper; PJ01 to PJ05 keep
their dates; ACQ-213 still waits until 8 Dec.
D. Bounds: eight lens sessions, then not eligible; an empty conclusion still rests 12 hours.
E. Capacity: in the last quarter of the reserve no discovery is assigned and the wake time is the moment
capacity returns; the closing session counts at once.
F. Order and switches. G. Duplicates and a failed project. H. A newer Search Console read reopens its lens.
I. v4.8.1 record keeping.
J. v4.8.2: after an empty lens the session may take the next one and is not forced to; a lens already examined
is refused; once a project is found a further discovery is refused and the session cannot stop before the
project has its first step; three discoveries appear in one session record and the chain goes on.

## 4. Live record, 28 Nov 2026 (UTC)

Make started session 1 at its own 17:41 check, because the wake time written at 08:39Z (17:28Z) had come due.
Nothing was started by hand. Sessions 2 to 10 were each started by Make's controller when the session before
reported `next yes`.

| # | session | from, to | started by | result |
|---|---|---|---|---|
| 1 | `cse_014eaiSciSmPDNJW5sH6Zuua` | 17:42, 17:58 | timer | lens objectives: project PJ06, pull request #97 |
| 2 | `cse_014eaiSepzj1UCJVbtZmLbox` | 17:58, 18:03 | completion of 1 | lens intermediaries: project PJ07 |
| 3 | `cse_014eaiSbLGzqqhWfy7gHtQH7` | 18:03, 18:04 | completion of 2 | lens search-demand: no project |
| 4 | `cse_014eaiSeHRfvS7seeirHN4eT` | 18:05, 18:07 | completion of 3 | lens local-intent: no project |
| 5 | `cse_014eaiScuivKeRhjfyzjYVBX` | 18:08, 18:09 | completion of 4 | lens visitors: no project |
| 6 | `cse_014eaiSbq7aqFJ2cxiVJ6Ley` | 18:10, 18:13 | completion of 5 | lens calendar: no project; task ACQ-221 |
| 7 | `cse_014eaiScQoNnzT7YjNGcmn7R` | 18:14, 18:16 | completion of 6 | lens assets: no project |
| 8 | `cse_014eaiSbz1sUgspSr42yV17R` | 18:16, 18:20 | completion of 7 | lens benchmarks: no project |
| 9 | `cse_014eaiScbwrV3He7oNLsZu4e` | 18:20, 18:44 | completion of 8 | backlog discovery, 3 avenues, 2 tasks, no rest: a new guide built, read, corrected, verified and added to batch #90 (ACQ-223 to ACQ-227); a post text for the operator (ACQ-222) |
| 10 | `cse_014eaiSeLrZ8RcaF3AZEJ9dZ` | 18:45, 18:49 | completion of 9 | backlog discovery, 4 avenues, 0 tasks: rest 12 hours (to 29 Nov 06:49Z), `next no`, wake in 30 minutes |

Make's own executions (organization 9701715):

- Timer 7147062: 17:26:25 idle (2 operations); 17:41:26 start, 4 operations
  (`cad7608428e94e14a9e7bd01c1eefe3e`); 17:56:26, 18:11:26, 18:26:26, 18:41:24 idle (2 each, a session held the lock).
- Controller 7147057, start of the next session, 3 operations each, all SUCCESS: 17:58:13
  `8f2f6d76943b4054bc82b86419a7588f`, 18:03:18 `18e27b27236c47dcae1b8e83d516cc30`, 18:05:08
  `db48b3fefb654c629fb23956ea1339c6`, 18:07:38 `e5b02518afbe47e0b8779cb539853792`, 18:09:32
  `1e1e3819dab244b1b847b451c41f6146`, 18:13:41 `021f70d69bd24d3dadacfc5a1355576a`, 18:16:13
  `360b87c48689459eb734c9c80ca9ba00`, 18:20:19 `f398422816fe49fcb6727aedd127ad94`, 18:44:30
  `aacd28aa3a8d4b6984a7fc3a8b9dbd6f`.
- Controller, chain finished, 2 operations: 18:49:26 `6856abaad31f40a7bcea16118faaa6bb`. Record `V3` after it:
  `expecting_run false`, `work_pending false`, `wake_at 2026-11-28T19:19:26Z`, `fires_hour 8` of
  `max_fires_per_hour 8`, `last_error none`.

Totals: 54 productive minutes; used time 3.1 of 6 hours (24 h) and 9.6 of 28 hours (7 d) at the end; 41 Make
credits.

## 5. What the live test did not show

- v4.8.1 and v4.8.2 were deployed after the chain had stopped. They are covered by sections I and J of the
  tests only. All eight lenses were examined on 28 Nov, so the next live discovery comes when a lens reopens:
  the search lens with the next Search Console read (about 2 Dec), three lenses on 5 Dec, or any lens when a
  project fails.
- The stop by the usage reserve was not reached (3.1 hours used; discovery stops at 4.5). It is covered by
  section E of the tests only.
- The hourly start limit was reached exactly (8 of 8 in the 18:00 hour) and not exceeded. A ninth start would
  have taken the controller's "Held back" route and waited for the timer's next check in the new hour.
- A refused start, the replacement of a failed project and the reopening of the search lens by a new Search
  Console read were not exercised live (tests G and H only).
- Session 1 was started by a wake time, not by discovery being recognised from outside: Make starts sessions
  at the wake time, on a report of `next yes`, or to recover; what is eligible is decided by the helper inside
  the session and at its close.
- The helper cannot check that a source was read. Four results were sampled by the supervising session. The
  figures compared held, with one difference: the search-demand result says "24 pages" where the stored read
  has 25. Sampled: the visitor and Search Console figures against `ops/cloud.json`, the HFS Cook County list of
  supportive living sites, Medicare.gov on Medigap after leaving a Medicare Advantage plan, and two quotations
  of pull request #97 against the City of Evanston's page.
- Three discovery results carry a reading window written by the worker that runs past the end of its own
  session; the helper's timestamps are the true ones.
