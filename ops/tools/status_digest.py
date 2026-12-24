#!/usr/bin/env python3
"""Status digest: run `loopctl.py status`, keep the full JSON in a file, print only what a session decides on.

Why (lab lens operations, 15 Dec 2026): `loopctl.py efficiency` for 14-15 Dec showed 66 status calls at 17,416
characters each (1.15 million in a day) and 10 of 22 sessions closed context-full. A first status of 15 Dec was
29,500 characters, of which a session acts on perhaps 2,000. The helper is not changed: this script calls it,
writes its whole output to --out (default /tmp/status.json), and prints a digest under ~3,000 characters.
Any field can then be read from the file with python3 -c, so nothing the procedure asks for is lost.

Usage (in /tmp/loop):
  python3 ops/tools/status_digest.py --run RUN [--core 5] [--out /tmp/status.json] [--monitor-hours 12]
Exit code: the helper's own.
"""
import argparse, json, subprocess, sys

def cut(s, n):
    s = "" if s is None else str(s)
    return s if len(s) <= n else s[: n - 1] + "…"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--core", default=None)
    ap.add_argument("--out", default="/tmp/status.json")
    ap.add_argument("--monitor-hours", default="12")
    a = ap.parse_args()
    cmd = [sys.executable, "ops/loopctl.py", "status", "--monitor-hours", a.monitor_hours, "--run", a.run]
    if a.core:
        cmd += ["--core", a.core]
    import os
    env = dict(os.environ, ESCG_STATUS_TO_FILE="1")  # lets the helper tell file captures from printed status (proposal 2026-12-16-status-chars-measured-at-the-reader)
    p = subprocess.run(cmd, capture_output=True, text=True, env=env)
    raw = p.stdout
    open(a.out, "w").write(raw)
    try:
        j = json.loads(raw[raw.index("{"):])
    except Exception:
        print(raw[:3000]); print(p.stderr[:1000], file=sys.stderr); return p.returncode
    g = lambda *ks: _get(j, ks)
    d = {
        "now": j.get("now"),
        "lock_live": g("lock", "live"), "lock_holder": g("lock", "holder"),
        "work_now": j.get("work_now"), "eligible": j.get("eligible"),
        "budget_over": g("budget", "over"), "window_open": g("window", "open"),
        "minutes_left_in_window": g("window", "minutes_left"),
        "ready": [{"id": t.get("id"), "lane": t.get("workstream"), "p": t.get("priority"), "title": cut(t.get("title"), 90)}
                  for t in (j.get("ready") or [])],
        "ready_next_session": [t.get("id") if isinstance(t, dict) else t for t in (j.get("ready_next_session") or [])],
        "event_waits": [t.get("id") for t in (j.get("event_waits") or [])],
        "recheck_due": [t.get("id") if isinstance(t, dict) else t for t in (j.get("recheck_due") or [])],
        "open_items": len(j.get("open_items") or []), "scouts_due": len(j.get("scouts_due") or []),
        "monitor_due": g("monitor", "due"), "plan_due": g("plan", "due"), "plannable": g("plan", "plannable"),
        "sweep_due": [x.get("id") if isinstance(x, dict) else x for x in (g("sweep", "due") or [])],
        "fallback_due": g("fallback", "due"), "frontier_due": g("frontier", "due"),
        "projects_due": g("projects", "due"), "stock_due": g("stock", "due"),
        "lab_due": g("project_discovery", "due"), "lab_lens": g("project_discovery", "lens", "id"),
        "package_due": g("package", "due"), "package_recut_due": g("package", "recut_due"),
        "strategy_review_due": g("strategy", "review_due"),
        "annexes_read_first": g("annexes", "read_first"),
        "addenda_count": len(j.get("addenda") or []) if isinstance(j.get("addenda"), list) else j.get("addenda"),
        "next_due": (j.get("next_due") or [])[:4], "wake_minutes": j.get("wake_minutes"),
        "helper": j.get("helper"),
        "lessons": ({"newest": (g("lessons", "newest") or [])[:3],
                     "search": "python3 ops/loopctl.py lessons WORD (evidence for judgment, not rules)"} if j.get("lessons") else None),
        "full_status": "%s (%d characters); read a field with python3 -c" % (a.out, len(raw)),
    }
    print(json.dumps(d, indent=0, ensure_ascii=False))
    return p.returncode

def _get(j, ks):
    for k in ks:
        if not isinstance(j, dict):
            return None
        j = j.get(k)
    return j

if __name__ == "__main__":
    sys.exit(main())
