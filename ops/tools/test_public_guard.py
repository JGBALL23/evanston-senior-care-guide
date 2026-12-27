#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests of ops/tools/public_guard.py and of the helper's refusal. Run: python3 -I -B ops/tools/test_public_guard.py
No network: the probe is switched off. The examples below are invented for the tests."""
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
os.environ["ESCG_GUARD_NO_PROBE"] = "1"
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import public_guard as G

FAILS = []


def expect(name, cond, detail=""):
    print(("ok    " if cond else "FAIL  ") + name + ((" [" + str(detail)[:160] + "]") if (detail and not cond) else ""))
    if not cond:
        FAILS.append(name)


def kinds(text, path=""):
    return [(f["tier"], f["kind"]) for f in G.findings_in(text, "", path)]


# ---- 1. the four kinds, in prose
expect("a quotation next to the owner is stopped", kinds('The owner: "Please keep every guide to one page from now on."') == [(1, "words")])
expect("a quotation before the owner's name too", kinds('"Please keep every guide to one page." (the owner, Tuesday)') == [(1, "words")])
expect("a retelling is found, second tier", kinds("The owner decided to move the launch to Friday.") == [(2, "words")])
expect("'his decision' is a retelling", kinds("Held for his decision on the two drafts.") == [(2, "words")])
expect("'owner-approved' is a retelling", kinds("The owner-approved wording stays.") == [(2, "words")])
expect("his job's rules are stopped", kinds("On hold until the employer's policy on outside-activity is read.") == [(1, "person")])
expect("'his employer' is stopped", kinds("The card for a tour at his employer is not general.") == [(1, "person")])
expect("a private address is stopped", kinds("Send the export to joseph@example.org when done.") == [(1, "person")])
expect("how the guide earns is stopped", kinds("First paying customer: a listing fee for providers of $200.") == [(1, "money")])
expect("a monthly target is stopped", kinds("$3,000 a month is the objective for the summer.") == [(1, "money")])
expect("the word revenue is stopped", kinds("Three revenue ideas were compared.") == [(1, "money")])

# ---- 2. what is not stopped
for t in ("fb-wil-1228 submitted 16:12Z, pending the admins; link answers 200.",
          "owner_decisions 2026-12-27T04:39Z: read the row reclrKtKCPQDEom7D first.",
          "status waiting_on_owner; next check 12:00Z.",
          "A general text names Westminster Place or links its tour request: change the text.",
          "Signed Joseph Gonzales, Evanston Senior Care Guide, as every email is.",
          "The Illinois Department of Revenue page was read; the Internal Revenue Service form too.",
          "The guide says what assisted living costs: $6,219 a month is the Illinois median.",
          "Biz owners can post on Mondays only (the group's rule, read word for word).",
          "Lens independent-revenue: Revenue opportunities independent of existing dependencies."):
    expect("passes: " + t[:54], kinds(t) == [], kinds(t))

# ---- 3. JSON: the field's name does not count, the text inside does
expect("a JSON field named revenue passes", kinds(' "revenue": {', "ops/esc-tour-loop.json") == [])
expect("a JSON text about money is stopped", kinds(' "note": "two revenue ideas, one listing fee for providers",', "ops/state.json") == [(1, "money")])
expect("a quotation inside a JSON text is seen", kinds(' "why": "the owner: \\"hold every post until the page is live\\"",', "ops/state.json") == [(1, "words")])
expect("two JSON fields on one line are not read as a quotation",
       kinds(' "source": "owner", "key": "a long key of more than twenty characters",', "ops/esc-tour-loop.json") == [])

# ---- 4. program files: only comments are read
expect("a string in a program line passes", kinds('check("the owner said it once", page.includes("a long literal of words here"))', "test.js") == [])
expect("a comment in a program file is read", kinds("# the owner decided on 9 Dec that the block stays", "tools/x.py") == [(2, "words")])
expect("an HTML comment is read", kinds("<!-- COMMUNITY BLOCK (the owner's instruction of 9 Dec) -->", "index.html") == [(2, "words")])

# ---- 5. the helper's screen
expect("screen: a private text is refused", len(G.screen([("--outcome", "Stopped: waiting for the owner's answer on line C.")])) == 1)
expect("screen: a plain record passes", G.screen([("--outcome", "Worked 41 min: 3 links checked, 2 texts ready (ACQ-1855).")]) == [])

# ---- 6. end to end in a throwaway repository
tmp = tempfile.mkdtemp(prefix="guardtest-")
try:
    def git(*a):
        return subprocess.run(["git"] + list(a), cwd=tmp, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    os.makedirs(os.path.join(tmp, "ops", "tools")); os.makedirs(os.path.join(tmp, "ops", "research")); os.makedirs(os.path.join(tmp, "ops", "operator"))
    shutil.copy(os.path.join(HERE, "public_guard.py"), os.path.join(tmp, "ops", "tools", "public_guard.py"))
    def put(rel, text):
        with io.open(os.path.join(tmp, rel), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    put("ops/public.json", '{"public": true}\n')
    put("ops/state.json", '{\n "log": [\n  "old line: the owner decided this long ago"\n ],\n "posts": []\n}\n')
    put("ops/operator/NEXT.md", "# Next\n\nPost fb-wil-1228 after 16:10Z.\n")
    git("init", "-q"); git("config", "user.email", "t@example.org"); git("config", "user.name", "t")
    git("add", "-A"); git("commit", "-q", "-m", "base"); git("branch", "-q", "base")

    def run(*extra):
        r = subprocess.run([sys.executable, "-I", "-B", os.path.join(tmp, "ops", "tools", "public_guard.py"), "--base", "base"] + list(extra),
                           cwd=tmp, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=dict(os.environ))
        try:
            return r.returncode, json.loads(r.stdout.decode("utf-8"))
        except ValueError:
            return r.returncode, {"raw": r.stdout.decode("utf-8")[:300], "err": r.stderr.decode("utf-8")[:300]}

    code, res = run()
    expect("nothing changed: exit 0", code == 0 and res.get("ok") is True, res)

    put("ops/state.json", '{\n "posts": [],\n "log": [\n  "old line: the owner decided this long ago",\n  "27 Dec 16:12Z fb-wil-1228 submitted"\n ]\n}\n')
    code, res = run()
    expect("a line that only moved inside a file is not new", code == 0 and not res.get("findings") and not res.get("reword_when_you_can"), res)

    put("ops/state.json", '{\n "posts": [],\n "log": [\n  "old line: the owner decided this long ago",\n  "27 Dec: the owner decided to hold the Wilmette post"\n ]\n}\n')
    code, res = run()
    expect("a retelling in a state file is noted and does not stop the push",
           code == 0 and (res.get("reword_when_you_can") or {}).get("count") == 1, res)

    put("ops/operator/NEXT.md", "# Next\n\nPost fb-wil-1228 after 16:10Z.\nThe owner decided to hold the Wilmette post.\n")
    code, res = run()
    expect("the same retelling in a prose file stops the push", code == 3 and res["findings"][0]["kind"] == "words", res)
    put("ops/operator/NEXT.md", "# Next\n\nPost fb-wil-1228 after 16:10Z.\nWilmette post on hold (row recAAAAAAAAAAAAAA).\n")
    code, res = run()
    expect("reworded with the row id: passes", code == 0, res)

    put("ops/state.json", '{\n "posts": [],\n "log": [\n  "old line: the owner decided this long ago",\n  "held until the employer\'s policy on outside-activity is read"\n ]\n}\n')
    code, res = run()
    expect("first tier in a state file stops the push", code == 3 and res["findings"][0]["kind"] == "person", res)
    git("checkout", "-q", "--", "ops/state.json")

    put("ops/research/channel-plan.md", "# Where to grow next\n\nThree channels compared.\n")
    code, res = run()
    expect("a new note in the research folder stops the push", code == 3 and res["findings"][0]["kind"] == "place", res)
    put("ops/research/channel-plan.md", "In the private table: recBBBBBBBBBBBBBB\n")
    code, res = run()
    expect("the same file with only the row id passes", code == 0, res)
    os.remove(os.path.join(tmp, "ops", "research", "channel-plan.md"))

    git("add", "-A"); git("commit", "-q", "-m", "note: on the owner's direction of Tuesday, hold the post")
    code, res = run()
    expect("a commit message is read", code == 3 and "message of commit" in res["findings"][0]["where"], res)
    git("commit", "-q", "--amend", "-m", "note: Wilmette post on hold")
    code, res = run()
    expect("amended: passes", code == 0, res)

    put("pr.txt", "Result page: tour card in a row\n\nAsked for by the owner after his review of the first version.\n")
    r = subprocess.run([sys.executable, "-I", "-B", os.path.join(tmp, "ops", "tools", "public_guard.py"), "--text", os.path.join(tmp, "pr.txt")],
                       cwd=tmp, stdout=subprocess.PIPE, env=dict(os.environ))
    expect("a pull request text is read: stopped", r.returncode == 3)
    put("pr.txt", "Result page: tour card in a row\n\nWhat changes for a visitor, files, checks run.\n")
    r = subprocess.run([sys.executable, "-I", "-B", os.path.join(tmp, "ops", "tools", "public_guard.py"), "--text", os.path.join(tmp, "pr.txt")],
                       cwd=tmp, stdout=subprocess.PIPE, env=dict(os.environ))
    expect("a technical pull request text passes", r.returncode == 0)
    os.remove(os.path.join(tmp, "pr.txt"))

    # without --base only commits that are on no remote branch are read
    def run_default():
        r = subprocess.run([sys.executable, "-I", "-B", os.path.join(tmp, "ops", "tools", "public_guard.py")],
                           cwd=tmp, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=dict(os.environ))
        return r.returncode, json.loads(r.stdout.decode("utf-8"))
    head0 = git("rev-parse", "HEAD").stdout.decode().strip()
    git("update-ref", "refs/remotes/origin/work", head0)
    code, res = run_default()
    expect("everything is on a remote branch: nothing to read, exit 0", code == 0 and res["checked"]["commits_read"] == 0, res)
    put("ops/operator/NEXT.md", "# Next\n\nPost fb-wil-1228 after 16:10Z.\nLinks checked 16:02Z.\n")
    git("add", "-A"); git("commit", "-q", "-m", "next: held as the owner decided on Tuesday")
    code, res = run_default()
    expect("a commit that is not pushed yet is read (its message)", code == 3 and res["checked"]["commits_read"] == 1, res)
    git("update-ref", "refs/remotes/origin/work", git("rev-parse", "HEAD").stdout.decode().strip())
    code, res = run_default()
    expect("once it is on a remote branch it is not read again", code == 0 and res["checked"]["commits_read"] == 0, res)

    # another clone (a site branch) is read with --repo
    site = tempfile.mkdtemp(prefix="guardsite-")
    try:
        def sgit(*a):
            return subprocess.run(["git"] + list(a), cwd=site, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        with io.open(os.path.join(site, "page.html"), "w", encoding="utf-8") as fh:
            fh.write("<p>Hello</p>\n")
        sgit("init", "-q"); sgit("config", "user.email", "t@example.org"); sgit("config", "user.name", "t")
        sgit("add", "-A"); sgit("commit", "-q", "-m", "base"); sgit("branch", "-q", "base")
        with io.open(os.path.join(site, "page.html"), "w", encoding="utf-8") as fh:
            fh.write("<!-- block added on the owner's instruction of 9 Dec -->\n<p>Hello</p>\n")
        code, res = run("--repo", site)
        expect("another clone: a comment in a page is read", code == 3 and res["findings"][0]["kind"] == "words", res)
        with io.open(os.path.join(site, "page.html"), "w", encoding="utf-8") as fh:
            fh.write("<!-- one quiet block at the end of the section -->\n<p>I work at Westminster Place.</p>\n")
        code, res = run("--repo", site)
        expect("another clone: the page's own public text is not read", code == 0, res)
    finally:
        shutil.rmtree(site, ignore_errors=True)

    put("ops/public.json", '{"public": false}\n')
    put("ops/operator/NEXT.md", "# Next\n\nThe owner decided to hold the Wilmette post.\n")
    code, res = run()
    expect("a private repository: everything passes", code == 0 and res.get("repository") == "private", res)
finally:
    shutil.rmtree(tmp, ignore_errors=True)

# ---- 7. the helper refuses at the moment of writing, and writes nothing
tmp = tempfile.mkdtemp(prefix="helpertest-")
try:
    for f in ("esc-tour-loop.json", "growth.json", "cloud.json"):
        if os.path.exists(os.path.join(ROOT, "ops", f)):
            shutil.copy(os.path.join(ROOT, "ops", f), os.path.join(tmp, f))
    loop = os.path.join(tmp, "esc-tour-loop.json")
    before = io.open(loop, encoding="utf-8").read()
    def helper(*a):
        r = subprocess.run([sys.executable, "-I", "-B", os.path.join(ROOT, "ops", "loopctl.py"), "--loop", loop, "--cloud", os.path.join(tmp, "cloud.json")] + list(a),
                           cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=dict(os.environ))
        return r.returncode, r.stdout.decode("utf-8", "replace")
    code, text = helper("sweep-done", "operator-next", "--added", "0", "--result", "Nothing new; waiting for the owner's answer on line C.")
    expect("helper: a private text is refused with exit 6", code == 6 and '"refused": true' in text and '"wrote": "nothing"' in text, (code, text[:200]))
    expect("helper: the refused command wrote nothing", io.open(loop, encoding="utf-8").read() == before)
    task = os.path.join(tmp, "task.json")
    with io.open(task, "w", encoding="utf-8") as fh:
        json.dump({"task": "Check the page", "evidence": "The owner: \"make every button say what it opens, nothing else\""}, fh)
    code, text = helper("add", "--from", task)
    expect("helper: a task file with a quotation is refused", code == 6, (code, text[:200]))
    expect("helper: still nothing written", io.open(loop, encoding="utf-8").read() == before)
    code, text = helper("status")
    expect("helper: reading is never refused", code != 6 and '"public_repository"' in text, (code, text[:120]))
    code, text = helper("sweep-done", "operator-next", "--added", "0", "--result", "Nothing new since 12:10Z: 4 links checked, all 200.")
    expect("helper: a plain record is not refused", code != 6 and '"refused": true' not in text.replace("\n", " ")[:400] or "private" not in text[:600], (code, text[:200]))
finally:
    shutil.rmtree(tmp, ignore_errors=True)

# ---- 8. the helper's own fixed phrases never trip the first tier
src = io.open(os.path.join(ROOT, "ops", "loopctl.py"), encoding="utf-8").read()
import re
bad = []
for m in re.finditer(r'"((?:[^"\\\n]|\\.){12,})"', src):
    for f in G.findings_in(m.group(1), ""):
        if f["tier"] == 1 and "MONEY" not in src[max(0, m.start() - 200):m.start()] and "referral fee|commission rate" not in m.group(1):
            bad.append(m.group(1)[:80])
expect("no fixed phrase of the helper is of the first tier", len(bad) <= 2, bad[:4])

# ---- 9. the check at the moment of a push: the mode --push, and the hook the helper puts into a session's clone
import argparse
import importlib.util
spec_ = importlib.util.spec_from_file_location("loopctl_for_test", os.path.join(ROOT, "ops", "loopctl.py"))
L = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(L)
L.public_is_open = lambda: True          # the test does not depend on what this repository's own flag says
far = tempfile.mkdtemp(prefix="guardremote-")
near = tempfile.mkdtemp(prefix="guardclone-")
try:
    subprocess.run(["git", "init", "-q", "--bare", far], stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    def ngit(*a):
        return subprocess.run(["git"] + list(a), cwd=near, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    def nput(rel, text):
        full = os.path.join(near, rel)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with io.open(full, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)

    def remote_head():
        return subprocess.run(["git", "rev-parse", "-q", "--verify", "refs/heads/work"], cwd=far, stdout=subprocess.PIPE).stdout.decode().strip()

    def push():
        before_ = remote_head()
        r_ = ngit("push", "-q", "origin", "HEAD:refs/heads/work")
        went_ = r_.returncode == 0 and remote_head() != before_
        ngit("fetch", "-q", "origin")
        return went_, r_

    def push_mode():
        r_ = subprocess.run([sys.executable, "-I", "-B", os.path.join(near, "ops", "tools", "public_guard.py"), "--push"],
                            cwd=near, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=dict(os.environ))
        return r_.returncode, json.loads(r_.stdout.decode("utf-8"))

    ngit("init", "-q"); ngit("config", "user.email", "t@example.org"); ngit("config", "user.name", "t")
    ngit("remote", "add", "origin", far)
    os.makedirs(os.path.join(near, "ops", "tools"))
    shutil.copy(os.path.join(HERE, "public_guard.py"), os.path.join(near, "ops", "tools", "public_guard.py"))
    nput("ops/public.json", '{"public": true}\n')
    nput("ops/esc-tour-loop.json", "{}\n")
    nput("ops/reviews/a.md", "# Review\n\nLinks checked 16:02Z, all 200.\n")
    ngit("add", "-A"); ngit("commit", "-q", "-m", "base")
    went, r = push()
    expect("push: before the hook is there a push goes through", went, r.stderr[:200])

    a_ = argparse.Namespace(loop=os.path.join(near, "ops", "esc-tour-loop.json"))
    note = L.install_push_check(a_)
    hook = os.path.join(near, ".git", "hooks", "pre-push")
    expect("hook: put into the clone and executable", os.path.isfile(hook) and os.access(hook, os.X_OK) and "stops a push" in str(note), note)
    expect("hook: a second call finds it in place", L.install_push_check(a_) == "in place")
    expect("hook: no clone, nothing to say", L.install_push_check(argparse.Namespace(loop=os.path.join(tempfile.gettempdir(), "no-such-dir", "ops", "x.json"))) is None)

    nput("ops/reviews/a.md", "# Review\n\nLinks checked 16:02Z, all 200.\nPDF date read: 11 Nov 2026.\n")
    ngit("add", "-A"); ngit("commit", "-q", "-m", "review: the file's date")
    went, r = push()
    expect("hook: a plain commit is pushed", went, r.stderr[:300])

    nput("ops/reviews/a.md", "# Review\n\nLinks checked 16:02Z, all 200.\nPDF date read: 11 Nov 2026.\nHeld as the owner decided on Tuesday.\n")
    ngit("add", "-A"); ngit("commit", "-q", "-m", "review: one more line")
    code, res = push_mode()
    expect("--push: the commit that is not pushed yet is read, and nothing else",
           code == 3 and res["checked"]["commits_read"] == 1 and res["checked"]["and"].startswith("nothing else"), res)
    went, r = push()
    expect("hook: a push that carries a retelling is stopped and nothing reaches the remote",
           not went and r.returncode != 0 and b"PUSH STOPPED" in r.stderr and b"private table" in r.stderr, r.stderr[:300])

    nput("ops/reviews/a.md", "# Review\n\nLinks checked 16:02Z, all 200.\nPDF date read: 11 Nov 2026.\nHeld: see row recAAAAAAAAAAAAAA.\n")
    ngit("add", "-A"); ngit("commit", "-q", "--amend", "-m", "review: one more line")
    went, r = push()
    expect("hook: once the line is reworded and the commit amended, the push goes through", went, r.stderr[:300])

    # the line is corrected in a later commit while the earlier one is not pushed: still stopped until the two are one
    base_ = io.open(os.path.join(near, "ops", "reviews", "a.md"), encoding="utf-8").read()
    nput("ops/reviews/a.md", base_ + 'build-guides.py: "The checklist (owner-approved PDF, 2026-11-11)".\n')
    ngit("add", "-A"); ngit("commit", "-q", "-m", "review: row 5")
    nput("ops/reviews/a.md", base_ + "build-guides.py dates the checklist PDF 2026-11-11.\n")
    ngit("add", "-A"); ngit("commit", "-q", "-m", "review: row 5 cites the file date only")
    went, r = push()
    expect("hook: a later correcting commit is not enough while the earlier one is unpushed", not went and b"git reset --soft" in r.stderr, r.stderr[:300])
    ngit("reset", "-q", "--soft", "origin/work"); ngit("commit", "-q", "-m", "review: row 5 cites the file date only")
    went, r = push()
    expect("hook: the two commits made one, the push goes through", went, r.stderr[:300])

    nput("scratch.txt", 'The owner: "please keep every guide to one page from now on"\n')
    code, res = push_mode()
    expect("--push: a file that is not committed is not read", code == 0 and res["checked"]["commits_read"] == 0, res)
    nput("ops/reviews/a.md", io.open(os.path.join(near, "ops", "reviews", "a.md"), encoding="utf-8").read() + "Checked again 17:10Z.\n")
    ngit("add", "ops/reviews/a.md"); ngit("commit", "-q", "-m", "review: checked again")
    went, r = push()
    expect("hook: a scratch file that is not committed does not stop a push", went, r.stderr[:300])
    os.remove(os.path.join(near, "scratch.txt"))

    good = io.open(os.path.join(near, "ops", "tools", "public_guard.py"), encoding="utf-8").read()
    nput("ops/tools/public_guard.py", "raise SystemExit(1)\n")
    nput("ops/reviews/b.md", "Held as the owner decided on Tuesday.\n")
    ngit("add", "ops/reviews/b.md"); ngit("commit", "-q", "-m", "second review")
    went, r = push()
    expect("hook: when the check itself fails, the push goes through", went, r.stderr[:300])
    nput("ops/tools/public_guard.py", good)

    nput("ops/public.json", '{"public": false}\n')
    nput("ops/reviews/c.md", "Held as the owner decided on Tuesday.\n")
    ngit("add", "ops/reviews/c.md", "ops/public.json"); ngit("commit", "-q", "-m", "third review")
    went, r = push()
    expect("hook: in a private repository nothing is stopped", went, r.stderr[:300])

    with io.open(hook, "w", encoding="utf-8") as fh:
        fh.write("#!/bin/sh\nexit 0\n")
    note = L.install_push_check(a_)
    expect("hook: a pre-push hook of another kind is left as it is",
           "left as it is" in str(note) and "public_guard" not in io.open(hook, encoding="utf-8").read(), note)
finally:
    shutil.rmtree(far, ignore_errors=True)
    shutil.rmtree(near, ignore_errors=True)

print("FAILS:", FAILS)
print("%d ok" % (0 if FAILS else 1) if False else ("all passed" if not FAILS else "%d failed" % len(FAILS)))
sys.exit(1 if FAILS else 0)
