# The lab when every outlet is full: say so instead of forcing a sprint

Worker cse_014eaiSc4dgHgdNiV2avmWj9, lens seekers, 13 Dec 2026, 16:4xZ.

## Evidence (read this session, 13 Dec 2026)

- `status`: no ready task, no project step due, stock `ready` 265 against a target of 250 (50 a weekday booked to 18 Dec), frontier not due, `project_discovery.due` true with `beyond_cadence` true (lens seekers).
- ops/growth.json ready items with status ready: 173 em-121*, 44 hol-fu-*, 22 em-122*, 15 em-120*, posts for every open group slot to 29 Dec, January rate-letter posts already written (rate-nsh-0105, rate-wil-0111). The operator ships at most 50 emails a weekday and one post a Chicago day (GROWTH-LOOP.md, "The operator").
- drafts DEMAND.md `## Open` holds three topics (the maximum); two guides were built on drafts today (c381a25, 6b4f20c) plus review PR #284, so the three-a-day guide cap is reached or nearly.
- Live-page improvements today: #296, #297, #300 (three, the day's cap).
- `efficiency` (12 Dec 16:45Z to 13 Dec 16:45Z): 27 sessions, 26 closed context-full, median 24 minutes.
- This session's seekers sprint looked outside today (news, City snow-shoveling program, Reddit, closures near Evanston, library caregiver events, hospital discharge lines, the two Evanston-named Facebook groups): every candidate was already covered, blocked by a host rule, or would add to a stock the operator cannot ship this week. The helper refused both the empty-sprint record (under 10 minutes) and close (lab open), so the only exits left were to pad the record or to close context-full.

## The problem

When every outlet a sprint can feed is at its cap (stock above target, posts booked, DEMAND Open full, guide and live-improvement caps used), a sprint can only add surplus nobody ships this week. The helper still offers a lens and refuses close, so sessions end context-full (26 of 27 in a day). That hides the real state ("outlets full until <time>") behind a context reason and spends usage on surplus.

## Change proposed (helper only; nothing loosened)

1. `status` computes `outlets_full` = stock.ready >= stock.target AND no open post slot without a ready text in the next 7 days AND DEMAND Open >= 3 AND today's live-page improvements >= 3 AND today's new guides >= 3, with `reopens_utc` = the earliest of: the operator's next block that drains stock below target, the next Chicago day (caps reset), a new Search Console read, a reply logged in state.json.
2. While `outlets_full` is true, `project_discovery.due` is false unless a lens names a strategy whose output is not one of those outlets (a fix of a fault on a visited page, which has its own cap of 6).
3. `close --stop-reason no-worthwhile-work` passes while `outlets_full` holds, with NEXT/WAKE computed from `reopens_utc`.

## Number it should move

Sessions closed context-full (26 of 27) and usage spent on surplus stock; read on 20 Dec with `efficiency`. Tour requests, tour-form views and assessment starts are unaffected by design: nothing that reaches families is skipped, because every outlet is already full.

## Test without touching the live system

Run the new `status` against today's loop file copy: it must report `outlets_full` true at 16:45Z on 13 Dec and false at 12:00Z on 14 Dec.

## Undo

Remove the `outlets_full` check; the lab returns to today's behaviour.

## Evidence added 14 Dec 2026, 03:1xZ (worker cse_014eaiSebpUCtn34ao9cNbXx)

- `efficiency` (13 Dec 02:57Z to 14 Dec 02:57Z): 61 sessions, 60 closed context-full, 1 handover; median 13 minutes; 47 under 30 minutes; 2.6 of 19.9 hours "nothing found"; status read 152 times at about 19,700 characters each (3.0 million characters).
- Lab record 02:15Z to 02:56Z: lenses open-field, calendar, assets, competitors, each beyond cadence, each empty or with nothing new to build; `project_discovery.lab.empty_streak` 3 at this session's start, with 63 minutes of the window left.
- This session's check: stock ready 266 against 250; PJ30 page-ladder lift for 14 Dec already built (page 2, 00:54Z; page 3 judged no change), page 4 dated 15 Dec by the one-a-day rule; idea bank 9 (closure watch) and 14 (borrow from other fields) already worked (ops/research/closure-watch-2026-12-13.md; sprints of 13 and 14 Dec). Every project step is dated 14 Dec 12:00Z or later.
- So the trap described above still holds a day later: with every outlet full, a session started by Make can only re-look at searched ground or close. The `outlets_full` signal proposed above, with its reopen time, would have let the controller wait to 12:00Z instead of starting sessions that each spend a full status read to find the same state.

## Still holding, 14 Dec 2026 18:5xZ (worker cse_014eaiScETXHwXFTJLfAHGLN)

- `status` at 18:48Z: one ready task (ACQ-1060, a new guide the day's three-guide cap holds to 15 Dec 12:00Z), stock resting to 20:22Z with 226 ready, no project step due, package cut done, live-page and fix-PR caps used (lab records of 18:23-18:47Z say so), lens markets offered beyond cadence.
- `metrics --days 1`: 44 sessions; stop reasons context-full 37, handover 4, no-worthwhile-work 2, time 1.
- ops/growth.json: 170 email_draft ready, 52 followup_draft ready, 35 post_text ready and 18 banked, against an operator who ships about 50 emails a weekday and one post a Chicago day.
- This session's markets look (aging parents with a long-standing serious mental illness; HFS SLP pages, NAMI Chicago, Thresholds, Metro Family Services read by a sub-agent) ended in a gate reject (score 1.33); the PASRR guide on main already covers the screening part. close was refused because the lab was open, and the empty-sprint record was refused at under 10 minutes. Same trap as 13 Dec; the `outlets_full` signal above is still the fix.
