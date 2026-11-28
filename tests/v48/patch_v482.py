#!/usr/bin/env python3
"""Builds loopctl v4.8.2 from v4.8.1 (md5 b1eb8bbb...). Usage: patch_v482.py IN OUT

v4.8 allowed one discovery per session and gave the reason of 27 Nov 2026 (thirteen frontier questions answered
in 29 minutes from an open list). The live test of 28 Nov 2026 did not bear that rule out: six lenses that held
no project took one to four minutes each whether or not they had a session to themselves, and the rule cost six
session starts in seventeen minutes and every start the controller allows in an hour (8 of 8 in the 18:00 hour).
A restriction that buys nothing is removed:

  - after a result of NO PROJECT the same session may take the next due lens;
  - after a PROJECT is found the session develops it, and the remaining lenses go to the next session
    (that part of the rule did its work: sessions 1 and 2 built what they found);
  - nothing forces a session on: one recorded discovery still satisfies the close, as before.

Unchanged: the lenses and their cadences, the usage reserve, the order (project steps and frontier questions
first), the close gates, every wait and switch.
"""
import sys

src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding="utf-8").read()


def rep(old, new, count=1):
    global t
    assert t.count(old) == count, (old[:90], t.count(old))
    t = t.replace(old, new)


# ------------------------------------------------------------------------------------------------ header
rep('''                                    it records why this evidence holds none. Exit 5 for a second one in the
                                    same session or for a lens examined inside its cadence
''', '''                                    it records why this evidence holds none. After a result of no project
                                    the same session may take the next due lens. Exit 5 once the session has
                                    found a project (it develops that one; the next session takes the next
                                    lens) or for a lens examined inside its cadence
''')

# -------------------------------------------------------------------------------------------- method text
rep('''    "PROJECT DISCOVERY: one assignment per session, worked deeply. Its result is a growth project, or a documented "
    "reason why this evidence holds none today. (1)''', '''    "PROJECT DISCOVERY: one lens at a time, worked deeply. Its result is a growth project, or a documented "
    "reason why this evidence holds none today. (1)''')
rep('''"helper stamps the time), and write figures exactly as the source shows them. Legitimate waits stay as they "
    "are: a measurement that needs time, a decision that is Joseph's, a source you cannot read.")''',
    '''"helper stamps the time), and write figures exactly as the source shows them. After a result of no project, "
    "take the next due lens (lenses_due_left) in this same session while time remains: a new session for every "
    "empty lens spends starts on minutes of work. After you find a project, develop it and leave the remaining "
    "lenses to the next session. Legitimate waits stay as they are: a measurement that needs time, a decision "
    "that is Joseph's, a source you cannot read.")''')

# --------------------------------------------------------------------------------------------------- view
rep('''    BOUNDS: one lens per cadence (the evidence has to have had time to change); one assignment per session
    (due is false for the run that recorded one, so that it develops what it found; the next session takes
    the next lens at once). A failed project reopens the lens examined longest ago for its replacement.
    Read only."""''', '''    BOUNDS: one lens per cadence (the evidence has to have had time to change). due is false for the run
    that has recorded a discovery, so nothing forces it on. A run whose discoveries found no project may take
    the next due lens (may_continue); a run that found a project develops it and the next session takes the
    next lens. A failed project reopens the lens examined longest ago for its replacement. Read only."""''')
rep('''    first = due_l[0] if due_l else None
    for_me = starts and not mine
    return {"enabled": enabled, "due": for_me, "starts_sessions": starts, "waiting_for": why_not,
            "this_session": len(mine),
            "lens": ({"id": first["id"], "name": first.get("name"), "evidence": first.get("evidence"),
                      "question": first.get("question")} if (for_me and first) else None),
            "how": PD_HOW if for_me else None,''', '''    first = due_l[0] if due_l else None
    for_me = starts and not mine
    found_here = next((e.get("project") for e in mine if e.get("project")), None)
    may_go_on = bool(starts and mine and not found_here)
    show = for_me or may_go_on
    return {"enabled": enabled, "due": for_me, "starts_sessions": starts, "waiting_for": why_not,
            "this_session": len(mine), "found_here": found_here, "may_continue": may_go_on,
            "lens": ({"id": first["id"], "name": first.get("name"), "evidence": first.get("evidence"),
                      "question": first.get("question")} if (show and first) else None),
            "how": PD_HOW if show else None,''')
rep('''                        "result": short(e.get("result") or "", 240 if not for_me else 700)} for e in log[:3]],''',
    '''                        "result": short(e.get("result") or "", 240 if not show else 700)} for e in log[:3]],''')

# ------------------------------------------------------------------------------------------------ command
rep('''        if pdv["this_session"] > 0:
            out({"rejected": True, "reason": "this session has recorded its discovery assignment. One per session, so "
                 "that it is worked deeply (27 Nov 2026: thirteen questions were answered in 29 minutes when the "
                 "list was open-ended). Develop the project you found; the next session takes the next lens at once.",
                 "lenses_due": pdv["lenses_due"]}, 5)''', '''        if pdv.get("found_here"):
            out({"rejected": True, "reason": "this session found project %s through discovery: develop it (start "
                 "project:%s, then project-step). A project found is worked, not followed by a search for the "
                 "next one; the next session takes the next lens at once." % (pdv["found_here"], pdv["found_here"]),
                 "lenses_due": pdv["lenses_due"]}, 5)''')
rep('''                    "recorded: this evidence holds no project today. Do not start another discovery in this session; "
                    "close when nothing else is due for you, and the next session takes the next lens."})''',
    '''                    ("recorded: this evidence holds no project today. Lens %s is due: take it now in this session "
                     "if time remains (start discover:%s, then project-discover %s --result-file FILE); otherwise "
                     "close and the next session takes it." % (left[0], left[0], left[0])) if left else
                    "recorded: this evidence holds no project today. No lens is due any more: close when nothing "
                    "else is due for you."})''')

rep('''project-step %s --run %s --result ... "''', '''project-step %s --run %s --result-file FILE "''')

open(dst, "w", encoding="utf-8").write(t)
print("written", dst, len(t.splitlines()), "lines")
