# Improvement log

Kept by the supervising session. One entry per change: what changed, the number it should move, the value before, the day it is read, and the verdict (kept, corrected or undone). The same entries are in planner/improve/log, where `python3 ops/loopctl.py efficiency` shows the newest five.

## Baseline: the first 16-hour day (11 Dec 23:27 UTC to 12 Dec 15:09 UTC)

- 25 sessions (18 working sessions and 7 of a few minutes at the 16-hour mark), 14.8 hours.
- By the worker's 197 commits: 84% of the time ended in something built, 10% in searches that found nothing, 6% in starting and closing. The old figure, 5.9 productive hours, counted timed tasks only.
- Stock 344 minutes, guides with reviews and fixes 309, lab 74, planning and sweeps 59, package 36, monitoring 33, project steps 21, starting 35, closing 22.
- Median working session 38 minutes; 7 of 18 under 30 minutes; 16 closed for a full context.
- A status: 26,000 characters, 17,000 of them the same standing texts at every call.
- Output: 153 stock items (12 put on hold by the supervising session as padding), 42 tasks, 11 pull requests, 5 strategies opened, 7 parked. Tour requests that day: 0.

## 12 Dec 2026 (helper v4.11)

1. Complete time accounting. Number: share of session time the helper sees as work. Before: 40%. Expected: within 5 points of the commit timeline. Read 14 Dec.
2. A status prints the standing texts once per session. Number: characters per status call, sessions under 30 minutes, median session. Before: 26,000; 7 of 18; 38 minutes. Read 14 Dec.
3. Classes that gave nothing and organisations screened are remembered. Number: minutes ending in a search that found nothing. Before: 10%. Expected: under 5%. Read 15 Dec.
4. A close for a full context inside 45 minutes names what filled it. Number: causes named. Read 14 Dec.
5. Lens operations once a day, and method lines. Number: one measured improvement a day, kept or undone. Read 19 Dec.
6. Ten standing rules are shown (nine were active since 18:52 UTC and the oldest was cut off; no session ran in between); the two rules on hours are one.

## 13 Dec 2026 (helper v4.11.1)

1. Found at the 00:25 UTC check: the first session after the day's pause (12 Dec 23:57 UTC) did the monitoring pass and closed with usage-reserve after two minutes, with 100 minutes of room (55 above the margin). Two causes: the session judged the first ready task longer than the room, and the hours rule spoke of inside and outside the window without saying that the rolling 24 hours hold until the window is in force (the supervising session's wording). Changed: a close with usage-reserve is refused while budget.over is false and work is eligible; status says in one line what holds; the rule says it too. Number: usage-reserve closes while not over. Before: 1 of 1. Expected: none. Read 13 Dec.
