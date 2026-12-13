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
