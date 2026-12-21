#!/usr/bin/env python3
"""Offline test of inbound_watch.py: python3 ops/operator/test_inbound_watch.py  (prints PASS lines; exit 1 on a failure)."""
import datetime as dt
import importlib.util
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("inbound_watch", os.path.join(HERE, "inbound_watch.py"))
iw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(iw)

NOW = dt.datetime(2026, 12, 21, 23, 30, tzinfo=dt.timezone.utc)      # Mon 21 Dec, 17:30 Chicago
fails = 0


def check(name, cond):
    global fails
    print(("PASS  " if cond else "FAIL  ") + name)
    fails += 0 if cond else 1


def run(state, loop=None, growth=None, now=NOW):
    d = tempfile.mkdtemp()
    for name, obj in (("state.json", state), ("esc-tour-loop.json", loop or {}), ("growth.json", growth or {})):
        with open(os.path.join(d, name), "w", encoding="utf-8") as fh:
            json.dump(obj, fh)
    return iw.view(d, now)


def email(tag, sender=None):
    a = {"id": "E-" + tag, "type": "email", "utc": "2026-12-21T15:58Z", "tag": tag}
    if sender:
        a["sender"] = sender
    return a


def bounce(tag, utc):
    return {"id": "B-" + tag, "type": "bounce", "utc": utc, "tag": tag}


# 1. Two cold emails from the Gmail address came back today: cold outreach from it stops, answers stay open.
v = run({"actions": [email("a1"), email("a2"), bounce("a1", "2026-12-21T16:01Z"), bounce("a2", "2026-12-21T16:02Z")]})
check("two cold failures today stop cold outreach from that address", v["cold_outreach"]["gmail"]["cold_outreach"] == "stopped for today")
check("the other address keeps its own count", v["cold_outreach"]["domain"]["cold_outreach"] == "open")
check("answers stay open on a day when cold outreach has stopped", v["answers"]["gmail"]["state"] == "open" and v["answers"]["domain"]["state"] == "open")

# 2. One failure does not stop anything.
v = run({"actions": [email("a1"), bounce("a1", "2026-12-21T16:01Z")]})
check("one failure stops nothing", v["cold_outreach"]["gmail"]["cold_outreach"] == "open")

# 3. Yesterday's failures do not stop today (the count is by Chicago date).
v = run({"actions": [email("a1"), email("a2"), bounce("a1", "2026-12-20T16:01Z"), bounce("a2", "2026-12-20T16:02Z")]})
check("yesterday's failures do not stop today", v["cold_outreach"]["gmail"]["cold_outreach"] == "open")
v = run({"actions": [email("a1"), email("a2"), bounce("a1", "2026-12-22T03:10Z"), bounce("a2", "2026-12-22T03:20Z")]},
        now=dt.datetime(2026, 12, 22, 3, 30, tzinfo=dt.timezone.utc))
check("a late evening in Chicago is still the same Chicago day", v["cold_outreach"]["gmail"]["cold_outreach"] == "stopped for today" and v["chicago_date"] == "2026-12-21")

# 4. Failures of the domain address count for the domain address.
v = run({"actions": [email("d1", "domain"), email("d2", "domain"), bounce("d1", "2026-12-21T15:40Z"), bounce("d2", "2026-12-21T15:50Z")]})
check("the domain address has its own stop", v["cold_outreach"]["domain"]["cold_outreach"] == "stopped for today" and v["cold_outreach"]["gmail"]["cold_outreach"] == "open")

# 5. A failed ANSWER is listed apart and stops nothing.
v = run({"actions": [{"id": "A-r1", "type": "email_reply", "utc": "2026-12-21T15:00Z", "tag": "r1"}, email("a1"),
                     bounce("r1", "2026-12-21T15:05Z"), bounce("a1", "2026-12-21T16:01Z")]})
check("a failed answer does not count toward the cold stop", v["cold_outreach"]["gmail"]["failures_today"] == 1 and len(v["answer_failures_today"]) == 1)

# 6. A mailbox hold (Gmail warning, 'message not sent', sending-limit notice) holds answers from that mailbox only.
v = run({"actions": [], "outreach": {"mailbox_hold": {"gmail": {"utc": "2026-12-21T16:10Z", "why": "sending-limit notice"}}}})
check("a mailbox hold holds answers from that mailbox", v["answers"]["gmail"]["state"] == "held" and v["answers"]["domain"]["state"] == "open")

# 7. Reply drafts: ready ones are listed, needs_owner is carried.
g = {"ready": [{"type": "reply_draft", "status": "ready", "tag": "x1", "class": "regulator", "created_utc": "2026-12-21T18:35Z", "needs_owner": True},
               {"type": "reply_draft", "status": "shipped", "tag": "x0", "created_utc": "2026-12-20T10:00Z"},
               {"type": "reply_draft", "status": "ready", "pr": 428, "created_utc": "2026-12-21T21:40Z"}]}
v = run({"actions": []}, growth=g)
check("ready reply drafts are listed oldest first", [d["tag"] for d in v["reply_drafts"]] == ["x1", "pr:428"])
check("a draft that needs the owner says so", v["reply_drafts"][0]["needs_owner"] is True and v["reply_drafts"][1]["needs_owner"] is False)

# 8. Lines for the owner: a line he has been told is quiet, a new one is listed once it appears.
old, new = "E. A LISTING waits for your yes.", "H. A NEWSPAPER ASKS FOR A COMMENT by Friday."
loop = {"owner_review_needed": [old, "FOR THE OPERATOR (nothing for you to do).", new],
        "strategy": {"constraint": {"held": [{"what": "Line E: a listing.", "holder": "owner", "since": "2026-12-19"},
                                             {"what": "An answered one.", "answered_utc": "2026-12-21T20:00Z"}]}}}
st = {"actions": [], "operator": {"escalations": {"told": [{"key": iw.key_of(old)}, {"key": iw.key_of("Line E: a listing.")}]}}}
v = run(st, loop=loop)
check("a new line for the owner is listed, a told one and an operator line are not", [n["key"] for n in v["new_for_owner"]] == [iw.key_of(new)])
st["operator"]["escalations"]["told"].append({"key": iw.key_of(new)})
v = run(st, loop=loop)
check("once told, the line is quiet", v["new_for_owner"] == [])

print("%d failure(s)" % fails)
sys.exit(1 if fails else 0)
