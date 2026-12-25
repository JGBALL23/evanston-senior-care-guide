#!/usr/bin/env python3
"""The business scorecard: nine lines from the records, for the daily report and the morning update.

The owner, 24 Dec 2026: "Maintain a concise, continuously updated business scorecard" covering qualified family
traffic, high-intent search performance, active distribution relationships, assessment completions, genuine
inquiries, tours and move-ins, prospective paying customers, revenue, expenses and profit, and progress toward
the July objective. "Integrate this into existing reporting without creating unnecessary administrative work."

It reads ops/cloud.json (scoreboard), ops/strategy/trajectory.json (the path) and the journey counts of
ops/operator/verify_funnel.py. It writes nothing and uses no network. A number that was not read is said to be
unread, never counted as zero. Money (prospects, revenue, expenses, profit, the money side of the path) is kept
in the private table only: the lines say so.

  python3 ops/operator/scorecard.py            the nine lines as text
  python3 ops/operator/scorecard.py --json     lines and numbers
"""
import json, os, re, subprocess, sys, datetime

HERE = os.path.dirname(os.path.abspath(__file__)); OPS = os.path.dirname(HERE)
LOCAL = re.compile(r"evanston|skokie|wilmette|winnetka|kenilworth|glenview|north shore")
PLACE = re.compile(r"assisted living|memory care|nursing home|senior living|dementia care|alzheimer|life care|ccrc|long term care|independent living")
MEDAL = re.compile(r"medicare")

def load(p, default):
    try:
        with open(os.path.join(OPS, p), encoding="utf-8") as fh: return json.load(fh)
    except Exception: return default

def journey():
    try:
        out = subprocess.run([sys.executable, "-I", os.path.join(HERE, "verify_funnel.py"), "--json"], capture_output=True, text=True, timeout=120).stdout
        return json.loads(out).get("journey") or {}
    except Exception: return {}

def window(daily, days, end=None):
    """Sums over the last `days` Chicago dates that have a row; a None is an unread day for that count."""
    rows = sorted([r for r in daily if r.get("date_chicago")], key=lambda r: r["date_chicago"])
    if end: rows = [r for r in rows if r["date_chicago"] <= end]
    rows = rows[-days:]
    out = {"from": rows[0]["date_chicago"] if rows else None, "to": rows[-1]["date_chicago"] if rows else None}
    for k in ("genuine_visitors", "assessment_starts", "assessment_completions", "tour_form_views", "tour_requests", "checklist_opens"):
        vals = [r.get(k) for r in rows]
        out[k] = sum(v for v in vals if isinstance(v, (int, float)))
        out[k + "_days_read"] = sum(1 for v in vals if isinstance(v, (int, float)))
    out["days"] = len(rows)
    return out

def agg(queries, test):
    q = [x for x in queries if test(x.get("query", "").lower())]
    imp = sum(x.get("impressions", 0) for x in q); clk = sum(x.get("clicks", 0) for x in q)
    pos = (sum(x.get("impressions", 0) * x.get("position", 0) for x in q) / imp) if imp else None
    return {"queries": len(q), "impressions": imp, "clicks": clk, "position": round(pos, 1) if pos else None}

def main():
    cloud = load("cloud.json", {}); sb = cloud.get("scoreboard") or {}
    traj = load("strategy/trajectory.json", {})
    j = journey()
    daily = sb.get("daily") or []
    w = window(daily, 28)
    sc = (sb.get("search_console") or [{}])[0]
    qs = (sb.get("search_console_queries") or {}); pg = (sb.get("search_console_pages") or {})
    local = agg(qs.get("queries") or [], lambda s: bool(LOCAL.search(s) and PLACE.search(s)))
    med = agg(qs.get("queries") or [], lambda s: bool(MEDAL.search(s) and "assisted living" in s))
    pages = pg.get("pages") or []
    first_ten = sum(1 for p in pages if p.get("position", 99) <= 10 and p.get("impressions", 0) >= 5)
    with_click = sum(1 for p in pages if p.get("clicks", 0) > 0)
    listings = len((sb.get("outside_links") or {}).get("listings") or []) or j.get("public_pages_that_list_us")
    fam = [x for x in (sb.get("family_inquiries") or []) if isinstance(x, dict)]
    tours_all = sum(r.get("tour_requests") or 0 for r in daily)
    inquiries_total = tours_all + len(fam)
    money = sb.get("money_note") or "kept in the private table (row BUSINESS SCORECARD, PRIVATE LINES)"
    today = datetime.datetime.now(datetime.timezone.utc)
    # the path: the current month if it has a row, otherwise the next one that has
    months = sorted((((traj.get("paths") or {}).get("A") or {}).get("months") or {}).keys())
    key = next((m for m in months if m >= today.strftime("%Y-%m")), None)
    A = (((traj.get("paths") or {}).get("A") or {}).get("months") or {}).get(key) or {}
    B = (((traj.get("paths") or {}).get("B") or {}).get("months") or {}).get(key) or {}
    actual = {"search_clicks_28d": sc.get("clicks"), "qualified_visits_28d": w["genuine_visitors"] if w["genuine_visitors_days_read"] >= 21 else None,
              "pages_of_others_that_list_us": listings, "tour_form_views_28d": w["tour_form_views"] if w["tour_form_views_days_read"] >= 21 else None,
              "inquiries_total": inquiries_total}
    def side(k):
        a, t = actual.get(k), A.get(k)
        if t is None: return None
        if a is None: return "%s unread (path %s)" % (k.replace("_", " "), t)
        return "%s %s (path %s)" % (k.replace("_", " "), a, t)
    path_bits = [x for x in (side(k) for k in ("search_clicks_28d", "qualified_visits_28d", "pages_of_others_that_list_us", "tour_form_views_28d", "inquiries_total")) if x]
    unread = lambda k: (" (%d of %d days read)" % (w[k + "_days_read"], w["days"])) if w[k + "_days_read"] < w["days"] else ""
    l7 = sc.get("last_7_days") or {}; p7 = sc.get("the_7_days_before") or {}
    week = (", %s in the last 7 days against %s the week before" % (l7.get("clicks"), p7.get("clicks"))) if l7 and p7 else ""
    lines = [
     "1. Qualified family traffic: %s search clicks in 28 days (Search Console, %s%s); %s qualified visits on the scoreboard%s." % (
         sc.get("clicks", "unread"), sc.get("period", "period unread"), week, w["genuine_visitors"], unread("genuine_visitors")),
     "2. High-intent search: families choosing a place near Evanston: %s impressions, %s clicks, position %s (%s searches on file); Medicare and assisted living: %s impressions, %s clicks, position %s; pages in the first ten places: %s, pages with a click: %s (lists read %s)." % (
         local["impressions"], local["clicks"], local["position"], local["queries"], med["impressions"], med["clicks"], med["position"], first_ten, with_click, (pg.get("read_utc") or "unread")[:10]),
     "3. Distribution relationships: %s pages of other organisations list the guide (each read on the page); %s organisations have answered an email (%s messages); visits from other sites in 28 days: %s." % (
         listings, j.get("organisations_that_answered", "unread"), j.get("answers_from_people", "unread"), j.get("visits_from_other_sites", "unread")),
     "4. Assessment: %s starts in 28 days%s; %s completions (on the scoreboard from 24 Dec 2026, %s of %s days read)." % (w["assessment_starts"], unread("assessment_starts"), w["assessment_completions"], w["assessment_completions_days_read"], w["days"]),
     "5. Genuine inquiries: %s in all (tour requests %s, family questions by email %s); the first objective is ten." % (inquiries_total, tours_all, len(fam)),
     "6. Tours and move-ins: none recorded (a tour or a move-in counts only when the owner or the community confirms it).",
     "7. Prospective paying customers: " + money + ".",
     "8. Revenue, expenses and profit: " + money + ".",
     "9. Against the path to July (%s, path A, %s): %s. %s" % (
         key or "no month on file", "what needs no new decision", "; ".join(path_bits) or "no path on file",
         ("With the owner's two decisions (path B) the month would read: inquiries %s, clicks from families choosing near Evanston %s." % (B.get("inquiries_total"), B.get("local_decision_clicks_28d"))) if B else ""),
    ]
    out = {"as_of_utc": today.strftime("%Y-%m-%dT%H:%MZ"), "lines": lines,
           "numbers": {"window": w, "search_console": {k: sc.get(k) for k in ("read_utc", "period", "clicks", "impressions", "average_position")},
                       "local_decision": local, "medicare_and_assisted_living": med, "pages_in_first_ten": first_ten, "pages_with_a_click": with_click,
                       "journey": j, "inquiries_total": inquiries_total, "path_month": key, "path_A": A, "path_B": B, "actual": actual},
           "note": "A number that was not read is said to be unread, never counted as zero. The path is an estimate for reading results, not a quota."}
    if "--json" in sys.argv: print(json.dumps(out, ensure_ascii=False, indent=1))
    else: print("\n".join(lines))

if __name__ == "__main__":
    main()
