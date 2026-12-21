#!/usr/bin/env python3
"""inbound_watch: what the operator's incoming-mail watch needs from the state files. Read only.

The owner, 21 Dec 2026, 17:19 Chicago (owner_decisions 2026-12-21T23:19Z; ops/GOVERNANCE.md):
  "Separate cold outreach from genuine inbound correspondence."
  "The two-bounce stopping rule should apply to prospecting and unsolicited follow-ups only."
  "Continue monitoring and responding promptly to legitimate incoming emails throughout the day, regardless of
   whether cold outreach has stopped."
  "Preserve existing approval requirements for sensitive correspondence, including regulatory matters."
  "Immediately escalate anything requiring my decision instead of waiting for the next scheduled session."

usage: python3 ops/operator/inbound_watch.py [--now 2026-12-21T23:30Z] [--ops DIR]

It prints one JSON object:
  cold_outreach  for each sending address ("gmail", "domain"): the delivery failures of COLD emails on today's
                 Chicago date and whether cold outreach from that address is stopped for today (two or more).
                 Cold = an action of type "email": a first contact or an unsolicited follow-up. A failed answer
                 (type "email_reply") is listed under answer_failures_today and stops nothing.
  answers        for each mailbox: "open", or "held" when ops/state.json outreach.mailbox_hold names it (a Gmail
                 warning, "message not sent" or a sending-limit notice: every send from that mailbox stops and the
                 owner is told at once; the hold is cleared on his word).
  reply_drafts   the reply drafts the worker has ready for the operator, oldest first; needs_owner is true when the
                 item says so (sensitive correspondence: sent only on the owner's OK).
  new_for_owner  lines of owner_review_needed and of strategy/constraint/held that he has not been told yet: their
                 key is not in ops/state.json operator.escalations.told (key = first 12 hex characters of the
                 sha256 of the line's first 80 characters).
It never touches the network, never runs git and never writes a file.
"""
import datetime as dt
import hashlib
import json
import os
import sys

STOP_AT = 2          # the owner's safeguard: the second delivery failure of a day's cold outreach from an address
ADDRESSES = ("gmail", "domain")


def key_of(text):
    return hashlib.sha256(str(text)[:80].encode("utf-8")).hexdigest()[:12]


def chicago_date(ts):
    """The Chicago calendar date of a UTC time. Uses the system's zone data; without it, US daylight-saving rules."""
    try:
        from zoneinfo import ZoneInfo
        return ts.astimezone(ZoneInfo("America/Chicago")).date()
    except Exception:
        y = ts.year
        mar = dt.datetime(y, 3, 8, 8, tzinfo=dt.timezone.utc)      # second Sunday of March, 02:00 CST = 08:00 UTC
        mar += dt.timedelta(days=(6 - mar.weekday()) % 7)
        nov = dt.datetime(y, 11, 1, 7, tzinfo=dt.timezone.utc)      # first Sunday of November, 02:00 CDT = 07:00 UTC
        nov += dt.timedelta(days=(6 - nov.weekday()) % 7)
        off = 5 if mar <= ts < nov else 6
        return (ts - dt.timedelta(hours=off)).date()


def parse_ts(s):
    s = str(s or "").strip()
    for fmt in ("%Y-%m-%dT%H:%MZ", "%Y-%m-%dT%H:%M:%SZ"):
        try:
            return dt.datetime.strptime(s, fmt).replace(tzinfo=dt.timezone.utc)
        except ValueError:
            pass
    return None


def load(path, default):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return default


def view(ops_dir, now):
    st = load(os.path.join(ops_dir, "state.json"), {})
    loop = load(os.path.join(ops_dir, "esc-tour-loop.json"), {})
    growth = load(os.path.join(ops_dir, "growth.json"), {})
    acts = [a for a in (st.get("actions") or []) if isinstance(a, dict)]
    by_id = {a.get("id"): a for a in acts}
    today = chicago_date(now)

    cold = {a: {"failures_today": 0, "tags": []} for a in ADDRESSES}
    answer_failures = []
    for a in acts:
        if a.get("type") != "bounce":
            continue
        ts = parse_ts(a.get("utc"))
        if ts is None or chicago_date(ts) != today:
            continue
        tag = a.get("tag")
        sent = by_id.get("E-%s" % tag) or by_id.get("A-%s" % tag) or {}
        addr = "domain" if (a.get("sender") or sent.get("sender")) == "domain" else "gmail"
        if sent.get("type") == "email_reply":
            answer_failures.append({"tag": tag, "address": addr, "utc": a.get("utc")})
            continue
        cold[addr]["failures_today"] += 1
        cold[addr]["tags"].append(tag)
    for a in ADDRESSES:
        cold[a]["cold_outreach"] = "stopped for today" if cold[a]["failures_today"] >= STOP_AT else "open"

    hold = (st.get("outreach") or {}).get("mailbox_hold") or {}
    answers = {}
    for a in ADDRESSES:
        h = hold.get(a) if isinstance(hold, dict) else None
        answers[a] = ({"state": "held", "why": h.get("why"), "since_utc": h.get("utc")}
                      if isinstance(h, dict) and h.get("why") else {"state": "open"})

    drafts = []
    for it in (growth.get("ready") or []):
        if isinstance(it, dict) and it.get("type") == "reply_draft" and it.get("status") == "ready":
            drafts.append({"tag": it.get("tag") or ("pr:%s" % it.get("pr") if it.get("pr") else None),
                           "class": it.get("class"), "created_utc": it.get("created_utc"),
                           "needs_owner": bool(it.get("needs_owner")), "asked_utc": it.get("asked_utc"),
                           "file": it.get("file")})
    drafts.sort(key=lambda d: str(d.get("created_utc") or ""))

    told = {t.get("key") for t in (((st.get("operator") or {}).get("escalations") or {}).get("told") or [])
            if isinstance(t, dict)}
    new = []
    for line in (loop.get("owner_review_needed") or []):
        if isinstance(line, str) and not line.startswith("FOR THE OPERATOR") and key_of(line) not in told:
            new.append({"from": "owner_review_needed", "key": key_of(line), "line": line[:300]})
    held = (((loop.get("strategy") or {}).get("constraint") or {}).get("held")) or []
    for h in held:
        if isinstance(h, dict) and not h.get("answered_utc") and key_of(h.get("what")) not in told:
            new.append({"from": "strategy/constraint/held", "key": key_of(h.get("what")),
                        "line": str(h.get("what"))[:300], "since": h.get("since")})

    return {"now_utc": now.strftime("%Y-%m-%dT%H:%MZ"), "chicago_date": today.isoformat(),
            "cold_outreach": cold, "answer_failures_today": answer_failures, "answers": answers,
            "reply_drafts": drafts, "new_for_owner": new,
            "rule": "the stop at the second delivery failure covers cold outreach only; answers to incoming mail go "
                    "on; sensitive correspondence is sent only on the owner's OK; what needs his decision goes to "
                    "him at the check that finds it (owner_decisions 2026-12-21T23:19Z)"}


def main(argv):
    ops_dir, now = os.path.dirname(os.path.dirname(os.path.abspath(__file__))), None
    i = 0
    while i < len(argv):
        if argv[i] == "--now" and i + 1 < len(argv):
            now = parse_ts(argv[i + 1]); i += 2
        elif argv[i] == "--ops" and i + 1 < len(argv):
            ops_dir = argv[i + 1]; i += 2
        else:
            raise SystemExit(__doc__)
    if now is None:
        now = dt.datetime.now(dt.timezone.utc).replace(second=0, microsecond=0)
    print(json.dumps(view(ops_dir, now), indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1:])
