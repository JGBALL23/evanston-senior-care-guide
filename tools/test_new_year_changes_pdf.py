#!/usr/bin/env python3
"""The 1 January 2027 printable (tools/new_year_changes_sheet.mjs) says nothing the
guide does not: every quotation and figure on it is on the built guide page, its
sources are the guide's own citations, and it is one US Letter page with the
default disclosure, no tour line, its dates, and the line on where the current
sheet is; /for-organizations/ offers it. ESCG worker ACQ-2032, 30 Dec 2026."""
import html, json, os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "_dist")
GUIDE = os.path.join(DIST, "guides", "new-year-changes-older-parents-illinois", "index.html")
ORGS = os.path.join(DIST, "for-organizations", "index.html")
fails = 0


def check(name, ok, detail=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" -- " + str(detail) if detail and not ok else ""))
    if not ok:
        fails += 1


js = ("Promise.all([import('" + os.path.join(ROOT, "tools", "new_year_changes_sheet.mjs") + "'), import('"
      + os.path.join(ROOT, "tools", "sheet_dates.mjs") + "')]).then(([m, d]) => console.log(JSON.stringify("
      "{html: m.html(), quotes: m.QUOTES, figures: m.FIGURES, src: m.SRC, file: m.FILE, checked: m.CHECKED, good: m.GOOD_THROUGH,"
      " want_good: d.goodThrough(m.CHECKED), orgs_line: d.ORGS_LINE, hasTour: ('TOUR_URI' in m) || ('TOUR_LINE' in m), guide: m.GUIDE_URL})))")
r = subprocess.run(["node", "-e", js], capture_output=True, text=True)
if r.returncode != 0:
    print("FAIL could not load the generator:", r.stderr.strip().splitlines()[-1:] or "")
    print("FAIL test_new_year_changes_pdf: 1 failure(s)")
    sys.exit(1)
m = json.loads(r.stdout)
PDF = os.path.join(DIST, "downloads", m["file"])
sheet = m["html"]
guide_raw = open(GUIDE, encoding="utf-8").read()
guide = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", guide_raw)))
sheet_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", sheet)))

for q in m["quotes"]:
    check("quotation is on the guide page: " + q[:50], q in guide)
    check("quotation is on the sheet: " + q[:50], q in sheet_text)
for f in m["figures"]:
    check("figure is on the guide page: " + f, f in guide)
    check("figure is on the sheet: " + f, f in sheet_text)
for f in set(re.findall(r"\$[\d,]+(?:\.\d\d)?", sheet_text)):
    check("every dollar figure on the sheet is in a quotation or the figure list: " + f,
          any(f in x for x in m["quotes"] + m["figures"]))
for title, url in m["src"]:
    check("source is a citation of the guide: " + url, ('href="' + url + '"') in guide_raw)
check("disclosure is the default line, word for word",
      "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions." in sheet_text)
check("no tour line, no tour link and no community named on the sheet",
      not m["hasTour"] and not re.search(r"westminster|presbyterian|where the author works|employee of|tour=|plan-visit|class=.tour.", sheet, re.I))
check("guide link carries ref=sheet-ny27", m["guide"].endswith("/guides/new-year-changes-older-parents-illinois/?ref=sheet-ny27"))
check("no form, script or tracking on the sheet", not re.search(r"<form|<input|<script|<img|mailto:", sheet, re.I))
check("Good through is Checked on plus the sheets' days", m["good"] == m["want_good"], (m["good"], m["want_good"]))
check("/for-organizations/ offers it", ('href="/downloads/%s"' % m["file"]) in open(ORGS, encoding="utf-8").read())
raw = open(PDF, "rb").read() if os.path.exists(PDF) else b""
t = raw.decode("latin1")
check("the PDF is published", len(raw) > 0)
check("one US Letter page under 200 KB", t[:5] == "%PDF-" and len(re.findall(r"/Type\s*/Page(?![a-zA-Z])", t)) == 1
      and re.search(r"/MediaBox\s*\[\s*0\s+0\s+612\s+792\s*\]", t) is not None and len(raw) < 200 * 1024, str(len(raw)) + " bytes")
if raw and shutil.which("pdftotext") and shutil.which("pdfinfo"):
    pdf_text = re.sub(r"\s+", " ", subprocess.run(["pdftotext", PDF, "-"], capture_output=True, text=True).stdout)
    pdf_urls = subprocess.run(["pdfinfo", "-url", PDF], capture_output=True, text=True).stdout
    check("the published PDF names no community and links no tour request",
          not re.search(r"westminster|presbyterian|where the author works|employee of|want a tour", pdf_text, re.I)
          and not re.search(r"tour=|plan-visit", pdf_urls))
    check("the published PDF carries the default line", "independent educational resource and currently receives no referral fees or commissions" in pdf_text)
    check("the published PDF prints Checked on, Good through and where the current sheet is",
          ("Checked on %s." % m["checked"]) in pdf_text and ("Good through %s." % m["good"]) in pdf_text and m["orgs_line"] in pdf_text)
    check("the published PDF is the current build (its dates match the generator)", ("re-read %s" % m["checked"]) in pdf_text)
print("FAIL" if fails else "PASS", "test_new_year_changes_pdf:", fails, "failure(s)")
sys.exit(1 if fails else 0)
