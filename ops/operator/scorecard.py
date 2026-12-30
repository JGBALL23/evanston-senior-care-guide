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
sys.path.insert(0, HERE)
import tagrecord   # one definition of a tag, of a landing and of '28 days' (26 Dec 2026)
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

# The request for help (/help/), from the day it is live. Six step totals, each the browser-class count of one /t/ file
# (a step, never a person), and five numbers the operator writes when a request is handled. A key that a row does not
# carry is a day not read: it is never printed as 0.
HELP_STEPS = ("help_views", "help_starts", "help_email", "help_tried", "help_saved", "help_out")
HELP_HANDLED = ("help_requests", "help_copies_in_time", "help_later_sent", "help_replies", "help_outcomes")
HELP_APART = ("help_families", "help_submissions", "help_tests", "own_checks")   # 30 Dec 2026 (ACQ-2061): kept apart, never added together
HELP_WORDS = {"help_views": "page opened", "help_starts": "first choice made", "help_email": "email field reached", "help_tried": "button pressed",
              "help_saved": "request saved", "help_out": "a link or number in the answer followed", "help_requests": "genuine requests (tests left out)",
              "help_copies_in_time": "copies sent within a working day", "help_later_sent": "later messages sent", "help_replies": "replies",
              "help_outcomes": "said they visited or chose a place"}


def help_line(w):
    """One line for the request for help. Every number carries the days it was read on; a count read on no day says so."""
    if not any(w[k + "_days_read"] for k in HELP_STEPS + HELP_HANDLED):
        return "B2. The request for help (/help/): no day read yet (not live, or the first pass after go-live has not run)."
    def part(k):
        n = w[k + "_days_read"]
        return "%s %s" % (HELP_WORDS[k], ("%s (read on %s of %s days)" % (w[k], n, w["days"])) if n else "not read")
    return ("B2. The request for help (/help/), %s days. Steps (counts of steps, not of people): %s. Handled: %s. %s" % (
        w["days"], "; ".join(part(k) for k in HELP_STEPS), "; ".join(part(k) for k in HELP_HANDLED), apart_line(w)))


def apart_line(w):
    """30 Dec 2026 (ACQ-2061): families, submissions, tests and the sessions' own checks, each apart. A count read on no
    day says so; none of them is added to another."""
    def part(k, words):
        n = w.get(k + "_days_read")
        return "%s %s" % (words, ("%s (read on %s of %s days)" % (w[k], n, w["days"])) if n else "not read")
    return "Kept apart: %s; %s; %s; %s." % (part("help_families", "families, each counted once"), part("help_submissions", "submissions (a family may send twice)"),
                                          part("help_tests", "marked tests"), part("own_checks", "the sessions' own marked checks"))


def weekly_line(daily):
    """The week's results against their levels (ops/operator/targets.json), one line. Activity is not on it. A count
    that was not read prints as not read. An empty string when the levels file or its tool is missing."""
    try:
        import importlib.util
        path = os.path.join(os.path.dirname(HERE), "tools", "weekly_targets.py")
        spec = importlib.util.spec_from_file_location("weekly_targets", path); wt = importlib.util.module_from_spec(spec); spec.loader.exec_module(wt)
        with open(os.path.join(HERE, "targets.json"), encoding="utf-8") as fh:
            targets = json.load(fh)
        return "B3. " + wt.line(targets, daily, wt.chicago_today())
    except Exception:
        return ""


def window(daily, days, end=None):
    """Sums over the `days` Chicago dates ending on `end` (default: today's Chicago date); a None is an unread day for
    that count. 26 Dec 2026 (ACQ-1837): one window for every report, the helper's (ops/loopctl.py outcomes_view),
    verify_funnel.py's and metrics_check.py's. It was the last `days` rows, which reached back past a day with no row."""
    rows = tagrecord.last_rows(daily, days, end)      # the one definition, shared with verify_funnel.py and metrics_check.py
    out = {"from": rows[0]["date_chicago"] if rows else None, "to": rows[-1]["date_chicago"] if rows else None}
    for k in ("genuine_visitors", "assessment_starts", "assessment_completions", "tour_form_views", "tour_requests", "checklist_opens",
              "evanston_page_loads", "community_site_clicks") + HELP_STEPS + HELP_HANDLED + HELP_APART:
        vals = [r.get(k) for r in rows]
        out[k] = sum(v for v in vals if isinstance(v, (int, float)))
        out[k + "_days_read"] = sum(1 for v in vals if isinstance(v, (int, float)))
    out["days"] = days   # a date with no row is a day not read (ACQ-1837)
    return out

def agg(queries, test):
    q = [x for x in queries if test(x.get("query", "").lower())]
    imp = sum(x.get("impressions", 0) for x in q); clk = sum(x.get("clicks", 0) for x in q)
    pos = (sum(x.get("impressions", 0) * x.get("position", 0) for x in q) / imp) if imp else None
    return {"queries": len(q), "impressions": imp, "clicks": clk, "position": round(pos, 1) if pos else None}

def steps_tied(sb):
    """A step on file is a person's, not necessarily a family's (audit, 26 Dec 2026: three tour-form views fell on the
    day after a round of emails to offices). scoreboard.steps_read says, through which day it was read, how many of
    the steps on file the day's own note puts on a visitor from a public group or from search. Absent: says nothing."""
    sr = sb.get("steps_read")
    if not isinstance(sr, dict) or not isinstance(sr.get("tied_to_a_family_source"), dict): return ""
    t = sr["tied_to_a_family_source"]; f = sr.get("on_file") or {}
    part = lambda k, name: "%s %s of %s" % (name, "unread" if t.get(k) is None else t[k], "unread" if f.get(k) is None else f[k])
    # Later days say it themselves where a monitoring pass wrote steps_by_source (tagrecord.py --row DAY --steps ...).
    later = [r for r in (sb.get("daily") or []) if isinstance(r, dict) and str(r.get("date_chicago", "")) > str(sr.get("through", "")) and isinstance(r.get("steps_by_source"), dict)]
    since = ""
    if later:
        known = tagrecord.registry(tagrecord.load("growth.json", {}), tagrecord.load("state.json", {}), {"scoreboard": sb})
        def tied(k):
            got = [(s, n) for r in later for s, n in (r["steps_by_source"].get(k) or {}).items() if isinstance(n, int)]
            return "%s %d of %d" % (k.replace("_", " "), sum(n for s, n in got if tagrecord.family_source(s, known)), sum(n for s, n in got))
        since = " Since then, on the %d days whose row gives each step its link: %s." % (len(later), ", ".join(tied(k) for k in ("checklist_opens", "assessment_starts", "tour_form_views")))
    return (" Whose steps (read through %s from each day's note): tied to a family's source, %s, %s, %s.%s"
            % (sr.get("through", "an unstated day"), part("checklist_opens", "checklist opens"), part("assessment_starts", "assessment starts"), part("tour_form_views", "tour-form views"),
               since or " Later days say it themselves once a pass writes each step's link (tagrecord.py --row DAY --steps)."))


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
    # 26 Dec 2026 (audit; owner: "Missing data must never silently become zero"). A figure whose source was not read
    # prints as "unread". rd() is the 28-day sum or "unread"; the inquiry counts say how much of their record was read.
    rd = lambda k: w[k] if w[k + "_days_read"] else "unread"
    fam_list = sb.get("family_inquiries")
    fam = [x for x in (fam_list or []) if isinstance(x, dict)]
    tour_vals = [r.get("tour_requests") for r in daily]
    tours_read = sum(1 for v in tour_vals if isinstance(v, (int, float)))
    tours_all = sum(v for v in tour_vals if isinstance(v, (int, float)))
    inquiries_known = bool(tours_read) and isinstance(fam_list, list)
    inquiries_total = (tours_all + len(fam)) if inquiries_known else "unread"
    methods = [d for d in ("2026-12-16", "2026-12-24") if w["from"] and w["from"] < d <= (w["to"] or "")]
    mixed = (" (counted %d different ways in this window, so not one series: see the measurement checks)" % (len(methods) + 1)) if methods else ""
    lists_read = bool(qs.get("queries"))
    # 26 Dec 2026: a list of searches that does not say how much the source held, or that covers other days than the
    # total, is the top of a longer list (the list of 23 Dec held 40 of 700 searches). Its counts are floors.
    partial = lists_read and (not isinstance(qs.get("in_source"), dict) or qs.get("period") != sc.get("period"))
    lv = lambda d, k: (("at least %s" % d[k]) if partial and k in ("impressions", "queries") else d[k]) if lists_read else "unread"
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
     "1. Qualified family traffic: %s search clicks in 28 days (Search Console, %s%s); %s qualified visits on the scoreboard%s%s." % (
         sc.get("clicks", "unread"), sc.get("period", "period unread"), week, rd("genuine_visitors"), unread("genuine_visitors"), mixed),
     "2. High-intent search: families choosing a place near Evanston: %s impressions, %s clicks, position %s (%s searches on file); Medicare and assisted living: %s impressions, %s clicks, position %s; pages in the first ten places: %s, pages with a click: %s (lists read %s)." % (
         lv(local, "impressions"), lv(local, "clicks"), lv(local, "position"), lv(local, "queries"), lv(med, "impressions"), lv(med, "clicks"), lv(med, "position"),
         first_ten if pages else "unread", with_click if pages else "unread", (pg.get("read_utc") or "unread")[:10]),
     "3. Distribution relationships: %s pages of other organisations list the guide (each read on the page); %s organisations have answered an email (%s messages); visits from other sites in 28 days: %s." % (
         listings, j.get("organisations_that_answered", "unread"), j.get("answers_from_people", "unread"), j.get("visits_from_other_sites", "unread")),
     "4. Assessment: %s starts in 28 days%s; %s completions (on the scoreboard from 24 Dec 2026, %s of %s days read)." % (rd("assessment_starts"), unread("assessment_starts"), rd("assessment_completions"), w["assessment_completions_days_read"], w["days"]),
     "5. Genuine inquiries: %s in all (tour requests %s, read on %s of %s days; family questions by email %s); the first objective is ten." % (
         inquiries_total, tours_all if tours_read else "unread", tours_read, len(tour_vals), len(fam) if isinstance(fam_list, list) else "unread"),
     "6. Tours and move-ins: none recorded (a tour or a move-in counts only when the owner or the community confirms it).",
     "7. Prospective paying customers: " + money + ".",
     "8. Revenue, expenses and profit: " + money + ".",
     "9. Against the path to July (%s, path A, %s): %s. %s" % (
         key or "no month on file", "what needs no new decision", "; ".join(path_bits) or "no path on file",
         ("With the owner's two decisions (path B) the month would read: inquiries %s, clicks from families choosing near Evanston %s." % (B.get("inquiries_total"), B.get("local_decision_clicks_28d"))) if B else ""),
    ]
    # The owner's three questions (25 Dec 2026), from the numbers above.
    lc = local["clicks"] if lists_read else None
    steps_read = bool(w["assessment_starts_days_read"] and w["tour_form_views_days_read"])
    steps = (w["assessment_starts"] + w["tour_form_views"]) if steps_read else None
    page_loads = ("%s in 28 days%s" % (w["evanston_page_loads"], unread("evanston_page_loads"))) if w["evanston_page_loads_days_read"] else "not on the scoreboard yet"
    site_clicks = ("%s in 28 days%s" % (w["community_site_clicks"], unread("community_site_clicks"))) if w["community_site_clicks_days_read"] else "not counted (the page that names communities is held)"
    if not lists_read:
        reading = "the search lists are unread, so the first question cannot be read."
    elif lc and steps is None:
        reading = "choosing families arrive (%s clicks) and the next steps were not read, so conversion cannot be read." % lc
    elif lc == 0:
        reading = ("the limit is traffic. Families choosing a place near Evanston are not reaching the site (%s impressions, no click, position %s), "
                   "so conversion cannot be judged yet: the visitors who do arrive came for a rule or a benefit." % (local["impressions"], local["position"]))
    elif steps == 0 and inquiries_total == 0 and inquiries_known:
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
    # 26 Dec 2026, later the same day. The owner: "Distinguish recurring link activity from confirmed distribution and
    # genuine family visits." So the first milestone counts only confirmed distribution whose family-facing link
    # (a sheet, a desk card, a listed link) brought visits in two or more weeks; link activity is shown beside it and
    # never counted as distribution. The measurement checks run with every scorecard.
    try:
        mc = json.loads(subprocess.run([sys.executable, "-I", os.path.join(HERE, "metrics_check.py"), "--json"], capture_output=True, text=True, timeout=300).stdout)
        k3, found, cnt = mc["three_kinds"], mc["findings"], mc["counts"]
        la, cd, fv = k3["link_activity"], k3["confirmed_distribution"], k3["family_visits"]
        u = lambda v: "unread" if v is None else v
        kinds = ("KEPT APART: link activity (a landing on an email's tag, which may be the office itself): %s organisations, %s in two or more weeks; "
                 "confirmed distribution (our link read on their own page or record): %s, and %s more organisations hold a family link that is not yet a placement; "
                 "family visits (a landing on the tag of a listed link, a sheet, a card or a family link): %s tags, %s in two or more weeks%s."
                 % (u(la["organisations_with_a_landing"]), u(la["in_two_or_more_weeks"]), u(cd["placements_read_on_the_organisation_s_own_page"]),
                    u(cd.get("family_links_held_by_organisations")), fv["family_facing_tags_with_a_landing"], fv["in_two_or_more_weeks"],
                    (("; %d more in doubt (its landings cannot be told from a machine's)" % len(fv["in_doubt"])) if fv.get("in_doubt") else "")
                    + (("; %d listed link was followed only before the listing was public (the directory building the record, or our review): not a family" % len(fv["before_it_was_public"])) if fv.get("before_it_was_public") else "")))
        active = "%s of 5" % fv["in_two_or_more_weeks"]
        errs = [f for f in found if f["level"] == "ERROR"]
        checks = "MEASUREMENT CHECKS: %d errors, %d to put right, %d standing limits (python3 ops/operator/metrics_check.py)%s" % (
            cnt["errors"], cnt["warnings"], cnt["notes"], (". DO NOT DECIDE ON: " + errs[0]["text"]) if errs else ".")
        ew = mc.get("evidence_watch") or {}
        checks += "\nEVIDENCE WATCH (owner, 26 Dec 2026: new evidence re-opens the decisions that rested on the old): %s decisions watched; %s" % (
            ew.get("watched", "unread"), ("RE-READ NOW: " + "; ".join("%s (%s)" % (w["id"], ", ".join(w["moved"])) for w in ew["moved"])) if ew.get("moved") else "none of their figures has moved.")
    except Exception:
        kinds, active, checks = "KEPT APART: unread (the measurement checks did not run).", "unread of 5", "MEASUREMENT CHECKS: DID NOT RUN. Treat every figure above as unchecked."
    milestones = ("MILESTONES (owner, 26 Dec 2026; markers, not limits): active distributors %s (confirmed distribution whose family-facing link brought visits in two or more weeks); "
                  "genuine family inquiries: %s of 10; first paying customer: not yet. %s\n%s" % (active, inquiries_total, kinds, checks))
    three = [
     "THE THREE QUESTIONS (owner, 25 Dec 2026), read every week:",
     "A. Are we attracting families actively looking for senior living? Searches of a family choosing a place near Evanston: %s impressions, %s clicks, position %s (%s searches on file)%s%s." % (
         lv(local, "impressions"), lv(local, "clicks"), lv(local, "position"), lv(local, "queries"),
         ("; all search clicks: %s in the last 7 days against %s the week before" % (l7.get("clicks"), p7.get("clicks"))) if l7 and p7 else "",
         "; sent by other organisations: %s visits from other sites in 28 days, %s pages that list the guide" % (j.get("visits_from_other_sites", "unread"), listings)),
     "B. Are those families exploring and taking a next step? Loads of /senior-living-evanston/: %s; assessment starts %s, completions %s; tour-form views %s; clicks on to a community's own site: %s; inquiries %s. Handed on by others, week by week: %s.%s" % (
         page_loads, rd("assessment_starts"), "%s (read on %s of %s days)" % (rd("assessment_completions"), w["assessment_completions_days_read"], w["days"]), rd("tour_form_views"), site_clicks, inquiries_total, handed_on, steps_tied(sb)),
     help_line(w),
     weekly_line(daily),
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
    three = [x for n, x in enumerate(three) if x or n == len(three) - 1]   # line B3 is empty where the levels file is not in the clone
    out["three_questions"] = three[:-1]
    if "--json" in sys.argv: print(json.dumps(out, ensure_ascii=False, indent=1))
    else: print("\n".join(three + lines))

if __name__ == "__main__":
    main()
