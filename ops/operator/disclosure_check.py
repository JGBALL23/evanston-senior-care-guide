#!/usr/bin/env python3
"""The disclosure rule of 7 Dec 2026 (ops/operator/disclosure-policy.md), applied to one prepared text.

  check(text, kind) -> list of problems (empty list = the text passes)
  fix(text, kind)   -> (new text, list of what was changed)
  kind: 'email', 'form' (a contact-form message: it closes like an email) or 'fb' (a Facebook post or public reply)

Command line:
  python3 ops/operator/disclosure_check.py check [--kind email|form|fb] FILE     (FILE '-' reads the text from standard input)
  python3 ops/operator/disclosure_check.py fix   [--kind email|form|fb] FILE     (prints the corrected text)
  python3 ops/operator/disclosure_check.py items ITEMS.json [--fix OUT.json]     (a list of objects with "tag" and "body"; one line each)

The rule in one paragraph: every text ends with the default line. The employment sentence stands next to it
only where the text itself names Westminster Place or links a page whose next step is the Westminster Place
tour request; nowhere else. A general text does not name Westminster Place at all: the sentence that the guide
is "not a Westminster Place website" belongs to the employment sentence and never stands alone (owner's
adjustment of 7 Dec 2026). The old closing line is never sent again.
"""
import json
import re
import sys

DEFAULT = ("Evanston Senior Care Guide is an independent educational resource and currently receives "
           "no referral fees or commissions.")
DEFAULT_FB = ("I run Evanston Senior Care Guide, an independent educational resource; it currently receives "
              "no referral fees or commissions.")
EMPLOY = ("I work at Westminster Place in Evanston. The guide is my own independent project; it is not a "
          "Westminster Place website and does not speak for Westminster Place.")
EMPLOY_TOUR = EMPLOY[:-1] + ", and it includes an optional way to request a tour there."
SIGN = "Joseph Gonzales"
BRAND = "Evanston Senior Care Guide"
OPT_OUT_END = "reply no."

# every form the old closing line took in the prepared texts: one paragraph that says "I work at Westminster Place
# in Evanston" and is NOT the policy's sentence (which says "does not speak for Westminster Place")
_WORK_LINE = re.compile(r"^[^\n]*I work at Westminster Place[^\n]*$", re.M)
OLD_MARKS = ("Disclosure: I work", "I receive no referral fees", "I get no referral fees",
             "Independently developed by an employee")
TAG_LINE = re.compile(r"^[ \t]*#employed[ \t]*$", re.M)


def _old_lines(text):
    """spans of the old closing line (never the policy's own employment sentence)"""
    return [m for m in _WORK_LINE.finditer(text) if "does not speak for Westminster Place" not in m.group(0)]


SITE = r"https?://(?:www\.)?evanstonseniorcareguide\.com"
LINK = re.compile(SITE + r"[^\s\"')<>`]*")
# links whose next step is the Westminster Place tour request (policy, section 2, points 1 and 2)
TOUR_PATH = re.compile(
    SITE + r"(?:/?(?:\?[^\s#\"')<>`]*)?(?:#[^\s\"')<>`]*)?$"          # the home page (the check ends at their information)
    r"|/assisted-living-evanston/"
    r"|/guides/licensed-assisted-living-evanston-idph-list/"
    r"|/downloads/senior-living-tour-checklist\.pdf)")
# wording that would suggest Westminster Place stands behind the guide
IMPLIES = re.compile(
    r"(?:official(?:ly)?|endors\w+|sponsor\w+|partner\w*|approved|on behalf of|represent\w*|affiliat\w+)"
    r"[^.\n]{0,60}Westminster Place|Westminster Place[^.\n]{0,60}"
    r"(?:endors\w+|sponsor\w+|partner\w*|approves|recommends|backs)", re.I)
# the non-representation words on their own (outside the employment sentence): not wanted in a general text
LONE_NOT_WP = re.compile(r"(?:It|The guide|Evanston Senior Care Guide) is not (?:a|an official) Westminster Place "
                         r"(?:website|publication)(?: and does not speak for Westminster Place)?\.?[ \t]*|"
                         r"Not a Westminster Place publication\.[ \t]*")
ALLOWED_NEGATIONS = ("not a Westminster Place website", "does not speak for Westminster Place",
                     "Not a Westminster Place publication", "not an official Westminster Place")


def _norm(text):
    return text.replace("\r\n", "\n").replace(" ", " ")


def _strip_disclosures(text):
    """the text with every disclosure sentence (old or new) taken out: what is left is the message itself"""
    t = _WORK_LINE.sub("", text)
    for s in (DEFAULT, DEFAULT_FB):
        t = t.replace(s, "")
    return LONE_NOT_WP.sub("", t)


def lone_not_wp(text):
    """the non-representation sentences that stand outside an employment sentence"""
    return [m.group(0).strip() for m in LONE_NOT_WP.finditer(_WORK_LINE.sub("", _norm(text)))]


def needs_employment(text):
    """(needed?, reasons): does the rule call for the employment sentence in this text?"""
    rest = _strip_disclosures(_norm(text))
    reasons = []
    if re.search(r"Westminster", rest):
        reasons.append("names Westminster Place")
    for u in LINK.findall(rest):
        u = u.rstrip(".,;:")
        if TOUR_PATH.match(u) or re.search(r"#tour\b|tour=form|#plan-visit", u):
            reasons.append("links a tour path: " + re.sub(r"\?[^#]*", "", u))
    return bool(reasons), reasons


def check(text, kind="email"):
    t = _norm(text)
    problems = []
    default = DEFAULT_FB if kind == "fb" else DEFAULT
    if default not in t:
        problems.append("default line missing or altered")
    if t.count(default) > 1:
        problems.append("default line appears twice")
    for mark in OLD_MARKS:
        if mark in t:
            problems.append("old wording still present: " + mark)
    need, reasons = needs_employment(t)
    has = "I work at Westminster Place" in t
    if need and not has:
        problems.append("employment sentence required and missing (" + "; ".join(reasons) + ")")
    if has and not need:
        problems.append("employment sentence present without a reason under the rule (general communication)")
    if has and "does not speak for Westminster Place" not in t:
        problems.append("employment sentence is not the policy's sentence")
    if lone_not_wp(t) and not need:
        problems.append("names Westminster Place only to say the guide is not its website: remove that sentence "
                        "(a general text does not name Westminster Place)")
    probe = t
    for ok in ALLOWED_NEGATIONS:
        probe = probe.replace(ok, "")
    m = IMPLIES.search(probe)
    if m:
        problems.append("wording that could suggest Westminster Place stands behind the guide: " + m.group(0)[:80])
    if kind in ("email", "form"):
        if not t.rstrip().endswith(OPT_OUT_END):
            problems.append("opt-out line is not last")
        if not re.search(r"^" + SIGN + r"[ \t]*\n" + BRAND + r"[ \t]*$", t, re.M):
            problems.append("signature is not the name with the guide's name on the next line")
        k = t.find(default)
        s = t.find("\n" + SIGN)
        if k != -1 and s != -1 and k > s:
            problems.append("default line stands after the signature")
    return problems


def fix(text, kind="email"):
    """Replace the old closing line by what the rule calls for; touch nothing else in the message."""
    t = _norm(text)
    changed = []
    default = DEFAULT_FB if kind == "fb" else DEFAULT
    need, reasons = needs_employment(t)
    tour_link = any(r.startswith("links a tour path") for r in reasons)
    employ = EMPLOY_TOUR if tour_link else EMPLOY
    sep = "\n\n"
    closing = default + (sep + employ if need else "")
    olds = _old_lines(t)
    if len(olds) > 1:
        return t, ["OLD LINE FOUND %d TIMES: fix by hand" % len(olds)]
    if olds:
        m = olds[0]
        line = m.group(0)
        tag_on_line = "#employed" in line
        if default in t:
            t = t[:m.start()] + t[m.end():]
            changed.append("old line removed beside the new one")
        else:
            t = t[:m.start()] + closing + t[m.end():]
            changed.append("old line replaced" + (" (employment sentence kept: " + "; ".join(reasons) + ")" if need else ""))
        if tag_on_line and not TAG_LINE.search(t):
            t = t.rstrip("\n") + "\n#employed"
            changed.append("tag #employed moved to its own line: confirm it against the group's rule")
    elif default not in t:
        return t, ["NO OLD LINE AND NO DEFAULT LINE: place the default line by hand"]
    # the text now carries the default line: set the employment sentence to what the rule calls for
    has_new = [m for m in _WORK_LINE.finditer(t) if "does not speak for Westminster Place" in m.group(0)]
    if need and not has_new:
        t = t.replace(default, default + sep + employ, 1)
        changed.append("employment sentence added (" + "; ".join(reasons) + ")")
    if has_new and not need:
        for m in reversed(has_new):
            line = m.group(0)
            keep = line.replace(EMPLOY_TOUR, "").replace(EMPLOY, "").strip()
            t = t[:m.start()] + keep + t[m.end():]
        changed.append("employment sentence removed (general communication)")
    if not need and lone_not_wp(t):
        keep_lines = []
        for line in t.split("\n"):
            if "I work at Westminster Place" in line:
                keep_lines.append(line)
            else:
                new_line = LONE_NOT_WP.sub("", line)
                keep_lines.append(new_line.rstrip() if new_line != line else line)
        t = "\n".join(keep_lines)
        changed.append("lone not-a-Westminster-Place sentence removed (general communication)")
    t = re.sub(r"\n{3,}", "\n\n", t)
    if kind == "fb" and TAG_LINE.search(t):
        changed.append("tag #employed present: confirm it against the group's rule before posting")
    if kind in ("email", "form") and not re.search(r"^" + SIGN + r"[ \t]*\n" + BRAND + r"[ \t]*$", t, re.M):
        new, n = re.subn(r"^" + SIGN + r"[ \t]*$", SIGN + "\n" + BRAND, t, flags=re.M)
        if n == 1:
            t = new
            changed.append("guide's name added under the signature")
        else:
            changed.append("SIGNATURE LINE FOUND %d TIMES: fix by hand" % n)
    return t, changed


def _main(argv):
    if len(argv) < 3 or argv[1] not in ("check", "fix", "items"):
        sys.stderr.write(__doc__)
        return 2
    kind = "email"
    if "--kind" in argv:
        kind = argv[argv.index("--kind") + 1]
    if argv[1] == "items":
        items = json.load(open(argv[2], encoding="utf-8"))
        out = argv[argv.index("--fix") + 1] if "--fix" in argv else None
        bad = 0
        for it in items:
            k = it.get("kind", kind)
            if out:
                it["body"], ch = fix(it["body"], k)
            else:
                ch = []
            pr = check(it["body"], k)
            bad += bool(pr)
            print("%-12s %s%s" % (it.get("tag", "?"), "PASS" if not pr else "FAIL: " + " | ".join(pr),
                                  (" [" + "; ".join(ch) + "]") if ch else ""))
        if out:
            json.dump(items, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("%d items, %d failing" % (len(items), bad))
        return 1 if bad else 0
    path = argv[-1]
    text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
    if argv[1] == "check":
        pr = check(text, kind)
        print("PASS" if not pr else "FAIL\n- " + "\n- ".join(pr))
        return 1 if pr else 0
    new, ch = fix(text, kind)
    sys.stdout.write(new)
    sys.stderr.write("; ".join(ch) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(_main(sys.argv))
