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

The owner, 25 Dec 2026 (evening): "I want us to measure three things separately: 1. Are we attracting families
actively looking for senior living? 2. Are those families exploring communities and taking meaningful next steps?
3. Can we turn that demonstrated demand into sustainable revenue?" and "Review evidence weekly, distinguish
traffic problems from conversion problems". The three questions are printed above the nine lines, from the same
numbers, with one reading of which of the first two is the limit this week. The reading is an aid, not a verdict.

  python3 ops/operator/scorecard.py            the three questions and the nine lines as text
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
    for k in ("genuine_visitors", "assessment_starts", "assessment_completions", "tour_form_views", "tour_requests", "checklist_opens",
              "evanston_page_loads", "community_site_clicks"):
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
    # The owner's three questions (25 Dec 2026), from the numbers above.
    lc = local["clicks"] or 0
    steps = (w["assessment_starts"] or 0) + (w["tour_form_views"] or 0)
    page_loads = ("%s in 28 days%s" % (w["evanston_page_loads"], unread("evanston_page_loads"))) if w["evanston_page_loads_days_read"] else "not on the scoreboard yet"
    site_clicks = ("%s in 28 days%s" % (w["community_site_clicks"], unread("community_site_clicks"))) if w["community_site_clicks_days_read"] else "not counted (the page that names communities is held)"
    if not (qs.get("queries") or []):
        reading = "the search lists are unread, so the first question cannot be read."
    elif lc == 0:
        reading = ("the limit is traffic. Families choosing a place near Evanston are not reaching the site (%s impressions, no click, position %s), "
                   "so conversion cannot be judged yet: the visitors who do arrive came for a rule or a benefit." % (local["impressions"], local["position"]))
    elif steps == 0 and inquiries_total == 0:
        reading = "the limit is conversion. Choosing families arrive (%s clicks in the period) and none has taken a next step." % lc
    else:
        reading = "choosing families arrive (%s clicks) and some take a next step (%s assessment starts and tour-form views in 28 days); compare each with last week and look at where they stop." % (lc, steps)
    # Recurring distribution (owner, 26 Dec 2026: "Measure actual adoption, recurring distribution"). A daily row may
    # carry tags_active: the link tags with a genuine visit or a sheet fetch that day. A tag names a link, never a person.
    tag_weeks, tags_read = {}, False
    for row in daily:
        ta = row.get("tags_active")
        if ta is None: continue
        try: age = (today.date() - datetime.datetime.strptime(str(row.get("date_chicago")), "%Y-%m-%d").date()).days
        except Exception: continue
        if not (0 <= age < 28): continue
        tags_read = True
        for tag in (ta.keys() if isinstance(ta, dict) else ta):
            tag_weeks.setdefault(tag, set()).add(age // 7)
    handed_on = ("%s tags active this week, %s in two or more of the last four weeks" % (
        sum(1 for s in tag_weeks.values() if 0 in s), sum(1 for s in tag_weeks.values() if len(s) >= 2))) if tags_read else "not on the scoreboard yet"
    # Milestones (owner, 26 Dec 2026): "Prioritize getting our first five active distributors, first ten genuine family
    # inquiries and first paying customer. Treat these as milestones, not operating restrictions." Markers, never limits.
    # An organisation is counted here when its tags show landings in two or more weeks (verify_funnel.py
    # --by-organisation). That is the nearest thing the records hold to "active"; it is not yet proof of a family,
    # because a tag on an email link cannot tell the office from a family. The definition is the audit's, his to change.
    try:
        rows = json.loads(subprocess.run([sys.executable, "-I", os.path.join(HERE, "verify_funnel.py"), "--by-organisation", "--json"],
                                         capture_output=True, text=True, timeout=120).stdout)
        active = "%s of 5" % sum(1 for r in rows if (r.get("weeks_with_a_landing") or 0) >= 2)
        landed = sum(1 for r in rows if r.get("landing_days"))
    except Exception:
        active, landed = "unread of 5", "unread"
    milestones = ("MILESTONES (owner, 26 Dec 2026; markers, not limits): organisations whose links brought a visit in two or more weeks: %s "
                  "(%s have brought one or more; a visit on an email's link may be the office itself); genuine family inquiries: %s of 10; "
                  "first paying customer: not yet." % (active, landed, inquiries_total))
    three = [
     "THE THREE QUESTIONS (owner, 25 Dec 2026), read every week:",
     "A. Are we attracting families actively looking for senior living? Searches of a family choosing a place near Evanston: %s impressions, %s clicks, position %s (%s searches on file)%s%s." % (
         local["impressions"], local["clicks"], local["position"], local["queries"],
         ("; all search clicks: %s in the last 7 days against %s the week before" % (l7.get("clicks"), p7.get("clicks"))) if l7 and p7 else "",
         "; sent by other organisations: %s visits from other sites in 28 days, %s pages that list the guide" % (j.get("visits_from_other_sites", "unread"), listings)),
     "B. Are those families exploring and taking a next step? Loads of /senior-living-evanston/: %s; assessment starts %s, completions %s; tour-form views %s; clicks on to a community's own site: %s; inquiries %s. Handed on by others, week by week: %s." % (
         page_loads, w["assessment_starts"], w["assessment_completions"], w["tour_form_views"], site_clicks, inquiries_total, handed_on),
     "C. Can that demand become sustainable revenue? " + money + ".",
     "Reading (an aid, not a verdict): " + reading,
     milestones,
     "",
    ]
    out = {"as_of_utc": today.strftime("%Y-%m-%dT%H:%MZ"), "three_questions": three[:-1], "lines": lines,
           "numbers": {"window": w, "search_console": {k: sc.get(k) for k in ("read_utc", "period", "clicks", "impressions", "average_position")},
                       "local_decision": local, "medicare_and_assisted_living": med, "pages_in_first_ten": first_ten, "pages_with_a_click": with_click,
                       "journey": j, "inquiries_total": inquiries_total, "path_month": key, "path_A": A, "path_B": B, "actual": actual},
           "note": "A number that was not read is said to be unread, never counted as zero. The path is an estimate for reading results, not a quota."}
    if "--json" in sys.argv: print(json.dumps(out, ensure_ascii=False, indent=1))
    else: print("\n".join(three + lines))

if __name__ == "__main__":
    main()
