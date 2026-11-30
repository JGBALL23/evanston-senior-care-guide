"""Offline check: the "Remind me in January" calendar link (PJ10 step 1).

Run:  python3 tools/test_reminder_link.py   (reads _dist only; no network)

A visitor who is not ready to tour can put ONE event on their own calendar:
a static .ics file, or a Google Calendar link that opens Google's own
"add event" screen. Nothing is collected and nothing is sent to this site
beyond the ordinary request for the file. No new /t/ tally is added: the
privacy notice lists every tally and ends "That is the whole list", so the
count comes from requests for the .ics file and from return visits that
carry ref=cal-jan (the landing tally already notes how a visitor arrived).

Covers: the calendar file is valid iCalendar (CRLF line ends, lines folded
at 75 octets, one all-day VEVENT on Monday 11 January 2027, a stable UID,
the link back with ref=cal-jan); the Google Calendar link carries the same
date, title and link back; the line appears exactly once on the homepage
(in the tour section, after the checklist), on the assessment result and
on the holiday-visit guide, with identical hrefs everywhere; it asks for
nothing (no form, input, mailto or script); no beacon or tally path was
added for it; the external link opens safely.
"""
import io
import os
import re
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "_dist")
ICS = os.path.join(DIST, "downloads", "remind-me-january.ics")
ICS_HREF = "/downloads/remind-me-january.ics"
BACK = "https://evanstonseniorcareguide.com/?ref=cal-jan#tour"
GUIDE = os.path.join(DIST, "guides", "noticed-changes-in-parent-holiday-visit", "index.html")

passed = failed = 0


def check(name, ok, detail=""):
    global passed, failed
    if ok:
        passed += 1
    else:
        failed += 1
    print("%s  %-66s %s" % ("PASS" if ok else "FAIL", name, detail))


def read(p):
    return io.open(p, encoding="utf-8", newline="").read() if os.path.isfile(p) else ""


# ---- the calendar file ----
raw = io.open(ICS, "rb").read() if os.path.isfile(ICS) else b""
check("calendar file is published", len(raw) > 0)
text = raw.decode("utf-8", "replace")
check("every line ends in CRLF", text.endswith("\r\n") and "\n" not in text.replace("\r\n", ""))
phys = text.split("\r\n")[:-1]
check("no physical line is longer than 75 octets",
      all(len(l.encode("utf-8")) <= 75 for l in phys),
      str(max([len(l.encode("utf-8")) for l in phys] or [0])))
unfolded = text.replace("\r\n ", "").split("\r\n")[:-1]
props = {}
for l in unfolded:
    k, _, v = l.partition(":")
    props.setdefault(k, []).append(v)
check("starts and ends as one calendar",
      unfolded[0] == "BEGIN:VCALENDAR" and unfolded[-1] == "END:VCALENDAR")
check("exactly one event", props.get("BEGIN", []).count("VEVENT") == 1)
check("VERSION 2.0 and a PRODID", props.get("VERSION") == ["2.0"] and len(props.get("PRODID", [])) == 1)
check("a stable UID and a DTSTAMP",
      props.get("UID") == ["january-reminder-2027@evanstonseniorcareguide.com"] and
      re.match(r"^\d{8}T\d{6}Z$", (props.get("DTSTAMP") or [""])[0]) is not None)
check("all-day event on Monday 11 January 2027",
      props.get("DTSTART;VALUE=DATE") == ["20270111"] and props.get("DTEND;VALUE=DATE") == ["20270112"])
desc = (props.get("DESCRIPTION") or [""])[0].replace("\\,", ",").replace("\\;", ";")
check("the event links back with ref=cal-jan",
      props.get("URL") == [BACK] and BACK in desc)
check("the event names no community and no person",
      not re.search(r"westminster|@(?!evanstonseniorcareguide)", text, re.I))

# ---- the Google Calendar link ----
pages = {
    "homepage": read(os.path.join(DIST, "index.html")),
    "assessment result (app.js)": read(os.path.join(DIST, "app.js")),
    "holiday-visit guide": read(GUIDE),
}
GC_RE = re.compile(r'<a href="(https://calendar\.google\.com/calendar/render\?[^"]+)"([^>]*)>')
gc_hrefs = {}
for name, h in pages.items():
    m = GC_RE.findall(h)
    check("one Google Calendar link on the " + name, len(m) == 1, str(len(m)))
    if m:
        gc_hrefs[name] = m[0][0]
        check("it opens safely on the " + name,
              'rel="noopener"' in m[0][1] and 'target="_blank"' in m[0][1])
check("the Google Calendar link is identical everywhere", len(set(gc_hrefs.values())) == 1)
if gc_hrefs:
    q = urllib.parse.parse_qs(urllib.parse.urlparse(
        list(gc_hrefs.values())[0].replace("&amp;", "&")).query)
    check("Google Calendar: add-event template", q.get("action") == ["TEMPLATE"])
    check("Google Calendar: the same all-day date as the file", q.get("dates") == ["20270111/20270112"])
    check("Google Calendar: the same title as the file",
          q.get("text") == [(props.get("SUMMARY") or [""])[0]])
    check("Google Calendar: the same link back", BACK in (q.get("details") or [""])[0])

# ---- the line itself ----
ICS_LINK = '<a href="' + ICS_HREF + '" download="Senior-Care-Reminder-January.ics">'
for name, h in pages.items():
    check("one calendar-file link on the " + name, h.count(ICS_LINK) == 1, str(h.count(ICS_LINK)))
    m = re.search(r'<p class="narrow-p[a-z -]*remind-line">([\s\S]*?)</p>', h)
    block = m.group(1) if m else ""
    check("the reminder line is present on the " + name, bool(block))
    check("it states the date and asks for nothing on the " + name,
          "Monday, 11 January" in block and "asks for no name, email or phone number" in block and
          not re.search(r"<form|<input|mailto:|onclick|<script", block, re.I))
    check("no beacon on the reminder links on the " + name, "data-beacon" not in block)
home = pages["homepage"]
tour = (re.search(r'<section[^>]*\bid="tour"[^>]*>[\s\S]*?</section>', home) or [""])[0]
check("homepage: the line sits in the tour section, after the checklist",
      ICS_LINK in tour and tour.index(ICS_LINK) > tour.index('class="dl-cta"'))
check("no tally path was added for the reminder",
      not re.search(r"/t/[a-z0-9-]*(remind|calendar|cal-)", "\n".join(pages.values()), re.I) and
      not any(re.search(r"remind|calendar", f) for f in os.listdir(os.path.join(DIST, "t"))))

print("\n  %d passed, %d failed   (%d checks)" % (passed, failed, passed + failed))
sys.exit(0 if failed == 0 else 1)
