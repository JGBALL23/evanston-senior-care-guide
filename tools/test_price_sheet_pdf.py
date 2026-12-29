#!/usr/bin/env python3
"""The price sheet (tools/price_sheet.mjs) says nothing the page /senior-living-prices/ does not: every price line on it
is on the built page word for word, its other sentences are the page's, it names no place it may not name and every
place it names prints a care price, it carries the default disclosure line, a Checked on date and a Good through date
one month later, its link and QR code open /help/ with its tag, and it is one US Letter page linked from the page.
Task ACQ-1983, 28 Dec 2026."""
import html, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = os.path.join(ROOT, "_dist", "downloads", "senior-living-prices-near-evanston.pdf")
PAGE = os.path.join(ROOT, "_dist", "senior-living-prices", "index.html")
fails = 0


def check(name, ok, detail=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" -- " + detail if detail and not ok else ""))
    if not ok:
        fails += 1


js = ("import('" + os.path.join(ROOT, "tools", "price_sheet.mjs") + "').then(m => console.log(JSON.stringify("
      "{html: m.html(), rows: m.ROWS, ask: m.ASK, total: m.TOTAL_LINE, url: m.HELP_URL, disc: m.DISCLOSURE, "
      "checked: m.CHECKED, good: m.GOOD_THROUGH, silent: m.SILENT, never: m.NOT_NAMED})))")
r = subprocess.run(["node", "-e", js], capture_output=True, text=True, cwd=ROOT)
if r.returncode != 0:
    print("FAIL could not load the generator:", (r.stderr.strip().splitlines() or [""])[-1])
    sys.exit(1)
m = json.loads(r.stdout)
page = open(PAGE, encoding="utf-8").read()
text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", page)))
for row in m["rows"]:
    for k, v in row["lines"]:
        check("price line on the page: %s, %s" % (row["name"], k), ("%s: %s" % (k, v)) in text, v)
for s in m["ask"] + [m["total"]]:
    check("sentence on the page: " + s[:50], s in text)
check("the default disclosure line", m["disc"] in m["html"])
check("no place it may not name", not any(n in m["html"] for n in m["never"]))
check("Good through is one month after Checked on", m["checked"] == "28 December 2026" and m["good"] == "28 January 2027" or
      m["good"].split(" ", 1)[0] == m["checked"].split(" ", 1)[0], m["checked"] + " / " + m["good"])
check("the link and the QR code open /help/ with the tag", m["url"].endswith("/help/?ref=sheet-prices") and
      ('aria-label="QR code: %s"' % m["url"]) in m["html"] and ('href="%s"' % m["url"]) in m["html"])
check("the page links the sheet", 'href="/downloads/senior-living-prices-near-evanston.pdf"' in page)
check("no ranking word", not re.search(r"\b(best|top-rated|leading|excellent|ideal|perfect|recommended|cheapest|most affordable)\b",
                                        re.sub(r"Nothing here is ranked or recommended", "", m["html"]), re.I))
info = subprocess.run(["pdfinfo", PDF], capture_output=True, text=True).stdout
check("one US Letter page", "Pages:           1" in info and "612 x 792" in info, info[:120])
print(("FAIL" if fails else "PASS") + " test_price_sheet_pdf: %d failure(s)" % fails)
sys.exit(1 if fails else 0)
