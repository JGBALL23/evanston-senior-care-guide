#!/usr/bin/env python3
"""The memory care visit printable (tools/memory_care_visit_sheet.mjs) says
nothing the live guide does not: every sentence on it is printed word for word
on /guides/memory-care-evanston/, its links are links that guide carries, it
names no community and recommends none, it carries the default disclosure line
and no tour line, it is one US Letter page, and the guide, the Evanston page
and the homepage's tour section link it. Task ACQ-1841, 26 Dec 2026."""
import html, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = os.path.join(ROOT, "_dist", "downloads", "memory-care-visit-questions.pdf")
HUB = os.path.join(ROOT, "_dist", "senior-living-evanston", "index.html")
HOME = os.path.join(ROOT, "_dist", "index.html")
fails = 0


def check(name, ok, detail=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" -- " + detail if detail and not ok else ""))
    if not ok:
        fails += 1


js = ("import('" + os.path.join(ROOT, "tools", "memory_care_visit_sheet.mjs") + "').then(m => console.log(JSON.stringify("
      "{html: m.html(), sentences: m.SENTENCES, lists: m.LISTS, url: m.GUIDE_URL, guide: m.GUIDE, disc: m.DISCLOSURE})))")
r = subprocess.run(["node", "-e", js], capture_output=True, text=True)
if r.returncode != 0:
    print("FAIL could not load the generator:", (r.stderr.strip().splitlines() or [""])[-1])
    print("FAIL test_memory_care_visit_pdf: 1 failure(s)")
    sys.exit(1)
m = json.loads(r.stdout)
sheet = m["html"]
norm = lambda t: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
sheet_text = norm(sheet)
pages = {}
def page(slug):
    if slug not in pages:
        raw = open(os.path.join(ROOT, "_dist", "guides", slug, "index.html"), encoding="utf-8").read()
        pages[slug] = (raw, norm(raw))
    return pages[slug]

for q in m["sentences"]:
    check("sentence is on %s: %s" % (m["guide"], q[:50]), q in page(m["guide"])[1])
    check("sentence is on the sheet: " + q[:50], q in sheet_text)
g_raw, g_text = page(m["guide"])
for k, (label, url) in m["lists"].items():
    check("link is one the guide carries: " + url, ('href="' + url + '"') in g_raw)
    check("link is on the sheet: " + url, url.replace("https://", "") in sheet_text)
h1 = re.search(r"<h1[^>]*>(.*?)</h1>", g_raw, re.S)
check("the lead names the guide by its heading", h1 is not None and norm(h1.group(1)).strip() in sheet_text)
data = json.load(open(os.path.join(ROOT, "data", "evanston-communities.json"), encoding="utf-8")) if os.path.exists(os.path.join(ROOT, "data", "evanston-communities.json")) else {"communities": []}
for c in data.get("communities", []):
    name = html.unescape(c["name"])
    check("names no community: " + name, name not in sheet_text)
check("no Westminster Place and no tour line", "Westminster" not in sheet and "tour=form" not in sheet)
check("default disclosure line, once", sheet_text.count(m["disc"]) == 1
      and m["disc"] == "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.")
check("guide link carries ref=sheet-memory", m["url"] == "https://evanstonseniorcareguide.com/guides/memory-care-evanston/?ref=sheet-memory"
      and ('href="' + m["url"] + '"') in sheet)
check("no form, script or tracking on the sheet", not re.search(r"<form|<input|<script|<img|mailto:", sheet, re.I))
LINK = 'href="/downloads/memory-care-visit-questions.pdf"'
check("the memory care guide links the sheet", LINK in g_raw)
check("the Evanston page links the sheet", os.path.exists(HUB) and LINK in open(HUB, encoding="utf-8").read())
home = open(HOME, encoding="utf-8").read() if os.path.exists(HOME) else ""
tour = home[home.find('id="tour"'):home.find('</section>', home.find('id="tour"'))] if 'id="tour"' in home else ""
check("the homepage's tour section links the sheet", LINK in tour)
check("the homepage's tour section points to where to look", 'href="/senior-living-evanston/' in tour)
raw = open(PDF, "rb").read() if os.path.exists(PDF) else b""
t = raw.decode("latin1")
check("the PDF is published", len(raw) > 0)
check("one US Letter page under 200 KB", t[:5] == "%PDF-" and len(re.findall(r"/Type\s*/Page(?![a-zA-Z])", t)) == 1
      and re.search(r"/MediaBox\s*\[\s*0\s+0\s+612\s+792\s*\]", t) is not None and len(raw) < 200 * 1024, str(len(raw)) + " bytes")
print("FAIL" if fails else "PASS", "test_memory_care_visit_pdf:", fails, "failure(s)")
sys.exit(1 if fails else 0)
