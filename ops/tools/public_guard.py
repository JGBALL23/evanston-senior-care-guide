#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""public_guard.py: what must not reach this repository while anyone can read it.

Run it before every push, and on every text before it is posted here
(a pull request title and description, a comment, a commit message):

    python3 ops/tools/public_guard.py                     the commits of this clone that are on no remote branch yet
                                                          (their messages and what they add), and uncommitted work
    python3 ops/tools/public_guard.py --push              only what a push would send: those commits, without
                                                          uncommitted work (the mode of the pre-push hook)
    python3 ops/tools/public_guard.py --repo DIR          the same for another clone (a site branch)
    python3 ops/tools/public_guard.py --base REF          every commit after REF instead (for a look back; what is
                                                          already on GitHub cannot be taken back)
    python3 ops/tools/public_guard.py --text FILE         a text that is about to be posted ('-' reads standard input)
    python3 ops/tools/public_guard.py --state             is the repository public? (prints one line of JSON)

Exit 0: nothing found. Exit 3: findings, do not push and do not post.
Each finding names the line, the kind and what to do. The remedy is always
the same: the text goes into the private table as a row, and this
repository gets the row's id and nothing more.

FOUR KINDS ARE STOPPED
  words     what the owner says or decides: a quotation is stopped everywhere; a retelling is stopped
            in prose files, commit messages and texts to be posted, and noted (not stopped) in the
            state files, where the helper refuses it at the moment it is written
  person    the owner as a person: his job and its rules, private contact details
  money     how the guide earns or is meant to earn; targets, terms, paying relationships
  place     a new note in the folders kept for plans and research (a new .md or .txt file under
            ops/strategy or ops/research) and any addition to ops/GOVERNANCE.md or
            ops/procedure/owner-words.md; a line that only gives a row id is allowed there

WHAT IS STILL WRITTEN HERE: what was done and what was found. Item ids,
times, counts, links checked, statuses, the texts that go out to the public,
technical changes and their tests.

In program files (.py, .js, .html and the like) only comment lines are read.

WHAT THIS CANNOT DO. It reads words, not meaning. A plan written without any
of the words below passes. It lowers what reaches the repository; only a
private repository ends it. When the repository is private (ops/public.json
says so, or GitHub's own answer does) every check passes.

Standard library only. It reads the outgoing diff with git and changes nothing.
"""
import io
import json
import os
import re
import subprocess
import sys

REPO = "JGBALL23/evanston-senior-care-guide"
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
FLAG = os.path.join(ROOT, "ops", "public.json")
WORK = ROOT            # the clone whose outgoing changes are read (--repo DIR changes it)
MOST, NEWEST = 40, 10  # more than MOST commits "not on GitHub" means the clone cannot tell: read the NEWEST only
TOO_MANY = []
TABLE = "the private table 'Strategy (private)'"
REMEDY = ("Move this text into " + TABLE + " as a row (or add it to the row it belongs to), put the row's id "
          "(rec...) in its place, and run this again.")

# Files whose own text is the list of words: never read as findings.
SELF = ("ops/tools/public_guard.py", "ops/tools/test_public_guard.py")
# Folders and files kept for plans, research and the owner's words: no new prose.
PLACES_NEW_PROSE = ("ops/strategy/", "ops/research/")          # a new .md or .txt file here
PLACES_ANY = ("ops/GOVERNANCE.md", "ops/procedure/owner-words.md")  # any added line here
ROW_ID = re.compile(r"\brec[A-Za-z0-9]{14}\b")

# "Joseph Gonzales" in full is the public signature of the guide's emails and guides; it is not read as "the owner".
# "the owner" is the guide's owner. A law's "owner or operator", "the owner of the establishment", "a building owner"
# and the like are other people: they are not read.
OWNER = (r"(?:\b[Tt]he owner(?:'s|\u2019s)?(?! or operator| of (?:the|a|an|that|this|each|any) )(?![\w-])|"
         r"\bTHE OWNER(?:'S|\u2019S)?(?![\w-])|(?:^|[\s(\[])[Oo]wner:(?=\s)|"
         r"\b[Oo]wner(?:'s|\u2019s) (?=instruction|direction|decision|words|rule|review|approval|message|answer|correction|request)|"
         r"\bJoseph(?! Gonzales)(?:'s|\u2019s)?\b)")
CODE = (".py", ".js", ".mjs", ".cjs", ".sh", ".html", ".css", ".toml", ".yml", ".yaml")
COMMENT = re.compile(r"^\s*(?:#|//|/\*|\*|<!--)")
QUOTE = r"[\"\u201c\u201d][^\"\u201c\u201d\n]{20,}[\"\u201c\u201d]"
SAYS = (r"(?:said|says|wrote|writes|told|tells|asked|asks|wants|wanted|decided|decides|instructed|ordered|approved|"
        r"approves|rejected|chose|chooses|prefers|corrected|answered|replied|reviewed|will review|is reviewing|"
        r"does not want|doesn't want|has not (?:yet )?(?:decided|answered|approved|reviewed))")
# Fixed phrases the helper itself writes; they name a planning lens, not a plan.
ALLOW = ("Revenue opportunities independent of existing dependencies", "independent-revenue", "planner/revenue",
         "no revenue is recorded and the guide has no way of earning yet; revenue ideas and their figures are kept "
         "outside this public repository")
# The state files a helper writes line by line. In them the second tier is noted, not stopped.
STATE_FILES = ("ops/esc-tour-loop.json", "ops/state.json", "ops/growth.json", "ops/strategy/LEDGER.json",
               "ops/cloud.json", "ops/live.json", "ops/tag_ledger.json", "ops/decisions_evidence.json")
RULES = [
    (1, "words", "a quotation next to the owner's name", re.compile(
        OWNER + r"[^\n]{0,160}?" + QUOTE + r"|" + QUOTE + r"[^\n]{0,80}?" + OWNER)),
    (2, "words", "what the owner said or decided, retold", re.compile(
        OWNER + r"[^.\n]{0,50}?\b(?i:" + SAYS + r")\b")),
    (2, "words", "what the owner said or decided, retold", re.compile(
        r"\bthe owner(?:'s|\u2019s) (?:own )?(?:words?|message|instruction|instructions|direction|decision|decisions|"
        r"correction|corrections|approval|answer|reply|review|request|feedback|comments?|objection|go-ahead|say-so)\b|"
        r"\bhis (?:own words|instruction|instructions|direction|approval|correction|corrections|go-ahead|say-so|review list)\b|"
        r"\bowner[- ]approved\b|\bper (?:the owner|Joseph(?! Gonzales))\b|"
        r"\b(?:asked(?: for)?|requested|wanted|ordered|directed|instructed|told|reviewed|chosen|approved|decided|corrected|"
        r"rejected|held|released) by (?:the owner|Joseph(?! Gonzales))\b|"
        r"\b(?:waits?|waiting|held|on hold) (?:for|on|until) (?:his|the owner(?:'s|\u2019s)) "
        r"(?:word|approval|decision|review|answer|yes)\b", re.I)),
    (1, "person", "the owner's job or its rules", re.compile(
        r"\bemployer(?:'s|\u2019s)? (?:polic\w+|rules?|handbook|permission)|\boutside[- ]activit\w+|"
        r"\bconflict[- ]of[- ]interest (?:polic\w+|form|review)\b|"
        r"\b(?:his|the owner(?:'s|\u2019s)|Joseph(?:'s|\u2019s)) (?:job|shift|work schedule|supervisor|manager|boss|"
        r"promotion|salary|pay|workplace|employer|employment)\b", re.I)),
    (1, "person", "a private address of the owner", re.compile(
        r"\bjoseph@[\w.-]+|\bjgball\w*@[\w.-]+|\b(?:his|the owner(?:'s|\u2019s)) (?:personal|private|home) "
        r"(?:e-?mail|address|phone)", re.I)),
    (1, "money", "how the guide earns or is meant to earn", re.compile(
        r"(?<!Department of )(?<!Internal )(?<![-\w/])revenue\b(?! service| code| ruling| procedure)|\bmonetiz\w+|"
        r"\bpaying (?:customer|client|relationship|partner|sponsor|provider)s?\b|\bbusiness model\b|"
        r"\b(?:income|revenue|earnings?|profit) (?:target|goal|objective)s?\b|"
        r"\bJuly (?:2027 )?(?:objective|target|goal)\b|"
        r"\b(?:sponsor(?:ship)?|listing|placement|referral) (?:fee|price|rate|package|terms)s? "
        r"(?:for|to|we|offered|proposed|of \$)|\bwhat (?:a|the) (?:community|provider|business) (?:would|could|will) pay\b|"
        r"\$\s?\d[\d,]*(?:\s?(?:-|\u2013|to)\s?\$?\d[\d,]*)?\s*(?:a|per|/|each)\s*month\b[^\n]{0,60}\b(?:objective|target|goal|by July)",
        re.I)),
]


def sh(args, cwd=None):
    r = subprocess.run(["git"] + args, cwd=cwd or WORK, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return r.returncode, r.stdout.decode("utf-8", "replace")


def repo_state(probe=True):
    """'public', 'private' or 'unknown'. The flag file decides; GitHub's own answer can only add 'private'.
    probe=False reads the flag file only (the helper calls it on every command and must not wait on a network)."""
    flag = None
    try:
        with io.open(FLAG, encoding="utf-8") as fh:
            flag = json.load(fh).get("public")
    except Exception:
        flag = None
    if flag is False:
        return "private", "ops/public.json"
    if not probe or os.environ.get("ESCG_GUARD_NO_PROBE") == "1":
        return ("public", "ops/public.json") if flag is True else ("unknown", "treated as public")
    try:
        import urllib.request
        req = urllib.request.Request("https://api.github.com/repos/" + REPO,
                                     headers={"User-Agent": "escg-public-guard", "Accept": "application/vnd.github+json"})
        with urllib.request.urlopen(req, timeout=6) as r:
            body = json.loads(r.read().decode("utf-8", "replace"))
        if body.get("private") is True:
            return "private", "GitHub says so"
        if body.get("private") is False:
            return "public", "GitHub says so"
    except Exception:
        pass
    return ("public", "ops/public.json") if flag is True else ("unknown", "treated as public")


def plain(line, path):
    """The line as a reader meets it. In a JSON file: without the field's name and without the file's own
    quotation marks, the ones inside its texts kept. Everywhere: without the helper's own fixed phrases."""
    if path.endswith(".json"):
        line = re.sub(r'^\s*"[^"\n]{1,60}"\s*:\s*', "", line)
        line = line.replace('\\"', "\u201d").replace('"', " ")
    for phrase in ALLOW:
        line = line.replace(phrase, " ")
    return line


def findings_in(text, where, path=""):
    """Every finding in a text. Each carries its tier: 1 is stopped everywhere; 2 is stopped in prose, in
    messages and in texts to be posted, and only noted in the state files the helper writes."""
    out = []
    code = path.endswith(CODE)
    for n, raw in enumerate(text.split("\n"), 1):
        if code and not COMMENT.match(raw):
            continue        # in program files only the comments are read: quotation marks there are syntax
        line = plain(raw, path)
        if len(line) < 8:
            continue
        for tier, kind, what, rx in RULES:
            m = rx.search(line)
            if m:
                a = max(0, m.start() - 50)
                out.append({"where": "%s, line %d" % (where, n) if where else "line %d" % n, "kind": kind, "what": what,
                            "tier": tier, "text": line[a:m.end() + 60].strip()[:220], "do": REMEDY})
                break
    return out


def screen(texts):
    """For the helper: the findings in the texts a command was given, all of them stopping. [] when the
    repository is private or nothing is found. No network."""
    if repo_state(probe=False)[0] == "private":
        return []
    found = []
    for label, text in texts:
        if isinstance(text, str) and text.strip():
            for f in findings_in(text, label):
                f.pop("tier", None)
                found.append(f)
    return found


def commits_to_read(base):
    """The commits whose text is about to become public: with --base REF every commit after REF; without it the
    commits that are on no remote branch yet. What is already on GitHub is not read again: it cannot be taken back,
    and a branch that carries it (a package that merges it) must not be stopped for it."""
    if base:
        code, out = sh(["rev-list", "--reverse", base + "..HEAD"])
    else:
        known = ["--remotes"]
        if sh(["rev-parse", "--verify", "-q", "FETCH_HEAD"])[0] == 0:
            known.append("FETCH_HEAD")          # what the last fetch brought is on GitHub too
        code, out = sh(["rev-list", "--reverse", "HEAD", "--not"] + known)
    found = [h for h in out.split() if h] if code == 0 else []
    if len(found) > MOST:
        # A clone that does not know its remote branches would name its whole history. Read the newest few only.
        TOO_MANY.append(len(found))
        found = found[-NEWEST:]
    return found


def outgoing(base, commits_only=False):
    """[(where, path, added text)] for the messages and additions of the commits to read, and for uncommitted work
    (left out with commits_only: a push sends commits, not the working folder)."""
    parts = []
    for h in commits_to_read(base):
        code, msg = sh(["log", "-1", "--format=%B", h])
        if code == 0:
            parts.append(("message of commit " + h[:10], "", msg))
        code, par = sh(["rev-list", "--parents", "-n", "1", h])
        merge = code == 0 and len(par.split()) > 2
        code, diff = sh(["show", "--unified=0", "--no-color", "--no-ext-diff", "--format=", h])
        if code == 0:
            parts += added_by_file(diff, "commit " + h[:10], h + "^", merge)
    if commits_only:
        return parts
    code, diff = sh(["diff", "--unified=0", "--no-color", "--no-ext-diff", "HEAD"])
    parts += added_by_file(diff, "not yet committed", "HEAD") if code == 0 else []
    code, others = sh(["ls-files", "--others", "--exclude-standard"])
    for p in (others.split("\n") if code == 0 else []):
        p = p.strip()
        full = os.path.join(WORK, p)
        if not p or p.startswith(("node_modules", "_dist/")) or not os.path.isfile(full) or os.path.getsize(full) > 2000000:
            continue
        try:
            with io.open(full, encoding="utf-8") as fh:
                parts.append(("new file " + p, p, fh.read()))
        except Exception:
            continue
    return parts


def added_by_file(diff, label, base=None, merge=False):
    """Added lines by file. A line that the file already held at the base is left out: text that only
    moved (a task going from the queue to the finished list) is not new and is not this session's to answer for.
    merge=True: the diff of a merge commit; only lines new against both parents count ("++")."""
    parts, path, buf, new_file = [], None, [], False
    def flush():
        if path is None or not buf:
            return
        old = set()
        if base and not new_file:
            code, was = sh(["show", "%s:%s" % (base, path)])
            if code == 0:
                old = set(l.strip().rstrip(",") for l in was.split("\n"))
        kept = [l for l in buf if l.strip().rstrip(",") not in old]
        if kept:
            parts.append(("%s (%s%s)" % (path, label, ", new file" if new_file else ""), path, "\n".join(kept)))
    for line in diff.split("\n"):
        if line.startswith("--- "):
            flush(); path, buf = None, []
            new_file = line.startswith("--- /dev/null")
        elif line.startswith("+++ "):
            path = line[6:] if line.startswith("+++ b/") else None
            buf = []
        elif merge:
            if line.startswith("++") and not line.startswith("+++") and path is not None:
                buf.append(line[2:])
        elif line.startswith("+") and not line.startswith("+++") and path is not None:
            buf.append(line[1:])
    flush()
    return parts


def check_parts(parts):
    """(findings that stop the push, lines read, findings that are only noted)"""
    found, lines, noted = [], 0, []
    for where, path, text in parts:
        if path in SELF:
            continue
        lines += text.count("\n") + 1
        new_prose = (", new file)" in where and path.endswith((".md", ".txt"))
                     and any(path.startswith(p) for p in PLACES_NEW_PROSE))
        if path and (path in PLACES_ANY or new_prose or
                     (where.startswith("new file ") and path.endswith((".md", ".txt"))
                      and any(path.startswith(p) for p in PLACES_NEW_PROSE))):
            for n, raw in enumerate(text.split("\n"), 1):
                s = raw.strip()
                if len(s) > 3 and not ROW_ID.search(s) and not re.fullmatch(r"[\[\]{}(),:\"'#*\-_=|` ]*", s):
                    found.append({"where": "%s, added line %d" % (where, n), "kind": "place",
                                  "what": "new text in a folder kept for plans, research and the owner's words",
                                  "text": s[:220], "do": REMEDY + " A line that only gives the row id may stay."})
                    break
            continue
        for f in findings_in(text, where, path):
            soft = f.pop("tier") == 2 and path in STATE_FILES
            (noted if soft else found).append(f)
    return found, lines, noted


def main(argv):
    global WORK
    if "--repo" in argv:
        WORK = os.path.abspath(argv[argv.index("--repo") + 1])
    state, how = repo_state()
    if "--state" in argv:
        print(json.dumps({"repository": state, "known_from": how}))
        return 0
    if state == "private":
        print(json.dumps({"ok": True, "repository": "private", "known_from": how,
                          "note": "The repository is private: nothing is checked."}))
        return 0
    if "--text" in argv:
        src = argv[argv.index("--text") + 1]
        text = sys.stdin.read() if src == "-" else io.open(src, encoding="utf-8").read()
        found, lines, noted = findings_in(text, ""), text.count("\n") + 1, []
        for f in found:
            f.pop("tier", None)
        checked = {"text_lines": lines}
    else:
        base = argv[argv.index("--base") + 1] if "--base" in argv else None
        only = "--push" in argv
        parts = outgoing(base, only)
        found, lines, noted = check_parts(parts)
        checked = {"commits_read": sum(1 for w, _, _ in parts if w.startswith("message of commit ")),
                   "which": ("every commit after " + base) if base else "the commits that are on no remote branch yet",
                   "and": "nothing else (what a push would send)" if only else "uncommitted changes and new files",
                   "pieces": len(parts), "added_lines": lines}
        if TOO_MANY:
            checked["note"] = ("%d commits here are on no remote branch this clone knows of, so it cannot tell which are new: "
                               "only the newest %d were read. Run git fetch origin, or pass --base REF." % (TOO_MANY[0], NEWEST))
    out = {"ok": not found, "repository": state, "checked": checked, "findings": found[:25]}
    if noted:
        out["reword_when_you_can"] = {"count": len(noted), "first": [{k: f[k] for k in ("where", "text")} for f in noted[:5]],
                                      "why": "A state file retells what the owner said or decided. It does not stop the push. "
                                             "Next time name the decision by its row in the private table."}
    if found:
        out["count"] = len(found)
        out["rule"] = ("Do not push and do not post. Nothing of these kinds is written in this repository while it is "
                       "public: what the owner says or decides (quoted or retold), the owner as a person, how the guide "
                       "earns, plans and research. Each goes into " + TABLE + " as a row; this repository gets the row's id. "
                       "If a commit that is not pushed yet carries it, amend that commit before pushing. "
                       "Never rewrite a commit that is already on GitHub.")
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0 if not found else 3


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
