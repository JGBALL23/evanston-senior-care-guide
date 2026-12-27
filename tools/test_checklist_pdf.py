#!/usr/bin/env python3
"""Offline test: the tour checklist PDF has the general footer (no community named, no tour line), and its links work.

Until 27 Dec 2026 this test REQUIRED a tour line in the footer; it now holds the opposite. A failure here is not
repaired by putting the words back or by adding an affiliation sentence.

Needs poppler-utils (pdfinfo, pdftotext). Checks: one US Letter page; exactly three links (homepage, Medicare
Care Compare, IDPH assisted living page), none with a query string; each link box covers its printed words and
no others; the official URLs match the ones the guides cite; the footer is the default line and the sentence
that the checklist ranks no community; no community named, nothing about the author and no tour request anywhere;
nothing is printed below the footer; the contract box names its law (210 ILCS 9/90) word for word; every
other word outside the footer paragraph stands where it stood in the file published before the change; no font was added; the link script leaves the file as it is. Exit 0 on pass.
"""
import html, os, re, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = os.path.join(ROOT, "_dist", "downloads", "senior-living-tour-checklist.pdf")
sys.path.insert(0, os.path.join(ROOT, "tools"))
from link_checklist_pdf import LINKS  # noqa: E402
URI = "https://evanstonseniorcareguide.com/"
CARE_COMPARE = "https://www.medicare.gov/care-compare/"
IDPH_AL = "https://dph.illinois.gov/topics-services/health-care-regulation/assisted-living.html"
# printed words each link must cover (and nothing else)
COVERS = {URI: ["evanstonseniorcareguide.com"],
          CARE_COMPARE: ["Medicare", "Care", "Compare."],
          IDPH_AL: ["IDPH's", "online", "list."]}
DEFAULT = "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions."
FOOTER = DEFAULT + " It ranks no community: use it on every tour. Educational only, not legal or financial advice. Checked November 2026."
# Words that may not be printed anywhere on a general printable.
GONE = re.compile(r"westminster|presbyterian|employee|employ|where the author works|where i work|want a tour|ask online", re.I)
FOOT_LEFT, FOOT_TOP = 260.0, 700.0   # the footer paragraph is the text right of and below this point (pt, from the top)
# 27 Dec 2026 (ACQ-1859, reader check C1 in ops/reviews/desk-card-tour-checklist.md on the loop branch): the
# contract box of the bottom band (right of x 355 pt, between 640 and 690 pt from the top) now names the law it
# rests on, 210 ILCS 9/90, the Assisted Living and Shared Housing Act (tools/checklist_contract_line_pdf.py).
# It is checked word for word on its own below; every other word is still compared with the old file.
BOX = lambda w: w[0] >= 355.0 and 640.0 <= w[1] <= 690.0
CONTRACT = ("Illinois assisted living law: the contract must state the base rate, extra-service fees and "
            "whether the community fee is refundable.")
fails = 0


def check(name, ok, info=""):
    global fails
    print(("  ok    " if ok else "  FAIL  ") + name + (("  (" + str(info) + ")") if info and not ok else ""))
    if not ok:
        fails += 1


def run(*a):
    p = subprocess.run(a, capture_output=True, text=True)
    return p.stdout, p.stderr


def words_of(path):
    bbox, _ = run("pdftotext", "-bbox", path, "-")
    return [(html.unescape(t), tuple(map(float, b)))
            for *b, t in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)<', bbox)]


info, err = run("pdfinfo", PDF)
check("pdfinfo parses it without warnings", err.strip() == "", err)
check("exactly one page", re.search(r"^Pages:\s+1$", info, re.M) is not None)
check("US Letter", "612 x 792 pts" in info)
check("the document's own description names no community", GONE.search(info) is None, info)
urls, _ = run("pdfinfo", "-url", PDF)
rows = [l.split() for l in urls.splitlines()[1:] if l.strip()]
check("exactly three links: homepage, Care Compare, IDPH",
      rows == [["1", "Annotation", u] for u in (URI, CARE_COMPARE, IDPH_AL)], rows)
check("link script targets the same three URLs", [l[0] for l in LINKS] == [URI, CARE_COMPARE, IDPH_AL])
raw = open(PDF, "rb").read()
uris = [u.decode() for u in re.findall(rb"/URI \(([^)]*)\)", raw)]
check("no query string or fragment on any link", [u for u in uris if re.search(r"[?#]", u)] == [], uris)
check("no link leads to the tour request", not [u for u in uris if re.search(r"tour=|plan-visit", u)], uris)
check("every link is borderless", raw.count(b"/Subtype /Link") == len(re.findall(rb"/Border \[ ?0 0 0 ?\]", raw)) == 3)
check("one /Type /Page object (not an incremental update)",
      len(re.findall(rb"/Type\s*/Page(?![a-zA-Z])", raw)) == 1)
# Official destinations must be ones the built guides already cite.
cited = set()
for dp, _, fs in os.walk(os.path.join(ROOT, "_dist", "guides")):
    for f in fs:
        if f.endswith(".html"):
            cited |= set(re.findall(r'href="(https://[^"]+)"', open(os.path.join(dp, f), encoding="utf-8").read()))
for u in (CARE_COMPARE, IDPH_AL):
    check("guides already cite " + u, u in cited)
words = words_of(PDF)
annots = []
for d in re.findall(rb"<<(?:[^<>]|<<[^<>]*>>)*/Subtype /Link(?:[^<>]|<<[^<>]*>>)*>>", raw):
    r = re.search(rb"/Rect \[ ?([\d. ]+?) ?\]", d)
    u = re.search(rb"/URI \(([^)]*)\)", d)
    if r and u:
        annots.append((r.group(1), u.group(1)))
for uri, want in COVERS.items():
    m = [r for r, u in annots if u.decode() == uri]
    if len(m) != 1:
        check("one link box for " + uri, False, m)
        continue
    a, b, c, d = map(float, m[0].split())
    inside = lambda w: a <= w[0] and c >= w[2] and b <= 792 - w[3] and d >= 792 - w[1]
    touches = lambda w: not (w[2] <= a or w[0] >= c or 792 - w[1] <= b or 792 - w[3] >= d)
    hit = [t for t, w in words if touches(w)]
    check("link box for %s covers %s" % (uri, " ".join(want)),
          all(any(t == x and inside(w) for t, w in words) for x in want), hit)
    check("link box for %s touches no other words" % uri, sorted(hit) == sorted(want), hit)
text, _ = run("pdftotext", "-layout", PDF, "-")
for s in ["Senior Living Tour Checklist", "evanstonseniorcareguide.com", "Ask two residents"]:
    check("still prints: " + s, s in text)
# The footer paragraph, read as the reader does: the words right of and below the address block, in order.
foot = [(t, w) for t, w in words if w[0] >= FOOT_LEFT and w[1] >= FOOT_TOP]
foot_text = " ".join(t for t, w in sorted(foot, key=lambda x: (round(x[1][1]), x[1][0])))
check("the footer is the default line, then that the checklist ranks no community, then the advice line",
      foot_text == FOOTER, foot_text)
box = " ".join(t for t, w in sorted([(t, w) for t, w in words if BOX(w)], key=lambda x: (round(x[1][1]), x[1][0])))
check("the contract box names the law it rests on, word for word", box == CONTRACT, box)
check("the unscoped contract line is gone", "Illinois law: the contract" not in " ".join(text.split()))
check("the contract box keeps its three lines inside the band",
      len({round(w[1]) for t, w in words if BOX(w)}) == 3 and max(w[2] for t, w in words if BOX(w)) <= 570)
check("no community named, nothing about the author and no tour request anywhere on the page",
      GONE.search(" ".join(t for t, w in words)) is None, GONE.findall(" ".join(t for t, w in words)))
check("the same holds for the text a search engine reads", GONE.search(" ".join(text.split())) is None)
check("nothing is printed below the footer (where the tour line stood)", [t for t, w in words if w[1] > 755.5] == [],
      [t for t, w in words if w[1] > 755.5])
check("the footer keeps its left edge and stays inside the table width",
      bool(foot) and abs(min(w[0] for t, w in foot) - 265.5) < 0.2 and max(w[2] for t, w in foot) <= 579)
check("the page content is one stream", len(re.findall(rb"/Contents \d+ 0 R", raw)) == 1 and b"/Contents [" not in raw)
check("no font was added", len(re.findall(rb"/Type /Font\b", raw)) == 8 and raw.count(b"/FontFile2") == 4)
with tempfile.TemporaryDirectory() as t:
    cp = os.path.join(t, "c.pdf")
    shutil.copy(PDF, cp)
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "link_checklist_pdf.py"), cp], capture_output=True)
    check("link script leaves the committed file as it is", open(cp, "rb").read() == raw)
    # Everything outside the footer paragraph stands where it stood in the last file published with the old
    # footer (main 3be5d41, 26 Dec 2026), if git has it.
    src = subprocess.run(["git", "-C", ROOT, "show", "3be5d41:_dist/downloads/senior-living-tour-checklist.pdf"], capture_output=True)
    if src.returncode == 0:
        op = os.path.join(t, "old.pdf")
        open(op, "wb").write(src.stdout)
        outside = lambda ws: [(tx, tuple(round(v, 1) for v in w)) for tx, w in ws
                              if not (w[0] >= FOOT_LEFT and w[1] >= FOOT_TOP) and not BOX(w)]
        old = words_of(op)
        check("every word outside the footer paragraph stands where it stood", outside(words) == outside(old),
              "%d words now, %d before" % (len(outside(words)), len(outside(old))))
        check("the old file is the one this test was written against",
              "Westminster" in " ".join(tx for tx, w in old) and len(outside(old)) > 200)
    try:
        import pikepdf  # noqa: F401
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "checklist_footer_pdf.py"), cp], capture_output=True, text=True)
        r2 = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "checklist_contract_line_pdf.py"), cp], capture_output=True, text=True,
                            cwd=os.path.join(ROOT, "tools"))
        check("the contract script leaves the committed file as it is", open(cp, "rb").read() == raw and "already rewritten" in r2.stdout, r2.stdout + r2.stderr)
        check("the footer script leaves the committed file as it is", open(cp, "rb").read() == raw and "already rewritten" in r.stdout, r.stdout + r.stderr)
    except ImportError:
        print("  --    the footer script was not re-run here (pikepdf is not installed)")
print("\n  %d failed" % fails)
sys.exit(1 if fails else 0)
