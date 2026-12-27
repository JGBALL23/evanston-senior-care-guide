#!/usr/bin/env python3
"""Offline test: the one-page planner says only what its guides say.

Needs poppler-utils (pdfinfo, pdftotext). Checks: one US Letter page that
poppler parses with no warnings; every dollar figure, day count and dated
rule printed on the sheet is printed on a built guide page the sheet links
to; every link to the site is a live guide (built in _dist) carrying the ref
tag sheet-plan; the footer is the default line, with no tour line and no word
about the owner's employer (his direction of 26 Dec 2026); the sheet says when
it was checked. Exit 0 on pass.
"""
import html, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = os.path.join(ROOT, "_dist", "downloads", "senior-living-planner.pdf")
sys.path.insert(0, os.path.join(ROOT, "tools"))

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
check("site links are only tagged guides",
      all(GUIDE.match(u) for u in own), [u for u in own if not GUIDE.match(u)])
check("links to at least five guides", len(slugs) >= 5, slugs)
missing = [s for s in slugs if not os.path.exists(os.path.join(ROOT, "_dist", "guides", s, "index.html"))]
check("every linked guide is built", not missing, missing)

pages = " ".join(page_text(s) for s in slugs if s not in missing)
facts = sorted(set(FACT.findall(flat)))
check("the sheet prints its figures", len([f for f in facts if f.startswith("$")]) >= 3, facts)
check("every figure, day count and date is on a linked guide page",
      all(f in pages for f in facts), [f for f in facts if f not in pages])
check("the survey is named", "CareScout 2025 Cost of Care Survey" in flat and "CareScout 2025 Cost of Care Survey" in pages)

# 27 Dec 2026. The owner, 26 Dec 2026: "Stop unnecessarily publicizing where I work." Until then this test REQUIRED a
# tour line naming his employer; it now holds the opposite. A failure here is not repaired by putting the line back:
# a tour line or an employment sentence on a printable is the owner's decision, never a session's.
check("the disclosure is the default line, word for word",
      "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions." in flat)
check("no tour line and no word about the owner's employer on the sheet",
      not re.search(r"westminster|presbyterian|where the author works|employee of|want a tour|ask online", flat, re.I))
check("no link leads to the tour request", not [u for u in urls if re.search(r"tour=|plan-visit", u)], urls)
check("it ranks no community", "ranks no community" in flat)
check("it says when it was checked", re.search(r"checked against the guides on \d{1,2} \w+ 20\d\d", flat) is not None)

print("FAIL" if fails else "PASS", "test_planner_pdf:", fails, "failure(s)")
sys.exit(1 if fails else 0)
