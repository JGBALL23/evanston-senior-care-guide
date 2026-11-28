#!/usr/bin/env python3
"""Builds loopctl v4.8.1 from v4.8 (md5 780a7f4e...). Usage: patch_v481.py IN OUT

Three faults of record keeping found in the live test of 28 Nov 2026 (17:42Z onward). None changes what work is
eligible, when a session may stop or when Make starts one.

1. Discovery and project-step results were cut at 1,500 characters: three of eight discovery results lost their last
   candidates and their conclusion. They are now kept to 4,000.
2. A result given as --result "..." passes through the shell: "$0" became "/bin/bash" in the assets result
   (cse_014eaiScQoNnzT7YjNGcmn7R). --result-file FILE reads the text from a file, and a --result that shows the
   marks of shell expansion is refused before anything is recorded.
3. Four results carried a clock window written by the worker that ran past the end of its own session
   ("18:10-18:25Z" in a session that ended 18:09Z). The method text now asks for dates only: the helper stamps
   the time itself.
"""
import sys

src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding="utf-8").read()


def rep(old, new, count=1):
    global t
    assert t.count(old) == count, (old[:90], t.count(old))
    t = t.replace(old, new)


# ------------------------------------------------------------------------------------------------ header
rep('''  project-discover LENS --result TEXT [--from FILE]
''', '''  project-discover LENS --result-file FILE [--from FILE]
''')
rep('''  project-step ID --run RUN --result TEXT --new-evidence NEXT [--resume-when UTC] [--lane STAGE]
''', '''  project-step ID --run RUN --result-file FILE --new-evidence NEXT [--resume-when UTC] [--lane STAGE]
''')
rep('''                                    same session or for a lens examined inside its cadence
''', '''                                    same session or for a lens examined inside its cadence
  Any command that takes --result TEXT also takes --result-file FILE (the text is read from the file). Use
  the file for anything longer than a line or holding a dollar sign: inside --result "..." the shell rewrites
  "$0", "$1,200" and backticks before the helper sees them (28 Nov 2026: "$0" was recorded as "/bin/bash").
  A --result that shows such a rewrite is refused with exit 5 and nothing is recorded.
''')

# -------------------------------------------------------------------------------------------- method text
rep('''"project-discover <lens id> --from FILE --result \\"<sources read with dates; the candidates; why this one>\\". "''',
    '''"project-discover <lens id> --from FILE --result-file RESULT.txt (the sources you read, each with its date; "
    "the candidates; why this one). "''')
rep('''    "project waits only for a named event outside your control. If none qualifies: project-discover <lens id> "
    "--result \\"<sources read with dates; each candidate and why it failed>\\". That is a complete result: never "
    "stretch a weak finding into a project. Legitimate waits stay as they are: a measurement that needs time, a "
    "decision that is Joseph's, a source you cannot read.")''',
    '''    "project waits only for a named event outside your control. If none qualifies: project-discover <lens id> "
    "--result-file RESULT.txt (the sources you read, each with its date; each candidate and why it failed). That "
    "is a complete result: never stretch a weak finding into a project. Write the result to a file (up to 4,000 "
    "characters are kept): name only sources you opened in this session, give dates and no clock times (the "
    "helper stamps the time), and write figures exactly as the source shows them. Legitimate waits stay as they "
    "are: a measurement that needs time, a decision that is Joseph's, a source you cannot read.")''')

# ------------------------------------------------------------------------------------------- the argument
rep('''    p.add_argument("--result", default="")
''', '''    p.add_argument("--result", default="")
    p.add_argument("--result-file", dest="result_file")
''')
rep('''    a = p.parse_args()

    now = parse_ts(a.now) if a.now else dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
''', '''    a = p.parse_args()

    if a.result_file:
        try:
            with open(a.result_file, encoding="utf-8") as fh:
                a.result = fh.read()
        except (OSError, UnicodeDecodeError) as e:
            fail("cannot read --result-file %s: %s" % (a.result_file, e))
    elif RESULT_SHELL_MARKS.search(a.result or ""):
        fail("the shell changed your --result text before the helper saw it (a dollar sign was expanded: an amount "
             "lost its leading figure or became the shell's own name). Nothing was recorded. Write the text to a "
             "file and pass --result-file FILE.", 5)

    now = parse_ts(a.now) if a.now else dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
''')
rep('''def short(value, n=110):
''', '''# What "$0", "$1,200" or "$5.50" leave behind inside a double-quoted shell argument.
RESULT_SHELL_MARKS = re.compile(r"(?:^|[\\s(])(?:-?/(?:usr/)?bin/(?:ba|da|z)?sh\\b|,\\d{3}\\b|\\.\\d{2}\\b)")
PD_RESULT_KEEP = 4000


def short(value, n=110):
''')

# ------------------------------------------------------------------------------------------ what is kept
rep('''                 "result": short(a.result, 1500)}
''', '''                 "result": short(a.result, PD_RESULT_KEEP)}
''')
rep('''"result": short(a.result, 1500),
                                        "stage": a.lane or p.get("stage")})''',
    '''"result": short(a.result, PD_RESULT_KEEP),
                                        "stage": a.lane or p.get("stage")})''')

rep('''            fail("usage: project-discover LENS --result TEXT [--from FILE]; lenses: "''',
    '''            fail("usage: project-discover LENS --result-file FILE [--from FILE]; lenses: "''')

open(dst, "w", encoding="utf-8").write(t)
print("written", dst, len(t.splitlines()), "lines")
