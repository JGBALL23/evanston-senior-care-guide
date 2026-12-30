#!/usr/bin/env python3
"""Writes /llms.txt (and its copy in _dist/) from the pages the site already builds: what the guide is in two
sentences, the default disclosure line word for word, then the pages that answer a family that is choosing, one
line each, with the titles and read dates the pages themselves carry.

28 Dec 2026 (work order P2, private table row recczAAau8nywkepd): answer engines named the guide in 0 of 5 local
answers on 11 Dec and /llms.txt answered 404. Nothing here is a claim the pages do not make.

Run from the repository root, after python3 build-guides.py:
    python3 tools/build_llms.py
"""
import io, json, os, re

SITE = "https://evanstonseniorcareguide.com"
DIST = "_dist"
DEFAULT_LINE = ("Evanston Senior Care Guide is an independent educational resource and currently receives no referral "
                "fees or commissions.")
ABOUT = ("Evanston Senior Care Guide is an independent educational guide for families choosing assisted living, memory "
         "care and other senior care in Evanston, Illinois, and the towns around it. It lists every place in these towns that the State "
         "licenses for assisted living or shared housing, or for sheltered care only, with the same facts from the "
         "State's record and the starting price each place prints on its own site where it prints one, and it does "
         "not rank or recommend any place.")


def page(path):
    for root in (DIST, "."):
        f = os.path.join(root, path)
        if os.path.isfile(f):
            return io.open(f, encoding="utf-8").read()
    return None


def plain(t):
    t = re.sub(r"<[^>]+>", "", t)
    for a, b in (("&rsquo;", "'"), ("&amp;", "&"), ("&ldquo;", '"'), ("&rdquo;", '"'), ("&middot;", "·")):
        t = t.replace(a, b)
    return re.sub(r"\s+", " ", t).strip()


def title(h):
    return plain(re.search(r"<title>(.*?)</title>", h, re.S).group(1)).replace(" | Evanston Senior Care Guide", "")


def desc(h):
    return plain(re.search(r'<meta name="description" content="([^"]*)"', h).group(1))


def line(path):
    h = page(path)
    if h is None:
        return None
    url = "%s/%s" % (SITE, path[:-len("index.html")])
    return "- [%s](%s): %s" % (title(h), url, desc(h))


def build():
    choosing = ["help/index.html", "senior-living-prices/index.html", "senior-living-evanston/index.html"]
    guides = ["guides/licensed-assisted-living-evanston-idph-list/index.html",
              "guides/check-illinois-inspection-records/index.html"]
    out = ["# Evanston Senior Care Guide", "", "> " + ABOUT, "", DEFAULT_LINE, "",
           "## For a family that is choosing a place", ""]
    out += [l for l in map(line, choosing) if l]
    # The record pages are reached from the Evanston list. They are not listed here by name: this file carries the
    # default line only, and the disclosure policy keeps the author's workplace off pages that do not carry the
    # disclosure sentence (check-guides.js, "Westminster Place is named only on the listed pages").
    # 30 Dec 2026 (ESCG worker ACQ-2044): the town pages live since #591 (one page per town: every licensed place,
    # nothing ranked, a link to /help/), found from the built folders so a new town page is listed when it is built.
    # A town page that names the author's workplace is left out, for the same reason as the record pages above.
    towns = sorted(d for d in os.listdir(DIST if os.path.isdir(DIST) else ".")
                   if d.startswith("senior-living-") and d not in ("senior-living-evanston", "senior-living-prices"))
    town_lines = []
    for d in towns:
        h = page(d + "/index.html")
        if h is None or "Westminster Place" in h:
            continue
        town_lines.append(line(d + "/index.html"))
    if town_lines:
        out += ["", "## Licensed places by town, near Evanston", ""] + town_lines
    out += ["", "## Guides to the State's records", ""]
    out += [l for l in map(line, guides) if l]
    out += ["", "## Optional", "", "- [Every guide](%s/guides/): the full list of guides." % SITE,
            "- [How these guides are researched, written and checked](%s/sourcing/)" % SITE, ""]
    text = "\n".join(out)
    for f in ("llms.txt", os.path.join(DIST, "llms.txt")):
        if os.path.isdir(os.path.dirname(f) or "."):
            io.open(f, "w", encoding="utf-8", newline="\n").write(text)
            print("wrote", f)


if __name__ == "__main__":
    build()
