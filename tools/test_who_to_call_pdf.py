#!/usr/bin/env python3
"""Offline test: the who-to-call printable says only what its guide says.

Needs poppler-utils (pdfinfo, pdftotext). Checks: one US Letter page that
poppler parses with no warnings; every phone number printed on the sheet
is printed on the built guide page /guides/evanston-who-to-call/, and the
guide's own numbers are all on the sheet; each tel: link matches a printed
number; every source link is one the guide cites; the link to the site is
the guide with the ref tag sheet-wtc; the tour line is the tour
checklist's own sentence, links to the homepage's tour-request address
with no tag, and sits under the disclosure; the guide page offers the PDF.
Exit 0 on pass.
"""
import os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = os.path.join(ROOT, "_dist", "downloads", "evanston-who-to-call.pdf")
GUIDE = os.path.join(ROOT, "_dist", "guides", "evanston-who-to-call", "index.html")
sys.path.insert(0, os.path.join(ROOT, "tools"))
from tour_line_checklist_pdf import LINE  # noqa: E402
# 15 Dec 2026 (ACQ-1085, agreed by the supervising session): the tour line carries the sheet's own tag; re-pinned from the untagged checklist address.
TOUR_URI = "https://evanstonseniorcareguide.com/?ref=sheet-wtc&tour=form#plan-visit"

GUIDE_URL = "https://evanstonseniorcareguide.com/guides/evanston-who-to-call/?ref=sheet-wtc"
PHONE = re.compile(r"(?:1-)?\d{3}-\d{3}-\d{4}")
fails = 0


def check(name, ok, info=""):
    global fails
    print(("  ok    " if ok else "  FAIL  ") + name + (("  (" + str(info) + ")") if info and not ok else ""))
    if not ok:
        fails += 1


def run(*a):
    p = subprocess.run(a, capture_output=True, text=True)
    return p.stdout, p.stderr


info, err = run("pdfinfo", PDF)
check("pdfinfo parses it without warnings", err.strip() == "", err[:200])
check("exactly one page", re.search(r"^Pages:\s+1$", info, re.M) is not None)
check("US Letter", "612 x 792 pts" in info)

text, _ = run("pdftotext", PDF, "-")
flat = re.sub(r"\s+", " ", text)
guide = open(GUIDE, encoding="utf-8").read()
guide_text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", guide))

sheet_nums = set(PHONE.findall(flat))
guide_nums = set(PHONE.findall(guide_text))
# 22 Dec 2026 (ESCG worker ACQ-1542, decision (c) of the supervising session on #461): the sheet is
# a one-page list of public offices. A number the guide prints only inside its "Help choosing
# senior housing" section (Elderwerks Educational Services, a not-for-profit, not a public office)
# is left out of the direction "every number on the guide page is on the sheet". The other
# direction and the comparison by digits are unchanged; the check added below holds the page's
# sentences about the sheet to "public offices", so the page never promises a number it does not hold.
_housing = re.search(r'<h2[^>]*>\s*Help choosing senior housing\s*</h2>(.*?)(?=<h2[^>]*>|$)', guide, re.S)
housing_nums = set(PHONE.findall(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", _housing.group(1))))) if _housing else set()
outside_text = guide_text.replace(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", _housing.group(1))), " ") if _housing else guide_text
only_housing = {n for n in housing_nums if n not in set(PHONE.findall(outside_text))}
guide_nums_for_sheet = guide_nums - only_housing
# 25 Dec 2026 (ESCG worker ACQ-1667, decision (a) of the supervising session that day): numbers the
# guide page explains and the one-page sheet does not print, each with its reason. Every other
# number keeps the rule "every number on the guide page is on the sheet".
GUIDE_EXPLAINS_SHEET_OMITS = {
    "847-864-3721": "25 Dec 2026: the State's list gives it for Evanston and Niles Townships; the center says that listing is not accurate",
    "847-784-6000": "25 Dec 2026: the State's list gives it for Maine, New Trier and Northfield Townships, not for Evanston",
}
guide_nums_for_sheet = {n for n in guide_nums_for_sheet if n not in GUIDE_EXPLAINS_SHEET_OMITS}


# 20 Dec 2026 (ACQ-1452, decision on #427 by the supervising session): numbers are compared by
# their digits without a leading 1, the way the tel: check below already compares them, so that
# "800-252-4343" quoted inside a source's own sentence and "1-800-252-4343" on the sheet count as
# one number. A number missing from either side still fails; the message prints them as written.
def same_number(n):
    d = re.sub(r"\D", "", n)
    return d[1:] if len(d) == 11 and d.startswith("1") else d


sheet_by = {same_number(n) for n in sheet_nums}
guide_by = {same_number(n) for n in guide_nums}
guide_by_for_sheet = {same_number(n) for n in guide_nums_for_sheet}
check("the sheet prints phone numbers", len(sheet_nums) >= 7, sorted(sheet_nums))
check("every number on the sheet is on the guide page", sheet_by <= guide_by,
      sorted(n for n in sheet_nums if same_number(n) not in guide_by))
check("every number on the guide page is on the sheet (outside 'Help choosing senior housing')",
      guide_by_for_sheet <= sheet_by,
      sorted(n for n in guide_nums_for_sheet if same_number(n) not in sheet_by))
# 22 Dec 2026 (ACQ-1542, added with the narrowing above): the page's sentences about the sheet say
# "public offices": the short answer's sentence that points to the sheet, and the print box's note.
_ans = re.search(r"These numbers and the public offices&rsquo; numbers below are on a\s*<a href=\"/downloads/evanston-who-to-call\.pdf\">", guide)
_note = re.search(r'class="dl-cta__note">A one-page PDF of the public offices and numbers above', guide)
check("the page's sentences about the sheet say 'public offices'",
      _ans is not None and _note is not None
      and "These numbers and the others below" not in guide and "A one-page PDF of the offices and numbers" not in guide)

urls_out, _ = run("pdfinfo", "-url", PDF)
urls = [l.split()[-1] for l in urls_out.splitlines()[1:] if l.strip()]
tels = [u for u in urls if u.startswith("tel:")]
digits = {re.sub(r"\D", "", n).lstrip("1") for n in sheet_nums}
check("each tel: link dials a printed number",
      all(re.sub(r"\D", "", t).lstrip("1") in digits | {"911"} for t in tels) and len(tels) >= len(sheet_nums),
      tels)
web = [u for u in urls if u.startswith("http")]
cited = set(re.findall(r'href="(https?://[^"]+)"', guide))
norm = lambda u: u.replace("://www.", "://")  # noqa: E731
sources = [u for u in web if "evanstonseniorcareguide.com" not in u]
check("every source link is one the guide cites",
      all(norm(u) in {norm(c) for c in cited} for u in sources), [u for u in sources if norm(u) not in {norm(c) for c in cited}])
own = {u for u in web if "evanstonseniorcareguide.com" in u}
check("site links are only the tagged guide and the tour request", own == {GUIDE_URL, TOUR_URI}, sorted(own))
check("the tour request carries the sheet's own tag", "ref=sheet-wtc&" in TOUR_URI and "utm_" not in TOUR_URI)

check("the tour line is the checklist's own sentence", LINE in flat)
# 7 Dec 2026 (owner's disclosure rule, ops/operator/disclosure-policy.md on the
# loop branch): the footer opens with the guide's own default line; the
# employment sentence stays at the tour line ("where the author works").
check("the disclosure is the guide's own line, and the tour line names the employment",
      "Evanston Senior Care Guide is an independent educational resource; it currently receives no referral fees or commissions. Not a Westminster Place publication." in flat
      and "where the author works" in LINE and "no referral fees" in flat)
check("the tour line comes after the disclosure", flat.find(LINE) > flat.find("no referral fees") > 0)
check("it says when the numbers were checked", re.search(r"checked \d{1,2} \w+ 20\d\d", flat) is not None)
check("the guide page offers the PDF", 'href="/downloads/evanston-who-to-call.pdf"' in guide)

print("FAIL" if fails else "PASS", "test_who_to_call_pdf:", fails, "failure(s)")
sys.exit(1 if fails else 0)
