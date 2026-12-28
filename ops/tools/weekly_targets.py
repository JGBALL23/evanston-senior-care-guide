#!/usr/bin/env python3
"""Weekly targets: one week's counts against its targets, and an investigation task for every miss.

Usage (from the loop clone):
  python3 -I -B ops/tools/weekly_targets.py                  the last finished week and the running one
  python3 -I -B ops/tools/weekly_targets.py --week 2027-01-04
  python3 -I -B ops/tools/weekly_targets.py --line           one line for the scorecard
  python3 -I -B ops/tools/weekly_targets.py --open-tasks     adds one queue task for each miss of the last
                                                             finished week (once: the task's key names the
                                                             week and the count), through ops/loopctl.py add

Reads ops/operator/targets.json (the levels, Monday to Sunday in Chicago days; kept in the private table and
written into a clone when the check runs, so it may be absent: then the tool says so and changes nothing) and the
daily rows of ops/cloud.json. Three kinds of count are kept apart and never added together:
  commercial  a family did something that the business lives on (a request);
  leading     the step before it (the page of the request was opened; the share of openings that end in a request);
  activity    what a session did (posts made, messages sent). Activity is printed and never judged as progress.
A count that no row of the week carries is NOT READ. It is never treated as 0, and it is never a miss:
four or more unread days in a finished week open a task to read it.
Counts only. No address, no name, no amount of money: the private table holds those.
"""
import datetime, json, os, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TARGETS = os.path.join(ROOT, "ops", "operator", "targets.json")
CLOUD = os.path.join(ROOT, "ops", "cloud.json")
LOOP = os.path.join(ROOT, "ops", "esc-tour-loop.json")
MIN_FOR_SHARE = 25          # openings in a week before a share of them is judged at all
UNREAD_DAYS = 4             # unread days in a finished week that open a task to read the count


def monday(day):
    d = datetime.date.fromisoformat(day) if isinstance(day, str) else day
    return d - datetime.timedelta(days=d.weekday())


def chicago_today(now=None):
    now = now or datetime.datetime.now(datetime.timezone.utc)
    try:
        from zoneinfo import ZoneInfo
        return now.astimezone(ZoneInfo("America/Chicago")).date()
    except Exception:
        return (now - datetime.timedelta(hours=6)).date()


def week_rows(daily, start):
    days = {(start + datetime.timedelta(days=i)).isoformat() for i in range(7)}
    return [r for r in daily if isinstance(r, dict) and r.get("date_chicago") in days]


def total(rows, key):
    """Sum of a key over the week's rows and the number of days that carry it. (None, 0) when no day does."""
    seen = [r[key] for r in rows if isinstance(r.get(key), (int, float)) and not isinstance(r.get(key), bool)]
    return (sum(seen), len(seen)) if seen else (None, 0)


def target_for(metric, start):
    """The target of the week that starts on `start`: its own entry, or the newest earlier one."""
    t = metric.get("targets") or {}
    keys = sorted(k for k in t if k <= start.isoformat())
    return t[keys[-1]] if keys else None


def judge(targets, daily, start, today):
    """One dict per metric for the week starting `start`."""
    rows = week_rows(daily, start)
    finished = today > start + datetime.timedelta(days=6)
    out = []
    for name, m in targets["metrics"].items():
        tgt = target_for(m, start)
        rec = {"metric": name, "kind": m["kind"], "words": m["words"], "target": tgt, "finished": finished}
        if m.get("share_of"):
            num, nd = total(rows, m["key"])
            den, dd = total(rows, m["share_of"])
            rec.update({"days_read": min(nd, dd), "actual": None})
            if num is None or den is None:
                rec["verdict"] = "not read"
            elif den < MIN_FOR_SHARE:
                rec.update({"actual": "%d of %d" % (num, den), "verdict": "too few to judge"})
            else:
                share = 100.0 * num / den
                rec.update({"actual": round(share, 1),
                            "verdict": "met" if share >= tgt else ("missed" if finished else "running")})
        else:
            val, nd = total(rows, m["key"])
            rec.update({"days_read": nd, "actual": val})
            if val is None:
                rec["verdict"] = "not read"
            elif m["kind"] == "activity" or tgt is None:
                rec["verdict"] = "counted"
            else:
                rec["verdict"] = "met" if val >= tgt else ("missed" if finished else "running")
        rec["unread_days"] = 7 - rec["days_read"] if finished else None
        out.append(rec)
    return out


def missed_before(targets, daily, start, today, name):
    """True when the same count was also missed in the week before `start`."""
    prev = start - datetime.timedelta(days=7)
    if prev.isoformat() < targets["first_week"]:
        return False
    return any(r["metric"] == name and r["verdict"] == "missed" for r in judge(targets, daily, prev, today))


def line(targets, daily, today):
    """One line for the scorecard: the last finished week, then the running one."""
    this = monday(today)
    parts = []
    for label, start in (("last week", this - datetime.timedelta(days=7)), ("this week so far", this)):
        if start.isoformat() < targets["first_week"]:
            continue
        bits = []
        for r in judge(targets, daily, start, today):
            if r["kind"] == "activity":
                continue
            a = "not read" if r["verdict"] == "not read" else str(r["actual"])
            bits.append("%s %s against %s (%s)" % (r["words"], a, r["target"], r["verdict"]))
        parts.append("%s, from %s: %s" % (label, start.isoformat(), "; ".join(bits)))
    if not parts:
        return "WEEKLY TARGETS: the first week starts on %s." % targets["first_week"]
    return "WEEKLY TARGETS (commercial and leading counts only; activity is never progress): " + ". ".join(parts) + "."


def task_for(targets, rec, start, twice):
    """The queue task that investigates one miss. It gives the week, the count as it was read and the row to read:
    the level itself and the steps are in the levels file and its row, not in the task."""
    week = start.isoformat()
    row = targets.get("levels_row") or targets.get("private_row") or "the row of the weekly levels"
    head = ("WEEK OF %s: %s stood at %s and is under its weekly level." % (week, rec["words"], rec["actual"]))
    if rec["verdict"] == "not read":
        head = ("WEEK OF %s: %s was read on %s of 7 days. A count that is not read cannot be judged, and a day not "
                "read within 24 hours is lost." % (week, rec["words"], rec["days_read"]))
    again = " THE SECOND WEEK IN A ROW for this count." if twice else ""
    return {
        "task": head + again + " Investigate it by the steps in the private table, row %s, in their order, with counts "
                "and no guesses. RESULT: one row in the private table (type Note, title 'Week of %s: %s') with the "
                "counts read, the one cause found, the one change made and the day the count is read again; this "
                "task's result gives that row's id and the counts, and nothing else." % (row, week, rec["words"]),
        "workstream": "acquisition", "lane": "measurement", "source": "audit", "priority": 1,
        "key": "missed-%s-%s" % (rec["metric"], week),
        "evidence": "ops/tools/weekly_targets.py --week %s: %s, verdict %s, read on %s of 7 days."
                    % (week, rec["words"], rec["verdict"], rec["days_read"]),
        "expected_tour_acquisition_value": "A week under its level is looked into within days instead of at the end "
                                           "of a month.",
        "executor": "worker (research and preparation only)",
        "done_when": "the cause is named from counts, one change is made or handed to the session that can make "
                     "it, and the private row says when the count is read again.",
    }


def known_keys(loop):
    keys = set()
    for part in ("queue", "completed", "blocked"):
        for t in loop.get(part) or []:
            if isinstance(t, dict) and t.get("key"):
                keys.add(t["key"])
    return keys


def due_tasks(targets, daily, today, loop):
    """The tasks to add for the last finished week: misses, and counts unread on four days or more."""
    start = monday(today) - datetime.timedelta(days=7)
    if start.isoformat() < targets["first_week"]:
        return []
    have = known_keys(loop)
    out = []
    for r in judge(targets, daily, start, today):
        if r["kind"] == "activity":
            continue
        miss = r["verdict"] == "missed"
        unread = r["verdict"] == "not read" or (r["unread_days"] or 0) >= UNREAD_DAYS
        if not (miss or unread):
            continue
        if not miss:
            r = dict(r, verdict="not read")
        t = task_for(targets, r, start, miss and missed_before(targets, daily, start, today, r["metric"]))
        if t["key"] not in have:
            out.append(t)
    return out


def read_json(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def main(argv):
    if not os.path.exists(TARGETS):
        print(json.dumps({"levels_file": None, "note": "ops/operator/targets.json is not in this clone: the levels are "
                          "kept in the private table and written here when the check runs. Nothing was read or changed."}))
        return 0
    targets = read_json(TARGETS)
    daily = (read_json(CLOUD).get("scoreboard") or {}).get("daily") or []
    today = chicago_today()
    if "--line" in argv:
        print(line(targets, daily, today))
        return 0
    if "--open-tasks" in argv:
        loop = read_json(LOOP)
        added = []
        for t in due_tasks(targets, daily, today, loop):
            with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
                json.dump(t, f)
            r = subprocess.run([sys.executable, "-I", "-B", os.path.join(ROOT, "ops", "loopctl.py"), "add", "--from", f.name],
                               capture_output=True, text=True)
            os.unlink(f.name)
            added.append({"key": t["key"], "ok": r.returncode == 0, "out": (r.stdout or r.stderr).strip()[:200]})
        print(json.dumps({"week": (monday(today) - datetime.timedelta(days=7)).isoformat(), "added": added}, indent=1))
        return 0 if all(a["ok"] for a in added) else 1
    start = monday(argv[argv.index("--week") + 1]) if "--week" in argv else monday(today) - datetime.timedelta(days=7)
    weeks = [start] if "--week" in argv else [start, monday(today)]
    print(json.dumps({"today_chicago": today.isoformat(),
                      "weeks": [{"week_of": w.isoformat(), "counts": judge(targets, daily, w, today)}
                                for w in weeks if w.isoformat() >= targets["first_week"]]}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
