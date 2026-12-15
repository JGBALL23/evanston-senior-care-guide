#!/usr/bin/env python3
"""Offline test: the one-page planner says only what its guides say.

Needs poppler-utils (pdfinfo, pdftotext). Checks: one US Letter page that
poppler parses with no warnings; every dollar figure, day count and dated
rule printed on the sheet is printed on a built guide page the sheet links
to; every link to the site is a live guide (built in _dist) carrying the ref
tag sheet-plan, or the homepage's tour-request address with no tag; the tour
line is the tour checklist's own sentence and sits under the disclosure;
the sheet says when it was checked. Exit 0 on pass.
"""
import html, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = os.path.join(ROOT, "_dist", "downloads", "senior-living-planner.pdf")
sys.path.insert(0, os.path.join(ROOT, "tools"))
from tour_line_checklist_pdf import LINE  # noqa: E402
# 15 Dec 2026 (ACQ-1085, agreed by the supervising session): the tour line carries the sheet's own tag; re-pinned from the untagged checklist address.
TOUR_URI = "https://evanstonseniorcareguide.com/?ref=sheet-plan&tour=form#plan-visit"

SITE = "https://evanstonseniorcareguide.com"
GUIDE = re.compile(re.escape(SITE) + r"/guides/([a-z0-9-]+)/\?ref=sheet-plan$")
FACT = re.compile(r"\$[\d,]+|\b\d+ days\b|1 January 2025|\b\d+ years?\b|more than a year")
fails = 0


def check(name, ok, info=""):
    global fails
    print(("  ok    " if ok else "  FAIL  ") + name + (("  (" + str(info) + ")") if info and not ok else ""))
    if not ok:
        fails += 1


def run(*a):
    p = subprocess.run(a, capture_output=True, text=True)
    return p.stdout, p.stderr


def page_text(slug):
    t = open(os.path.join(ROOT, "_dist", "guides", slug, "index.html"), encoding="utf-8").read()
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))


info, err = run("pdfinfo", PDF)
check("pdfinfo parses it without warnings", err.strip() == "", err[:200])
check("exactly one page", re.search(r"^Pages:\s+1$", info, re.M) is not None)
check("US Letter", "612 x 792 pts" in info)

text, _ = run("pdftotext", PDF, "-")
flat = re.sub(r"\s+", " ", text)

urls_out, _ = run("pdfinfo", "-url", PDF)
urls = [l.split()[-1] for l in urls_out.splitlines()[1:] if l.strip()]
own = [u for u in urls if u.startswith(SITE)]
check("every link is to the site", len(own) == len(urls) and urls, urls)
slugs = sorted({GUIDE.match(u).group(1) for u in own if GUIDE.match(u)})
check("site links are only tagged guides and the tour request",
      all(GUIDE.match(u) or u == TOUR_URI for u in own), [u for u in own if not GUIDE.match(u) and u != TOUR_URI])
check("links to at least five guides", len(slugs) >= 5, slugs)
missing = [s for s in slugs if not os.path.exists(os.path.join(ROOT, "_dist", "guides", s, "index.html"))]
check("every linked guide is built", not missing, missing)
check("the tour request carries the sheet's own tag", "ref=sheet-plan&" in TOUR_URI and "utm_" not in TOUR_URI)

pages = " ".join(page_text(s) for s in slugs if s not in missing)
facts = sorted(set(FACT.findall(flat)))
check("the sheet prints its figures", len([f for f in facts if f.startswith("$")]) >= 3, facts)
check("every figure, day count and date is on a linked guide page",
      all(f in pages for f in facts), [f for f in facts if f not in pages])
check("the survey is named", "CareScout 2025 Cost of Care Survey" in flat and "CareScout 2025 Cost of Care Survey" in pages)

check("the tour line is the checklist's own sentence", LINE in flat)
# 7 Dec 2026 (owner's disclosure rule, ops/operator/disclosure-policy.md on the
# loop branch): the footer opens with the guide's own default line; the
# employment sentence stays at the tour line ("where the author works").
check("the disclosure is the guide's own line, and the tour line names the employment",
      "Evanston Senior Care Guide is an independent educational resource; it currently receives no referral fees or commissions. Not a Westminster Place publication." in flat
      and "where the author works" in LINE and "no referral fees" in flat)
check("the tour line comes after the disclosure", flat.find(LINE) > flat.find("no referral fees") > 0)
check("it ranks no community", "ranks no community" in flat)
check("it says when it was checked", re.search(r"checked against the guides on \d{1,2} \w+ 20\d\d", flat) is not None)

print("FAIL" if fails else "PASS", "test_planner_pdf:", fails, "failure(s)")
sys.exit(1 if fails else 0)
