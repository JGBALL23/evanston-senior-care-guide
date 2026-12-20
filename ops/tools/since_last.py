#!/usr/bin/env python3
"""What changed since the last session closed (lab, lens operations, 18 Dec 2026).

Why: in the 24 hours to 18 Dec 20:27Z, 25 sessions ran (median 9 minutes, 21
under 30 minutes, 23 closed no-worthwhile-work) and each read about 174,000
characters of procedure and helper output before finding that nothing had
changed since the session before. This prints, in about 1,000 characters,
which inputs moved since the previous session's end commit, so a session can
go straight to the work the change opens (or to its stop statement with that
evidence) instead of re-deriving it lane by lane.

It reads only git history and the files of the ops branch; it writes nothing.
Usage (in /tmp/loop): python3 ops/tools/since_last.py [--run RUN]
Gmail, Search Console and the live site are not visible here: the monitor
pass and the routine-fire payload remain their sources.
"""
import json, subprocess, sys, datetime

def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout

def load_at(rev, path):
    try:
        return json.loads(git("show", f"{rev}:{path}"))
    except Exception:
        return None

run = sys.argv[sys.argv.index("--run") + 1] if "--run" in sys.argv else ""
log = git("log", "--format=%H|%cI|%s", "-200").splitlines()
end = None
for line in log:
    h, t, s = line.split("|", 2)
    if s.startswith("loop: ") and " end:" in s and (not run or run not in s):
        end = (h, t, s)
        break
if not end:
    print(json.dumps({"error": "no earlier end commit in the last 200"}))
    sys.exit(0)
h, t, s = end
newer = []
for line in log:
    hh, tt, ss = line.split("|", 2)
    if hh == h:
        break
    if run and run in ss:
        continue
    newer.append(f"{tt[:16]}Z {ss[:90]}")

out = {"previous_end": {"utc": t[:16] + "Z", "commit": h[:7], "subject": s[:120]},
       "commits_by_others_since": newer[:8]}

L0, L1 = load_at(h, "ops/esc-tour-loop.json"), load_at("HEAD", "ops/esc-tour-loop.json")
C0, C1 = load_at(h, "ops/cloud.json"), load_at("HEAD", "ops/cloud.json")
S0, S1 = load_at(h, "ops/state.json"), load_at("HEAD", "ops/state.json")
G0, G1 = load_at(h, "ops/growth.json"), load_at("HEAD", "ops/growth.json")

ch = {}
if L0 and L1:
    od0, od1 = L0.get("owner_decisions", []), L1.get("owner_decisions", [])
    if len(od1) != len(od0):
        ch["owner_decisions_new"] = len(od1) - len(od0)
    q0 = {x.get("id"): x.get("status") for x in L0.get("queue", [])}
    moved = [f"{x.get('id')}:{q0.get(x.get('id'))}->{x.get('status')}" for x in L1.get("queue", [])
             if q0.get(x.get("id")) != x.get("status")]
    if moved:
        ch["queue_status_changes"] = moved[:10]
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    came_due = [x.get("id") for x in L1.get("queue", [])
                if x.get("not_before_utc") and t[:16] + "Z" < x["not_before_utc"] <= now]
    if came_due:
        ch["dates_passed_since"] = came_due
    o0, o1 = L0.get("owner_review_needed", []), L1.get("owner_review_needed", [])
    if json.dumps(o0, sort_keys=True) != json.dumps(o1, sort_keys=True):
        ch["owner_review_needed_changed"] = f"{len(o0)} -> {len(o1)} lines"
if C0 and C1:
    m0, m1 = C0.get("metrics", {}), C1.get("metrics", {})
    if m0.get("last_utc") != m1.get("last_utc"):
        ch["monitor_read"] = f"{m0.get('last_utc')} -> {m1.get('last_utc')}"
    for k in ("tour_requests", "tour_form_views"):
        if json.dumps(m0.get(k), sort_keys=True) != json.dumps(m1.get(k), sort_keys=True):
            ch[k] = "changed (read the file)"
    if json.dumps(C0.get("inquiries"), sort_keys=True) != json.dumps(C1.get("inquiries"), sort_keys=True):
        ch["inquiries"] = "changed (read the file)"
    sb0, sb1 = C0.get("scoreboard", {}), C1.get("scoreboard", {})
    if json.dumps(sb0, sort_keys=True) != json.dumps(sb1, sort_keys=True):
        ch["scoreboard"] = "changed (outcomes --days 7)"
if S0 and S1 and json.dumps(S0, sort_keys=True) != json.dumps(S1, sort_keys=True):
    keys = [k for k in set(S0) | set(S1) if json.dumps(S0.get(k), sort_keys=True) != json.dumps(S1.get(k), sort_keys=True)]
    ch["operator_state_keys_changed"] = sorted(keys)[:10]
if G0 and G1 and json.dumps(G0, sort_keys=True) != json.dumps(G1, sort_keys=True):
    ch["growth_json"] = "changed"
out["changed"] = ch or "nothing in the ops files since the previous end commit"
# 20 Dec 2026 (lab, lens operations): a session at 16:1xZ found the pages of a package merged at 15:30Z
# answering 404 and spent several reads establishing that the publish-after-merge task simply had not run
# yet (it deploys at about :31). One read-only ls-remote answers it: is main ahead of the commit live.json
# records as deployed? Pages added by the newer commits are then expected to 404 until that task runs.
try:
    L = json.load(open("ops/live.json"))
    head = (git("ls-remote", "origin", "refs/heads/main").split() or [""])[0]
    out["deploy"] = {"main_head": head[:7], "live_main": (L.get("main") or "")[:7],
                     "live_published_utc": L.get("published_utc"),
                     "main_ahead_of_live": bool(head) and head != L.get("main"),
                     "read": "main_ahead_of_live true: pages from the newer merges 404 until 'ESCG publish after merge' deploys "
                             "(it has run at about :31 past the hour after a merge); not a site defect on its own"}
except Exception as e:
    out["deploy"] = {"error": str(e)[:120]}
out["not_visible_here"] = "Gmail, Search Console beyond the payload, the live site itself, open PR states: check those that your work needs"
print(json.dumps(out, indent=1, ensure_ascii=False))
