#!/usr/bin/env python3
"""MEASUREMENT CHECKS for the Evanston Senior Care Guide.

The owner, 26 Dec 2026: "Reconcile the reports against their underlying records. Add automated checks that detect
missing fields, contradictory totals and false zeros. Missing data must never silently become zero."

Why this file exists. On 26 Dec 2026 a report said that no organisation had brought a tagged visit. It had summed the
current monitoring window under a field name that window does not have, so it printed 0 for everyone on any day,
and a strategy was being built on that 0. This script reads the same records the reports read and says where a
figure is missing, where two records disagree, and where a 0 stands for "not read".

  python3 ops/operator/metrics_check.py            findings as text; exit 1 when one is an ERROR
  python3 ops/operator/metrics_check.py --json     the same as JSON
  python3 ops/operator/metrics_check.py --selftest the checks run against made-up faulty records

It writes nothing and uses no network. ERROR: a figure a report prints cannot be trusted as printed.
WARN: the figure stands, with the limit named. Nothing here is a rule for anyone; it reports.
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__)); OPS = os.path.dirname(HERE)
ROW_KEYS = ("genuine_visitors", "by_source", "assessment_starts", "tour_form_views", "tour_requests", "checklist_opens")
# Days on which the way visits are counted changed (ops/cloud.json, scoreboard.note).
BREAKS = (("2026-12-16", "visits from the host's totals instead of distinct visitors"),
          ("2026-12-24", "the stylesheet-load estimate"))
TAG = re.compile(r"\b((?:em|ls|sheet|card|hol|hsp|tue|uby)-[a-z0-9-]+)\b")
NOT_A_VISIT = re.compile(r"scanner|without beacons?|own check|link preview|mail-link|harness|automated", re.I)
# What a tag can prove. A tag on an email names the email: the office that received it clicks it too.
FAMILY_FACING = ("ls-", "sheet-", "card-")


def num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def landings_by_tag(daily):
    """{tag: sorted days with a landing}, from tags_active where a row carries it, else from the row's note."""
    out = {}
    for row in daily:
        day = row.get("date_chicago")
        ta = row.get("tags_active")
        if ta is not None:
            for tg in (ta.keys() if isinstance(ta, dict) else ta): out.setdefault(tg, set()).add(day)
            continue
        note = str(row.get("note") or "")
        for m in TAG.finditer(note):
            if NOT_A_VISIT.search(note[max(0, m.start() - 70):m.end() + 45]): continue
            out.setdefault(m.group(1), set()).add(day)
    return {k: sorted(v) for k, v in out.items()}


def check(cloud, journey, by_org):
    F = []
    add = lambda level, code, text: F.append({"level": level, "code": code, "text": text})
    sb = cloud.get("scoreboard") if isinstance(cloud, dict) else None
    if not isinstance(sb, dict):
        add("ERROR", "no-scoreboard", "ops/cloud.json has no scoreboard. Every figure taken from it is unread; none of them is zero.")
        return F
    daily = sorted([r for r in (sb.get("daily") or []) if isinstance(r, dict) and r.get("date_chicago")], key=lambda r: r["date_chicago"])
    # One definition of '28 days' (ACQ-1837, 26 Dec 2026), the helper's (ops/loopctl.py outcomes_view) and
    # verify_funnel.py's: the 28 Chicago days ending on today's Chicago date. A day without a row is unread, not 0.
    import datetime as _d
    try:
        from zoneinfo import ZoneInfo
        _today = _d.datetime.now(ZoneInfo("America/Chicago")).date()
    except Exception:
        _today = (_d.datetime.utcnow() - _d.timedelta(hours=6)).date()
    _cut = (_today - _d.timedelta(days=27)).isoformat()
    last = [r for r in daily if _cut <= r["date_chicago"] <= _today.isoformat()]
    if daily and not last:
        last = daily[-28:]   # records older than the window (the self-test's made-up rows): judge what is there
    if not last:
        add("ERROR", "no-daily-rows", "The scoreboard has no daily rows: traffic and conversions are unread, not zero.")
    # 1. Missing fields and unread days.
    for k in ROW_KEYS:
        absent = [r["date_chicago"] for r in last if k not in r]
        if absent:
            add("ERROR", "missing-field", "%s is absent from %d of the last %d daily rows (first on %s). Absent is not zero." % (k, len(absent), len(last), absent[0]))
        unread = [r["date_chicago"] for r in last if k in r and r[k] is None]
        if len(unread) > len(last) * 0.25:
            add("WARN", "unread-days", "%s was not read on %d of the last %d days. A sum over them is a floor, not a total." % (k, len(unread), len(last)))
    # 2. Totals that contradict each other inside a row.
    for r in last:
        gv, bs = r.get("genuine_visitors"), r.get("by_source")
        if num(gv) and isinstance(bs, dict) and sum(v for v in bs.values() if num(v)) != gv:
            add("ERROR", "row-total", "%s: by_source adds to %s and genuine_visitors says %s." % (r["date_chicago"], sum(v for v in bs.values() if num(v)), gv))
        for a, b in (("tour_requests", "tour_form_views"), ("assessment_completions", "assessment_starts")):
            if num(r.get(a)) and num(r.get(b)) and r[a] > r[b]:
                add("WARN", "funnel-order", "%s: %s (%s) is larger than %s (%s)." % (r["date_chicago"], a, r[a], b, r[b]))
    # 3. One sum over several ways of counting.
    crossed = [(d, what) for d, what in BREAKS if last and last[0]["date_chicago"] < d <= last[-1]["date_chicago"]]
    if crossed:
        parts, edges = [], [last[0]["date_chicago"]] + [d for d, _ in crossed] + ["9999"]
        for i in range(len(edges) - 1):
            seg = [r for r in last if edges[i] <= r["date_chicago"] < edges[i + 1]]
            read = [r["genuine_visitors"] for r in seg if num(r.get("genuine_visitors"))]
            parts.append("%s on %d of %d days from %s" % (sum(read), len(read), len(seg), edges[i]))
        add("WARN", "mixed-methods", "Visits in the last %d days were counted %d different ways (%s). The parts: %s. Their sum is not one series, and a daily average across them means nothing."
            % (len(last), len(crossed) + 1, "; ".join("from %s, %s" % c for c in crossed), "; ".join(parts)))
    # 4. Search: the total against the lists.
    sc = (sb.get("search_console") or [None])[0]
    if not isinstance(sc, dict) or not num(sc.get("clicks")):
        add("ERROR", "search-unread", "The Search Console total is unread. Search clicks are unread, not zero.")
    else:
        for name, obj, key in (("pages", sb.get("search_console_pages"), "pages"), ("searches", sb.get("search_console_queries"), "queries")):
            rows = obj.get(key) if isinstance(obj, dict) else None
            if not rows:
                add("ERROR", "search-list-unread", "The list of %s is unread. Any count taken from it is unread, not zero." % name); continue
            miss = sum(1 for x in rows if not num(x.get("clicks")) or not num(x.get("impressions")))
            if miss: add("ERROR", "missing-field", "%d rows of the list of %s lack clicks or impressions. A sum would count them as zero." % (miss, name))
            s = sum(x["clicks"] for x in rows if num(x.get("clicks")))
            if s > sc["clicks"]:
                add("ERROR", "search-total", "The list of %s adds to %d clicks; the total says %d." % (name, s, sc["clicks"]))
            elif name == "pages" and s < sc["clicks"]:
                add("WARN", "search-partial", "%d of %d search clicks are on a page on file; %d belong to no listed page. A share 'of all clicks' must say so." % (s, sc["clicks"], sc["clicks"] - s))
            elif name == "searches" and s < sc["clicks"]:
                add("WARN", "search-partial", "The %d searches on file account for %d of %d clicks. The rest are searches the source does not name; a count over the list says nothing about them." % (len(rows), s, sc["clicks"]))
            if not obj.get("period"):
                add("WARN", "search-period", "The list of %s carries no period, so it cannot be shown to cover the same days as the total (%s)." % (name, sc.get("period")))
    # 5. Outreach: two records of one count, and two reports under one name.
    tot = sb.get("totals") or {}
    if not journey:
        add("ERROR", "funnel-unread", "verify_funnel.py --json gave nothing. Emails, answers and placements are unread, not zero.")
    else:
        for a, b, what in (("referral_emails_sent", "emails", "emails sent"), ("org_replies", "answers_from_people", "answers from people")):
            if num(tot.get(a)) and num(journey.get(b)) and tot[a] != journey[b]:
                add("WARN", "outreach-total", "%s: the scoreboard's total says %s, the record of actions says %s." % (what, tot[a], journey[b]))
        listed = (sb.get("outside_links") or {}).get("listings")
        if isinstance(listed, list) and num(tot.get("placements_live")) and len(listed) != tot["placements_live"]:
            add("ERROR", "placements-total", "Pages that list the guide: %d are named, the total says %s." % (len(listed), tot["placements_live"]))
        if num(journey.get("organisations_that_answered")) and num(journey.get("mail_domains_that_answered")) and by_org is not None:
            add("WARN", "three-counts", "'Organisations that answered' is three numbers: %s offices, %s mail domains, %d not closed. A sentence must say which it means."
                % (journey["organisations_that_answered"], journey["mail_domains_that_answered"], len(by_org)))
        w28 = sum(r["genuine_visitors"] for r in last if num(r.get("genuine_visitors")))
        if num(journey.get("qualified_visits")) and journey["qualified_visits"] != w28:
            add("WARN", "two-reports", "'Qualified visits in 28 days': verify_funnel.py says %s, the last 28 daily rows add to %s. One name, two windows." % (journey["qualified_visits"], w28))
    # 6. False zeros by tag: the monitoring window is not the record.
    per_tag = ((cloud.get("metrics") or {}).get("per_tag") or {})
    tags = landings_by_tag(daily)
    unwatched = sorted(t for t in tags if t not in per_tag)
    if unwatched:
        add("WARN", "unwatched-tags", "%d tags with a landing in the daily rows are not among the %d tags the monitor reads (for example %s). A tag that is not read is unread, not zero."
            % (len(unwatched), len(per_tag), ", ".join(unwatched[:3])))
    if by_org is not None:
        fz = [r for r in by_org if r.get("landing_days") and not r.get("visits_on_tags")]
        if fz:
            add("WARN", "window-only", "%d organisations read 0 in the current monitoring window and have landings in the daily rows. The window is not the record; a report must read the rows." % len(fz))
    # 7. Inquiries.
    if "family_inquiries" not in sb or not isinstance(sb.get("family_inquiries"), list):
        add("ERROR", "inquiries-unread", "The list of family inquiries is absent. Inquiries are unread, not zero.")
    return F


def three_kinds(cloud, by_org):
    """Link activity, confirmed distribution and family visits, kept apart (owner, 26 Dec 2026)."""
    sb = (cloud.get("scoreboard") or {}) if isinstance(cloud, dict) else {}
    daily = [r for r in (sb.get("daily") or []) if isinstance(r, dict) and r.get("date_chicago")]
    tags = landings_by_tag(daily)
    week = lambda d: tuple(__import__("datetime").date.fromisoformat(d).isocalendar()[:2])
    fam = {t: d for t, d in tags.items() if t.startswith(FAMILY_FACING)}
    listed = (sb.get("outside_links") or {}).get("listings")
    return {
        "link_activity": {"organisations_with_a_landing": None if by_org is None else sum(1 for r in by_org if r.get("landing_days")),
                          "in_two_or_more_weeks": None if by_org is None else sum(1 for r in by_org if (r.get("weeks_with_a_landing") or 0) >= 2),
                          "note": "a landing on an email's tag; it may be the office that received the email"},
        "confirmed_distribution": {"placements_read_on_the_organisation_s_own_page": len(listed) if isinstance(listed, list) else None,
                                   "note": "a link or record of ours read on the organisation's own page or directory, or its written word that it hands a sheet out"},
        "family_visits": {"family_facing_tags_with_a_landing": len(fam), "days_with_a_landing": sum(len(d) for d in fam.values()),
                          "in_two_or_more_weeks": sum(1 for d in fam.values() if len({week(x) for x in d}) >= 2), "tags": fam,
                          "note": "a landing on the tag of a sheet, a desk card or a listed link, which only a reader of that thing can follow"},
    }


def run(script, *args):
    try:
        out = subprocess.run([sys.executable, "-I", os.path.join(HERE, script)] + list(args), capture_output=True, text=True, timeout=180).stdout
        return json.loads(out)
    except Exception:
        return None


def selftest():
    row = lambda d, **k: dict(dict(date_chicago=d, genuine_visitors=2, by_source={"search": 2}, assessment_starts=0, tour_form_views=0, tour_requests=0, checklist_opens=0), **k)
    codes = lambda F: {f["code"] for f in F}
    assert "no-scoreboard" in codes(check({}, {}, None))
    bad = {"scoreboard": {"daily": [row("2026-12-20", by_source={"search": 5}), {"date_chicago": "2026-12-21"}, row("2026-12-22", tour_requests=2),
                                    row("2026-12-25", note="1 landed on em-x1 today")],
                          "search_console": [{"clicks": 10, "period": "p"}], "search_console_pages": {"pages": [{"clicks": 12, "impressions": 1}]},
                          "totals": {"referral_emails_sent": 5, "placements_live": 3}, "outside_links": {"listings": [1]}},
           "metrics": {"per_tag": {}}}
    got = codes(check(bad, {"emails": 4, "qualified_visits": 99}, [{"org": "x", "landing_days": ["2026-12-25"], "visits_on_tags": 0}]))
    want = {"missing-field", "row-total", "funnel-order", "mixed-methods", "search-total", "search-list-unread", "outreach-total", "placements-total",
            "two-reports", "unwatched-tags", "window-only", "inquiries-unread"}
    assert want <= got, sorted(want - got)
    assert "funnel-unread" in codes(check(bad, None, None))
    k = three_kinds({"scoreboard": {"daily": [row("2026-12-07", note="1 landed sheet-a"), row("2026-12-15", note="sheet-a again; em-b landed"), row("2026-12-16", note="mail scanner fetched em-c")]}}, None)
    assert k["family_visits"]["in_two_or_more_weeks"] == 1 and "em-b" not in k["family_visits"]["tags"] and k["link_activity"]["organisations_with_a_landing"] is None
    print("selftest ok: %d kinds of fault found in the made-up records" % len(want))


def main():
    if "--selftest" in sys.argv: return selftest()
    try:
        with open(os.path.join(OPS, "cloud.json"), encoding="utf-8") as fh: cloud = json.load(fh)
    except Exception:
        cloud = None
    journey = (run("verify_funnel.py", "--json") or {}).get("journey")
    by_org = run("verify_funnel.py", "--by-organisation", "--json")
    F = check(cloud if isinstance(cloud, dict) else {}, journey, by_org)
    kinds = three_kinds(cloud if isinstance(cloud, dict) else {}, by_org)
    if "--json" in sys.argv:
        print(json.dumps({"findings": F, "three_kinds": kinds}, indent=1, ensure_ascii=False))
    else:
        e = sum(1 for f in F if f["level"] == "ERROR")
        print("MEASUREMENT CHECKS: %d errors, %d warnings." % (e, len(F) - e))
        for f in sorted(F, key=lambda f: f["level"]): print("%-5s %-18s %s" % (f["level"], f["code"], f["text"]))
        print("THREE KINDS, kept apart: link activity %s organisations (%s in two or more weeks); confirmed distribution %s placements; family visits on %s family-facing tags (%s in two or more weeks)."
              % (kinds["link_activity"]["organisations_with_a_landing"], kinds["link_activity"]["in_two_or_more_weeks"],
                 kinds["confirmed_distribution"]["placements_read_on_the_organisation_s_own_page"],
                 kinds["family_visits"]["family_facing_tags_with_a_landing"], kinds["family_visits"]["in_two_or_more_weeks"]))
    sys.exit(1 if any(f["level"] == "ERROR" for f in F) else 0)


if __name__ == "__main__":
    main()
