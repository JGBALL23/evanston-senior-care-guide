#!/usr/bin/env python3
"""Writes, from data/town-records.json and data/help-places.json:
- /senior-living-<town>/<slug>/index.html: the State's license and inspection record of each licensed assisted
  living place outside Evanston that /help/ lists, built by tools/build_records.py's own page (the same fields in
  the same order, the same rules for every place, the starting price it prints);
- /senior-living-<town>/index.html: one page for each town, every licensed place that /help/ lists there in
  alphabetical order, the same facts for each, nothing ranked, a link to each record page and to /help/.

Released after a reader check of their values and a release check (private table row recczAAau8nywkepd). Nothing here
ranks, scores or recommends a place; no person's name is copied.

Run from the repository root, after tools/build_records.py:
    python3 tools/build_towns.py
"""
import io, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_hub as hub
import build_records as br

DATA = os.path.join("data", "town-records.json")


def town_read(recs, d):
    """2 Jan 2027 (ESCG worker ACQ-2118): the day the town's records were read; the file's day unless every place of
    the town carries its own (read_dates), and never a mix."""
    days = {(r.get("read_dates") or {}).get("idph", d["read"]["idph"]) for r in recs}
    if len(days) != 1:
        raise SystemExit("the records of one town were read on different days: %s" % sorted(days))
    return days.pop()


def town_slug(town):
    return "senior-living-" + re.sub(r"[^a-z0-9]+", "-", town.lower()).strip("-")


def key(name):
    return re.sub(r"^The ", "", name).lower()


def same(name, help_places):
    return bool(next((x for x in help_places if x["name"] == name), {}).get("same_operator"))


def same_operator(name):
    """The one standard sentence, with the operator clause in the per-place form that /senior-living-evanston/ carries
    for another place ("<name> has the same operator."), settled in the private table on 30 Dec 2026."""
    return "%s %s has the same operator. %s" % (hub.SAID, br.esc(name), hub.FULL)


def record_page(p, d, others, nav, price, help_places):
    town, ts = p["town"], town_slug(p["town"])
    c = {"name": p["name"], "contact": {"url": p["contact"], "label": "Its own site"}}
    h = br.build_one(p, c, d, others, nav, price)
    # The page of tools/build_records.py names Evanston where it means the place's town.
    h = h.replace("%s/%s/" % (hub.SLUG, p["slug"]), "%s/%s/" % (ts, p["slug"]))
    h = h.replace('href="/%s/%s/"' % (hub.SLUG, p["slug"]), 'href="/%s/%s/"' % (ts, p["slug"]))
    h = h.replace("for %s in Evanston:" % p["name"], "for %s in %s:" % (p["name"], town))
    h = h.replace("%s, Evanston</dd>" % p["address"], "%s, %s</dd>" % (p["address"], town))
    # 30 Dec 2026 (ESCG worker ACQ-2027, release check of #591, fault 2): main's build_records.py (#592) writes the
    # place's structured-data address with "addressLocality": "Evanston"; here it is the place's own town.
    h = h.replace('"addressLocality": "Evanston"', '"addressLocality": %s' % json.dumps(town))
    h = h.replace('"name": "Senior living in Evanston", "item": "%s/%s/"' % (hub.SITE, hub.SLUG),
                  '"name": "Senior living in %s", "item": "%s/%s/"' % (town, hub.SITE, ts))
    h = re.sub(r'"name": "Senior living in Evanston",\s*"item": "%s/%s/"' % (re.escape(hub.SITE), hub.SLUG),
               '"name": "Senior living in %s",\n          "item": "%s/%s/"' % (town, hub.SITE, ts), h)
    h = h.replace('<a href="/%s/">Senior living in Evanston</a></p>' % hub.SLUG,
                  '<a href="/%s/">Senior living in %s</a></p>' % (ts, town))
    h = h.replace("The other licensed assisted living in Evanston", "The other licensed assisted living in %s" % town)
    h = h.replace('<a href="/%s/">Every kind of senior living in Evanston</a>' % hub.SLUG,
                  '<a href="/%s/">Every licensed place in %s</a>' % (ts, town))
    # Titles carry the place's and the town's name and the words a family types (work order P1, part 4).
    # 29 Dec 2026: "Starting Price" only where the price section prints one (a care price, or rates without the kind);
    # a title promises only what the page shows.
    pr = next(x for x in help_places if x["name"] == p["name"]).get("price") or {}
    priced = any(pr.get(k) for k in ("assisted", "memory", "other"))
    h = h.replace("%s: State License and Inspection Record" % p["name"],
                  ("%s, %s: Assisted Living License, Inspections and Starting Price" if priced else
                   "%s, %s: Assisted Living License and Inspections") % (p["name"], town))
    # The disclosure policy: the one-sentence disclosure stands on the pages that list Westminster Place; these do not,
    # except the page of a place that data/help-places.json marks same_operator (private table row recDIYXWnI6J6A7ty),
    # where it stands once, with the operator clause in the per-place form of /senior-living-evanston/.
    h = h.replace('\n    <p class="hub__key">%s</p>' % br.disclosure(),
                  '\n    <p class="hub__key">%s</p>' % same_operator(p["name"]) if same(p["name"], help_places) else "")
    if not others:
        h = re.sub(r'\n  <section class="kind" id="others".*?</section>\n', "\n", h, flags=re.S)
    return h


def card(p, rec, help_entry, ts):
    """The same facts for every place of a town."""
    lic = help_entry["license"]
    rows = []
    if help_entry.get("kind") == "sheltered":
        nxt = help_entry.get("license_next")
        rows.append(("License", "Sheltered care (a long term care license), %s, %s to %s%s" % (
            lic["status"], br.words_iso(lic["from"]), br.words_iso(lic["to"]),
            "; the next, %s, %s to %s" % (nxt["status"], br.words_iso(nxt["from"]), br.words_iso(nxt["to"])) if nxt else "")))
        rows.append(("Beds on the record", "%d" % help_entry["beds"]))
    else:
        rows.append(("License", "Assisted living, %s, %s to %s" % (lic["status"], br.words_iso(lic["from"]), br.words_iso(lic["to"]))))
        rows.append(("Units on the record", br.units(rec["units"]) if rec else br.units(help_entry["units"])))
    rows.append(("Alzheimer&rsquo;s Special Care Program", help_entry["program"]))
    last = help_entry.get("last_annual")
    rows.append(("Last yearly inspection on the record", br.words_iso(last) if last else "none on the record"))
    facts = "\n".join("          <div><dt>%s</dt><dd>%s</dd></div>" % r for r in rows)
    go = ('<a class="place__go" href="/%s/%s/">Its license and inspection record</a>' % (ts, rec["slug"])) if rec else \
        "Its long term care record is on the State&rsquo;s lookup."
    return """      <li class="place" id="%s">
        <h3 class="place__name">%s</h3>
        <p class="place__addr">%s, %s</p>%s
        <dl class="rec">
%s
        </dl>
        <p class="place__acts">%s
          <a class="place__go" href="%s" target="_blank" rel="noopener" data-own-site>Its own site <span aria-hidden="true">&#8599;</span></a></p>
      </li>""" % (rec["slug"] if rec else br.esc(re.sub(r"[^a-z0-9]+", "-", key(help_entry["name"])).strip("-")),
                  br.esc(help_entry["name"]), br.esc(help_entry["address"]), help_entry["town"],
                  ('\n        <p class="hub__key">%s</p>' % same_operator(help_entry["name"])) if help_entry.get("same_operator") else "",
                  facts, go, help_entry["contact"])


def town_page(town, recs, help_places, shell, d):
    ts = town_slug(town)
    entries = sorted((x for x in help_places if x["town"] == town), key=lambda x: key(x["name"]))
    by_name = {r["name"]: r for r in recs}
    cards = "\n".join(card(x, by_name.get(x["name"]), x, ts) for x in entries)
    n = len(entries)
    title = "Assisted Living and Memory Care in %s, IL: Every Licensed Place" % town
    # 30 Dec 2026 (ESCG worker ACQ-2045, reader check of #602): the description says what the page lists, as its first
    # paragraph does: places licensed for assisted living or for sheltered care alone, nursing homes not listed, and a
    # starting price only where the place prints one (the sheltered-care entries carry no price and no record page).
    desc = ("Every place in %s, IL that the State licenses for assisted living, or for sheltered care alone (nursing homes "
            "are not listed), with the facts from the State&rsquo;s record and the starting price where the place prints one." % town)
    main = """<main class="band" id="main">
  <div class="wrap hub">
    <p class="eyebrow"><a href="/">Evanston Senior Care Guide</a> &middot; <a href="/help/">Help finding a community</a></p>
    <h1 class="h2">Assisted living and memory care in %(town)s: every licensed place</h1>
    <p class="hub__dek">The %(count)s in %(town)s that the State licenses for assisted living, or for sheltered care alone, in alphabetical order, each with the same facts from the State&rsquo;s record. A nursing home can also hold sheltered care beds; nursing homes are not listed here. Nothing here is ranked or recommended. Read on %(read)s.</p>

  <section class="kind" id="places" aria-labelledby="places-h">
    <h2 class="kind__h" id="places-h">The licensed places in %(town)s</h2>
    <ul class="places">
%(cards)s
    </ul>
    <p class="kind__note">%(not_total)s <a href="/senior-living-prices/">The starting price every place near Evanston prints</a></p>
  </section>

  <section class="kind" id="help" aria-labelledby="help-h">
    <h2 class="kind__h" id="help-h">Choosing between them</h2>
    <p class="kind__intro">The request for help lists every licensed place in @@TOWN_COUNT@@ towns that fits the kind of care, the town and the budget you give, with the starting price each prints.</p>
    <p class="place__acts"><a class="place__go" href="/help/">See every licensed place that fits, in @@TOWN_COUNT@@ towns</a></p>
  </section>

  <section class="res__block">
    <h2 class="res__h">Sources</h2>
    <ul class="res__list">
      <li><a href="%(lookup)s" target="_blank" rel="noopener">Illinois Department of Public Health, Facility Lookup, read %(read)s</a></li>
    </ul>
    <p class="visit__fine">Records change; the State&rsquo;s lookup is always the current one. A place is not judged, scored or recommended here. If something is wrong or out of date, write to <a href="mailto:hello@evanstonseniorcareguide.com">hello@evanstonseniorcareguide.com</a>. Educational information, not medical, legal or financial advice.</p>
  </section>
  </div>
</main>""" % {"town": town, "count": "one place" if n == 1 else "%d places" % n, "read": town_read(recs, d),
             "cards": cards, "not_total": br.NOT_TOTAL, "lookup": br.LOOKUP}
    url = "%s/%s/" % (hub.SITE, ts)
    plain = lambda t: t.replace("&rsquo;", "'")
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": plain(title), "description": plain(desc), "url": url,
          "inLanguage": "en-US", "isAccessibleForFree": True, "publishingPrinciples": hub.SITE + "/sourcing/"}
    h = re.sub(r"<main.*?</main>", lambda m: main, shell, flags=re.S)
    h = re.sub(r"<title>.*?</title>", "<title>%s | Evanston Senior Care Guide</title>" % title, h)
    h = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*"', lambda m: m.group(1) + desc + '"', h)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*"', lambda m: m.group(1) + title + '"', h)
    h = re.sub(r'(<link rel="canonical" href=")[^"]*"', lambda m: m.group(1) + url + '"', h)
    h = re.sub(r'(<meta property="og:url" content=")[^"]*"', lambda m: m.group(1) + url + '"', h)
    h = re.sub(r'<script type="application/ld\+json">.*?</script>',
               lambda m: '<script type="application/ld+json">\n%s\n</script>' % json.dumps(ld, indent=2, ensure_ascii=False), h, flags=re.S)
    return ts, h


def pages():
    d = json.load(io.open(DATA, encoding="utf-8"))
    help_places = json.load(io.open(br.HELP, encoding="utf-8"))
    printed = json.load(io.open(br.PRINTED, encoding="utf-8"))
    nav = hub.NAV.replace(' aria-current="page"', "")
    out = {}
    towns = sorted({p["town"] for p in d["places"]} | {x["town"] for x in help_places if x["town"] != "Evanston"})
    for town in towns:
        recs = sorted((p for p in d["places"] if p["town"] == town), key=lambda p: key(p["name"]))
        for p in recs:
            others = [(p2["slug"], p2["name"]) for p2 in recs if p2 is not p]
            h = record_page(p, d, others, nav, br.price_section(p["name"], help_places, printed), help_places)
            for s, nm in others:
                h = h.replace('<li><a href="/%s/%s/">%s</a></li>' % (hub.SLUG, s, nm),
                              '<li><a href="/%s/%s/">%s</a></li>' % (town_slug(town), s, nm))
            out[os.path.join(town_slug(town), p["slug"], "index.html")] = h
        shell = next(iter(out.values())) if recs else None
        if shell is None:
            continue
        ts, h = town_page(town, recs, help_places, shell, d)
        out[os.path.join(ts, "index.html")] = h
    return {k: v.replace(hub.TOWNS_MARK, str(hub.TOWN_COUNT)) for k, v in out.items()}


def build():
    for path, h in pages().items():
        os.makedirs(os.path.dirname(path), exist_ok=True)
        io.open(path, "w", encoding="utf-8", newline="\n").write(h.replace(hub.TOWNS_MARK, str(hub.TOWN_COUNT)))
        print("wrote", path)


if __name__ == "__main__":
    build()
