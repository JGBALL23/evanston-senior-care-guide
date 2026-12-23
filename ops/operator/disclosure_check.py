#!/usr/bin/env python3
"""The disclosure rule of 7 Dec 2026 (ops/operator/disclosure-policy.md), applied to one prepared text.

  check(text, kind, cred=None) -> list of problems (empty list = the text passes)
  fix(text, kind)   -> (new text, list of what was changed)
  add_credibility(text) / remove_credibility(text) -> the text with the credibility line put under, or taken
                       from under, the signature (policy, section 9)
  kind: 'email', 'form' (a contact-form message: it closes like an email), 'reply' (our answer in the thread of an
        organisation that wrote to us: every email rule, but no P.S. opt-out line and no credibility line, policy
        section 10) or 'fb' (a Facebook post or public reply)

Command line:
  python3 ops/operator/disclosure_check.py check [--kind email|form|reply|fb] FILE     (FILE '-' reads the text from standard input)
  python3 ops/operator/disclosure_check.py fix   [--kind email|form|reply|fb] FILE     (prints the corrected text)
  python3 ops/operator/disclosure_check.py items ITEMS.json [--fix OUT.json]     (a list of objects with "tag" and "body"; one line each;
                                                                                 an item may say "credibility": true or false, see below)

The rule in one paragraph: every text ends with the default line. The employment sentence stands next to it
only where the text itself names Westminster Place or links a page whose next step is the Westminster Place
tour request; nowhere else. A general text does not name Westminster Place at all: the sentence that the guide
is "not a Westminster Place website" belongs to the employment sentence and never stands alone (owner's
adjustment of 7 Dec 2026). The old closing line is never sent again.

The credibility line (owner's instruction of 9 Dec 2026; policy, section 9) is one approved sentence with one
link, directly under the signature of a first-contact email to an organisation the rule names. cred=True: the
line must be there. cred=False: it must not be (a verification request, a reply, an elected official's office,
a family, a form message, a post). cred=None: it may be there. Wherever it stands it must be the approved
sentence, once, with its link on the next line, and the office is named nowhere else in the text.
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

# The credibility line. One entry per verified public citation; the first is the one in use.
# The same sentences and links stand in similarity_guard.py (test_disclosure_check.py holds the two files equal).
CREDIBILITY_LINES = (
    "Publicly cited by the Office of Illinois State Representative Kevin Olickal.",
)
CREDIBILITY_URLS = (
    "https://staterepkevinolickal.com/seniors-older-adults/",
)
CRED = CREDIBILITY_LINES[0]
CRED_URL = CREDIBILITY_URLS[0]
CRED_BLOCK = CRED + "\n" + CRED_URL
# any mention of the office (its name, or its site in a link)
CRED_NAME = re.compile(r"olickal", re.I)
# with the line in the text, wording that would turn a citation into an endorsement by a public office
CRED_IMPLIES = re.compile(
    r"(?:endors\w+|approved|recommended|sponsored|backed|certified|vetted|supported)\s+by\s+(?:the\s+|a\s+|an\s+)?"
    r"(?:state|office|representative|rep\.|legislat\w+|lawmaker\w*|government|public office|elected)"
    r"|(?:state representative|rep\.|representative|legislat\w+|lawmaker\w*|his office|the office of)[^.\n]{0,60}"
    r"(?:endors\w+|approves?|approved|recommends?|recommended|sponsors?|sponsored|backs|backed|partners?\b|partnered|vouch\w*)"
    r"|official(?:ly)?\s+(?:partner|resource|guide|recognition|recognized)|in partnership with|on behalf of (?:the )?(?:state|office|representative)",
    re.I)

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


def has_credibility(text):
    return CRED in _norm(text)


def add_credibility(text):
    """Put the credibility line and its link directly under the signature. Nothing else in the text changes."""
    t = _norm(text)
    if CRED_NAME.search(t):
        return t, ["office already named in the text: place the line by hand"]
    new, n = re.subn(r"^(" + SIGN + r"[ \t]*\n" + BRAND + r")[ \t]*$", lambda m: m.group(1) + "\n" + CRED_BLOCK, t, flags=re.M)
    if n != 1:
        return t, ["SIGNATURE WITH THE GUIDE'S NAME FOUND %d TIMES: place the line by hand" % n]
    return new, ["credibility line added under the signature"]


def remove_credibility(text):
    """Take every credibility line and its link line out (the day a citation is gone, or where the rule leaves it out)."""
    t = _norm(text)
    out, n = [], 0
    for line in t.split("\n"):
        s = line.strip()
        if s in CREDIBILITY_LINES or s in CREDIBILITY_URLS or any(s == c.rstrip(".") + ": " + u for c in CREDIBILITY_LINES for u in CREDIBILITY_URLS):
            n += 1
            continue
        out.append(line)
    return "\n".join(out), (["credibility line removed (%d lines)" % n] if n else [])


def check_credibility(t, kind, cred):
    problems = []
    named = len(CRED_NAME.findall(t))
    if kind != "email":
        if named:
            what = {"fb": "post", "reply": "reply"}.get(kind, "form message")
            problems.append("credibility line or the office's name in a %s: it belongs to first-contact emails only" % what)
        return problems
    if cred is True and CRED not in t:
        problems.append("credibility line required and missing")
    if cred is False and named:
        problems.append("credibility line present where the rule leaves it out (verification request, reply, "
                        "elected official's office, family, unrelated)")
    if named and cred is not False:
        block = re.search(r"^" + SIGN + r"[ \t]*\n" + BRAND + r"[ \t]*\n" + re.escape(CRED) + r"[ \t]*\n" + re.escape(CRED_URL) + r"[ \t]*$", t, re.M)
        if not block:
            problems.append("credibility line is not the approved sentence with its link on the next line, directly under the signature")
        if t.count(CRED) > 1 or named != 2:
            problems.append("the office is named outside the credibility line (it is named there once, and nowhere else)")
        m = CRED_IMPLIES.search(t)
        if m:
            problems.append("wording that could turn the citation into an endorsement by a public office: " + m.group(0)[:80])
        need, reasons = needs_employment(t)
        if need:
            problems.append("credibility line in a text that names Westminster Place or links a tour path: leave the line out "
                            "(a public office's name never stands beside a tour request)")
    return problems


def check(text, kind="email", cred=None):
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
    if kind == "reply" and (re.search(r"^P\.S\.", t, re.M) or t.rstrip().endswith(OPT_OUT_END)):
        problems.append("a reply carries no P.S. or opt-out line (policy, section 10)")
    if kind in ("email", "form", "reply"):
        if kind != "reply" and not t.rstrip().endswith(OPT_OUT_END):
            problems.append("opt-out line is not last")
        if not re.search(r"^" + SIGN + r"[ \t]*\n" + BRAND + r"[ \t]*$", t, re.M):
            problems.append("signature is not the name with the guide's name on the next line")
        k = t.find(default)
        s = t.find("\n" + SIGN)
        if k != -1 and s != -1 and k > s:
            problems.append("default line stands after the signature")
    problems += check_credibility(t, kind, cred)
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
    if kind in ("email", "form", "reply") and not re.search(r"^" + SIGN + r"[ \t]*\n" + BRAND + r"[ \t]*$", t, re.M):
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
            cred = it.get("credibility")
            if out:
                it["body"], ch = fix(it["body"], k)
                if cred is True and not has_credibility(it["body"]):
                    it["body"], c2 = add_credibility(it["body"])
                    ch += c2
                if cred is False and CRED_NAME.search(it["body"]):
                    it["body"], c2 = remove_credibility(it["body"])
                    ch += c2
            else:
                ch = []
            pr = check(it["body"], k, cred)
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
