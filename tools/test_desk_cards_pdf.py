#!/usr/bin/env python3
"""Offline test: the desk cards and the dates on the sheets (ACQ-1817, 26 Dec 2026;
the check-a-place card and the dates on its sheet and the Evanston sheet, ACQ-1826).

Needs node and poppler-utils (pdfinfo, pdftotext); decodes the QR codes when
the Python package zxingcpp and Pillow are installed (pdftoppm renders the
card), and says SKIP for that one check otherwise. Checks, for each card in
tools/desk_cards.mjs: one 4.25 x 5.5 inch page under 200 KB that poppler
reads with no warnings; it prints the question /for-organizations/ prints,
Checked on and Good through (the sheet's own dates), the LINK_LINE of
tools/sheet_dates.mjs, a "What this is" box with "No sign-up
needed." (the words of the re-cut of 26 Dec 2026) and the default disclosure word for word; it names no
community and prints no phone number; its link and its QR code open the
guide page with the card's own ref tag, and that page offers the sheet;
/for-organizations/ offers the card. For each sheet: it prints Checked on
and Good through, and Good through is the oldest check date plus GOOD_DAYS.
Exit 0 on pass.
"""
import json, os, re, subprocess, sys, tempfile
from datetime import datetime, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "_dist")
DEFAULT_LINE = ("Evanston Senior Care Guide is an independent educational resource "
                "and currently receives no referral fees or commissions.")
LINK_LINE = "The link opens the guide page, which always carries the current sheet."
ORGS_LINE = "The current sheet is always at evanstonseniorcareguide.com/for-organizations/."
fails = 0


def check(name, ok, info=""):
    global fails
    print(("  ok    " if ok else "  FAIL  ") + name + (("  (" + str(info) + ")") if info and not ok else ""))
    if not ok:
        fails += 1


def run(*a):
    p = subprocess.run(a, capture_output=True, text=True)
    return p.stdout, p.stderr


js = """
const c = await import(process.argv[1] + '/tools/desk_cards.mjs');
const w = await import(process.argv[1] + '/tools/who_to_call_sheet.mjs');
const d = await import(process.argv[1] + '/tools/discharge_questions_sheet.mjs');
const s = await import(process.argv[1] + '/tools/sheet_dates.mjs');
const k = await import(process.argv[1] + '/tools/check_a_place_sheet.mjs');
const e = await import(process.argv[1] + '/tools/evanston_where_to_look_sheet.mjs');
console.log(JSON.stringify({cards: c.CARDS.map(x => ({...x, url: c.cardUrl(x)})), good_days: s.GOOD_DAYS,
  sheets: [["evanston-who-to-call.pdf", [w.CHECKED], w.GOOD_THROUGH],
           ["hospital-discharge-questions.pdf", Object.values(d.GUIDES).map(g => g[2]), d.GOOD_THROUGH],
           ["check-a-place-yourself.pdf", Object.values(k.REVIEWED), k.GOOD_THROUGH],
           ["senior-living-evanston-where-to-look.pdf", [e.DATA.read.idph, e.DATA.read.cms], e.GOOD_THROUGH]],
  reviewed: k.REVIEWED}));
"""
out = subprocess.run(["node", "--input-type=module", "-e", js, ROOT], capture_output=True, text=True)
if out.returncode:
    print(out.stderr)
    sys.exit("FAIL: could not read tools/desk_cards.mjs")
M = json.loads(out.stdout)
day = lambda s: datetime.strptime(s, "%d %B %Y")
fmt = lambda d: "%d %s" % (d.day, d.strftime("%B %Y"))
flat = lambda t: re.sub(r"\s+", " ", t.replace("\u00ad", "")).strip()
forg = open(os.path.join(DIST, "for-organizations", "index.html"), encoding="utf-8").read()

try:
    import zxingcpp
    from PIL import Image
except ImportError:
    zxingcpp = None

for c in M["cards"]:
    pdf = os.path.join(DIST, "downloads", "desk-card-%s.pdf" % c["name"])
    print(c["name"])
    check("the card is built", os.path.exists(pdf))
    if not os.path.exists(pdf):
        continue
    info, err = run("pdfinfo", pdf)
    check("poppler reads it with no warnings", err.strip() == "", err.strip()[:200])
    check("one page", re.search(r"^Pages:\s+1$", info, re.M) is not None)
    check("4.25 x 5.5 inches", "Page size:       306 x 396 pts" in info)
    check("under 200 KB", os.path.getsize(pdf) < 200 * 1024, os.path.getsize(pdf))
    text, err = run("pdftotext", pdf, "-")
    check("pdftotext reads it with no warnings", err.strip() == "", err.strip()[:200])
    t = flat(text)
    q = c["question"]
    check("the question in the family's words", q in t, q)
    check("/for-organizations/ asks the same question",
          q.replace("\u2019", "&rsquo;") in forg or q in forg)
    check("Checked on is the sheet's date", "Checked on %s." % c["checked"] in t, c["checked"])
    check("Good through is the sheet's date", "Good through %s." % c["good"] in t, c["good"])
    check("the line on the current one", LINK_LINE in t)
    # 26 Dec 2026 (re-cut of #559 on main 330cc454, supervising session's review):
    # "No sign-up, no form, nothing sold." became "No sign-up needed."; what the
    # guide says about selling is the owner's to word.
    check("a What this is box", "WHAT THIS IS" in t and "No sign-up needed." in t)
    check("the default disclosure, word for word", DEFAULT_LINE in t)
    check("names no community", not re.search(r"westminster|presbyterian|trulee|three crowns|mather|king home|merion", t, re.I))
    check("no phone number", not re.search(r"\d{3}-\d{3}-\d{4}", t))
    raw = open(pdf, "rb").read()
    check("its link is the guide with the card's own tag", c["url"].encode() in raw and
          c["url"].endswith("/?ref=" + c["ref"]) and c["ref"].startswith("card-"))
    check("no other link", set(re.findall(rb"https?://[^)\s>]+", raw)) <= {c["url"].encode()},
          set(re.findall(rb"https?://[^)\s>]+", raw)))
    # 27 Dec 2026 (ACQ-1854, the tour checklist card): every card opens a
    # general guide page, never the home page's tour section or a tour link,
    # and never a page whose wording is the owner's to change.
    check("opens a general guide, never a tour link",
          not re.search(r"tour=|#tour|#plan-visit|senior-living-evanston|assisted-living-evanston|licensed-assisted-living-evanston",
                        c["url"]), c["url"])
    page = os.path.join(DIST, "guides", c["slug"], "index.html")
    check("the guide it opens offers the sheet", os.path.exists(page) and
          ('href="/downloads/%s"' % c["sheet"]) in open(page, encoding="utf-8").read())
    check("/for-organizations/ offers the card", ('href="/downloads/desk-card-%s.pdf"' % c["name"]) in forg)
    if zxingcpp is None:
        print("  SKIP  the QR code opens the same link (zxingcpp or Pillow not installed)")
    else:
        with tempfile.TemporaryDirectory() as tmp:
            run("pdftoppm", "-r", "300", "-png", pdf, os.path.join(tmp, "c"))
            png = [f for f in os.listdir(tmp) if f.endswith(".png")]
            got = [r.text for r in zxingcpp.read_barcodes(Image.open(os.path.join(tmp, png[0])))] if png else []
        check("the QR code opens the same link", got == [c["url"]], got)

# 26 Dec 2026 (ACQ-1826): the check-a-place sheet's dates are the reviewed dates
# of the guides its lines come from, as build-guides.py gives them.
src = open(os.path.join(ROOT, "build-guides.py"), encoding="utf-8").read()
for slug, d in M["reviewed"].items():
    i = src.find('"slug": "%s"' % slug)
    m = re.search(r'"reviewed":\s*"(\d{4}-\d{2}-\d{2})"', src[i:]) if i >= 0 else None
    check("check-a-place: %s reviewed %s as build-guides.py gives it" % (slug, d),
          m is not None and fmt(datetime.strptime(m.group(1), "%Y-%m-%d")) == d, m and m.group(1))
# 27 Dec 2026 (ACQ-1854): the tour checklist's card. Its date is the one the
# checklist's own footer gives ("Checked November 2026").
tc = [c for c in M["cards"] if c["name"] == "tour-checklist"]
check("a card for the tour checklist", len(tc) == 1)
if tc:
    ft = flat(run("pdftotext", os.path.join(DIST, "downloads", "senior-living-tour-checklist.pdf"), "-")[0])
    check("tour checklist: the month of Checked on is the one its footer gives",
          "Checked %s." % tc[0]["checked"].split(" ", 1)[1] in ft, tc[0]["checked"])
    check("tour checklist: Good through is Checked on plus %d days" % M["good_days"],
          tc[0]["good"] == fmt(day(tc[0]["checked"]) + timedelta(days=M["good_days"])), tc[0]["good"])
    check("tour checklist: its sheet carries no tour link and no employer",
          not re.search(r"westminster|tour=|plan-visit", ft + open(os.path.join(DIST, "downloads", "senior-living-tour-checklist.pdf"), "rb").read().decode("latin-1"), re.I))
# The Evanston page's card is the owner's decision (26 Dec 2026): none is built.
check("no desk card for /senior-living-evanston/", not any("senior-living-evanston" in c["url"] for c in M["cards"]))

print("sheets")
for f, checked, good in M["sheets"]:
    pdf = os.path.join(DIST, "downloads", f)
    t = flat(run("pdftotext", pdf, "-")[0])
    oldest = min(day(x) for x in checked)
    want = fmt(oldest + timedelta(days=M["good_days"]))
    check(f + ": Good through is the oldest check plus %d days" % M["good_days"], good == want, (good, want))
    check(f + ": prints Checked on and Good through", ("Checked on %s." % fmt(oldest)) in t and ("Good through %s." % good) in t)
    # Reader check 26 Dec 2026: the discharge sheet's own link opens a guide that
    # does not offer the sheet, so it names /for-organizations/, which does.
    line = ORGS_LINE if f == "hospital-discharge-questions.pdf" else LINK_LINE
    check(f + ": the line on where the current one is", line in t)
    if f == "check-a-place-yourself.pdf":
        g = open(os.path.join(DIST, "guides", "check-illinois-inspection-records", "index.html"), encoding="utf-8").read()
        check(f + ": the guide it links offers it", ('href="/downloads/%s"' % f) in g)
    if f == "senior-living-evanston-where-to-look.pdf":
        g = open(os.path.join(DIST, "senior-living-evanston", "index.html"), encoding="utf-8").read()
        check(f + ": the page it links offers it", ('href="/downloads/%s"' % f) in g)
    if line == ORGS_LINE:
        check(f + ": /for-organizations/ offers it", ('href="/downloads/%s"' % f) in forg)
    # 26 Dec 2026 (re-cut of #559): the box ends "No sign-up needed."; the sentence on
    # selling and on how the tour line is offered is the owner's to word.
    check(f + ": a What this is box", "What this is." in t and "No sign-up needed." in t and "nothing sold" not in t)

print(("PASS" if not fails else "FAIL") + " test_desk_cards_pdf: %d failure(s)" % fails)
sys.exit(1 if fails else 0)
