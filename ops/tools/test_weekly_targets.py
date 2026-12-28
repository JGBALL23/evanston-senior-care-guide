#!/usr/bin/env python3
"""Tests of weekly_targets.py and of the queue tool's hook: a count that was not read is never a zero, a missed
finished week opens exactly one task, a second miss in a row says the approach changes, and a session that takes the
lock gets those tasks ready without asking.
Run: python3 -I -B ops/tools/test_weekly_targets.py"""
import datetime
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


W = load('weekly_targets', os.path.join(HERE, 'weekly_targets.py'))
REAL_PATH = os.path.join(ROOT, 'ops', 'operator', 'targets.json')
REAL = json.load(open(REAL_PATH, encoding='utf-8')) if os.path.exists(REAL_PATH) else None
T = {"first_week": "2027-01-04", "levels_row": "recEXAMPLE0000000", "protocol": ["step one", "step two"], "metrics": {
    "requests": {"kind": "commercial", "key": "help_requests", "words": "genuine requests for help", "targets": {"2027-01-04": 2, "2027-01-18": 3}},
    "openings": {"kind": "leading", "key": "help_views", "words": "openings of the request page", "targets": {"2027-01-04": 40}},
    "share": {"kind": "leading", "key": "help_saved", "share_of": "help_views", "words": "requests saved per 100 openings", "targets": {"2027-01-04": 5}},
    "posts": {"kind": "activity", "key": "posts_out", "words": "posts that went out", "targets": {"2027-01-04": 99}}}}
D = datetime.date.fromisoformat
fails = 0


def check(name, ok, got=None):
    global fails
    fails += not ok
    print(('ok   ' if ok else 'FAIL ') + name + ('' if ok or got is None else ': ' + repr(got)))


def rows(start, **per_day):
    """Seven daily rows from `start`; each keyword is a list of seven values, None leaves the key out of that day."""
    out = []
    for i in range(7):
        r = {"date_chicago": (D(start) + datetime.timedelta(days=i)).isoformat()}
        for k, vals in per_day.items():
            if vals[i] is not None:
                r[k] = vals[i]
        out.append(r)
    return out


def by(recs):
    return {r["metric"]: r for r in recs}


# 1. the Monday of a day, and which level a week takes
check('a Wednesday belongs to the week of its Monday', W.monday("2027-01-06") == D("2027-01-04"))
check('a week takes its own level', W.target_for(T["metrics"]["requests"], D("2027-01-18")) == 3)
check('a week without a level of its own takes the newest earlier one', W.target_for(T["metrics"]["requests"], D("2027-01-11")) == 2)
check('a week before the first level has none', W.target_for(T["metrics"]["requests"], D("2026-12-28")) is None)

# 2. not read is never zero and never a miss
empty = rows("2027-01-04")
j = by(W.judge(T, empty, D("2027-01-04"), D("2027-01-12")))
check('a count no day carries is NOT READ', j["requests"]["verdict"] == "not read" and j["requests"]["actual"] is None, j["requests"])
check('a share whose parts were not read is NOT READ', j["share"]["verdict"] == "not read", j["share"])
check('the line prints the words not read, never a 0', 'genuine requests for help not read against 2 (not read)' in W.line(T, empty, D("2027-01-12")), W.line(T, empty, D("2027-01-12")))

# 3. a real zero, read on every day, is a miss once the week is over, and only running before that
zero = rows("2027-01-04", help_requests=[0] * 7, help_views=[3] * 7, help_saved=[0] * 7)
j = by(W.judge(T, zero, D("2027-01-04"), D("2027-01-12")))
check('zero requests read on seven days in a finished week is missed', j["requests"]["verdict"] == "missed" and j["requests"]["actual"] == 0, j["requests"])
check('21 openings against 40 is missed', j["openings"]["verdict"] == "missed" and j["openings"]["actual"] == 21, j["openings"])
check('a share on fewer than 25 openings is not judged', j["share"]["verdict"] == "too few to judge" and j["share"]["actual"] == "0 of 21", j["share"])
j = by(W.judge(T, zero, D("2027-01-04"), D("2027-01-08")))
check('the same counts in a week still running are running, not missed', j["requests"]["verdict"] == "running" and j["openings"]["verdict"] == "running", j)

# 4. met, and the share judged at 25 openings or more
good = rows("2027-01-04", help_requests=[1, 0, 1, 0, 0, 0, 0], help_views=[10] * 7, help_saved=[1, 0, 1, 1, 0, 1, 0])
j = by(W.judge(T, good, D("2027-01-04"), D("2027-01-12")))
check('two requests against two is met', j["requests"]["verdict"] == "met", j["requests"])
check('4 saved of 70 openings is 5.7 per 100 and met', j["share"]["actual"] == 5.7 and j["share"]["verdict"] == "met", j["share"])
low = rows("2027-01-04", help_requests=[2] + [0] * 6, help_views=[10] * 7, help_saved=[1] + [0] * 6)
j = by(W.judge(T, low, D("2027-01-04"), D("2027-01-12")))
check('1 saved of 70 openings is 1.4 per 100 and missed', j["share"]["actual"] == 1.4 and j["share"]["verdict"] == "missed", j["share"])

# 5. activity is counted and never judged, and never opens a task
act = rows("2027-01-04", posts_out=[1] * 7, help_requests=[1, 1, 0, 0, 0, 0, 0], help_views=[10] * 7, help_saved=[1, 1, 1, 1, 0, 0, 0])
j = by(W.judge(T, act, D("2027-01-04"), D("2027-01-12")))
check('activity under its level is only counted', j["posts"]["verdict"] == "counted" and j["posts"]["actual"] == 7, j["posts"])
check('a week that met every result opens no task, whatever the activity', W.due_tasks(T, act, D("2027-01-12"), {}) == [], W.due_tasks(T, act, D("2027-01-12"), {}))
check('the line leaves activity out', 'posts that went out' not in W.line(T, act, D("2027-01-12")))

# 6. a missed week opens one task per missed count, once
due = W.due_tasks(T, zero, D("2027-01-12"), {})
keys = sorted(t["key"] for t in due)
check('a missed week opens a task for requests and one for openings', keys == ["missed-openings-2027-01-04", "missed-requests-2027-01-04"], keys)
check('each task has every field the queue asks for', all(all(t.get(k) for k in ("task", "workstream", "evidence", "expected_tour_acquisition_value", "executor", "done_when", "key")) for t in due))
check('the task names the week and the count as it was read', 'WEEK OF 2027-01-04: genuine requests for help stood at 0 and is under its weekly level.' in [t for t in due if 'requests' in t["key"]][0]["task"])
check('the task does not give the level or the steps', all('target of' not in t["task"] and 'step one' not in t["task"] and ' 2.' not in t["task"].replace('2027', '') for t in due))
check('the task points to the row with the steps', all('recEXAMPLE0000000' in t["task"] for t in due))
check('the result goes to the private table, not to a new note here', all('private table' in t["task"] and 'ops/research' not in t["task"] for t in due))
have = {"queue": [{"key": "missed-requests-2027-01-04"}], "completed": [{"key": "missed-openings-2027-01-04"}]}
check('a task already in the queue or finished is not opened again', W.due_tasks(T, zero, D("2027-01-12"), have) == [])
check('nothing is opened for a week before the first one', W.due_tasks(T, rows("2026-12-28", help_requests=[0] * 7), D("2027-01-05"), {}) == [])
check('nothing is opened while the week is running', all('2027-01-11' not in t["key"] for t in W.due_tasks(T, zero + rows("2027-01-11", help_requests=[0] * 3 + [None] * 4), D("2027-01-14"), {})))

# 7. the same count missed two weeks in a row: the task says the approach changes
two = zero + rows("2027-01-11", help_requests=[0] * 7, help_views=[10] * 7, help_saved=[0] * 7)
due = {t["key"]: t for t in W.due_tasks(T, two, D("2027-01-19"), {})}
check('the second miss in a row says the approach changes', 'SECOND WEEK IN A ROW' in due["missed-requests-2027-01-11"]["task"], list(due))
check('a count met this week after a miss opens nothing', "missed-openings-2027-01-11" not in due)
first = {t["key"]: t for t in W.due_tasks(T, zero, D("2027-01-12"), {})}
check('a first miss does not say so', 'SECOND WEEK IN A ROW' not in first["missed-requests-2027-01-04"]["task"])

# 8. a count unread on four days or more of a finished week opens a task to read it, and is never called a miss
part = rows("2027-01-04", help_requests=[1, 1, 0, None, None, None, None], help_views=[20] * 7, help_saved=[1] * 7)
due = W.due_tasks(T, part, D("2027-01-12"), {})
check('four unread days open one task for that count', [t["key"] for t in due] == ["missed-requests-2027-01-04"], [t["key"] for t in due])
check('that task says how many days were read and never calls it a miss', due and 'was read on 3 of 7 days' in due[0]["task"] and 'under its weekly level' not in due[0]["task"], due[0]["task"][:160] if due else None)
three = rows("2027-01-04", help_requests=[1, 1, 0, 0, None, None, None], help_views=[20] * 7, help_saved=[1] * 7)
check('three unread days with the level met open nothing', W.due_tasks(T, three, D("2027-01-12"), {}) == [])
none = rows("2027-01-04", help_views=[20] * 7, help_saved=[1] * 7)
due = W.due_tasks(T, none, D("2027-01-12"), {})
check('a count read on no day opens the task to read it', [t["key"] for t in due] == ["missed-requests-2027-01-04"] and 'was read on 0 of 7 days' in due[0]["task"], [t["key"] for t in due])

# 9. the levels file, where a clone has one, is well formed; without it the tool says so and changes nothing
if REAL is not None:
    ok = (REAL.get("first_week") and all(m["kind"] in ("commercial", "leading", "activity") and m["key"] and m["words"] and m["targets"] for m in REAL["metrics"].values())
          and all(W.monday(k).isoformat() == k for m in REAL["metrics"].values() for k in m["targets"])
          and not any(m["kind"] == "activity" for m in REAL["metrics"].values()))
    check('the levels file in this clone is well formed: Mondays, a kind for each count, no activity judged', bool(ok))
else:
    r = subprocess.run([sys.executable, "-I", "-B", os.path.join(HERE, "weekly_targets.py"), "--open-tasks"], capture_output=True, text=True)
    check('without a levels file the tool says so and adds nothing', r.returncode == 0 and '"levels_file": null' in r.stdout, (r.stdout + r.stderr)[:200])

# 10. the queue tool: a session that takes the lock gets the tasks, once; a heartbeat and a second session add none
tmp = tempfile.mkdtemp(prefix="wt-")
try:
    ops = os.path.join(tmp, "ops")
    os.makedirs(os.path.join(ops, "operator"))
    os.makedirs(os.path.join(ops, "tools"))
    for f in ("loopctl.py",):
        shutil.copy(os.path.join(ROOT, "ops", f), os.path.join(ops, f))
    for f in ("weekly_targets.py", "public_guard.py"):
        shutil.copy(os.path.join(HERE, f), os.path.join(ops, "tools", f))
    loop = json.load(open(os.path.join(ROOT, "ops", "esc-tour-loop.json"), encoding="utf-8"))
    loop["controller"]["lock"] = {}
    json.dump(loop, open(os.path.join(ops, "esc-tour-loop.json"), "w", encoding="utf-8"))
    json.dump(T, open(os.path.join(ops, "operator", "targets.json"), "w", encoding="utf-8"))
    json.dump({"scoreboard": {"daily": zero}}, open(os.path.join(ops, "cloud.json"), "w", encoding="utf-8"))
    json.dump({"public": False}, open(os.path.join(ops, "public.json"), "w", encoding="utf-8"))

    def ctl(*args):
        r = subprocess.run([sys.executable, "-I", "-B", os.path.join(ops, "loopctl.py")] + list(args)
                           + ["--loop", os.path.join(ops, "esc-tour-loop.json"), "--cloud", os.path.join(ops, "cloud.json"),
                              "--now", "2027-01-12T13:00:00Z"], capture_output=True, text=True, cwd=tmp)
        try:
            return json.loads(r.stdout)
        except ValueError:
            return {"_raw": (r.stdout + r.stderr)[:400]}

    before = len(loop["queue"])
    out = ctl("lock", "test_run_one")
    opened = out.get("weekly_targets_opened") or []
    check('taking the lock opens the two tasks of the missed week', len(opened) == 2, out)
    after = json.load(open(os.path.join(ops, "esc-tour-loop.json"), encoding="utf-8"))
    mine = [t for t in after["queue"] if str(t.get("key", "")).startswith("missed-")]
    check('they are in the queue, ready, first in the order, with ids of their own', len(after["queue"]) == before + 2 and len(mine) == 2
          and all(t["status"] == "ready" and t["priority"] == 1 and t["id"] in opened for t in mine) and len(set(opened)) == 2, [(t.get("id"), t.get("status")) for t in mine])
    out = ctl("lock", "test_run_one")
    check('a heartbeat of the same session opens nothing more', not out.get("weekly_targets_opened"), out)
    st = ctl("status", "--run", "test_run_one", "--full")
    ready = [r.get("id") for r in (st.get("ready") or [])]
    check('the first status shows them among the ready tasks', all(i in ready for i in opened), ready[:6])
    line = ((st.get("constraint") or {}).get("weekly_targets")) or ""
    check('the constraint brief carries the weekly line', line.startswith("WEEKLY TARGETS") and "missed" in line, line[:200])
    after["controller"]["lock"] = {}
    json.dump(after, open(os.path.join(ops, "esc-tour-loop.json"), "w", encoding="utf-8"))
    out = ctl("lock", "test_run_two")
    check('the next session opens nothing for the same week', not out.get("weekly_targets_opened"), out)
    os.remove(os.path.join(ops, "operator", "targets.json"))
    after["controller"]["lock"] = {}
    json.dump(after, open(os.path.join(ops, "esc-tour-loop.json"), "w", encoding="utf-8"))
    out = ctl("lock", "test_run_three")
    check('without the levels file a session still takes the lock', out.get("holder") == "test_run_three" and not out.get("weekly_targets_opened"), out)
finally:
    shutil.rmtree(tmp, ignore_errors=True)

print('failures:', fails)
sys.exit(1 if fails else 0)
