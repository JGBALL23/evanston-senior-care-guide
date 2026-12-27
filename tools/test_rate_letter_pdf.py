#!/usr/bin/env python3
"""The rate-letter printable (tools/rate_letter_sheet.mjs) says nothing the
guide does not: every sentence of rule on it is on the built guide page word
for word, its sources are the guide's own citations, it prints no telephone
number, and it is one US Letter page with the default disclosure and no tour
line. Project PJ17, 14 Dec 2026. The guide does not link the sheet yet (its
next change waits for PJ17 step 2, after 5 January 2027), so that check is
not here; add it with that change."""
import html, json, os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = os.path.join(ROOT, "_dist", "downloads", "assisted-living-rate-letter-checklist.pdf")
GUIDE = os.path.join(ROOT, "_dist", "guides", "illinois-assisted-living-rate-increase", "index.html")
fails = 0


def check(name, ok, detail=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" -- " + detail if detail and not ok else ""))
    if not ok:
        fails += 1


js = ("import('" + os.path.join(ROOT, "tools", "rate_letter_sheet.mjs") + "').then(m => console.log(JSON.stringify("
      "{html: m.html(), rules: m.RULES, src: m.SRC, hasTour: ('TOUR_URI' in m) || ('TOUR_LINE' in m), guide: m.GUIDE_URL})))")
r = subprocess.run(["node", "-e", js], capture_output=True, text=True)
if r.returncode != 0:
    print("FAIL could not load the generator:", r.stderr.strip().splitlines()[-1:] or "")
    print("FAIL test_rate_letter_pdf: 1 failure(s)")
    sys.exit(1)
m = json.loads(r.stdout)
sheet = m["html"]
guide_raw = open(GUIDE, encoding="utf-8").read()
guide = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", guide_raw)))
sheet_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", sheet)))

PAPERS = ["can request a copy of the most recent assessment and the updated service plan",
          "The contract with its fee schedule was to be given to your parent or their representative.",
          "any supplemental assessment the community made"]
for q in m["rules"] + PAPERS:
    check("sentence is on the guide page: " + q[:50], q.lower() in guide.lower())
    check("sentence is on the sheet: " + q[:50], q in sheet_text)
check("no telephone number on the sheet (the guide prints none)", not re.search(r"\b\d{3}-\d{3}-\d{4}\b", sheet_text))
check("no quotation marks around a rule (the sheet paraphrases the guide, as the guide does)", "&ldquo;" not in sheet.split("<h2>2.")[1].split('<div class="foot">')[0])
for title, url in m["src"]:
    check("source is a citation of the guide: " + url, ('href="' + url + '"') in guide_raw)
# 27 Dec 2026. The owner, 26 Dec 2026: "Stop unnecessarily publicizing where I work." "Remove unnecessary references
# to my employer and personal employment from general educational content and communications." Until then this test
# REQUIRED a tour line naming his employer; it now holds the opposite. A failure here is not repaired by putting the
# line back: a tour line or an employment sentence on a printable is the owner's decision, never a session's.
check("disclosure is the default line, word for word",
      "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions." in sheet_text)
check("no tour line, no tour link and no word about the owner's employer on the sheet",
      not m["hasTour"] and not re.search(r"westminster|presbyterian|where the author works|employee of|tour=|plan-visit|class=.tour.", sheet, re.I))
check("guide link carries ref=sheet-rate", m["guide"].endswith("/guides/illinois-assisted-living-rate-increase/?ref=sheet-rate"))
check("no form, script or tracking on the sheet", not re.search(r"<form|<input|<script|<img|mailto:", sheet, re.I))
raw = open(PDF, "rb").read() if os.path.exists(PDF) else b""
t = raw.decode("latin1")
check("the PDF is published", len(raw) > 0)
check("one US Letter page under 200 KB", t[:5] == "%PDF-" and len(re.findall(r"/Type\s*/Page(?![a-zA-Z])", t)) == 1
      and re.search(r"/MediaBox\s*\[\s*0\s+0\s+612\s+792\s*\]", t) is not None and len(raw) < 200 * 1024, str(len(raw)) + " bytes")
if raw and shutil.which("pdftotext") and shutil.which("pdfinfo"):
    pdf_text = subprocess.run(["pdftotext", PDF, "-"], capture_output=True, text=True).stdout
    pdf_urls = subprocess.run(["pdfinfo", "-url", PDF], capture_output=True, text=True).stdout
    check("the published PDF says nothing about the owner's employer and links no tour request",
          not re.search(r"westminster|presbyterian|where the author works|employee of|want a tour", pdf_text, re.I)
          and not re.search(r"tour=|plan-visit", pdf_urls))
    check("the published PDF carries the default line", "independent educational resource and currently receives no referral fees or commissions" in re.sub(r"\s+", " ", pdf_text))
print("FAIL" if fails else "PASS", "test_rate_letter_pdf:", fails, "failure(s)")
sys.exit(1 if fails else 0)
