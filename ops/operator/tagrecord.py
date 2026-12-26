#!/usr/bin/env python3
"""tagrecord.py: one record of link tags, and one '28 days', for every report.

Why (26 Dec 2026, the audit the owner asked for: "Missing data must never silently become zero"). Each report had
its own idea of what a tag is and where a tag's visits are kept:
  - ops/cloud.json metrics.per_tag is whatever the last monitoring pass wrote for a tag. It is not a total:
    fb-lkf-1129 read 4 there on 3 Dec and 0 from 5 Dec on, and a rule was written on that 0.
  - two scripts matched a fixed list of prefixes, so a new kind of tag (fd-, the link an organisation passes on;
    fb-, a post) could never show a landing however many it had.
  - the scoreboard keeps 35 daily rows, so a tag's history left the record after five weeks.
This module is the single definition. Reports import it. It reads; --fold is the one thing that writes, and it
only adds to ops/tag_ledger.json.

  python3 -I ops/operator/tagrecord.py                every tag with a landing on record, by kind
  python3 -I ops/operator/tagrecord.py fb-lkf-1129    one tag: its kind and its days
  python3 -I ops/operator/tagrecord.py --fold         copy the daily rows' landings into ops/tag_ledger.json
  python3 -I ops/operator/tagrecord.py --row 2026-12-26 --tags '{"hol-fm-1226": 2}' --own-checks 0
                                                      write a monitoring pass's figures into that day's row: tags_active
                                                      (landings per tag) and own_checks (browser loads that carried our own
                                                      marker, ?ref=test-do-not-count). Each call ADDS its window to the row,
                                                      as the passes do; --set replaces instead. Then it folds the ledger.
  python3 -I ops/operator/tagrecord.py --selftest

What a tag can prove depends on who can follow the link it is on (KINDS below). A landing is a page load that
carried the tag. It is never a person, and never a count of people.
"""
import datetime as dt, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__)); OPS = os.path.dirname(HERE)
LEDGER = os.path.join(OPS, "tag_ledger.json")

# kind -> what a landing on such a tag shows
KINDS = {
    "family": "the link an organisation passes on to a family (an item's family_tag); only a family it was given to follows it",
    "listing": "a link in someone else's directory, newsletter or page; its readers follow it",
    "sheet": "a link printed on a sheet or a desk card; only someone holding the paper follows it",
    "post": "a link in a post of ours in a public group; group members follow it (phone apps often drop the tag)",
    "email": "a link in an email or form message to an office; the office that received it follows it too",
    "own": "our own checks and tests; never a visitor",
    "internal": "a link from one of our own pages to another; shows a path through the site, not an arrival",
}
FAMILY_KINDS = ("family", "listing", "sheet")       # a landing here is a reader of the thing, not the office we wrote to
ORDER = ("own", "family", "listing", "sheet", "post", "email", "internal")
GROWTH_KIND = {"post_text": "post", "form_listing": "listing", "newsletter_item": "listing", "email_draft": "email",
               "followup_draft": "email", "reply_draft": "email", "form_message": "email"}
STATE_KIND = {"facebook_post": "post", "facebook_reply": "post", "facebook_comment": "post", "listing": "listing", "email": "email",
              "form": "email", "reply": "email", "email_reply": "email", "bounce": "email", "auto_reply": "email", "test": "own"}
# For a tag no record gave out. A report must still see it; metrics_check.py names it as unknown.
PREFIX_KIND = {"fd": "family", "ls": "listing", "sheet": "sheet", "card": "sheet", "fb": "post", "tue": "post", "uby": "post",
               "em": "email", "fu": "email", "hsp": "email", "qa": "own", "test": "own", "g": "internal"}
# Said of a tag inside one clause of a note (clauses end at ';' or '|'): these fetches were machines, not a reader.
# "Without a beacon" and "not counted" are NOT in this list: guide pages and PDFs fire no beacon, so a reader of one
# was "not counted" by the rule of the day and is a landing all the same.
NOT_A_VISIT = re.compile(r"scanners?\b(?! probes)|link preview|preview-scanner|mail-link|harness|automated|link-checker|data-centre|datacenter|implausible|cloud bot|own check\b(?!s?\))", re.I)
CLAUSE_END = re.compile(r"[;|]")
SHAPE = re.compile(r"(?<![A-Za-z0-9])([a-z]{1,6}-[a-z0-9]+(?:-[a-z0-9]+)*)(?![A-Za-z0-9-])")


def load(name, default=None):
    try:
        with open(os.path.join(OPS, name), encoding="utf-8") as fh: return json.load(fh)
    except Exception:
        return default


def prefix(tag):
    return tag.split("-", 1)[0]


def registry(growth, state, cloud):
    """{tag: kind} for every tag a record gave out. A tag given out twice keeps its strongest kind (ORDER)."""
    found = {}
    def put(tag, kind):
        if not isinstance(tag, str) or not SHAPE.fullmatch(tag) or not kind: return
        if tag not in found or ORDER.index(kind) < ORDER.index(found[tag]): found[tag] = kind
    for x in (growth or {}).get("ready") or []:
        if not isinstance(x, dict): continue
        put(x.get("family_tag"), "family")
        put(x.get("tag"), GROWTH_KIND.get(x.get("type")) or PREFIX_KIND.get(prefix(str(x.get("tag") or "-"))))
    for x in (state or {}).get("actions") or []:
        if isinstance(x, dict): put(x.get("tag"), STATE_KIND.get(x.get("type")))
    for x in (state or {}).get("posts") or []:           # the operator's record of every post, with its outcome
        if isinstance(x, dict): put(x.get("tag"), "post")
    for tag in list(((cloud or {}).get("metrics") or {}).get("per_tag") or {}) + list((cloud or {}).get("campaigns") or {}):
        put(tag, PREFIX_KIND.get(prefix(tag)))
    return found


def kind_of(tag, known):
    return (known or {}).get(tag) or PREFIX_KIND.get(prefix(tag))


def _note_tags(note, known):
    """Tags a note names beside a landing, and tag-shaped words no record knows."""
    hits, unknown = set(), set()
    for m in SHAPE.finditer(note):
        tg = m.group(1)
        is_known = tg in (known or {})
        if not is_known and not (prefix(tg) in PREFIX_KIND and (re.search(r"\d", tg) or note[max(0, m.start() - 5):m.start()].endswith("ref="))):
            continue
        ends = [e.start() for e in CLAUSE_END.finditer(note)]
        lo = max([e + 1 for e in ends if e < m.start()] or [0]); hi = min([e for e in ends if e >= m.end()] or [len(note)])
        if NOT_A_VISIT.search(note[lo:hi]): continue
        hits.add(tg)
        if not is_known and PREFIX_KIND.get(prefix(tg)) not in ("own", "internal"): unknown.add(tg)
    return hits, unknown


def landings(daily, known, ledger=None):
    """{tag: {day: count or None}}. None is a landing whose count is not on record; it is never 0.
    Sources, in this order: the ledger (every day ever folded), a row's tags_active, a row's note."""
    out = {}
    for tag, rec in ((ledger or {}).get("tags") or {}).items():
        for day, n in (rec.get("days") or {}).items(): out.setdefault(tag, {})[day] = n
    for row in daily or []:
        if not isinstance(row, dict) or not row.get("date_chicago"): continue
        day = row["date_chicago"]; ta = row.get("tags_active")
        read_none = set()
        if isinstance(ta, dict):
            for tg, n in ta.items():
                if n == 0: read_none.add(tg); continue               # read and none: not a landing
                cur = out.setdefault(tg, {}).get(day)
                out[tg][day] = n if isinstance(n, (int, float)) and not isinstance(n, bool) else cur
        elif isinstance(ta, list):
            for tg in ta: out.setdefault(tg, {}).setdefault(day, None)
        # The note is read as well, so a row whose tags_active covers one pass only loses nothing the note holds.
        for tg in _note_tags(str(row.get("note") or ""), known)[0]:
            if tg in read_none or kind_of(tg, known) in ("own", "internal"): continue
            out.setdefault(tg, {}).setdefault(day, None)
    return out


def unknown_tags(daily, known):
    out = set()
    for row in daily or []:
        if isinstance(row, dict): out |= _note_tags(str(row.get("note") or ""), known)[1]
    return sorted(out)


def weeks(days):
    return len({tuple(dt.date.fromisoformat(d).isocalendar()[:2]) for d in days})


def chicago_today():
    try:
        from zoneinfo import ZoneInfo
        return dt.datetime.now(ZoneInfo("America/Chicago")).date()
    except Exception:
        return (dt.datetime.utcnow() - dt.timedelta(hours=6)).date()


def last_rows(daily, days=28, end=None):
    """One definition of 'the last 28 days', the helper's (ops/loopctl.py outcomes_view; ACQ-1837, 26 Dec 2026): the
    `days` Chicago dates ending on `end` (default: today's Chicago date). A day with no row inside that span is a day
    that was not read, not a day of 0. Records that all lie before the window (a self-test's made-up rows) are judged
    as they stand: their last `days` rows."""
    rows = sorted([r for r in daily or [] if isinstance(r, dict) and r.get("date_chicago")], key=lambda r: r["date_chicago"])
    if not rows: return []
    end = end or chicago_today().isoformat()
    cut = (dt.date.fromisoformat(end) - dt.timedelta(days=days - 1)).isoformat()
    inside = [r for r in rows if cut <= r["date_chicago"] <= end]
    return inside or [r for r in rows if r["date_chicago"] <= end][-days:]


STEP_KEYS = ("checklist_opens", "assessment_starts", "tour_form_views", "tour_requests")
PLAIN_SOURCES = ("search", "facebook", "direct", "other")      # an arrival with no tag: by the referring site, or none


def add_steps(row, steps, replace=False):
    """Writes into a daily row which link each tour-path step came by: {step: {tag or plain source: count}}. The
    beacons already carry the arrival's tag (s=); this keeps the count per tag that the totals give, nothing about
    a person. Returns an error text, or None. (Audit, 26 Dec 2026: six tour-form views were on file and nobody could
    say whether a family had made one.)"""
    if not isinstance(steps, dict) or any(k not in STEP_KEYS or not isinstance(v, dict) or any(
            not (s in PLAIN_SOURCES or SHAPE.fullmatch(str(s))) or not isinstance(n, int) or isinstance(n, bool) or n < 0 for s, n in v.items()) for k, v in steps.items()):
        return '--steps takes {"tour_form_views": {"a tag, or search, facebook, direct, other": whole number}}; the steps are %s' % ", ".join(STEP_KEYS)
    held = row.get("steps_by_source") if isinstance(row.get("steps_by_source"), dict) else {}
    for k, v in steps.items():
        cur = held.get(k) if isinstance(held.get(k), dict) else {}
        for s, n in v.items(): cur[s] = n if replace else (cur.get(s) or 0) + n
        held[k] = cur
    if steps: row["steps_by_source"] = held
    return None


def family_source(src, known=None):
    """Can a step that came by this source be a family's? Search, a post in a public group, a listed link, a sheet
    or a family link: yes. An email's tag (the office may be the one clicking), our own checks, direct, other: not
    known, so not counted as a family's."""
    return src in ("search", "facebook") or kind_of(src, known) in ("post",) + FAMILY_KINDS


def read_ledger():
    return load("tag_ledger.json", {}) or {}


def fold(daily, known, ledger):
    """Adds to the ledger every landing the daily rows hold and it lacks. Never removes, never lowers a count."""
    tags = ledger.setdefault("tags", {}); added = 0
    for tag, days in landings(daily, known).items():
        rec = tags.setdefault(tag, {"kind": kind_of(tag, known), "days": {}})
        if not rec.get("kind"): rec["kind"] = kind_of(tag, known)
        for day, n in days.items():
            if day not in rec["days"]: rec["days"][day] = n; added += 1
            elif rec["days"][day] is None and n is not None: rec["days"][day] = n; added += 1
    return added


def selftest():
    r = {}; assert add_steps(r, {"tour_form_views": {"fb-a-1": 1, "direct": 2}}) is None and add_steps(r, {"tour_form_views": {"fb-a-1": 1}}) is None
    assert r == {"steps_by_source": {"tour_form_views": {"fb-a-1": 2, "direct": 2}}}, r
    assert add_steps({}, {"tour_form_views": {"someone@example.org": 1}}) and add_steps({}, {"page_views": {"direct": 1}}) and add_steps({}, {"tour_form_views": {"direct": -1}})
    assert family_source("search") and family_source("fb-a-1") and family_source("ls-b") and family_source("fd-9") and not family_source("em-x1") and not family_source("direct")
    known = registry({"ready": [{"tag": "nfa-0107", "type": "followup_draft", "family_tag": "fd-0107"}, {"tag": "hol-x-1", "type": "post_text"}]},
                     {"actions": [{"tag": "ls-1", "type": "email"}, {"tag": "ls-1", "type": "listing"}, {"tag": "em-1", "type": "email"}]},
                     {"metrics": {"per_tag": {"sheet-wtc": {}}}})
    assert known == {"fd-0107": "family", "nfa-0107": "email", "hol-x-1": "post", "ls-1": "listing", "em-1": "email", "sheet-wtc": "sheet"}, known
    rows = [{"date_chicago": "2026-12-01", "note": "fd-0107 landed; mail scanner fetched em-1; re-read of the tour-form; ?ref=g-poa 1; ?ref=tue-gvnb-1222 2 loads"},
            {"date_chicago": "2026-12-09", "tags_active": {"fd-0107": 2, "em-1": 0}},
            {"date_chicago": "2026-12-10", "note": "hol-x-1 post: 3 landed"}]
    L = landings(rows, known)
    assert L == {"fd-0107": {"2026-12-01": None, "2026-12-09": 2}, "tue-gvnb-1222": {"2026-12-01": None}, "hol-x-1": {"2026-12-10": None}}, L
    assert registry({}, {"posts": [{"tag": "tue-gvnb-1222", "status": "declined"}]}, {}) == {"tue-gvnb-1222": "post"}
    both = landings([{"date_chicago": "2026-12-11", "tags_active": {"fd-0107": 1, "em-1": 0}, "note": "hol-x-1 landed; em-1 landed"}], known)
    assert both == {"fd-0107": {"2026-12-11": 1}, "hol-x-1": {"2026-12-11": None}}, both
    assert unknown_tags(rows, known) == ["tue-gvnb-1222"] and weeks(L["fd-0107"]) == 2
    kn = {"fb-wnk-1": "post", "fb-rp-2": "post", "fb-ev-3": "post", "em-4": "email"}
    assert _note_tags("fb-wnk-1 6 landed (2 possibly the poster's own check); fb-rp-2 drew 9 fetches from one link-checker, not counted; "
                      "fb-ev-3 post: 2 browser fetches without beacon (not counted); em-4 PDF fetched by a mail scanner and an own check", kn)[0] == {"fb-wnk-1", "fb-ev-3"}
    led = {}; assert fold(rows, known, led) == 4 and fold(rows, known, led) == 0 and led["tags"]["fd-0107"]["kind"] == "family"
    assert landings([], known, led)["fd-0107"]["2026-12-09"] == 2
    three = [{"date_chicago": "2026-11-01"}, {"date_chicago": "2026-12-10"}, {"date_chicago": "2026-11-13"}]
    assert [r["date_chicago"] for r in last_rows(three, 28, "2026-12-10")] == ["2026-11-13", "2026-12-10"]
    assert [r["date_chicago"] for r in last_rows(three, 2, "2030-01-01")] == ["2026-11-13", "2026-12-10"] and last_rows([]) == []
    print("selftest ok")


def main():
    if "--selftest" in sys.argv: return selftest()
    cloud = load("cloud.json", {}) or {}
    daily = ((cloud.get("scoreboard") or {}).get("daily") or [])
    known = registry(load("growth.json", {}), load("state.json", {}), cloud)
    ledger = read_ledger()
    if "--row" in sys.argv:
        arg = lambda name: sys.argv[sys.argv.index(name) + 1] if name in sys.argv and sys.argv.index(name) + 1 < len(sys.argv) else None
        day, replace = arg("--row"), "--set" in sys.argv
        row = next((r for r in daily if isinstance(r, dict) and r.get("date_chicago") == day), None)
        if row is None:
            print("no daily row for %s: the monitoring pass creates the row; run this after it" % day); sys.exit(2)
        tags = json.loads(arg("--tags") or "{}")
        if not isinstance(tags, dict) or any(not SHAPE.fullmatch(str(k)) or not isinstance(v, int) or isinstance(v, bool) or v < 0 for k, v in tags.items()):
            print('--tags takes {"tag": whole number of landings}'); sys.exit(2)
        ta = row.get("tags_active") if isinstance(row.get("tags_active"), dict) else {}
        for tg, n in tags.items(): ta[tg] = n if replace else (ta.get(tg) or 0) + n
        if arg("--tags") is not None: row["tags_active"] = ta      # no --tags: the tags were not read, and unread is not "none"
        else: ta = row.get("tags_active")
        if arg("--own-checks") is not None:
            own = int(arg("--own-checks"))
            row["own_checks"] = own if replace else (row.get("own_checks") or 0) + own
        bad = add_steps(row, json.loads(arg("--steps") or "{}"), replace)
        if bad: print(bad); sys.exit(2)
        with open(os.path.join(OPS, "cloud.json"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(json.dumps(cloud, indent=1, ensure_ascii=True) + "\n")      # the file's own formatting
        new = sorted(tg for tg in tags if tg not in known)
        if row.get("steps_by_source"): print("row %s: steps_by_source %s" % (day, json.dumps(row["steps_by_source"], sort_keys=True)))
        print("row %s: tags_active %s, own_checks %s%s" % (day, json.dumps(ta, sort_keys=True) if isinstance(ta, dict) else "not read", row.get("own_checks", "not given"),
                                                           ("; no record gave out: " + ", ".join(new)) if new else ""))
        sys.argv.append("--fold")
    if "--fold" in sys.argv:
        if not ledger:
            ledger = {"about": "Every day on which a link tag had a landing, kept for good: the scoreboard keeps 35 daily rows. Written only by "
                               "ops/operator/tagrecord.py --fold, which adds and never removes. A day's value is the count where a record gives one, "
                               "else null: a landing whose count is not on record. null is never 0. Totals only; a tag names a link, never a person.",
                      "tags": {}}
        n = fold(daily, known, ledger)
        ledger["folded_through"] = max([r.get("date_chicago") for r in daily if isinstance(r, dict) and r.get("date_chicago")] or [None])
        with open(LEDGER, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(ledger, fh, indent=1, ensure_ascii=False, sort_keys=True); fh.write("\n")
        print("folded %d new landing days; %d tags in the ledger" % (n, len(ledger["tags"]))); return
    L = landings(daily, known, ledger)
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if args:
        for tg in args:
            d = L.get(tg) or {}
            print("%s | %s | %s" % (tg, kind_of(tg, known) or "no record gave this tag out",
                                    ", ".join("%s%s" % (day, "" if n is None else " (%s)" % n) for day, n in sorted(d.items())) or "no landing on record"))
        return
    for kind in ORDER + (None,):
        rows = sorted((tg, d) for tg, d in L.items() if kind_of(tg, known) == kind)
        if not rows: continue
        print("%s: %d tags with a landing on record (%s)" % (kind or "unknown", len(rows), KINDS.get(kind, "no record gave these tags out")))
        for tg, d in rows: print("  %-22s %d days, %d weeks: %s" % (tg, len(d), weeks(d), ", ".join(sorted(d))[:120]))


if __name__ == "__main__":
    main()
