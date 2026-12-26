#!/usr/bin/env python3
"""Read again every outside page that lists the guide, and write what was found.

The owner, 26 Dec 2026: "Distinguish recurring link activity from confirmed distribution and genuine family visits."
A placement is confirmed distribution only while the organisation's own page still carries the link. This reads each
page in ops/cloud.json scoreboard.outside_links.listings and writes the day and the finding beside it, so that
"2 placements" is a figure somebody read, with its date, and not a figure remembered.

  python3 -I ops/research/read_placements.py         read each page, print, write the reads into ops/cloud.json
  python3 -I ops/research/read_placements.py --dry   read and print; write nothing
  python3 -I ops/research/read_placements.py --selftest

Public pages only, one GET each; it sends nothing and stores facts about a page (answer code, link present), nothing
about a person. A page that could not be read is written as unread (link_present null), never as gone: "gone" needs
a 200 answer without the link, and then this prints GONE and changes no total: taking a page off the list is a
session's entry, with a note.
"""
import datetime as dt, json, os, re, sys, urllib.request

OPS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLOUD = os.path.join(OPS, "cloud.json")
SITE = "evanstonseniorcareguide.com"
R211 = re.compile(r"211metrochicago\.org/search-for-resources/resource/(\d+)")


def address(page):
    """The address that answers with the page's content. The 2-1-1 record page is drawn by script; its own public
    API returns the same record (ops/research/read_211.py)."""
    m = R211.search(page or "")
    return "https://api.211metrochicago.org/api/programs/%s" % m.group(1) if m else page


def judge(status, body, tag=None):
    if status != 200 or body is None:
        return {"link_present": None, "tag_present": None}
    return {"link_present": SITE in body, "tag_present": ("ref=%s" % tag in body) if tag else None}


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "text/html,application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, None
    except Exception:
        return None, None


def selftest():
    assert address("https://211metrochicago.org/search-for-resources/resource/98001918") == "https://api.211metrochicago.org/api/programs/98001918"
    assert address("https://example.org/seniors/") == "https://example.org/seniors/"
    assert judge(200, "see https://evanstonseniorcareguide.com/?ref=ls-1", "ls-1") == {"link_present": True, "tag_present": True}
    assert judge(200, "nothing here", "ls-1") == {"link_present": False, "tag_present": False}
    assert judge(503, None) == {"link_present": None, "tag_present": None} and judge(None, None)["link_present"] is None
    print("selftest ok: an unread page is unread, not gone")


def main():
    if "--selftest" in sys.argv: return selftest()
    cloud = json.load(open(CLOUD, encoding="utf-8"))
    ol = (cloud.get("scoreboard") or {}).get("outside_links")
    if not isinstance(ol, dict) or not isinstance(ol.get("listings"), list):
        sys.exit("ops/cloud.json has no scoreboard.outside_links.listings: placements are unread, not zero")
    now = dt.datetime.utcnow(); day = now.strftime("%-d %b %Y"); unread = gone = 0
    for item in ol["listings"]:
        if not isinstance(item, dict) or not item.get("page"):
            unread += 1; print("UNREAD (no address in the record): %s" % json.dumps(item)[:120]); continue
        m = re.search(r"\(tag ([a-z0-9-]+)\)", str(item.get("kind") or ""))
        tag = m.group(1) if m and ("ref=%s" % m.group(1)) in str(item.get("read_today") or "") + str(item.get("links_to") or "") else None
        status, body = fetch(address(item["page"]))
        got = judge(status, body, tag)
        if got["link_present"] is None:
            unread += 1; said = "%s by ops/research/read_placements.py: not read (answer %s); the earlier read stands: %s" % (day, status, str(item.get("read_today") or "none")[:160])
        elif got["link_present"]:
            said = "%s by ops/research/read_placements.py: HTTP 200, the link present%s" % (day, {True: ", the tagged link ?ref=%s present" % tag, False: ", but the tag ?ref=%s is not on it" % tag, None: ""}[got["tag_present"]])
        else:
            gone += 1; said = "%s by ops/research/read_placements.py: HTTP 200 and the link is NOT on the page" % day
        print("%s  %s\n   %s" % ("GONE  " if got["link_present"] is False else "unread" if got["link_present"] is None else "live  ", item["page"], said))
        item["read_today"] = said; item["link_present"] = got["link_present"]; item["read_utc"] = now.strftime("%Y-%m-%dT%H:%MZ")
    live = sum(1 for i in ol["listings"] if isinstance(i, dict) and i.get("link_present") is True)
    print("%d of %d pages carry the link today; %d unread; %d gone." % (live, len(ol["listings"]), unread, gone))
    if gone:
        print("GONE: a page answered without the link. No total was changed: take it off the list and lower totals.placements_live in one entry, with a note of the day.")
    if "--dry" in sys.argv: return
    if not unread:
        ol["checked_utc"] = now.strftime("%Y-%m-%dT%H:%MZ"); ol["by"] = "ops/research/read_placements.py"
    with open(CLOUD, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(cloud, indent=1, ensure_ascii=True) + "\n")      # the file's own formatting
    print("written to ops/cloud.json%s" % ("" if not unread else "; checked_utc left as it was, because not every page was read"))


if __name__ == "__main__":
    main()
