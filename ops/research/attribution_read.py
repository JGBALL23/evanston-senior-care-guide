#!/usr/bin/env python3
"""attribution_read.py: who brought each tour-path step, for any window, from what is already counted.

Why (ACQ-1076, 15 Dec 2026; owner, 14 Dec 2026: "Resolve attribution limitations where
possible so we can understand which acquisition channels generate meaningful engagement
and qualified tour inquiries."). Read-only. It changes nothing the site collects: it reads
what the monitoring passes already stored in ops/cloud.json, plus, optionally, one or more
Netlify get-topk urls_with_query outputs of the /t/ beacons (the last 24 hours only: Netlify
keeps no more on this plan), and prints:
  1. qualified (genuine) visitors per day window by channel (facebook, referral, search, other);
  2. tour-path steps in the window (totals: the daily rows hold no channel per step);
  3. per ref tag, every step the monitoring pass attributed to it (metrics.per_tag: what the last monitoring pass wrote for each tag, NOT a total; a tag's history is ops/operator/tagrecord.py, corrected 26 Dec 2026);
  4. from beacon files: each step by its one-word arrival note (?s=), and which steps carry no note;
  5. placements: visitors per referring host where the store has them (scoreboard.outside_links);
  6. the unattributed share and what it is made of.
No address, agent or person is printed: counts only, safe for the public repository.

Usage: python3 -I ops/research/attribution_read.py [--cloud ops/cloud.json] [--from YYYY-MM-DD]
       [--to YYYY-MM-DD] [--days 28] [--beacons FILE ...] [--json]
A beacon FILE is the tool's JSON (data[0].attributes.items[].key/count) or
{"items": [["/t/x.txt?s=tag", n], ...]}.
"""
import argparse, datetime as dt, json, re, sys
from urllib.parse import urlparse, parse_qs

STEPS = ["checklist_opens", "assessment_starts", "tour_form_views", "tour_requests"]
# Beacons that carry the arrival note today (app.js on main, 15 Dec 2026) and those that do not.
NOTED = {"help-view", "help-started", "help-email", "help-tried", "help-saved", "help-out",   # the request for help (28 Dec 2026)
         "landed", "assessment-started", "assessment-completed", "plan-visit-submitted", "plan-visit-saved",
         "viewed-tour-questions", "westminster-website-click", "checklist-click"}


def load_beacons(path):
    raw = json.load(open(path))
    if isinstance(raw, str):
        raw = json.loads(raw)
    if isinstance(raw, dict) and "items" in raw:
        return [(k, int(n)) for k, n in raw["items"]]
    items = raw["data"][0]["attributes"]["items"]
    return [(i["key"], int(i["count"])) for i in items]


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--cloud", default="ops/cloud.json")
    a.add_argument("--from", dest="frm")
    a.add_argument("--to")
    a.add_argument("--days", type=int, default=28)
    a.add_argument("--beacons", nargs="*", default=[])
    a.add_argument("--json", action="store_true")
    o = a.parse_args()
    c = json.load(open(o.cloud))
    rows = c.get("scoreboard", {}).get("daily", [])
    to = dt.date.fromisoformat(o.to) if o.to else max(dt.date.fromisoformat(r["date_chicago"]) for r in rows)
    frm = dt.date.fromisoformat(o.frm) if o.frm else to - dt.timedelta(days=o.days - 1)
    win = [r for r in rows if frm <= dt.date.fromisoformat(r["date_chicago"]) <= to]
    out = {"window_chicago": f"{frm}..{to}", "days_in_window": (to - frm).days + 1, "days_with_rows": len(win)}
    by = {"facebook": 0, "referral": 0, "search": 0, "other": 0}
    unread_days, unread_src = [], {}
    gv = 0
    for r in win:
        if r.get("genuine_visitors") is None:
            unread_days.append(r["date_chicago"])
        else:
            gv += r["genuine_visitors"]
        for k, v in (r.get("by_source") or {}).items():
            if v is None:
                unread_src[k] = unread_src.get(k, 0) + 1
            else:
                by[k] = by.get(k, 0) + v
    steps = {s: sum((r.get(s) or 0) for r in win) for s in STEPS}
    steps_unread = {s: sum(1 for r in win if r.get(s) is None) for s in STEPS}
    out["qualified_visitors"] = gv
    out["by_channel"] = by
    out["days_not_read"] = unread_days
    out["channel_cells_not_read"] = unread_src
    out["missing_days"] = [str(frm + dt.timedelta(days=i)) for i in range((to - frm).days + 1)
                           if str(frm + dt.timedelta(days=i)) not in {r["date_chicago"] for r in win}]
    out["tour_path_steps_total"] = steps
    out["tour_path_steps_days_not_read"] = steps_unread
    out["tour_path_steps_by_channel"] = "not stored: the daily rows keep steps as totals only (see proposal)"
    pt = c.get("metrics", {}).get("per_tag", {})
    tags = {}
    for t, v in pt.items():
        nz = {k: n for k, n in v.items() if isinstance(n, (int, float)) and n}
        if nz:
            tags[t] = nz
    out["per_tag_all_time_nonzero"] = tags
    out["per_tag_tracked"] = len(pt)
    known = sum(by.values())
    out["unattributed"] = {"other": by.get("other", 0), "share_of_counted": round(by.get("other", 0) / known, 2) if known else None,
                           "made_of": "'other' = genuine visitors with no ref tag and no referrer host (typed address, "
                                      "bookmark, an app that strips the referrer, a PDF link without a tag), plus "
                                      "days or cells not read (listed above)"}
    ol = c.get("scoreboard", {}).get("outside_links")
    out["placements"] = ol if ol else "none stored"
    if o.beacons:
        ev = {}
        for f in o.beacons:
            for key, n in load_beacons(f):
                u = urlparse(key if "://" in key else "https://x" + key)
                m = re.match(r"^/t/(.+)\.txt$", u.path)
                if not m or "--" in u.netloc:
                    continue
                name = m.group(1)
                s = parse_qs(u.query).get("s", ["(no note)"])[0]
                ev.setdefault(name, {}).setdefault(s, 0)
                ev[name][s] += n
        out["beacons_by_note"] = ev
        out["beacons_without_note_by_design"] = sorted(k for k in ev if k not in NOTED and not k.startswith("result-"))
        out["note_carrying_beacons_seen_without_note"] = sorted(k for k in ev if k in NOTED and "(no note)" in ev[k])
    if o.json:
        print(json.dumps(out, indent=1, ensure_ascii=False))
        return
    for k, v in out.items():
        print(f"{k}: {json.dumps(v, ensure_ascii=False)}")


if __name__ == "__main__":
    main()
