#!/usr/bin/env python3
"""The disclosure rule (ops/operator/disclosure-policy.md), applied to one prepared text.

THE RULE (27 Dec 2026 wording):
a prepared text is a GENERAL text unless whoever sends it says otherwise. A general text does not name
Westminster Place, does not carry the employment sentence, and does not link the tour request or a page that
offers it (TOUR_PATH below). When a general text fails on that, the repair is to change the text or its link,
NEVER to add the employment sentence. The sentence belongs to one kind of text only, marked material=True
(--material): a reply to someone who asks who runs the guide, which community to choose, or about Westminster
Place itself.
What follows is the rule as first written on 7 Dec; where it says the sentence "stands next to" the default
line, read: in a material text.

  check(text, kind, cred=None) -> list of problems (empty list = the text passes)
  fix(text, kind)   -> (new text, list of what was changed)
  add_credibility(text) / remove_credibility(text) -> the text with the credibility line put under, or taken
                       from under, the signature (policy, section 9)
  kind: 'email', 'form' (a contact-form message: it closes like an email), 'reply' (our answer in the thread of an
        organisation that wrote to us: every email rule, but no P.S. opt-out line and no credibility line, policy
        section 10), 'fb' (a Facebook post or public reply by a member in a group) or 'page' (a post or caption of
        the guide's own Facebook Page: the default line in its standard form, once; no signature, no P.S., no
        opt-out line)

Command line:
  python3 ops/operator/disclosure_check.py check [--kind email|form|reply|fb|page] [--material] [--asked] [--line-on /guides/NAME/] FILE     (FILE '-' reads the text from standard input)
  python3 ops/operator/disclosure_check.py fix   [--kind email|form|reply|fb|page] [--material] FILE     (prints the corrected text)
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
# Pages that offer the Westminster Place tour or list it among the places to choose from. A general text links
# none of them, and neither the tour request itself (#tour, ?tour=, #plan-visit: caught below).
# 26 Dec 2026: the bare home page and the tour checklist left this list. The home page is the guide's own front
# door (what it shows of Westminster Place carries its own disclosure, on the page); the checklist no longer has a
# tour line. A link to either is a general link.
TOUR_PATH = re.compile(
    SITE + r"(?:/assisted-living-evanston/"
    r"|/guides/independent-living-evanston/"
    r"|/guides/licensed-assisted-living-evanston-idph-list/)")
# 31 Dec 2026 (private table, row rec76LKXQXW06PF8q): an ordinary text does not lead a reader to the disclosure either: no link to
# the sourcing page or to #disclosure, no phrase that announces it. The pages carry it where it is needed, and a person
# who asks is told at once (material=True). asked=True: the person asked how the guides are made (policy, section 8).
POINTS_LINK = re.compile(SITE + r"(?:/sourcing\b|[^\s\"')<>`]*#disclosure\b)", re.I)
POINTS_WORDS = re.compile(r"\b(?:guide['\u2019]s|author['\u2019]s|our|my|full|employment|conflict[- ]of[- ]interest)\s+disclosures?\b|^[ \t]*disclosure:", re.I | re.M)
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


def needs_employment(text, line_on=None):
    """(needed?, reasons): does the rule call for the employment sentence in this text?
    line_on: the path of one page of the guide that this text has to link because it asks an organisation to
    check its own line on that page (a verification request). A plain link to exactly that page is not counted;
    a link to the tour request on it still is."""
    rest = _strip_disclosures(_norm(text))
    reasons = []
    if re.search(r"Westminster", rest):
        reasons.append("names Westminster Place")
    own = re.compile(SITE + re.escape(line_on) + r"$") if line_on else None
    for u in LINK.findall(rest):
        u = u.rstrip(".,;:")
        tour = re.search(r"#tour\b|[?&]tour=|#plan-visit", u)
        if own and not tour and own.match(re.sub(r"[?#].*$", "", u)):
            continue
        if TOUR_PATH.match(u) or tour:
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
            what = {"fb": "post", "page": "Page post", "reply": "reply"}.get(kind, "form message")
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


def check(text, kind="email", cred=None, material=False, line_on=None, asked=False):
    """material=False (every prepared text, unless the sender says otherwise): a general text.
    material=True: a reply to someone who asks who runs the guide, which community to choose, or about the
    community named on the tour card; it carries the policy's employment sentence.
    line_on: see needs_employment (a verification request may link the page its line stands on)."""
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
    need, reasons = needs_employment(t, line_on)
    has = "I work at Westminster Place" in t
    if material:
        if not has:
            problems.append("employment sentence required and missing (a material text: " + ("; ".join(reasons) or "marked so by the sender") + ")")
        elif "does not speak for Westminster Place" not in t:
            problems.append("employment sentence is not the policy's sentence")
    else:
        if need:
            problems.append("a general text names Westminster Place or links its tour request (" + "; ".join(reasons) + "): change the "
                            "text or the link to a general page. Adding the employment sentence is not the repair (owner, 26 Dec 2026)")
        if has:
            problems.append("employment sentence in a general text: it goes (owner, 26 Dec 2026: 'Stop unnecessarily publicizing where I work.')")
        if re.search(r"#employed\b", t):
            problems.append("#employed in a general text: where a group's rule asks for a tag, a link to his own guide takes #affiliated")
        if POINTS_LINK.search(t) and not asked:
            problems.append("a general text links the sourcing page or the disclosure: leave the link out (policy, section 0, point 11)")
        if POINTS_WORDS.search(t):
            problems.append("a general text points to the disclosure: leave the phrase out (policy, section 0, point 11)")
        if lone_not_wp(t):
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
    if kind == "page":
        if DEFAULT_FB in t:
            problems.append("the first-person form of the default line in a Page post: the Page speaks as the guide, so the standard form")
        if re.search(r"^P\.S\.", t, re.M) or t.rstrip().endswith(OPT_OUT_END):
            problems.append("a Page post carries no P.S. or opt-out line")
        if re.search(r"^" + SIGN + r"[ \t]*$", t, re.M):
            problems.append("a Page post carries no signature")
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


def fix(text, kind="email", material=False):
    """Replace the old closing line by what the rule calls for; touch nothing else in the message.
    In a general text (material=False) the employment sentence is taken out and never put in: a text that names
    Westminster Place or links its tour request is reported for a change by hand."""
    t = _norm(text)
    changed = []
    default = DEFAULT_FB if kind == "fb" else DEFAULT
    need, reasons = needs_employment(t)
    by_hand = need and not material
    if not material:
        need = False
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
    if by_hand:
        changed.append("BY HAND: the text names Westminster Place or links its tour request (" + "; ".join(reasons) + "); "
                       "change the text or the link, the employment sentence is not added")
    if kind == "fb" and TAG_LINE.search(t):
        changed.append("tag #employed present: confirm it against the group's rule before posting"
                       + ("" if material else " (a general post takes #affiliated where a rule asks for a tag)"))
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
    material = "--material" in argv
    asked = "--asked" in argv
    line_on = argv[argv.index("--line-on") + 1] if "--line-on" in argv else None
    if argv[1] == "items":
        items = json.load(open(argv[2], encoding="utf-8"))
        out = argv[argv.index("--fix") + 1] if "--fix" in argv else None
        bad = 0
        for it in items:
            k = it.get("kind", kind)
            cred = it.get("credibility")
            mat = bool(it.get("material"))
            if out:
                it["body"], ch = fix(it["body"], k, mat)
                if cred is True and not has_credibility(it["body"]):
                    it["body"], c2 = add_credibility(it["body"])
                    ch += c2
                if cred is False and CRED_NAME.search(it["body"]):
                    it["body"], c2 = remove_credibility(it["body"])
                    ch += c2
            else:
                ch = []
            pr = check(it["body"], k, cred, mat, it.get("line_on"))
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
        pr = check(text, kind, None, material, line_on, asked)
        print("PASS" if not pr else "FAIL\n- " + "\n- ".join(pr))
        return 1 if pr else 0
    new, ch = fix(text, kind, material)
    sys.stdout.write(new)
    sys.stderr.write("; ".join(ch) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(_main(sys.argv))
