#!/usr/bin/env python3
"""Checks for the hour after a session that produced nothing, and for `bell` (ops/loopctl.py, 31 Dec 2026).
Runs on a temporary copy of ops/; changes nothing here, calls nothing outside. Exit 0: all passed."""
import datetime as dt
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FAILS = []


def check(name, ok, extra=""):
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else " | " + str(extra)[:400]))
    if not ok:
        FAILS.append(name)


def main():
    tmp = tempfile.mkdtemp(prefix="idle-")
    shutil.copytree(os.path.join(HERE, "ops"), os.path.join(tmp, "ops"),
                    ignore=shutil.ignore_patterns("research", "certs", "__pycache__"))
    os.chdir(tmp)
    sp = importlib.util.spec_from_file_location("loopctl", "ops/loopctl.py")
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    T = "ops/esc-tour-loop.json"
    base = open(T, encoding="utf-8").read()
    now = m.parse_ts("2026-12-31T19:00Z")
    at = lambda n: m.fmt(now + dt.timedelta(minutes=n))
    d = {"controller": {}}
    w = lambda nd, dd=d: m.idle_wake(dd, {"next_due": nd}, now)
    check("nothing dated: an hour", w([]) == 60)
    check("a dated task in 35 minutes: 35", w([{"utc": at(35), "what": "ACQ-1"}]) == 35)
    check("a dated task in 5 minutes: the next check, 15", w([{"utc": at(5), "what": "ACQ-1"}]) == 15)
    check("monitoring in 40 minutes is not waited past", w([{"utc": at(40), "what": "monitor"}]) == 40)
    check("a sweep angle does not shorten the hour", w([{"utc": at(20), "what": "sweep angle x"}]) == 60)
    check("a dated task in 3 hours: an hour", w([{"utc": at(180), "what": "ACQ-1"}]) == 60)
    check("the undo setting (15) brings the old wait back", w([], {"controller": {"idle_after_nothing_min": 15}}) == 15)

    def bell(t="2026-12-31T19:00Z"):
        r = subprocess.run([sys.executable, "-I", "-B", "ops/loopctl.py", "bell", "--now", t], capture_output=True, text=True)
        try:
            return json.loads(r.stdout)
        except ValueError:
            return {"_": r.stdout + r.stderr}

    def state(ready, lock=""):
        x = json.loads(base)
        for t in x["queue"]:
            if t.get("status") == m.READY:
                t["status"] = "blocked"
            if ready and t.get("status") == "waiting_on_data":
                t["not_before_utc"] = "2027-06-01T00:00Z"
        x["queue"] = [t for t in x["queue"] if t.get("status") != "waiting_on_data"]
        if ready:
            x["queue"].append({"id": "ACQ-9999", "status": m.READY, "priority": 1, "task": "test", "found_utc": "2026-12-31T18:59Z"})
        x["controller"]["lock"] = {"holder": lock, "utc": "2026-12-31T18:55Z" if lock else "", "since_utc": "2026-12-31T18:50Z" if lock else ""}
        m.save(T, x)
    state(True)
    b = bell()
    data = (b.get("report_to_make") or {}).get("data") or {}
    check("work queued, nobody running, window open: ring", b.get("ring") is True and "ACQ-9999" in b.get("ready", []), b)
    check("the ring says next yes, done 0, its own id", data.get("next") == "yes" and data.get("done") == "0" and data.get("run_id", "").startswith("queued-"), data)
    check("outside the working day: no ring", bell("2026-12-31T07:00Z").get("ring") is False)
    state(True, "cse_RUNNING")
    check("a session is running: no ring", bell().get("ring") is False, bell())
    state(False)
    check("no ready task: no ring", bell().get("ring") is False, bell())

    # a real close for lack of work, on the state of the moment, with the last full stop statement
    x = json.loads(base)
    prev = next(s["stop"] for s in x["controller"]["sessions"] if isinstance(s.get("stop"), dict) and isinstance(s["stop"].get("open"), dict))
    open("stop.json", "w").write(json.dumps({"reconsidered": prev.get("reconsidered") or "test copy: weighed again",
                                             "open": prev["open"], "constraint": prev.get("constraint")}))
    state(False)
    y = json.loads(open(T).read())
    m.save(T, y)
    src = open("ops/loopctl.py", encoding="utf-8").read()
    i = src.index("produced_ = a.done > 0")
    check("the close uses a task, a deliverable or stock as 'produced', never `changed` alone",
          "stock_grew" in src[i:i + 160] and "a.changed" not in src[i:i + 160])
    # replay: which of the recorded sessions would have been followed by the hour
    rows = [s for s in json.loads(base)["controller"]["sessions"] if s.get("stop_reason") in m.NO_WORK_REASONS and s.get("next") != "yes"]
    hour = [s for s in rows if not (s.get("done") or 0) and not s.get("deliverables")]
    prod = [s for s in rows if (s.get("done") or 0) or s.get("deliverables")]
    check("every recorded session classed searched-nothing would get the hour, no productive one",
          all(s.get("class") in ("searched-nothing", "monitor-only", "continuing") for s in hour) and
          not any(s.get("class") == "searched-nothing" for s in prod), [(s.get("class")) for s in hour + prod])
    print("     recorded closes for lack of work: %d; followed by the hour: %d; by the next check: %d" % (len(rows), len(hour), len(prod)))
    shutil.rmtree(tmp, ignore_errors=True)
    print("%d failed" % len(FAILS))
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
