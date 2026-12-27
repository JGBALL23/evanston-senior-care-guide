#!/usr/bin/env python3
"""The discharge-questions printable (tools/discharge_questions_sheet.mjs) says
nothing the live guides do not: every sentence of rule on it is word for word
on the built page of the guide it names, each guide it names is live and its
reviewed date is the one printed, and it is one US Letter page with the
disclosure and the untagged tour line. ACQ-1075, 15 Dec 2026."""
import html, json, os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = os.path.join(ROOT, "_dist", "downloads", "hospital-discharge-questions.pdf")
fails = 0


def check(name, ok, detail=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" -- " + detail if detail and not ok else ""))
    if not ok:
        fails += 1


def text(raw):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw)))


js = ("import('" + os.path.join(ROOT, "tools", "discharge_questions_sheet.mjs") + "').then(m => console.log(JSON.stringify("
      "{html: m.html(), rules: m.RULES, guides: m.GUIDES, hasTour: ('TOUR_URI' in m) || ('TOUR_LINE' in m), ref: m.REF})))")
r = subprocess.run(["node", "-e", js], capture_output=True, text=True)
if r.returncode != 0:
    print("FAIL could not load the generator:", r.stderr.strip().splitlines()[-1:] or "")
    print("FAIL test_discharge_questions_pdf: 1 failure(s)")
    sys.exit(1)
m = json.loads(r.stdout)
sheet = m["html"]
sheet_text = text(sheet)
pages = {}
for k, (slug, title, reviewed) in m["guides"].items():
    p = os.path.join(ROOT, "_dist", "guides", slug, "index.html")
    check("guide is built: " + slug, os.path.exists(p))
    raw = open(p, encoding="utf-8").read() if os.path.exists(p) else ""
    pages[k] = text(raw)
    check("reviewed date matches the guide: " + slug, ("Last reviewed " + reviewed) in pages[k])
    check("the sheet links the guide with ref=" + m["ref"],
          ('href="https://evanstonseniorcareguide.com/guides/' + slug + '/?ref=' + m["ref"] + '"') in sheet)
for k, s in m["rules"]:
    check("sentence is on guide " + k + ": " + s[:50], s in pages.get(k, ""))
    check("sentence is on the sheet: " + s[:50], s in sheet_text)
check("no telephone number on the sheet", not re.search(r"\b\d{3}-\d{3}-\d{4}\b", sheet_text))
# 27 Dec 2026. The owner, 26 Dec 2026: "Stop unnecessarily publicizing where I work." "Remove unnecessary references
# to my employer and personal employment from general educational content and communications." Until then this test
# REQUIRED a tour line naming his employer; it now holds the opposite. A failure here is not repaired by putting the
# line back: a tour line or an employment sentence on a printable is the owner's decision, never a session's.
check("disclosure is the default line, word for word",
      "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions." in sheet_text)
check("no tour line, no tour link and no word about the owner's employer on the sheet",
      not m["hasTour"] and not re.search(r"westminster|presbyterian|where the author works|employee of|tour=|plan-visit|class=.tour.", sheet, re.I))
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
print("FAIL" if fails else "PASS", "test_discharge_questions_pdf:", fails, "failure(s)")
sys.exit(1 if fails else 0)
