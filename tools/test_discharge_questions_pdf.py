#!/usr/bin/env python3
"""The discharge-questions printable (tools/discharge_questions_sheet.mjs) says
nothing the live guides do not: every sentence of rule on it is word for word
on the built page of the guide it names, each guide it names is live and its
reviewed date is the one printed, and it is one US Letter page with the
disclosure and the untagged tour line. ACQ-1075, 15 Dec 2026."""
import html, json, os, re, subprocess, sys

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
      "{html: m.html(), rules: m.RULES, guides: m.GUIDES, tour: m.TOUR_URI, line: m.TOUR_LINE, ref: m.REF})))")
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
check("disclosure line", "independent educational resource; it currently receives no referral fees or commissions" in sheet_text
      and "Not a Westminster Place publication." in sheet_text)
# 15 Dec 2026 (ACQ-1085, agreed by the supervising session): the tour line carries the sheet's own tag; re-pinned from the untagged checklist address.
check("tour line is the checklist's own sentence, with the sheet's own tag",
      m["line"] == "Want a tour of Westminster Place, where the author works? Ask online."
      and m["tour"] == "https://evanstonseniorcareguide.com/?ref=sheet-dc&tour=form#plan-visit" and ('href="' + m["tour"] + '"') in sheet)
check("no form, script or tracking on the sheet", not re.search(r"<form|<input|<script|<img|mailto:", sheet, re.I))
raw = open(PDF, "rb").read() if os.path.exists(PDF) else b""
t = raw.decode("latin1")
check("the PDF is published", len(raw) > 0)
check("one US Letter page under 200 KB", t[:5] == "%PDF-" and len(re.findall(r"/Type\s*/Page(?![a-zA-Z])", t)) == 1
      and re.search(r"/MediaBox\s*\[\s*0\s+0\s+612\s+792\s*\]", t) is not None and len(raw) < 200 * 1024, str(len(raw)) + " bytes")
print("FAIL" if fails else "PASS", "test_discharge_questions_pdf:", fails, "failure(s)")
sys.exit(1 if fails else 0)
