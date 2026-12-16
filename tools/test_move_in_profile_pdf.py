#!/usr/bin/env python3
"""The "about my parent" tour sheet (tools/move_in_profile_sheet.mjs) says
nothing the move-in steps guide does not: every rule phrase on it is on the
built guide page, its sources are the guide's own citations, and it is one
US Letter page with the disclosure and the untagged tour line, with no form,
script or tracking. Strategy lab, lens open-field, 13 Dec 2026."""
import html, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = os.path.join(ROOT, "_dist", "downloads", "about-my-parent-tour-sheet.pdf")
GUIDE = os.path.join(ROOT, "_dist", "guides", "how-long-to-move-into-assisted-living-illinois", "index.html")
fails = 0


def check(name, ok, detail=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" -- " + detail if detail and not ok else ""))
    if not ok:
        fails += 1


js = ("import('" + os.path.join(ROOT, "tools", "move_in_profile_sheet.mjs") + "').then(m => console.log(JSON.stringify("
      "{html: m.html(), phrases: m.PHRASES, src: m.SRC, tour: m.TOUR_URI, line: m.TOUR_LINE, guide: m.GUIDE_URL})))")
r = subprocess.run(["node", "-e", js], capture_output=True, text=True)
if r.returncode != 0:
    print("FAIL could not load the generator:", r.stderr.strip().splitlines()[-1:] or "")
    print("FAIL test_move_in_profile_pdf: 1 failure(s)")
    sys.exit(1)
m = json.loads(r.stdout)
sheet = m["html"]
guide_raw = open(GUIDE, encoding="utf-8").read()
guide = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", guide_raw)))
sheet_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", sheet)))
body = sheet[sheet.index("<body>"):sheet.index('<div class="foot">')]
body_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", body)))

for p in m["phrases"]:
    check("phrase is on the guide page: " + p[:50], p in guide)
    check("phrase is on the sheet: " + p[:50], p.lower() in sheet_text.lower())
check("no figure on the sheet but the 120 days", set(re.findall(r"\$\s?\d[\d,]*|\b\d+(?:\.\d+)?%|\b\d{2,}\b", body_text)) <= {"120", "13", "2004", "2026"},
      str(set(re.findall(r"\$\s?\d[\d,]*|\b\d+(?:\.\d+)?%|\b\d{2,}\b", body_text))))
for title, url in m["src"]:
    check("source is a citation of the guide: " + url, ('href="' + url + '"') in guide_raw)
check("no quotation marks around source text", "&ldquo;" not in sheet.split('class="foot"')[0])
check("disclosure lines", "independent educational resource; it currently receives no referral fees or commissions" in sheet_text
      and "employee of Westminster Place" in sheet_text and "not a Westminster Place publication" in sheet_text)
# 15 Dec 2026 (ACQ-1085, agreed by the supervising session): the tour line carries the sheet's own tag; re-pinned from the untagged checklist address.
check("tour line is the checklist's own sentence, with the sheet's own tag",
      m["line"] == "Want a tour of Westminster Place, where the author works? Ask online."
      and m["tour"] == "https://evanstonseniorcareguide.com/?ref=sheet-prof&tour=form#plan-visit" and ("href=\"" + m["tour"] + "\"") in sheet)
check("guide link carries ref=sheet-prof", m["guide"].endswith("/guides/how-long-to-move-into-assisted-living-illinois/?ref=sheet-prof"))
check("no form, script or tracking on the sheet", not re.search(r"<form|<input|<script|<img|mailto:", sheet, re.I))
raw = open(PDF, "rb").read() if os.path.exists(PDF) else b""
t = raw.decode("latin1")
check("the PDF is published", len(raw) > 0)
check("one US Letter page under 200 KB", t[:5] == "%PDF-" and len(re.findall(r"/Type\s*/Page(?![a-zA-Z])", t)) == 1
      and re.search(r"/MediaBox\s*\[\s*0\s+0\s+612\s+792\s*\]", t) is not None and len(raw) < 200 * 1024, str(len(raw)) + " bytes")
check("the guide page offers the PDF", 'href="/downloads/about-my-parent-tour-sheet.pdf"' in guide_raw)
print("FAIL" if fails else "PASS", "test_move_in_profile_pdf:", fails, "failure(s)")
sys.exit(1 if fails else 0)
