#!/usr/bin/env python3
"""What the hour after a session that produced nothing saves, and what it delays (31 Dec 2026). Reads only.

Per Chicago day, 6 AM to 10 PM: sessions, those that produced nothing (no task, no deliverable), their minutes and what
they read from the helper; and for tasks queued from outside a session, how long they waited for a session to start.
Only the last 80 sessions are on file (about three days). 'late' = work that was already queued when an hour's wait
began or came during it and waited more than 30 minutes, the wait before the change."""
import datetime as dt
import json
import os
import statistics as st
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CHI, UTC = ZoneInfo("America/Chicago"), dt.timezone.utc
BASE = {"days": "28 to 30 Dec 2026", "sessions": 24, "nothing": 11, "helper_chars_nothing": 1165000}


def ts(x):
    try:
        return dt.datetime.strptime(str(x)[:16], "%Y-%m-%dT%H:%M").replace(tzinfo=UTC)
    except ValueError:
        return None


def main():
    d = json.load(open(os.path.join(HERE, "ops/esc-tour-loop.json"), encoding="utf-8"))
    rows = sorted([(ts(s.get("start_utc")), ts(s.get("end_utc")), s) for s in d["controller"]["sessions"]
                   if ts(s.get("start_utc")) and ts(s.get("end_utc"))], key=lambda r: r[0])
    inwin = lambda t: 6 <= t.astimezone(CHI).hour < 22
    days = {}
    for a, b, s in rows:
        if inwin(a):
            n = s.get("done")
            n = len(n) if isinstance(n, list) else (n or 0)
            days.setdefault(a.astimezone(CHI).date(), []).append((a, b, s, not n and not s.get("deliverables")))
    waits = {}
    for t in (d.get("queue") or []) + (d.get("completed") or [])[-150:]:
        f = ts(t.get("found_utc"))
        if not f or not inwin(f) or f < rows[0][0] or t.get("not_before_utc") or any(a <= f <= b for a, b, _ in rows):
            continue
        nx = next((a for a, _, _ in rows if a >= f), None)
        if nx:
            waits.setdefault(f.astimezone(CHI).date(), []).append((round((nx - f).total_seconds() / 60), str(t.get("id"))))
    last = ""
    for day, q in sorted(days.items()):
        z = [x for x in q if x[3]]
        ch = sum((x[2].get("helper") or {}).get("chars") or 0 for x in z)
        w = waits.get(day, [])
        late = [i for m, i in w if m > 30]
        last = ("%s: %d sessions, %d produced nothing (%d min, %dk characters); queued from outside: %d, waited %s min at the "
                "median, %s at most; late: %s" % (day, len(q), len(z), sum((x[1] - x[0]).total_seconds() / 60 for x in z), ch / 1000, len(w),
                                             round(st.median([m for m, _ in w])) if w else "-", max(m for m, _ in w) if w else "-",
                                             ", ".join(late) or "none"))
        print(last)
    print("baseline a day (%(days)s): %(sessions)d sessions, %(nothing)d produced nothing, %(helper_chars_nothing)d characters" % BASE)


if __name__ == "__main__":
    main()
