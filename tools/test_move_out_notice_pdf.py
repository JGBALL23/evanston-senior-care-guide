#!/usr/bin/env python3
"""The move-out notice printable (tools/move_out_notice_sheet.mjs) says nothing
the guide does not: every sentence of rule on it is on the built guide page
word for word, every telephone number on it is one the guide prints, its
sources are the guide's own citations, and it is one US Letter page with the
disclosure and the untagged tour line. Strategy lab, 14 Dec 2026."""
import html, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = os.path.join(ROOT, "_dist", "downloads", "assisted-living-move-out-notice-checklist.pdf")
GUIDE = os.path.join(ROOT, "_dist", "guides", "illinois-assisted-living-involuntary-move-out", "index.html")
fails = 0


def check(name, ok, detail=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" -- " + detail if detail and not ok else ""))
    if not ok:
        fails += 1


js = ("import('" + os.path.join(ROOT, "tools", "move_out_notice_sheet.mjs") + "').then(m => console.log(JSON.stringify("
      "{html: m.html(), rules: m.RULES, src: m.SRC, tour: m.TOUR_URI, line: m.TOUR_LINE, phones: m.PHONES, guide: m.GUIDE_URL})))")
r = subprocess.run(["node", "-e", js], capture_output=True, text=True)
if r.returncode != 0:
    print("FAIL could not load the generator:", r.stderr.strip().splitlines()[-1:] or "")
    print("FAIL test_move_out_notice_pdf: 1 failure(s)")
    sys.exit(1)
m = json.loads(r.stdout)
sheet = m["html"]
guide_raw = open(GUIDE, encoding="utf-8").read()
guide = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", guide_raw)))
sheet_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", sheet)))

PAPERS = []
for q in m["rules"] + PAPERS:
    check("sentence is on the guide page: " + q[:50], q.lower() in guide.lower())
    check("sentence is on the sheet: " + q[:50], q in sheet_text)
for n in re.findall(r"\b(?:1-)?\d{3}-\d{3}-\d{4}\b", sheet_text):
    check("telephone number is one the guide prints: " + n, n in guide and n in m["phones"])
for n in m["phones"]:
    check("telephone number is on the sheet: " + n, n in sheet_text)
for title, url in m["src"]:
    check("source is a citation of the guide: " + url, ('href="' + url + '"') in guide_raw)
check("disclosure line", "independent educational resource; it currently receives no referral fees or commissions" in sheet_text
      and "Not a Westminster Place publication." in sheet_text)
check("tour line is the checklist's own sentence, untagged",
      m["line"] == "Want a tour of Westminster Place, where the author works? Ask online."
      and m["tour"] == "https://evanstonseniorcareguide.com/?tour=form#plan-visit" and ("href=\"" + m["tour"] + "\"") in sheet)
check("guide link carries ref=sheet-moveout", m["guide"].endswith("/guides/illinois-assisted-living-involuntary-move-out/?ref=sheet-moveout"))
check("no form, script or tracking on the sheet", not re.search(r"<form|<input|<script|<img|mailto:", sheet, re.I))
raw = open(PDF, "rb").read() if os.path.exists(PDF) else b""
t = raw.decode("latin1")
check("the PDF is published", len(raw) > 0)
check("one US Letter page under 200 KB", t[:5] == "%PDF-" and len(re.findall(r"/Type\s*/Page(?![a-zA-Z])", t)) == 1
      and re.search(r"/MediaBox\s*\[\s*0\s+0\s+612\s+792\s*\]", t) is not None and len(raw) < 200 * 1024, str(len(raw)) + " bytes")
print("FAIL" if fails else "PASS", "test_move_out_notice_pdf:", fails, "failure(s)")
sys.exit(1 if fails else 0)
