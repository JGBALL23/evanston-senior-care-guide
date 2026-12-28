#!/usr/bin/env python3
"""The Evanston where-to-look printable (tools/evanston_where_to_look_sheet.mjs)
says nothing the page /senior-living-evanston/ does not: every sentence on it
is on the built page word for word, its counts are the page's counts, its
lists are the page's links, it names no community in either state of the page,
it gives the page's own heading, it carries the default disclosure line and no tour line, and it is one
US Letter page linked from the page. Task ACQ-1812, 26 Dec 2026."""
import html, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = os.path.join(ROOT, "_dist", "downloads", "senior-living-evanston-where-to-look.pdf")
PAGE = os.path.join(ROOT, "_dist", "senior-living-evanston", "index.html")
DATA = json.load(open(os.path.join(ROOT, "data", "evanston-communities.json"), encoding="utf-8"))
fails = 0


def check(name, ok, detail=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" -- " + detail if detail and not ok else ""))
    if not ok:
        fails += 1


js = ("import('" + os.path.join(ROOT, "tools", "evanston_where_to_look_sheet.mjs") + "').then(m => console.log(JSON.stringify("
      "{html: m.html(), sentences: m.SENTENCES, lists: m.LISTS, n: m.N, url: m.PAGE_URL, disc: m.DISCLOSURE, heading: m.PAGE_HEADING})))")
r = subprocess.run(["node", "-e", js], capture_output=True, text=True)
if r.returncode != 0:
    print("FAIL could not load the generator:", (r.stderr.strip().splitlines() or [""])[-1])
    print("FAIL test_evanston_where_to_look_pdf: 1 failure(s)")
    sys.exit(1)
m = json.loads(r.stdout)
sheet = m["html"]
page_raw = open(PAGE, encoding="utf-8").read()
norm = lambda t: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
page = norm(page_raw)
sheet_text = norm(sheet)

h1 = norm(re.search(r"<h1[^>]*>(.*?)</h1>", page_raw, re.S).group(1)).strip()
check("the sheet gives the page's own heading", m["heading"] == h1 and h1 in sheet_text, h1)
for q in m["sentences"]:
    check("sentence is on the page: " + q[:50], q in page)
    check("sentence is on the sheet: " + q[:50], q in sheet_text)
for k, label in (("assisted", "on the State’s list"), ("memory", "state-listed programs"), ("nursing", "on Medicare’s list")):
    want = sum(1 for c in DATA["communities"] if k in c["kinds"])
    check("count for %s is the data's (%d)" % (k, want), m["n"][k] == want and ("%d %s" % (want, label)) in page and ("%d %s" % (want, label)) in sheet_text)
for k, (label, url) in m["lists"].items():
    check("list is one the page links: " + url, ('href="' + url + '"') in page_raw and label in page)
    check("list is on the sheet: " + url, url.replace("https://", "") in sheet_text and label in sheet_text)
for c in DATA["communities"]:
    name = html.unescape(c["name"])
    check("names no community: " + name, name not in sheet_text)
check("no Westminster Place and no tour line", "Westminster" not in sheet and "tour=form" not in sheet)
check("default disclosure line, once", sheet_text.count(m["disc"]) == 1
      and m["disc"] == "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.")
check("page link carries ref=sheet-evanston", m["url"] == "https://evanstonseniorcareguide.com/senior-living-evanston/?ref=sheet-evanston"
      and ('href="' + m["url"] + '"') in sheet)
check("no form, script or tracking on the sheet", not re.search(r"<form|<input|<script|<img|mailto:", sheet, re.I))
check("the page links the sheet", 'href="/downloads/senior-living-evanston-where-to-look.pdf"' in page_raw)
raw = open(PDF, "rb").read() if os.path.exists(PDF) else b""
t = raw.decode("latin1")
check("the PDF is published", len(raw) > 0)
check("one US Letter page under 200 KB", t[:5] == "%PDF-" and len(re.findall(r"/Type\s*/Page(?![a-zA-Z])", t)) == 1
      and re.search(r"/MediaBox\s*\[\s*0\s+0\s+612\s+792\s*\]", t) is not None and len(raw) < 200 * 1024, str(len(raw)) + " bytes")
print("FAIL" if fails else "PASS", "test_evanston_where_to_look_pdf:", fails, "failure(s)")
sys.exit(1 if fails else 0)
