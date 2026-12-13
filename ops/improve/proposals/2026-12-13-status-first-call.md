# Status: drop what the session will not use (first and later calls)

Worker cse_014eaiSbqLyhRzJdp1xNgPcd, lens operations, 13 Dec 2026.

## Evidence (measured this session, 13 Dec 2026 05:07Z and 05:3xZ)

`python3 ops/loopctl.py efficiency` (12 Dec 05:08Z to 13 Dec 05:08Z): 26 sessions, 18 closed context-full, median 36 minutes, 9 under 30 minutes; helper output 602,149 characters, of which status 500,192 in 26 calls (19,238 per call).

This session's two status calls, measured field by field (json.dumps, indent 1):

| field | first call | second call |
|---|---|---|
| addenda | 8,465 | 1,031 |
| project_discovery | 7,271 (how ~3,700, recent 2,395) | 3,549 (recent 2,395) |
| fallback | 4,817 (recent, 14 days of avenues) | 1,106 |
| stock | 1,480 (used_up 599) | 1,480 |
| whole status | 26,439 | 11,039 |

The status-once change (12 Dec) works for addenda and the lab text (second call 11,039, near its 10,000 target). What it leaves:

1. `fallback.recent` costs 3,700 characters on the first call when `project_discovery.due` is true, although the 7 Dec addendum says a lab sprint REPLACES the three fallback avenues for that session. In that case the list is never used.
2. `project_discovery.recent` (three sprint results of ~700 characters) is repeated in full on every call. After the first call a pointer, lens and first 120 characters are enough to avoid a repeat.
3. `stock.used_up` (12 classes with a date) is repeated on every call while `stock.due` is false.

## Number it should move

Status characters per call (efficiency `context.status_chars_per_call`): from 19,238 to under 15,000 on first calls and under 8,000 on later ones; with it, sessions closed context-full (18 of 26) and the median session (36 minutes).

## Change proposed (helper only; nothing loosened)

- First call: when `project_discovery.due` is true, print `fallback.recent` as a count plus the keys of the last 14 days (one line each, no result text); `status --full` prints all.
- Later calls in the same session: `project_discovery.recent` as {utc, lens, project, first 120 characters}; `stock.used_up` as a count while `stock.due` is false.
- No check, gate, reader or disclosure changes: the repeat checks live in `explore` (exit 5) and `pool-check`, not in what status prints.

## How to test without touching the live system

Copy ops/esc-tour-loop.json to a sandbox, run status twice with the same --run on the old and the new helper, and compare `wc -c` and that every key the procedure reads (work_now, ready, package, budget, fallback.due, project_discovery.due/lens, frontier.due, next_due) is unchanged.

## How to undo

Revert the helper commit; status prints as before.
