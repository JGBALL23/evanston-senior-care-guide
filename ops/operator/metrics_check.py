#!/usr/bin/env python3
"""MEASUREMENT CHECKS for the Evanston Senior Care Guide.

The owner, 26 Dec 2026: "Reconcile the reports against their underlying records. Add automated checks that detect
missing fields, contradictory totals and false zeros. Missing data must never silently become zero."

Why this file exists. On 26 Dec 2026 a report said that no organisation had brought a tagged visit. It had summed the
current monitoring window under a field name that window does not have, so it printed 0 for everyone on any day,
and a strategy was being built on that 0. This script reads the same records the reports read and says where a
figure is missing, where two records disagree, and where a 0 stands for "not read".

  python3 ops/operator/metrics_check.py            findings as text; exit 1 when one is an ERROR
  python3 ops/operator/metrics_check.py --json     the same as JSON, with the three kinds of visit kept apart
  python3 ops/operator/metrics_check.py --selftest the checks run against made-up faulty records
  python3 ops/operator/metrics_check.py --reread ID "what changed and what was done"
                                                   after re-reading a decision the evidence watch named (below)

It writes nothing and uses no network. Three levels:
  ERROR  a figure a report prints cannot be trusted as printed. Do not decide on it.
  WARN   something a session can put right now; the text says what.
  NOTE   a limit that stays (a method that changed, a day lost for good). The figure stands with the limit named.
Nothing here is a rule for anyone's work; it reports.
"""
import datetime as dt, glob, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__)); OPS = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import tagrecord

ROW_KEYS = ("genuine_visitors", "by_source", "assessment_starts", "tour_form_views", "tour_requests", "checklist_opens")
# Days on which the way visits are counted changed (ops/cloud.json, scoreboard.note).
BREAKS = (("2026-12-16", "visits from the host's totals instead of distinct visitors"),
          ("2026-12-24", "the stylesheet-load estimate"))
ESTIMATE_FROM = "2026-12-24"      # from here a visit is a browser-class load of the stylesheet, whoever made it
TOTALS_ONLY_FROM = "2026-12-16"   # from here no single request is read, so a machine with a browser's name is not told apart
PLACEMENTS_READ_WITHIN = 14       # days after which "the page lists us" is a memory and not a reading
START_LIMIT, PAYLOAD_WARN = 65536, 45000   # the platform's limit on a start's text; say so well before it


def num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def last_payload_chars():
    """Size of the newest Search Console payload, as ops/tools/gsc_payload_to_md.py wrote it down; None when unread."""
    files = sorted(glob.glob(os.path.join(OPS, "research", "gsc-*-make.md")))
    try:
        m = re.search(r"^Payload: (\d+) characters", open(files[-1], encoding="utf-8").read(), re.M) if files else None
    except OSError:
        m = None
    return int(m.group(1)) if m else None


def check(cloud, journey, by_org, state=None, growth=None, ledger=None, payload_chars=None, today=None):
    F = []
    add = lambda level, code, text: F.append({"level": level, "code": code, "text": text})
    sb = cloud.get("scoreboard") if isinstance(cloud, dict) else None
    if not isinstance(sb, dict):
        add("ERROR", "no-scoreboard", "ops/cloud.json has no scoreboard. Every figure taken from it is unread; none of them is zero.")
        return F
    daily = sorted([r for r in (sb.get("daily") or []) if isinstance(r, dict) and r.get("date_chicago")], key=lambda r: r["date_chicago"])
    last = tagrecord.last_rows(daily, 28)
    if not last:
        add("ERROR", "no-daily-rows", "The scoreboard has no daily rows: traffic and conversions are unread, not zero.")
    # 1. Missing fields and unread days.
    for k in ROW_KEYS:
        absent = [r["date_chicago"] for r in last if k not in r]
        if absent:
            add("ERROR", "missing-field", "%s is absent from %d of the last %d daily rows (first on %s). Absent is not zero." % (k, len(absent), len(last), absent[0]))
    unread = {k: sum(1 for r in last if k in r and r[k] is None) for k in ROW_KEYS}
    if any(unread.values()):
        add("NOTE", "unread-days", "Days not read in the last %d: %s. A sum over them is a floor, never a total, and a report says how many days it covers."
            % (len(last), ", ".join("%s %d" % (k, v) for k, v in unread.items() if v)))
    # 2. Totals that contradict each other inside a row.
    for r in last:
        # 30 Dec 2026 (ACQ-2061, private row reck8tWqMN0nMi82m, point 4): a family is counted once
        # however often it submits; help_requests is the count of families, help_submissions of saved requests without the test.
        hf, hs, hr, hv = r.get("help_families"), r.get("help_submissions"), r.get("help_requests"), r.get("help_saved")
        if num(hf) and num(hs) and hf > hs:
            add("ERROR", "help-families-over-submissions", "%s: help_families %s is more than help_submissions %s. A family is counted only when it submitted." % (r["date_chicago"], hf, hs))
        if num(hr) and num(hf) and hr != hf:
            add("ERROR", "help-requests-not-families", "%s: help_requests %s and help_families %s differ. Genuine requests are counted by family, once each." % (r["date_chicago"], hr, hf))
        if num(hv) and num(hs) and hv != hs:
            add("ERROR", "help-saved-not-submissions", "%s: help_saved %s (the test left out) and help_submissions %s differ. Every saved request is a submission." % (r["date_chicago"], hv, hs))
        gv, bs = r.get("genuine_visitors"), r.get("by_source")
        if num(gv) and isinstance(bs, dict) and sum(v for v in bs.values() if num(v)) != gv:
            add("ERROR", "row-total", "%s: by_source adds to %s and genuine_visitors says %s." % (r["date_chicago"], sum(v for v in bs.values() if num(v)), gv))
        for a, b in (("tour_requests", "tour_form_views"), ("assessment_completions", "assessment_starts")):
            if num(r.get(a)) and num(r.get(b)) and r[a] > r[b]:
                add("WARN", "funnel-order", "%s: %s (%s) is larger than %s (%s)." % (r["date_chicago"], a, r[a], b, r[b]))
    # 3. One sum over several ways of counting, and visits that may be our own.
    crossed = [(d, what) for d, what in BREAKS if last and last[0]["date_chicago"] < d <= last[-1]["date_chicago"]]
    if crossed:
        parts, edges = [], [last[0]["date_chicago"]] + [d for d, _ in crossed] + ["9999"]
        for i in range(len(edges) - 1):
            seg = [r for r in last if edges[i] <= r["date_chicago"] < edges[i + 1]]
            read = [r["genuine_visitors"] for r in seg if num(r.get("genuine_visitors"))]
            parts.append("%s on %d of %d days from %s" % (sum(read), len(read), len(seg), edges[i]))
        add("NOTE", "mixed-methods", "Visits in the last %d days were counted %d different ways (%s). The parts: %s. Their sum is not one series, and a daily average or a trend across them means nothing. Search Console's clicks are the one series counted the same way throughout."
            % (len(last), len(crossed) + 1, "; ".join("from %s, %s" % c for c in crossed), "; ".join(parts)))
    est = [r for r in last if r["date_chicago"] >= ESTIMATE_FROM and num(r.get("genuine_visitors"))]
    unmarked = [r for r in est if "own_checks" not in r]
    lost = [r for r in est if "own_checks" in r and not num(r.get("own_checks"))]
    if unmarked:
        add("WARN", "own-checks", "%d daily rows since %s count every browser-class load of the stylesheet as a visit and say nothing of our own checks, so our live checks and the owner's visits are in the %d visits they hold. "
            "A check a session opens in a browser carries ?ref=test-do-not-count (the site then marks its beacons s=test-do-not-count); the monitoring pass writes the day's marked loads with: python3 -I ops/operator/tagrecord.py --row DAY --own-checks N."
            % (len(unmarked), ESTIMATE_FROM, sum(r["genuine_visitors"] for r in unmarked)))
    if lost:
        add("NOTE", "own-checks-lost", "On %d days since %s our own checks could not be told from visitors (%s): the %d visits of those days include them."
            % (len(lost), ESTIMATE_FROM, ", ".join(r["date_chicago"] for r in lost), sum(r["genuine_visitors"] for r in lost)))
    steps = [(r["date_chicago"], k, r[k]) for r in last if r["date_chicago"] >= TOTALS_ONLY_FROM for k in ("assessment_starts", "tour_form_views") if num(r.get(k)) and r[k] > 0 and not r.get(k + "_checked")]
    if steps:
        add("NOTE", "steps-unconfirmed", "Tour-path steps counted since %s (%s) come from totals, which cannot tell a family from a machine with a browser's name; on 15 Dec such a machine fired the same beacons and was left out by hand. Count them as 'up to'."
            % (TOTALS_ONLY_FROM, ", ".join("%s %s %s" % s for s in steps)))
    # 4. Search: the total against the lists of the same period.
    scs = [x for x in (sb.get("search_console") or []) if isinstance(x, dict)]
    sc = scs[0] if scs else None
    if not sc or not num(sc.get("clicks")):
        add("ERROR", "search-unread", "The Search Console total is unread. Search clicks are unread, not zero.")
    else:
        for name, obj, key in (("pages", sb.get("search_console_pages"), "pages"), ("searches", sb.get("search_console_queries"), "queries")):
            rows = obj.get(key) if isinstance(obj, dict) else None
            if not rows:
                add("ERROR", "search-list-unread", "The list of %s is unread. Any count taken from it is unread, not zero." % name); continue
            miss = sum(1 for x in rows if not num(x.get("clicks")) or not num(x.get("impressions")))
            if miss: add("ERROR", "missing-field", "%d rows of the list of %s lack clicks or impressions. A sum would count them as zero." % (miss, name))
            s = sum(x["clicks"] for x in rows if num(x.get("clicks")))
            if not obj.get("period"):
                add("WARN", "search-period", "The list of %s carries no period, so it cannot be shown to cover the same days as the total (%s). Store the period with the list." % (name, sc.get("period")))
            elif obj["period"] != sc.get("period"):
                add("WARN", "search-period", "The list of %s covers %s and the total covers %s. A share of the total taken from this list compares different days; read both in one sitting."
                    % (name, obj["period"], sc.get("period")))
            elif name == "pages":
                if s != sc["clicks"]:
                    add("ERROR" if s > sc["clicks"] else "WARN", "search-total", "Same period, and the list of pages adds to %d clicks where the total says %d." % (s, sc["clicks"]))
            else:
                src = obj.get("in_source") if isinstance(obj.get("in_source"), dict) else None
                if s > sc["clicks"]:
                    add("ERROR", "search-total", "Same period, and the list of searches adds to %d clicks where the total says %d." % (s, sc["clicks"]))
                if src and num(src.get("queries")) and num(src.get("impressions")) and num(sc.get("impressions")):
                    add("NOTE", "search-named-share", "Search Console names the search for %d of %d clicks and %d of %d showings (%d searches); the rest it keeps back as too rare. A count over named searches is a floor."
                        % (src.get("clicks") or 0, sc["clicks"], src["impressions"], sc["impressions"], src["queries"]))
                elif not src:
                    add("WARN", "search-list-partial", "The list of searches holds %d rows and does not say how many the source held. A count taken from it (searches of a family choosing a place) may be the top of a longer list; store in_source with it."
                        % len(rows))
    # 5. Outreach: the counters against the record of actions.
    tot = sb.get("totals") or {}
    acts = [a for a in ((state or {}).get("actions") or []) if isinstance(a, dict)]
    if state is not None and not acts:
        add("ERROR", "actions-unread", "ops/state.json holds no actions. Emails and answers are unread, not zero.")
    if acts:
        sent = [a for a in acts if a.get("type") == "email" and a.get("status") == "completed" and a.get("utc")]
        notime = [a.get("id") for a in acts if a.get("type") == "email" and a.get("status") == "completed" and not a.get("utc")]
        if notime:
            add("WARN", "send-without-time", "%d email actions are marked completed and have no send time (%s). An email that went out has one: give it, or give the action the status its note describes. Until then it is in no count of emails."
                % (len(notime), ", ".join(str(x) for x in notime)))
        for where, val in (("scoreboard totals.referral_emails_sent", tot.get("referral_emails_sent")), ("state.json outreach.sent_total", ((state or {}).get("outreach") or {}).get("sent_total"))):
            if num(val) and val != len(sent):
                add("WARN", "outreach-total", "Emails sent: %s says %s; the record holds %d completed emails with a send time." % (where, val, len(sent)))
        msgs = [a for a in acts if a.get("type") == "reply"]
        if num(tot.get("org_replies")) and tot["org_replies"] != len(msgs):
            add("WARN", "outreach-total", "Answers from people: the scoreboard's total says %s; the record holds %d messages." % (tot["org_replies"], len(msgs)))
        if journey and by_org is not None and num(journey.get("organisations_that_answered")):
            add("NOTE", "answered-many-numbers", "'Answered' is several numbers, each true of something else: %d messages from people, on %d different emails of ours, from %s offices as the funnel report matches them, %d mail domains, %d not closed. A sentence says which it means."
                % (len(msgs), len({a.get("tag") for a in msgs}), journey["organisations_that_answered"], len({a.get("domain_sha256") for a in msgs}), len(by_org)))
    if not journey:
        add("ERROR", "funnel-unread", "verify_funnel.py --json gave nothing. Emails, answers and placements are unread, not zero.")
    else:
        listed = (sb.get("outside_links") or {}).get("listings")
        if isinstance(listed, list) and num(tot.get("placements_live")) and len(listed) != tot["placements_live"]:
            add("ERROR", "placements-total", "Pages that list the guide: %d are named, the total says %s." % (len(listed), tot["placements_live"]))
        w28 = sum(r["genuine_visitors"] for r in last if num(r.get("genuine_visitors")))
        if num(journey.get("qualified_visits")) and journey["qualified_visits"] != w28:
            add("WARN", "two-reports", "'Qualified visits in 28 days': verify_funnel.py says %s, the daily rows add to %s. One name, two windows: both must use tagrecord.last_rows." % (journey["qualified_visits"], w28))
    ol = sb.get("outside_links") or {}
    if isinstance(ol.get("listings"), list) and ol["listings"]:
        try: age = ((today or tagrecord.chicago_today()) - dt.date.fromisoformat(str(ol.get("checked_utc") or "")[:10])).days
        except ValueError: age = None
        if age is None or age > PLACEMENTS_READ_WITHIN:
            add("WARN", "placements-stale", "The %d pages that list the guide were last read %s. A placement is confirmed distribution only while the page still carries the link. Run: python3 -I ops/research/read_placements.py, and commit ops/cloud.json."
                % (len(ol["listings"]), "on %s, %d days ago" % (str(ol.get("checked_utc"))[:10], age) if age is not None else "on no date the record gives"))
    if num(payload_chars) and payload_chars >= PAYLOAD_WARN:
        add("WARN", "payload-size", "The Search Console read rides in every timer start. A start takes %d characters and the last read was %d. Past the limit every start is refused and the worker stops. Shorten the read before then, in Make scenario 7147062: raise 'Queries with 3 or more impressions' (module 23's filter) or lower the row limits of modules 22 and 29. A session without Make writes it at the top of ops/operator/NEXT.md."
            % (START_LIMIT, payload_chars))
    # 6. Tags: the record against the monitoring window, and against what was given out.
    known = tagrecord.registry(growth or {}, state or {}, cloud)
    per_tag = ((cloud.get("metrics") or {}).get("per_tag") or {})
    rows_only = tagrecord.landings(daily, known)
    tags = tagrecord.landings(daily, known, ledger)
    gone = sorted(t for t, v in per_tag.items() if t in tags and isinstance(v, dict) and not v.get("genuine_visitors"))
    absent = sorted(t for t in tags if t not in per_tag)
    if gone or absent:
        add("NOTE", "window-is-not-the-record", "metrics.per_tag is what the last monitoring pass wrote, not a total: %d tags read 0 there and %d are absent from it, and all of them have a landing on record (for example %s). A tag's history is read with ops/operator/tagrecord.py, never from per_tag."
            % (len(gone), len(absent), ", ".join((gone + absent)[:3])))
    cited = sum(1 for x in ((growth or {}).get("ready") or []) if isinstance(x, dict) and x.get("status") in ("ready", "hold", "banked")
                and any("metrics.per_tag" in str(x.get(k) or "") or "cloud.json per_tag" in str(x.get(k) or "") for k in ("measure", "test")))
    if cited:
        add("WARN", "per-tag-cited", "%d planned posts and emails name metrics.per_tag as the place their result is read. It would read 0 days later whatever they brought; point them at the tag record." % cited)
    unknown = tagrecord.unknown_tags(daily, known)
    if unknown:
        add("WARN", "unknown-tags", "%d tags in the daily notes were given out by no record (%s). Record each where it was used (ops/state.json or ops/growth.json), or its visits belong to nothing." % (len(unknown), ", ".join(unknown[:4])))
    behind = sum(1 for t, d in rows_only.items() for day in d if day not in (((ledger or {}).get("tags") or {}).get(t, {}).get("days") or {}))
    if behind:
        add("WARN", "ledger-behind", "%d landing days in the daily rows are not yet in ops/tag_ledger.json, and the scoreboard keeps %d rows of 35. Run: python3 -I ops/operator/tagrecord.py --fold, and commit the ledger."
            % (behind, len(daily)))
    recs = ((ledger or {}).get("tags")) or {}
    undated = sorted(t for t in tags if tagrecord.kind_of(t, known) in tagrecord.FAMILY_KINDS and not (recs.get(t) or {}).get("public_from") and not (recs.get(t) or {}).get("doubt"))
    if undated:
        add("WARN", "family-tag-no-date", "%d family-facing tags have a landing on record and no day from which the listing, sheet or link was public (%s). Until that day is written in ops/tag_ledger.json (public_from), a landing on it may be the organisation checking the link, and the reports count it as a family visit."
            % (len(undated), ", ".join(undated[:4])))
    if by_org is not None:
        nofam = [r for r in by_org if r.get("family_tags")]
        fam_known = [t for r in nofam for t in r["family_tags"] if t not in known]
        if fam_known:
            add("ERROR", "family-tag-unseen", "%d family links are held by organisations and are not in the tag record (%s): their landings would read as none." % (len(fam_known), ", ".join(fam_known[:3])))
    # A post's record that says two things: pending, and visible. Whether a group's slot is open, and whether the
    # visits on the post's tag were members, both hang on which is true (found 26 Dec 2026 on a post of 15 Dec).
    two = sorted(str(p.get("tag")) for p in ((state or {}).get("posts") or []) if isinstance(p, dict) and str(p.get("status") or "").lower().startswith("pending")
                 and (p.get("visible_utc") or "published at once" in str(p.get("note") or "").lower()))
    if two:
        add("WARN", "post-says-two-things", "Posts whose record in ops/state.json reads both pending and visible: %d (%s). A pending post closes its group to the next one and its visits were not members; a visible one does neither. Only a look at the group settles it: the operator's next Facebook pass corrects the status or the note."
            % (len(two), ", ".join(two[:4])))
    # 7. Inquiries.
    if "family_inquiries" not in sb or not isinstance(sb.get("family_inquiries"), list):
        add("ERROR", "inquiries-unread", "The list of family inquiries is absent. Inquiries are unread, not zero.")
    return F


def three_kinds(cloud, by_org, state=None, growth=None, ledger=None):
    """Link activity, confirmed distribution and family visits, kept apart (owner, 26 Dec 2026)."""
    sb = (cloud.get("scoreboard") or {}) if isinstance(cloud, dict) else {}
    daily = [r for r in (sb.get("daily") or []) if isinstance(r, dict) and r.get("date_chicago")]
    known = tagrecord.registry(growth or {}, state or {}, cloud)
    tags = tagrecord.landings(daily, known, ledger)
    recs = ((ledger or {}).get("tags")) or {}
    doubt = {t for t, rec in recs.items() if rec.get("doubt")}
    fam = {t: sorted(d) for t, d in tags.items() if tagrecord.kind_of(t, known) in tagrecord.FAMILY_KINDS}
    # A listing, a sheet or a family link can bring a family only from the day it is public (ops/tag_ledger.json,
    # public_from). A landing before that day is the organisation building or checking it, or our own review. Found on
    # 26 Dec 2026: the 2-1-1 record's two landings (8 and 9 Dec) came before the record went live (11 Dec) and had been
    # reported as family visits.
    early = {t: [d for d in days if d < str((recs.get(t) or {}).get("public_from") or "")] for t, days in fam.items()}
    early = {t: d for t, d in early.items() if d}
    sure = {t: [d for d in days if d not in early.get(t, [])] for t, days in fam.items() if t not in doubt}
    sure = {t: d for t, d in sure.items() if d}
    posts = {t: sorted(d) for t, d in tags.items() if tagrecord.kind_of(t, known) == "post"}
    listed = (sb.get("outside_links") or {}).get("listings")
    return {
        "link_activity": {"organisations_with_a_landing": None if by_org is None else sum(1 for r in by_org if r.get("landing_days")),
                          "in_two_or_more_weeks": None if by_org is None else sum(1 for r in by_org if (r.get("weeks_with_a_landing") or 0) >= 2),
                          "note": "a landing on the tag of an email; it may be the office that received the email"},
        "confirmed_distribution": {"placements_read_on_the_organisation_s_own_page": len(listed) if isinstance(listed, list) else None,
                                   "family_links_held_by_organisations": None if by_org is None else sum(1 for r in by_org if r.get("family_tags")),
                                   "note": "our link or record read on the organisation's own page or directory, or its written word that it hands a sheet out. A family link held is an offer made, not yet a placement"},
        "family_visits": {"family_facing_tags_with_a_landing": len(sure), "days_with_a_landing": sum(len(d) for d in sure.values()),
                          "in_two_or_more_weeks": sum(1 for d in sure.values() if tagrecord.weeks(d) >= 2), "tags": sure,
                          "in_doubt": {t: fam[t] for t in fam if t in doubt},
                          "before_it_was_public": early,
                          "note": "a landing on the tag of a listed link, a sheet, a desk card or the link an organisation passes on, which only a reader of that thing can follow"},
        "our_own_posts": {"post_tags_with_a_landing": len(posts), "note": "group members who followed a post of ours; reach we made ourselves, not distribution by someone else"},
    }


WATCH = os.path.join(OPS, "decisions_evidence.json")


def figures(cloud, funnel, kinds):
    """The figures standing decisions rest on, each read from its record. None means unread, never 0."""
    import scorecard as S                      # the scorecard's own test of a 'choosing' search, so there is one
    sb = (cloud.get("scoreboard") or {}) if isinstance(cloud, dict) else {}
    daily = [r for r in (sb.get("daily") or []) if isinstance(r, dict)]
    qs = ((sb.get("search_console_queries") or {}).get("queries")) or None
    pages = ((sb.get("search_console_pages") or {}).get("pages")) or None
    sc = ([x for x in (sb.get("search_console") or []) if isinstance(x, dict)] or [{}])[0]
    ch = [q for q in qs or [] if S.LOCAL.search(str(q.get("query", "")).lower()) and S.PLACE.search(str(q.get("query", "")).lower())]
    total = lambda rows, k: sum(r[k] for r in rows if num(r.get(k))) if any(num(r.get(k)) for r in rows) else None
    fam = sb.get("family_inquiries")
    reqs = total(daily, "tour_requests")
    ver = [v for k, v in ((funnel or {}).get("by_approach") or {}).items() if k.startswith("VERIFY") and v.get("delivered")]
    def path(u): return str(u).split("evanstonseniorcareguide.com")[-1]
    out = {
        "choosing_clicks": sum(q["clicks"] for q in ch if num(q.get("clicks"))) if qs else None,
        "choosing_showings": sum(q["impressions"] for q in ch if num(q.get("impressions"))) if qs else None,
        "search_clicks_28d": sc.get("clicks") if num(sc.get("clicks")) else None,
        "clicks_on_pages_about_evanston": (sum(p["clicks"] for p in pages if num(p.get("clicks")) and "evanston" in path(p.get("page", "")) and path(p.get("page", "")) != "/") if pages else None),
        "tour_form_views_on_file": total(daily, "tour_form_views"),
        "inquiries_total": (reqs + len(fam)) if reqs is not None and isinstance(fam, list) else None,
        "placements": (kinds.get("confirmed_distribution") or {}).get("placements_read_on_the_organisation_s_own_page"),
        "family_links_with_visits_in_two_weeks": (kinds.get("family_visits") or {}).get("in_two_or_more_weeks"),
        "family_facing_tags_with_a_landing": (kinds.get("family_visits") or {}).get("family_facing_tags_with_a_landing"),
        "post_tags_with_a_landing": (kinds.get("our_own_posts") or {}).get("post_tags_with_a_landing"),
        "verify_answers_per_100": round(100.0 * sum(v["answered"] for v in ver) / sum(v["delivered"] for v in ver), 1) if ver else None,
    }
    return out


def moved(was, now, how, by):
    if how == "above": return now > was + (by or 0)
    if how == "changes": return now != was
    if how == "reaches": return now >= by
    if how == "by_share": return abs(now - was) >= (by or 0.3) * max(abs(was), 1)
    return False


def watch(figs, doc):
    """Owner, 26 Dec 2026: "Whenever new evidence changes our understanding, automatically reconsider affected
    decisions and execute the appropriate authorized changes." Each standing decision names the figures it rests on
    and what they were. When one moves, every scorecard says so until a session has re-read the decision."""
    F, state = [], []
    for d in (doc or {}).get("decisions") or []:
        hits = []
        for r in d.get("rests_on") or []:
            now = figs.get(r.get("figure"))
            if now is None:
                hits.append("%s is unread now (it was %s)" % (r.get("figure"), r.get("was")))
            elif num(r.get("was")) and moved(r["was"], now, r.get("moves"), r.get("by")):
                hits.append("%s was %s and is %s" % (r.get("figure"), r["was"], now))
        state.append({"id": d.get("id"), "moved": hits})
        if hits:
            F.append({"level": "WARN", "code": "evidence-moved", "text": "RE-READ THE DECISION '%s' (%s): %s. Re-read it against the new figure, make the authorized changes, then: python3 ops/operator/metrics_check.py --reread %s \"what changed and what was done\"."
                      % (d.get("id"), str(d.get("decision"))[:150], "; ".join(hits), d.get("id"))})
    return F, state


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
    bad = {"scoreboard": {"daily": [row("2026-12-20", by_source={"search": 5}, genuine_visitors=None), {"date_chicago": "2026-12-21"}, row("2026-12-22", tour_requests=2),
                                    row("2026-12-25", note="1 landed on em-x1 today; ?ref=tue-zz-1225 2 loads", tour_form_views=1)],
                          "search_console": [{"clicks": 10, "impressions": 100, "period": "p"}],
                          "search_console_pages": {"period": "p", "pages": [{"clicks": 12, "impressions": 1}]},
                          "search_console_queries": {"period": "q", "queries": [{"clicks": 1, "impressions": 1}]},
                          "totals": {"referral_emails_sent": 5, "org_replies": 9, "placements_live": 3}, "outside_links": {"listings": [1]}},
           "metrics": {"per_tag": {"em-x1": {"genuine_visitors": 0}}}}
    state = {"actions": [{"type": "email", "status": "completed", "utc": "2026-12-01T10:00Z", "tag": "em-x1"}, {"id": "P-1", "type": "email", "status": "completed"},
                         {"type": "reply", "utc": "2026-12-02T10:00Z", "tag": "em-x1", "domain_sha256": "d"}], "outreach": {"sent_total": 2},
             "posts": [{"tag": "fb-a-1", "status": "pending", "visible_utc": "2026-12-15T15:26Z"}, {"tag": "fb-a-2", "status": "pending admin approval"}, {"tag": "fb-a-3", "status": "live", "visible_utc": "x"},
                       {"tag": "fb-a-4", "status": "gone (not in posted, pending or declined lists)", "visible_utc": "x"}]}
    growth = {"ready": [{"tag": "fb-a-1", "type": "post_text", "status": "ready", "measure": "visitors (cloud.json metrics.per_tag)"}]}
    got = codes(check(bad, {"emails": 1, "qualified_visits": 99, "organisations_that_answered": 1}, [{"org": "x", "landing_days": ["2026-12-25"], "family_tags": ["fd-9"]}], state, growth, {}))
    want = {"missing-field", "unread-days", "funnel-order", "mixed-methods", "own-checks", "steps-unconfirmed", "search-total", "search-period", "send-without-time",
            "outreach-total", "answered-many-numbers", "placements-total", "placements-stale", "two-reports", "window-is-not-the-record", "per-tag-cited", "unknown-tags", "ledger-behind", "post-says-two-things",
            "family-tag-unseen", "inquiries-unread"}
    assert want <= got, sorted(want - got)
    said = [f["text"] for f in check(bad, None, None, state) if f["code"] == "post-says-two-things"]; assert said and "fb-a-1" in said[0] and "fb-a-2" not in said[0] and "fb-a-3" not in said[0] and "fb-a-4" not in said[0]
    assert "row-total" in codes(check({"scoreboard": {"daily": [row("2026-12-20", by_source={"search": 5})]}}, None, None))
    assert {"funnel-unread", "actions-unread"} <= codes(check(bad, None, None, {"actions": []}))
    led = {"tags": {"sheet-a": {"kind": "sheet", "days": {"2026-11-01": None}, "doubt": "same address fetched by a machine"}, "ls-b": {"kind": "listing", "days": {"2026-11-03": 1, "2026-11-12": 1}},
                    "ls-c": {"kind": "listing", "days": {"2026-11-05": 1}, "public_from": "2026-11-08"}}}
    k = three_kinds({"scoreboard": {"daily": [row("2026-12-07", note="1 landed sheet-a"), row("2026-12-16", note="mail scanner fetched em-c; em-b landed")]}}, None, None, None, led)
    assert k["family_visits"]["tags"] == {"ls-b": ["2026-11-03", "2026-11-12"]} and k["family_visits"]["in_two_or_more_weeks"] == 1 and list(k["family_visits"]["in_doubt"]) == ["sheet-a"]
    assert k["link_activity"]["organisations_with_a_landing"] is None
    assert k["family_visits"]["before_it_was_public"] == {"ls-c": ["2026-11-05"]} and k["family_visits"]["family_facing_tags_with_a_landing"] == 1
    assert "family-tag-no-date" in codes(check({"scoreboard": {"daily": [row("2026-12-07", note="1 landed ls-b")], "family_inquiries": []}}, None, None, None, None, led))
    led["tags"]["ls-b"]["public_from"] = "2026-11-01"
    assert "family-tag-no-date" not in codes(check({"scoreboard": {"daily": [row("2026-12-07", note="1 landed ls-b")], "family_inquiries": []}}, None, None, None, None, led))
    doc = {"decisions": [{"id": "a", "decision": "x", "rests_on": [{"figure": "f", "was": 0, "moves": "above"}]}, {"id": "b", "decision": "y", "rests_on": [{"figure": "g", "was": 100, "moves": "by_share", "by": 0.3}]},
                         {"id": "c", "decision": "z", "rests_on": [{"figure": "h", "was": 2, "moves": "changes"}, {"figure": "v", "was": 6, "moves": "reaches", "by": 25}]}]}
    WF, ws = watch({"f": 0, "g": 120, "h": 2, "v": 24}, doc); assert not WF, WF
    WF, ws = watch({"f": 1, "g": 131, "h": 3, "v": 25}, doc); assert [w["id"] for w in ws if w["moved"]] == ["a", "b", "c"] and len(ws[2]["moved"]) == 2
    WF, ws = watch({"f": None, "g": 100, "h": 2, "v": 6}, doc); assert "unread" in WF[0]["text"] and len(WF) == 1
    lostrow = {"scoreboard": {"daily": [row("2026-12-24", own_checks=None), row("2026-12-25", own_checks=0), row("2026-12-26")], "family_inquiries": []}}
    cs = codes(check(lostrow, None, None)); assert {"own-checks", "own-checks-lost"} <= cs, cs
    read = {"scoreboard": {"daily": [row("2026-12-26", own_checks=0)], "family_inquiries": [], "outside_links": {"checked_utc": "2026-12-20T10:00Z", "listings": [1, 2]}}}
    day = dt.date(2026, 12, 26)
    assert "placements-stale" not in codes(check(read, None, None, today=day)) and "placements-stale" in codes(check(read, None, None, today=dt.date(2027, 1, 4)))
    assert "payload-size" in codes(check(read, None, None, payload_chars=50000, today=day)) and "payload-size" not in codes(check(read, None, None, payload_chars=18000, today=day))
    fam = lambda **k: {"scoreboard": {"daily": [row("2026-12-29", own_checks=0, **k)], "family_inquiries": []}}
    FC = {"help-families-over-submissions", "help-requests-not-families", "help-saved-not-submissions"}
    assert FC <= codes(check(fam(help_families=3, help_submissions=2, help_requests=1, help_saved=1), None, None, today=day))
    assert not FC & codes(check(fam(help_families=1, help_submissions=2, help_requests=1, help_saved=2), None, None, today=day))
    assert not FC & codes(check(fam(help_saved=2), None, None, today=day))     # a count not read is not compared
    print("selftest ok: %d kinds of fault found in the made-up records" % (len(want) + 5 + len(FC)))


def two_texts(growth):
    """29 Dec 2026: a prepared email stands twice, as `text` in its item and as the block under its tag in the file
    the item names. Eighteen rewritten follow-ups kept the older text in their items. The two must be one text."""
    import re as _re
    F, root, cache = [], os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), {}
    diff = []
    for it in (growth or {}).get("ready") or [] if isinstance(growth, dict) else []:
        if not isinstance(it, dict) or it.get("status") != "ready" or not it.get("tag") or not it.get("file") or not isinstance(it.get("text"), str):
            continue
        f = str(it["file"])
        if f not in cache:
            try:
                with open(os.path.join(root, f), encoding="utf-8") as fh: cache[f] = fh.read()
            except OSError:
                cache[f] = None
        if cache[f] is None: continue
        mm = _re.search(r"^#{1,4} [^\n]*" + _re.escape(str(it["tag"])) + r"\b[^\n]*\n(?:(?!^#{1,4} ).)*?^```[^\n]*\n(.*?)\n```", cache[f], _re.S | _re.M)
        if mm and mm.group(1).strip() != it["text"].strip():
            diff.append(str(it["tag"]))
    if diff:
        F.append({"level": "ERROR", "code": "two-texts-differ",
                  "text": "%d ready item(s) hold one text in ops/growth.json and another in the file they name (%s). Decide which is meant, make both the same, "
                          "then: python3 -I -B ops/tools/outgoing_check.py --prefix <tag prefix> --stamp" % (len(diff), ", ".join(diff[:8]))})
    return F


def closing_totals(loop):
    """29 Dec 2026: a session's closing line gives a total that the session's own stock records contradict
    (42 said, 15 + 10 + 7 + 5 = 37 stocked). A number that is repeated in reports has to be the number on file."""
    import re as _re
    F = []
    rows = ((loop or {}).get("controller") or {}).get("sessions") or [] if isinstance(loop, dict) else []
    for s in rows[:80]:
        if not isinstance(s, dict) or s.get("correction"): continue
        m = _re.search(r"(\d+)\s[^.;:]{0,80}?\bstocked\b", str(s.get("outcome") or ""))
        added = [int(x) for d in (s.get("deliverables") or []) for x in _re.findall(r"^stock:.*?\+(\d+)", str(d))[:1]]
        if m and added and int(m.group(1)) != sum(added):
            F.append({"level": "WARN", "code": "closing-total-differs",
                      "text": "Session %s says %s stocked in its closing line; its stock records add up to %d (%s). Count the items on file, "
                              "correct the line at its source (a 'correction' in the session's record) and whatever repeats it."
                              % (s.get("run"), m.group(1), sum(added), " + ".join(str(a) for a in added))})
    return F


def main():
    if "--selftest" in sys.argv: return selftest()
    cloud = tagrecord.load("cloud.json", None)
    state = tagrecord.load("state.json", None); growth = tagrecord.load("growth.json", None); ledger = tagrecord.read_ledger()
    funnel = run("verify_funnel.py", "--json") or {}
    journey = funnel.get("journey")
    by_org = run("verify_funnel.py", "--by-organisation", "--json")
    C = cloud if isinstance(cloud, dict) else {}
    F = check(C, journey, by_org, state if isinstance(state, dict) else {"actions": []}, growth, ledger, payload_chars=last_payload_chars())
    if growth is None: F.append({"level": "ERROR", "code": "growth-unread", "text": "ops/growth.json could not be read: which tags were given out is unread."})
    F += closing_totals(tagrecord.load("esc-tour-loop.json", None))
    F += two_texts(growth)
    kinds = three_kinds(C, by_org, state, growth, ledger)
    figs = figures(C, funnel, kinds); doc = tagrecord.load("decisions_evidence.json", None)
    if "--reread" in sys.argv:
        i = sys.argv.index("--reread"); did = sys.argv[i + 1] if i + 1 < len(sys.argv) else None; said = sys.argv[i + 2] if i + 2 < len(sys.argv) else ""
        d = next((x for x in (doc or {}).get("decisions") or [] if x.get("id") == did), None)
        if not d or len(said) < 20:
            print("usage: --reread ID \"what changed and what was done\" (ids: %s)" % ", ".join(x.get("id") for x in (doc or {}).get("decisions") or [])); sys.exit(2)
        import datetime as _d
        before = {r["figure"]: r.get("was") for r in d.get("rests_on") or []}
        for r in d.get("rests_on") or []:
            if figs.get(r["figure"]) is not None: r["was"] = figs[r["figure"]]
        d.setdefault("readings", []).append({"utc": _d.datetime.utcnow().strftime("%Y-%m-%dT%H:%MZ"), "was": before,
                                             "now": {r["figure"]: r.get("was") for r in d.get("rests_on") or []}, "note": said})
        with open(WATCH, "w", encoding="utf-8", newline="\n") as fh: fh.write(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
        print("re-read recorded for %s: %s" % (did, json.dumps(d["readings"][-1]["now"]))); return
    if doc is None:
        F.append({"level": "WARN", "code": "evidence-watch-unread", "text": "ops/decisions_evidence.json could not be read: no decision is being watched against its evidence."}); WF, wstate = [], []
    else:
        WF, wstate = watch(figs, doc)
    F += WF
    n = lambda lv: sum(1 for f in F if f["level"] == lv)
    if "--json" in sys.argv:
        print(json.dumps({"findings": F, "counts": {"errors": n("ERROR"), "warnings": n("WARN"), "notes": n("NOTE")}, "three_kinds": kinds, "figures": figs,
                          "evidence_watch": {"watched": len(wstate), "moved": [w for w in wstate if w["moved"]]}}, indent=1, ensure_ascii=False))
    else:
        print("MEASUREMENT CHECKS: %d errors, %d to put right, %d standing limits." % (n("ERROR"), n("WARN"), n("NOTE")))
        for lv in ("ERROR", "WARN", "NOTE"):
            for f in F:
                if f["level"] == lv: print("%-5s %-24s %s" % (f["level"], f["code"], f["text"]))
        fv = kinds["family_visits"]
        print("THREE KINDS, kept apart: link activity %s organisations (%s in two or more weeks); confirmed distribution %s placements (%s family links held, none of them a placement yet); "
              "family visits on %s family-facing tags (%s in two or more weeks; %s more in doubt; %s with landings only from before the listing was public, which are not a family's)."
              % (kinds["link_activity"]["organisations_with_a_landing"], kinds["link_activity"]["in_two_or_more_weeks"],
                 kinds["confirmed_distribution"]["placements_read_on_the_organisation_s_own_page"], kinds["confirmed_distribution"]["family_links_held_by_organisations"],
                 fv["family_facing_tags_with_a_landing"], fv["in_two_or_more_weeks"], len(fv["in_doubt"]), len(fv.get("before_it_was_public") or {})))
    sys.exit(1 if n("ERROR") else 0)


if __name__ == "__main__":
    main()
