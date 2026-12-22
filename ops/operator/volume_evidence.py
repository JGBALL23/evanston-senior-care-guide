#!/usr/bin/env python3
"""volume_evidence: what the sending evidence supports today. Read only.

The owner, 22 Dec 2026 (15:34 Chicago; owner_decisions 2026-12-22T21:34Z): "Replace the arbitrary 50-email ceiling
with evidence-based scaling. Preserve sender reputation, bounce protection, recipient relevance, opt-outs and
legitimate sending safeguards. Increase volume responsibly as the evidence supports it." And: "Keep the gradual
domain rollout and its deliverability safeguards."

Run from the root of a checkout of ops/operator-state:

  python3 ops/operator/volume_evidence.py [--ops-dir ops] [--now 2026-12-23T15:10Z]

For each sending address it prints what the operator reads before a day's first batch: how many cold emails left
from it, how many of the last 100 came back, its largest clean day, what went out and what came back today, whether
the mailbox is on hold, and the day size these numbers support. It sets nothing and stops nothing. The method is
written in ops/operator/send-pass.txt (VOLUME); it is the supervising session's method under the owner's words, and
the numbers below are not his. Whoever changes one of them says so in ops/GOVERNANCE.md, with the evidence.
"""
import datetime as dt
import json
import os
import sys

# The test for "the returned share is clean": not more than RETURNED_MAX of the last RETURNED_OF cold emails from an
# address came back. It is the test the owner's audit set for the domain address on 20 and 21 Dec 2026
# (ops/operator/sender-transition.md); the supervising session reads the Gmail address by the same test.
RETURNED_MAX, RETURNED_OF = 3, 100
# How far a day may go beyond the address's largest clean day while the evidence is clean. Google's advice to
# senders ("Top 10 Gmail sender issues", support.google.com/mail/answer/15256272): ramp up slowly, "a common daily
# increase of 25% to 100%", and reduce volume when messages bounce. 2 is the top of that range.
STEP_FACTOR = 2
# The domain address's gradual move, set by the owner's audit (20 and 21 Dec 2026) and kept on the owner's word of
# 22 Dec 2026: until SENT emails have left from it, at most N of a day's first contacts go from it.
DOMAIN_STEPS = ((50, 10), (150, 20), (300, 35))
# Google's own sending limits a day (support.google.com/mail/answer/22839 and the Workspace sending limits page):
# they stand outside the method.
GOOGLE_A_DAY = {"gmail": 500, "domain": 2000}


def chicago_date(ts):
    """The Chicago calendar date of a UTC time. Uses the system's zone data; without it, US daylight-saving rules."""
    try:
        from zoneinfo import ZoneInfo
        return ts.astimezone(ZoneInfo("America/Chicago")).date()
    except Exception:
        y = ts.year
        mar = dt.datetime(y, 3, 8, 8, tzinfo=dt.timezone.utc)
        mar += dt.timedelta(days=(6 - mar.weekday()) % 7)
        nov = dt.datetime(y, 11, 1, 7, tzinfo=dt.timezone.utc)
        nov += dt.timedelta(days=(6 - nov.weekday()) % 7)
        off = 5 if mar <= ts < nov else 6
        return (ts - dt.timedelta(hours=off)).date()


def parse_ts(s):
    try:
        s = str(s).strip().replace("Z", "+00:00")
        t = dt.datetime.fromisoformat(s)
        return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)
    except Exception:
        return None


def view(ops_dir, now):
    st = json.load(open(os.path.join(ops_dir, "state.json"), encoding="utf-8"))
    acts = [a for a in st.get("actions") or [] if isinstance(a, dict)]
    returned = {a.get("tag") for a in acts if a.get("type") == "bounce" and a.get("tag")}
    hold = (st.get("outreach") or {}).get("mailbox_hold") or {}
    today = chicago_date(now)
    out = {}
    for who in ("gmail", "domain"):
        mine = [a for a in acts if a.get("type") == "email" and a.get("status") == "completed"
                and parse_ts(a.get("utc")) is not None and ((a.get("sender") == "domain") == (who == "domain"))]
        mine.sort(key=lambda a: parse_ts(a.get("utc")))
        last = mine[-RETURNED_OF:]
        back = [a.get("tag") for a in last if a.get("tag") in returned]
        days = {}
        for a in mine:
            d = chicago_date(parse_ts(a.get("utc"))).isoformat()
            n = days.setdefault(d, [0, 0])
            n[0] += 1
            n[1] += 1 if a.get("tag") in returned else 0
        clean = {d: n for d, n in days.items() if n[1] < 2 and d != today.isoformat()}
        largest = max(clean.items(), key=lambda kv: kv[1][0]) if clean else None
        on_hold = isinstance(hold.get(who), dict) and bool(hold.get(who))
        share_clean = len(back) <= RETURNED_MAX
        base = largest[1][0] if largest else 0
        if who == "domain":
            step = next((n for sent, n in DOMAIN_STEPS if len(mine) < sent), None)
            supported = step if step is not None else (base * STEP_FACTOR if share_clean else base)
            how = ("the gradual move: at most %d of a day's first contacts until %d have left from it" %
                   (step, next(sent for sent, n in DOMAIN_STEPS if len(mine) < sent))) if step is not None else \
                "the gradual move is complete: the method of the Gmail address applies"
            if step is not None and not share_clean:
                how += "; MORE THAN %d OF ITS LAST %d CAME BACK: the next step waits" % (RETURNED_MAX, RETURNED_OF)
        else:
            supported = base * STEP_FACTOR if share_clean else base
            how = ("up to %d times its largest clean day" % STEP_FACTOR) if share_clean else \
                ("more than %d of its last %d came back: at or under its largest clean day until the share is back; "
                 "look today for what the returned addresses have in common" % (RETURNED_MAX, RETURNED_OF))
        if on_hold:
            supported, how = 0, "the mailbox is on hold (a Gmail warning or limit notice): nothing leaves until the owner lifts it"
        t = days.get(today.isoformat(), [0, 0])
        out[who] = {"cold_emails_sent": len(mine), "of_the_last": len(last), "came_back": len(back),
                    "came_back_tags": back, "returned_share_clean": share_clean,
                    "largest_clean_day": ({"day": largest[0], "sent": largest[1][0]} if largest else None),
                    "today": {"sent": t[0], "came_back": t[1]}, "on_hold": on_hold,
                    "day_size_supported": min(supported, GOOGLE_A_DAY[who]), "why": how,
                    "google_limit_a_day": GOOGLE_A_DAY[who]}
    return {"now_utc": now.strftime("%Y-%m-%dT%H:%MZ"), "chicago_date": today.isoformat(), "addresses": out,
            "planning_figure": out["gmail"]["day_size_supported"] + out["domain"]["day_size_supported"],
            "read_me": "No fixed number of emails a day stands (the owner, 22 Dec 2026). A day's round is every ready "
                       "email that is due and passes its checks, in batches of three with a look for a delivery failure "
                       "after each; the second failure of a day stops cold outreach from that address for the day and a "
                       "Gmail warning stops the mailbox (send-pass.txt, STOP RULES). day_size_supported is how far a "
                       "day may go on today's evidence; planning_figure is what planner/stock/per_weekday is set to at "
                       "the day block. Neither is a number to fill."}


def main(argv):
    ops_dir, now = "ops", dt.datetime.now(dt.timezone.utc)
    if "--ops-dir" in argv:
        ops_dir = argv[argv.index("--ops-dir") + 1]
    if "--now" in argv:
        now = parse_ts(argv[argv.index("--now") + 1]) or now
    print(json.dumps(view(ops_dir, now), ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
